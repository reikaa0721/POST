#!/bin/bash
set -eu
if [ "${1:-}" != mux ];then
 python render.py 1280 30 0 120 webraw.mp4
fi
ffmpeg -v error -y -i webraw.mp4 -c:v libx264 -threads 2 -preset veryfast -crf 22 -g 30 -keyint_min 30 -sc_threshold 0 -bf 0 -pix_fmt yuv420p webbase.mp4
bash export.sh webbase.mp4 film.mp4 cut.mp4
