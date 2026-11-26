"""Shared fixtures. Tests run offline and write only to a temporary folder."""
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from core import config  # noqa: E402

# Loggers open their files on import, so redirect them before anything else loads.
config.LOGS_DIR = Path(tempfile.mkdtemp(prefix="synthocad-test-logs-"))

from services import gemini_service  # noqa: E402


@pytest.fixture(autouse=True)
def workspace(tmp_path, monkeypatch):
    """Redirect every generated file into tmp_path."""
    outputs = tmp_path / "outputs"
    folders = {
        "OUTPUT_DIR": outputs,
        "PY_OUTPUT_DIR": outputs / "py",
        "STEP_OUTPUT_DIR": outputs / "step",
        "JSON_OUTPUT_DIR": outputs / "json",
        "LOGS_DIR": outputs / "logs",
        "UPLOAD_DIR": outputs / "uploads",
        "PREVIEWS_DIR": outputs / "previews",
        "GLB_OUTPUT_DIR": outputs / "glb",
        "DATA_DIR": tmp_path / "data",
    }
    for name, path in folders.items():
        path.mkdir(parents=True, exist_ok=True)
        monkeypatch.setattr(config, name, path)
    (config.DATA_DIR / "uploads").mkdir()
    return tmp_path


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    """Never let a test reach Gemini or use a real API key."""
    def refuse(*args, **kwargs):
        raise AssertionError("A test tried to call the network")

    monkeypatch.setattr(gemini_service.requests, "post", refuse)
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-2.5-flash")
    monkeypatch.delenv("HOST", raising=False)
    monkeypatch.delenv("ALLOWED_HOSTS", raising=False)


@pytest.fixture
def app(offline, monkeypatch):
    from api.app import create_app

    application = create_app()
    # Importing the app loads .env; put the dummy key back.
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    return application


@pytest.fixture
def client(app):
    client = app.test_client()
    client.environ_base["HTTP_HOST"] = "localhost:5000"
    return client


@pytest.fixture
def pipeline():
    from core.main import SynthoCadPipeline

    return SynthoCadPipeline()
