#!/bin/zsh
set -e

PROJECT_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"
cd "$PROJECT_DIR"
export UV_CACHE_DIR="${UV_CACHE_DIR:-/private/tmp/synthocad-uv-cache}"
export PIP_CACHE_DIR="${PIP_CACHE_DIR:-$UV_CACHE_DIR/pip}"

PYTHON_BIN="$(command -v python3.11 || command -v python3.12 || command -v python3 || true)"
if [[ -z "$PYTHON_BIN" ]]; then
  print -u2 "Python 3.10 or newer is required. Install Python 3.11 and try again."
  read -k 1 "?Press any key to close..."
  exit 1
fi

if ! "$PYTHON_BIN" -c 'import sys; raise SystemExit(sys.version_info < (3, 10))'; then
  print -u2 "Python 3.10 or newer is required. Found: $($PYTHON_BIN --version)"
  read -k 1 "?Press any key to close..."
  exit 1
fi

VENV_PYTHON="$PROJECT_DIR/.venv-demo/bin/python"
if [[ ! -x "$VENV_PYTHON" ]]; then
  if command -v uv >/dev/null 2>&1; then
    uv venv .venv-demo --python "$PYTHON_BIN"
  else
    "$PYTHON_BIN" -m venv .venv-demo
  fi
fi

if command -v uv >/dev/null 2>&1; then
  uv pip install --python "$VENV_PYTHON" -r backend/requirements-demo.txt
else
  "$VENV_PYTHON" -m pip install -r backend/requirements-demo.txt
fi

export DISABLE_RAG=true
export PORT="${PORT:-5000}"
print "SynthoCAD is starting. Open http://localhost:${PORT} in your browser."
exec "$VENV_PYTHON" backend/api/app.py
