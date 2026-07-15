#!/usr/bin/env bash
# One-time setup: isolated venv + Piper TTS + a small (cheap) English voice model.
# Safe to re-run; skips steps that are already done.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

if [ ! -x .venv/bin/python ]; then
  PY=/usr/bin/python3.12
  command -v "$PY" >/dev/null || PY=python3
  "$PY" -m venv --without-pip .venv
  curl -sSL https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
  ./.venv/bin/python /tmp/get-pip.py
fi

./.venv/bin/pip show piper-tts >/dev/null 2>&1 || ./.venv/bin/pip install piper-tts -q

mkdir -p models
if [ ! -f models/en_US-lessac-low.onnx ]; then
  base="https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/low"
  curl -sL -o models/en_US-lessac-low.onnx "$base/en_US-lessac-low.onnx"
  curl -sL -o models/en_US-lessac-low.onnx.json "$base/en_US-lessac-low.onnx.json"
fi

echo "read-aloud setup complete."
