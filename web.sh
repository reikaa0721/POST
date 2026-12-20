set -e
python render.py 1280 24 0 120 websilent.mp4
ffmpeg -y -loglevel error -i websilent.mp4 -i score.wav -c:v libx264 -preset veryfast -threads 2 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart POST-2050.mp4
