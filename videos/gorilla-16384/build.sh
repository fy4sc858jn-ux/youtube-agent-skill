#!/bin/bash
# Braucht: Blender als Python-Modul (PY), numpy/numba/cv2/pillow (T), Assets ueber ../kolben-3d/ph_get.py, Ausgabeordner EN
set -e; cd "$(dirname "$0")"; : "${PY:?}" "${T:?}" "${EN:?}"; export PY EN
[ -e bild.png ] || $PY bild.py bild.png
bash render.sh; $T ton.py; rm -rf f; for k in 0 1 2 3; do $T fertig.py $k 4 & done; wait
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i ton.wav -af "loudnorm=I=-14:TP=-2.5,aresample=44100,alimiter=limit=0.8:level=false,apad" -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 18.4 gorilla-16384.mp4
