#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODEL="$DIR/models/en_US-lessac-low.onnx"
PIPER="$DIR/.venv/bin/piper"

if [ "$#" -eq 0 ]; then
  echo "usage: speak.sh file1.txt [file2.txt ...]" >&2
  exit 1
fi

for f in "$@"; do
  echo "-- speaking: $f --"
  wav="$(mktemp --suffix=.wav)"
  "$PIPER" -m "$MODEL" -f "$wav" < "$f"
  aplay -q "$wav"
  rm -f "$wav"
done
