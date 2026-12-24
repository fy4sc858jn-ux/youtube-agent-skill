#!/usr/bin/env bash
# Baut rennen-3d.mp4. Zuerst einmal ../oma-turbo/build.sh starten (Stimmen). Der 3D-Teil dauert auf 4 Kernen ueber eine Stunde.
set -euo pipefail
cd "$(dirname "$0")"
R=https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models
mkdir -p models
[ -f models/car.glb ] || curl -fsSL -o models/car.glb $R/CarConcept/glTF-Binary/CarConcept.glb
[ -f models/toy.glb ] || curl -fsSL -o models/toy.glb $R/ToyCar/glTF-Binary/ToyCar.glb
[ -d venv ] || { uv venv -q -p 3.13 venv; uv pip install -q -p venv/bin/python bpy==5.3.1 numpy opencv-python-headless; }
xargs -a lines.txt -d '\n' -P4 -I{} bash -c 'IFS="|" read -r a b c d e f <<< "$1"; bash say.sh "$a" "$b" "$c" "$d" "$e" "$f"' _ {}
../oma-turbo/v/bin/python audio.py
[ -d ph/m ] || venv/bin/python -I ph_get.py h:german_town_street:8k m:modular_urban_apartments_facade:2k m:street_lamp_01:1k m:concrete_road_barrier:2k m:jacaranda_tree:1k t:asphalt_04:2k t:concrete_pavers:2k t:concrete_pavement:2k
venv/bin/python scene2.py render 0 1   # scene.py: erste, einfachere Fassung
venv/bin/python rauch3d.py   # Startszene ohne Rauch (fr3) + rauch.json
cp fr3/*.jpg fr2/
rm -rf o f; node r.js 0 2 & node r.js 1 2 & wait
venv/bin/python zusammen.py fr2
ffmpeg -v error -y -framerate 24 -i f/%05d.jpg -i audio.wav -af "loudnorm=I=-14:TP=-1.5,apad" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -ar 44100 -b:a 192k -movflags +faststart -t 18 rennen-3d.mp4
