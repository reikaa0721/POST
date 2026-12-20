#!/bin/bash
set -eu
if [ "${1:-}" != mux ];then
 python beat.py
 python render.py 3840 30 0 44 first.mp4
 python render.py 3840 30 44 120 second.mp4
fi
printf 'file first.mp4\nfile second.mp4\n' >sources
ffmpeg -y -v error -f concat -i sources -c copy joined.mp4
d=${OUTDIR:-.}
bash export.sh joined.mp4 "$d/POST-Prism-4K.mp4" "$d/POST-Prism-60-4K.mp4"
python inspect_media.py "$d/POST-Prism-4K.mp4" 120
python inspect_media.py "$d/POST-Prism-60-4K.mp4" 60
