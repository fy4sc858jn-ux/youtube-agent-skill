#!/usr/bin/env bash
# Baut oma-rs6.mp4. Vorher einmal ../oma-turbo/build.sh starten (Stimmen). Braucht node mit playwright, npm und ffmpeg.
set -euo pipefail
cd "$(dirname "$0")"
[ -d node_modules/three ] || npm i --no-save --no-package-lock --silent three@0.188 esbuild
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
../oma-turbo/v/bin/python audio.py
node_modules/.bin/esbuild film.js --bundle --outfile=film.bundle.js --log-level=warning
node r.js cover ../covers/oma-rs6-vertikal.jpg
rm -rf f; pids=(); for k in 0 1 2 3; do node r.js render $k 4 & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
# Die letzten 0,4 s zeigen das Titelbild, damit man es als Vorschaubild waehlen kann.
for i in $(seq 936 947); do cp ../covers/oma-rs6-vertikal.jpg f/$(printf %05d "$i").jpg; done
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,aresample=44100,lowpass=f=16000,alimiter=limit=0.6:level=0" -c:v libx264 -preset medium -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 256k -movflags +faststart -shortest oma-rs6.mp4
