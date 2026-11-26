"""Input sanitising and request guards for the local SynthoCAD server."""
import os
import re
from pathlib import Path
from typing import Optional
from urllib.parse import urlsplit

LOOPBACK_HOSTS = {"localhost", "127.0.0.1", "::1"}
SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}

# CORS origins allowed in addition to the server's own origin (local dev servers).
LOCAL_ORIGIN_PATTERN = r"^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$"


def safe_name(name: Optional[str], default: str = "output", max_length: int = 80) -> str:
    """Reduce *name* to characters that are safe in file names and generated code."""
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(name or ""))
    cleaned = cleaned.strip("._-")[:max_length]
    return cleaned or default


def resolve_within(base: Path, relative: str) -> Optional[Path]:
    """Return ``base / relative`` only if it stays inside *base*."""
    base = base.resolve()
    candidate = (base / relative).resolve()
    if candidate == base or base not in candidate.parents:
        return None
    return candidate


def bind_host() -> str:
    """Listen on this machine only unless HOST says otherwise."""
    return os.environ.get("HOST", "127.0.0.1")


def _allowed_hosts() -> Optional[set]:
    """Host names the server answers to, or None to accept any."""
    configured = os.environ.get("ALLOWED_HOSTS", "")
    if configured:
        return {h.strip().lower() for h in configured.split(",") if h.strip()}
    if bind_host() in LOOPBACK_HOSTS:
        return LOOPBACK_HOSTS
    return None


def rejection_reason(method: str, host: str, origin: Optional[str]) -> Optional[str]:
    """Explain why a request must be refused, or return None to allow it.

    The Host check blocks DNS rebinding. The Origin check stops other websites
    from driving state-changing endpoints through the user's browser.
    """
    allowed = _allowed_hosts()
    hostname = (urlsplit(f"//{host}").hostname or "").lower()
    if allowed is not None and hostname not in allowed:
        return "Host not allowed"

    if method in SAFE_METHODS or origin is None:
        return None
    if urlsplit(origin).netloc.lower() == host.lower():
        return None
    if re.match(LOCAL_ORIGIN_PATTERN, origin):
        return None
    return "Cross-origin request refused"
