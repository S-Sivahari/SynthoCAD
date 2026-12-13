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
  uv pip install --python "$VENV_PYTHON" -r backend/requirements.txt
else
  "$VENV_PYTHON" -m pip install -r backend/requirements.txt
fi

# Port 5000 belongs to AirPlay on macOS, so start at 5050 and take the first free port.
export PORT="${PORT:-5050}"
while lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; do
  PORT=$((PORT + 1))
done

URL="http://localhost:${PORT}"
print "SynthoCAD is starting. Your browser will open ${URL} when it is ready."

# Open the browser once the server answers (the first start can take a minute).
(
  for _ in {1..120}; do
    if curl -fs -o /dev/null "${URL}/api/v1/health"; then
      [[ -n "$NO_BROWSER" ]] || open "$URL"
      exit 0
    fi
    sleep 1
  done
) &

exec "$VENV_PYTHON" backend/api/app.py
