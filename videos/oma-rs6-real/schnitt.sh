#!/usr/bin/env bash
# Legt die 2D-Ebene ueber die gerenderten Bilder und schneidet Bild und Ton zusammen.
set -euo pipefail
cd "$(dirname "$0")"; C=../covers/oma-rs6-real-vertikal.jpg
node r.js cover "$C"
rm -rf g; pids=(); for k in 0 1 2 3; do node r.js render $k 4 & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
# Die letzten 0,4 s zeigen das Titelbild, damit man es als Vorschaubild waehlen kann.
for i in $(seq 1430 1439); do cp "$C" g/0$i.jpg; done
ffmpeg -v error -y -framerate 24 -i g/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,aresample=44100,lowpass=f=16000,alimiter=limit=0.6:level=0" -c:v libx264 -preset medium -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 256k -movflags +faststart -shortest oma-rs6-real.mp4
