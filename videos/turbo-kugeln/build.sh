#!/usr/bin/env bash
# Baut turbo-kugeln.mp4 (rund 5 Minuten auf 4 Kernen)
set -euo pipefail
cd "$(dirname "$0")"; [ -d venv ] || { uv venv -q -p 3.12 venv; uv pip install -q -p venv/bin/python numba numpy opencv-python-headless pillow; }
PY=venv/bin/python; $PY sim.py; $PY ton.py; rm -rf f; for k in 0 1 2 3; do $PY bild.py $k 4 & done; wait
ffmpeg -v error -y -framerate 60 -i f/%05d.jpg -i ton.wav -af "loudnorm=I=-14:TP=-1.5" -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 26 turbo-kugeln.mp4
