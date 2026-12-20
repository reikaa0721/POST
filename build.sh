set -e
mkdir -p ../shared
if [ ! -f score.wav ]; then python score.py; fi
python render.py 3840 24 0 120 silent.mp4
ffmpeg -loglevel error -y -i silent.mp4 -i score.wav -c:v copy -c:a aac -b:a 320k -movflags +faststart -metadata title="POST / 2050 — Low Water" -metadata artist="Isle Systems" ../shared/POST-2050.mp4
