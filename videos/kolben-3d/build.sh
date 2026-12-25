#!/usr/bin/env bash
# Baut kolben-3d.mp4 (Rendern dauert auf 4 Kernen rund 80 Minuten)
set -euo pipefail
cd "$(dirname "$0")"; [ -d venv ] || { uv venv -q -p 3.13 venv; uv pip install -q -p venv/bin/python bpy numpy numba opencv-python-headless pillow; }
PY=$PWD/venv/bin/python; python3 ph_get.py h:machine_shop_02:2k m:garden_gnome:1k m:rubber_duck_toy:1k; mkdir -p blend ft
for n in 2 1 3 4; do $PY szene.py bau $n; $PY szene.py render $n; done
export PYTHONPATH=$PWD/../physik-kern; $PY ton.py; rm -rf f; for k in 0 1 2 3; do $PY fertig.py ft $k 4 & done; wait
ffmpeg -v error -y -framerate 24 -i f/%05d.jpg -i ton.wav -af "loudnorm=I=-14:TP=-2.5,aresample=44100,alimiter=limit=0.8:level=false,apad" -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 23.83 kolben-3d.mp4
