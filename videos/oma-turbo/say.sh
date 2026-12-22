# id voice pitch text
cd "$(dirname "$0")"; mkdir -p l
echo "$4" | v/bin/python -m piper -m voices/$2/de-$2.onnx --length-scale $5 -f l/$1.raw.wav 2>/dev/null
ffmpeg -v error -y -i l/$1.raw.wav -af "rubberband=pitch=$3,silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-15:TP=-2,aresample=44100" -ac 1 l/$1.wav
echo "$1 $(ffprobe -v error -show_entries format=duration -of csv=p=0 l/$1.wav)"
