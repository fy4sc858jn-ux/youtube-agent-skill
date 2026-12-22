#!/usr/bin/env bash
# Builds oma-turbo.mp4. Needs python3, node with playwright, ffmpeg (rubberband) and the Inter font.
set -euo pipefail
cd "$(dirname "$0")"
[ -d v ] || { python3 -m venv v; v/bin/pip -q install piper-tts numpy; }
for n in thorsten-low kerstin-low; do
  [ -f voices/$n/de-$n.onnx ] && continue
  mkdir -p voices/$n
  curl -fsSL https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-de-$n.tar.gz | tar xz -C voices/$n
done
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e"' _ {}
v/bin/python audio.py
rm -rf f
pids=(); for k in 0 1 2 3; do node r.js render $k 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
# The last 0.4 s show the cover, so it can be picked as the thumbnail frame.
for i in $(seq 1230 1241); do cp ../covers/oma-turbo-vertikal.jpg f/$(printf %05d "$i").jpg; done
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 41.4 "${1:-oma-turbo.mp4}"
