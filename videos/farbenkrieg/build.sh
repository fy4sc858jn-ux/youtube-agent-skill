#!/usr/bin/env bash
# Baut farbenkrieg.mp4. Die Python-Umgebung kommt aus ../physik-kern (dort einmal build.sh laufen lassen).
set -euo pipefail
cd "$(dirname "$0")"; PY=${PY:-$PWD/../physik-kern/venv/bin/python}; export PYTHONPATH=../physik-kern
$PY sim.py; rm -rf f; pids=(); ($PY ton.py; $PY bild.py cover) & pids+=($!); for k in 0 1 2 3; do $PY bild.py $k 4 & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
ffmpeg -v error -y -framerate 60 -i f/%05d.jpg -i ton.wav -af "loudnorm=I=-14:TP=-1.5,aresample=44100,lowpass=f=16000,alimiter=limit=0.6:level=0" -c:v libx264 -preset faster -crf 21 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 256k -movflags +faststart -shortest farbenkrieg.mp4
