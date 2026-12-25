#!/usr/bin/env bash
# Baut oma-schnee.mp4 aus clips/s1-s3.mp4 (vorher: clips.py). Vorher einmal ../oma-turbo/build.sh starten (Stimmen).
#   bash build.sh vorschau    baut vorschau.mp4 mit grauen Platzhaltern, ohne Runway und ohne Credits
set -euo pipefail
cd "$(dirname "$0")"
C=clips; AUS=oma-schnee.mp4
if [ "${1:-}" = vorschau ]; then
  C=platzhalter; AUS=vorschau.mp4; mkdir -p $C
  for s in s1:6:0x5b6b7a s2:4:0x7a6b8a s3:6:0x5b7a6b; do IFS=: read -r n d f <<< "$s"
    ffmpeg -v error -y -f lavfi -i "color=$f:s=1080x1920:r=24:d=$d" -vf "drawtext=font=Inter:text='Clip $n':fontsize=90:fontcolor=white:x=(w-tw)/2:y=(h-th)/2" -pix_fmt yuv420p $C/$n.mp4
  done
fi
for n in s1 s2 s3; do [ -f $C/$n.mp4 ] || { echo "Es fehlt $C/$n.mp4, erst: python clips.py $n"; exit 1; }; done
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
../oma-turbo/v/bin/python audio.py
rm -rf o; node r.js 0 2 & p=$!; node r.js 1 2; wait $p
N="fps=24,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts=PTS-STARTPTS"
ffmpeg -v error -y -i $C/s1.mp4 -i $C/s2.mp4 -i $C/s3.mp4 -framerate 24 -i o/%05d.png -i audio.wav -filter_complex \
 "[0:v]$N,tpad=stop_mode=clone:stop_duration=1,trim=duration=6[a];[1:v]$N,tpad=stop_mode=clone:stop_duration=1,trim=duration=4[b];[2:v]$N,tpad=stop_mode=clone:stop_duration=1,trim=duration=6[c];[a][b][c]concat=n=3:v=1:a=0[v];[v][3:v]overlay=format=auto,format=yuv420p[out]" \
 -map '[out]' -map 4:a -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset medium -crf 19 -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 16 $AUS
