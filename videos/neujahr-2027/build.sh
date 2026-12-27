#!/usr/bin/env bash
# Baut neujahr-2027.mp4: Physik und Bilder mit ../physik-kern, danach schneidet film.py Aufhaenger, Ruecklauf und Titelbild dazu.
set -euo pipefail
cd "$(dirname "$0")"; export PY=${PY:-$PWD/../physik-kern/venv/bin/python}
bash ../physik-kern/build.sh neujahr-2027
PYTHONPATH=../physik-kern "$PY" film.py cover; PYTHONPATH=../physik-kern "$PY" film.py
ffmpeg -v error -y -framerate 60 -i g/%05d.jpg -i film.wav -af "loudnorm=I=-14:TP=-1.5,aresample=44100,alimiter=limit=0.63:level=0" -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -shortest neujahr-2027.mp4
