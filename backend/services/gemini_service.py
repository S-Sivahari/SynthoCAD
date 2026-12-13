"""Gemini LLM Service - Production-safe REST API client with error recovery."""
import os
import re
import time
import requests
import sys
from pathlib import Path
from typing import Optional, Tuple
from dotenv import load_dotenv

sys.path.append(str(Path(__file__).parent.parent))

from services.error_recovery_service import NonRetryableError

# Load environment variables
load_dotenv()

# Import error recovery service
try:
    from services.error_recovery_service import ErrorRecoveryService, RetryConfig, RetryableError
    from core import config
    ERROR_RECOVERY_ENABLED = config.RETRY_ENABLED if hasattr(config, 'RETRY_ENABLED') else True
except ImportError:
    ERROR_RECOVERY_ENABLED = False
    print("[WARNING] Error recovery service not available")

# API configuration
BASE_URL = "https://generativelanguage.googleapis.com/v1beta"
MODEL_NAME_PATTERN = re.compile(r"^gemini-[A-Za-z0-9.-]+$")
DEFAULT_MODEL = "gemini-2.5-flash"

# Rate limits: how often to try, and the longest wait worth sitting through.
RATE_LIMIT_ATTEMPTS = 3
MAX_RATE_LIMIT_WAIT_SECONDS = 60


class GeminiResponseError(RuntimeError):
    """Gemini answered, but without a complete, usable text response."""


class GeminiQuotaError(NonRetryableError):
    """The request quota is exhausted; retrying now cannot succeed."""


def _rate_limit_details(resp) -> Tuple[bool, Optional[str], Optional[float]]:
    """Read (daily quota hit, quota limit, suggested wait in seconds) from a 429."""
    daily, limit, delay = False, None, None
    try:
        details = resp.json()["error"].get("details", [])
    except (ValueError, KeyError, TypeError, AttributeError):
        return daily, limit, delay

    for detail in details:
        for violation in detail.get("violations", []):
            if "PerDay" in violation.get("quotaId", ""):
                daily, limit = True, violation.get("quotaValue")
        match = re.fullmatch(r"(\d+(?:\.\d+)?)s", str(detail.get("retryDelay", "")))
        if match:
            delay = float(match.group(1))
    return daily, limit, delay


def _format_wait(seconds: float) -> str:
    seconds = int(round(seconds))
    if seconds < 60:
        return f"{seconds}s"
    hours, minutes = divmod(round(seconds / 60), 60)
    return f"{hours}h {minutes}m" if hours else f"{minutes}m"


def _extract_text_from_response(resp_json: dict) -> str:
    """Extract text from a Gemini API response, rejecting incomplete answers."""
    candidates = (resp_json or {}).get("candidates") or []
    if not candidates:
        feedback = (resp_json or {}).get("promptFeedback", {})
        raise GeminiResponseError(f"Gemini returned no answer. {feedback.get('blockReason', '')}".strip())

    first = candidates[0]
    finish_reason = first.get("finishReason")
    if finish_reason == "MAX_TOKENS":
        raise GeminiResponseError(
            "Gemini's answer was cut off at the output limit. "
            "Use fewer or simpler features."
        )

    parts = first.get("content", {}).get("parts", [])
    text = "".join(p["text"] for p in parts if isinstance(p.get("text"), str))
    if not text:
        raise GeminiResponseError(f"Gemini returned an empty answer (finishReason={finish_reason}).")
    return text


def _redact_api_key(message: str, api_key: str) -> str:
    """Keep request exceptions useful without writing credentials to logs."""
    return str(message).replace(api_key, "[redacted]") if api_key else str(message)


def call_gemini(prompt: str, model: Optional[str] = None, max_tokens: Optional[int] = None,
                temperature: float = 0.1, json_mode: bool = False) -> str:
    """
    Call Google Gemini REST API with automatic retry and error recovery.

    Args:
        json_mode: When True, sets responseMimeType to application/json so Gemini
                   is constrained to output valid JSON. Use for all structured
                   generation calls (SCL JSON, plausibility checks, etc.).
    """
    if ERROR_RECOVERY_ENABLED:
        error_recovery = ErrorRecoveryService()
        retry_config = RetryConfig(
            max_attempts=getattr(config, 'RETRY_MAX_ATTEMPTS', 3),
            initial_delay=getattr(config, 'RETRY_INITIAL_DELAY', 1.0),
            max_delay=getattr(config, 'RETRY_MAX_DELAY', 60.0),
            exponential_base=getattr(config, 'RETRY_EXPONENTIAL_BASE', 2.0)
        )
        return error_recovery.execute_with_retry(
            _call_gemini_internal,
            config=retry_config,
            operation_name="gemini_api_call",
            prompt=prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            json_mode=json_mode,
        )
    else:
        return _call_gemini_internal(prompt, model, max_tokens, temperature, json_mode=json_mode)


def _call_gemini_internal(prompt: str, model: Optional[str] = None, max_tokens: Optional[int] = None,
                          temperature: float = 0.1, json_mode: bool = False) -> str:
    """Internal Gemini API call (without retry wrapper)."""
    
    # Get API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment")
    
    # Use specified model or default
    if model is None:
        model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL)
    
    if not MODEL_NAME_PATTERN.match(model):
        raise ValueError(f"Invalid Gemini model name '{model}'. Check GEMINI_MODEL in .env.")
    
    # Build request
    url = f"{BASE_URL}/models/{model}:generateContent"
    gen_config = {"temperature": float(temperature)}
    if max_tokens is not None:
        gen_config["maxOutputTokens"] = int(max_tokens)
    if json_mode:
        gen_config["responseMimeType"] = "application/json"
    
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": gen_config
    }
    
    # Short rate limits are waited out here. Anything longer fails at once.
    for attempt in range(RATE_LIMIT_ATTEMPTS):
        try:
            resp = requests.post(url, params={"key": api_key}, json=body, timeout=120)
        except requests.RequestException as exc:
            raise RuntimeError(_redact_api_key(str(exc), api_key)) from None
        
        if resp.status_code == 429:
            daily, limit, delay = _rate_limit_details(resp)
            if daily:
                allowance = f" ({limit} requests per day)" if limit else ""
                retry = f" Try again in about {_format_wait(delay)}," if delay else " Try again later,"
                raise GeminiQuotaError(
                    f"The daily Gemini quota for {model}{allowance} is used up."
                    f"{retry} or enable billing for your API key."
                )
            wait = delay if delay is not None else (attempt + 1) * 10
            if wait > MAX_RATE_LIMIT_WAIT_SECONDS or attempt == RATE_LIMIT_ATTEMPTS - 1:
                raise GeminiQuotaError(
                    f"Gemini is rate limiting requests. Try again in about {_format_wait(wait)}."
                )
            print(f"  Rate limited. Waiting {_format_wait(wait)} before retry...")
            time.sleep(wait)
            continue
        
        if resp.status_code >= 500:
            # Server error - retryable
            message = (
                "Gemini is overloaded right now (503). Please try again in a minute."
                if resp.status_code == 503 else f"Gemini server error: {resp.status_code}"
            )
            raise (RetryableError if ERROR_RECOVERY_ENABLED else RuntimeError)(message)
        
        try:
            resp.raise_for_status()
        except requests.HTTPError as exc:
            raise RuntimeError(_redact_api_key(str(exc), api_key)) from None
        data = resp.json()
        return _extract_text_from_response(data)
