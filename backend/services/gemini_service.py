"""Gemini LLM Service - Production-safe REST API client with error recovery."""
import os
import re
import time
import requests
import sys
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

sys.path.append(str(Path(__file__).parent.parent))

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


class GeminiResponseError(RuntimeError):
    """Gemini answered, but without a complete, usable text response."""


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
    print(f"[DEBUG] Request URL: {url}")
    
    gen_config = {"temperature": float(temperature)}
    if max_tokens is not None:
        gen_config["maxOutputTokens"] = int(max_tokens)
    if json_mode:
        gen_config["responseMimeType"] = "application/json"
    
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": gen_config
    }
    
    # Retry logic for rate limits (internal simple retry)
    max_retries = 3
    for attempt in range(max_retries):
        try:
            resp = requests.post(url, params={"key": api_key}, json=body, timeout=120)
        except requests.RequestException as exc:
            raise RuntimeError(_redact_api_key(str(exc), api_key)) from None
        
        if resp.status_code == 429:
            wait_time = (attempt + 1) * 10
            print(f"  Rate limited. Waiting {wait_time}s before retry...")
            time.sleep(wait_time)
            continue
        
        if resp.status_code >= 500:
            # Server error - retryable
            if ERROR_RECOVERY_ENABLED:
                raise RetryableError(f"Gemini server error: {resp.status_code}")
            raise RuntimeError(f"Gemini server error: {resp.status_code}")
        
        try:
            resp.raise_for_status()
        except requests.HTTPError as exc:
            raise RuntimeError(_redact_api_key(str(exc), api_key)) from None
        data = resp.json()
        return _extract_text_from_response(data)
    
    # Rate limit exhausted
    if ERROR_RECOVERY_ENABLED:
        raise RetryableError(f"Failed after {max_retries} retries due to rate limiting")
    raise RuntimeError(f"Failed after {max_retries} retries due to rate limiting")
