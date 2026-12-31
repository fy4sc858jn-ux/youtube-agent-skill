#!/usr/bin/env bash
# Rendert alle Einstellungen nach f/ (fertige Bilder werden uebersprungen). Aufruf: film.sh <python mit bpy> [prozesse]
cd "$(dirname "$0")"; PY=${1:-python3}
printf '%s\n' ausfahrt jagd front drohne cockpit junge polizei vorbei rad tanke heck | xargs -P"${2:-3}" -I{} sh -c "$PY szene.py {} f b=\${B:-648} spp=\${SPP:-9} th=2 >> log_{}.txt 2>&1"
