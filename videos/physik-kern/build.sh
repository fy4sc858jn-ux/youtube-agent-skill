#!/usr/bin/env bash
# build.sh <ordner>: baut <ordner>/<ordner>.mp4
set -euo pipefail
cd "$(dirname "$0")"; PY=${PY:-$PWD/venv/bin/python}
[ -x "$PY" ] || { uv venv -q -p 3.12 venv; uv pip install -q -p venv/bin/python numba numpy opencv-python-headless pillow; }
export PYTHONPATH=$PWD; cd "../$1"; $PY sim.py; $PY ton.py; rm -rf f; for k in 0 1 2 3; do $PY bild.py $k 4 & done; wait
ffmpeg -v error -y -framerate 60 -i f/%05d.jpg -i ton.wav -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t $($PY -c "import sim;print(sim.END)") "$(basename "$1").mp4"
