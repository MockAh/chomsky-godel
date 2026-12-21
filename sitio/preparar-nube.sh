#!/usr/bin/env bash
# Crea sitio/.venv con lo necesario para el sitio, las pruebas y vista.py (P-43).
# Para una máquina nueva (Claude Code en la nube). Si ya está listo, no hace nada.
set -euo pipefail
cd "$(dirname "$0")"
if ! .venv/bin/python -c "import fastapi, uvicorn, argon2, pytest, httpx, playwright" 2>/dev/null; then
  python3 -m venv .venv
  .venv/bin/python -m pip install -q --disable-pip-version-check -r requirements-dev.txt
fi
echo "sitio/.venv listo: $(.venv/bin/python --version)"
