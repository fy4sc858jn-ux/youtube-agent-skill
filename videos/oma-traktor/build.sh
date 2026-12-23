#!/usr/bin/env bash
# Builds oma-traktor.mp4. Run ../oma-turbo/build.sh once first: it installs the voices used here.
set -euo pipefail
cd "$(dirname "$0")"
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
../oma-turbo/v/bin/python audio.py
node r.js cover ../covers/oma-traktor-vertikal.jpg
rm -rf f
pids=(); for k in 0 1 2 3; do node r.js render $k 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
# The last 0.4 s show the cover, so it can be picked as the thumbnail frame.
for i in $(seq 750 761); do cp ../covers/oma-traktor-vertikal.jpg f/$(printf %05d "$i").jpg; done
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 25.4 "${1:-oma-traktor.mp4}"
