set -e
python render.py 768 10 44 120 B.mp4
printf 'file A.mp4\nfile B.mp4\n' >parts
ffmpeg -v error -y -f concat -i parts -i beat.wav -c:v copy -c:a aac -b:a 192k preview.mp4
