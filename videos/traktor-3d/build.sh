#!/usr/bin/env bash
# Baut traktor-3d.mp4. Vorher ../rennen-3d/build.sh starten (venv, Automodell, Stimmen). Der 3D-Teil dauert auf 4 Kernen ueber zwei Stunden.
set -euo pipefail
cd "$(dirname "$0")"; R=../rennen-3d; PY=$R/venv/bin/python
cp trecker.py feld.py $R/
$PY -I $R/ph_get.py h:spaichingen_hill:8k h:spaichingen_hill:1k m:grass_medium_01:1k m:grass_medium_02:1k m:jacaranda_tree:1k t:brown_mud:2k t:brown_mud_03:2k t:leafy_grass:2k
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
../oma-turbo/v/bin/python audio.py
$PY $R/feld.py pos; cp $R/abgas.json .; $PY $R/feld.py render 0 1
rm -rf o f; node r.js 0 2 & node r.js 1 2 & wait
$PY zusammen.py $R/ft
ffmpeg -v error -y -framerate 24 -i f/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 20 traktor-3d.mp4
