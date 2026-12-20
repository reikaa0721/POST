#!/bin/bash
set -euo pipefail
file=$1
out=$2
short=$3
ffmpeg -nostdin -y -v error -i "$file" -i beat.wav -c:v copy -c:a aac -b:a 320k -movflags +faststart "$out"
# The inputs are closed GOP, with one keyframe per second and no reordering.
for pair in "0 4" "20 40" "44 54" "66 74" "88 94" "100 103" "110 112" "113 120"
do
 read -r begin end <<< "$pair"
 printf 'file %s\ninpoint %s\noutpoint %s\n' "$file" "$begin" "$end"
done > "$file.edl"
ffmpeg -nostdin -v error -y -f concat -safe 0 -i "$file.edl" -i short.wav -c:v copy -c:a aac -b:a 320k -movflags +faststart "$short"
