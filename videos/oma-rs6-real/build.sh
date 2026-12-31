#!/usr/bin/env bash
# Baut oma-rs6-real.mp4. Vorher einmal ../oma-turbo/build.sh starten (Stimmen).
# Braucht node mit playwright, ffmpeg und ein Python 3.11 mit bpy, numpy, scikit-image, pillow: PY=<pfad> bash build.sh
# Das Rendern dauert auf 4 Kernen rund 4 Stunden; fertige Bilder in f/ bleiben liegen, ein Abbruch schadet also nicht.
set -euo pipefail
cd "$(dirname "$0")"; PY=${PY:-python3}
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
"$PY" daten.py
../oma-turbo/v/bin/python audio.py
mkdir -p f tex; node figur.js; bash film.sh "$PY" 3
"$PY" szene.py zapf platte platte=1 b=1080 spp=40
"$PY" szene.py front platte titel=1 t=34.4 b=1080 spp=40 mb=0 ev=1.05; mv platte/00826.jpg platte/titel.jpg
bash schnitt.sh
