#!/bin/bash
# Použití: bash spoj.sh <uvod.mp4> <dil.mp4> <zaver.mp4> <vystup.mp4> – úvod a závěr přes prolínačku
set -euo pipefail
u=$1; d=$2; z=$3; o=$4
du=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$u")
dd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$d")
x=0.6
o1=$(python3 -c "print($du-$x)"); o2=$(python3 -c "print($du+$dd-2*$x)")
ffmpeg -v error -y -i "$u" -i "$d" -i "$z" -filter_complex \
"[0:v][1:v]xfade=transition=fade:duration=$x:offset=$o1[v1];[v1][2:v]xfade=transition=fade:duration=$x:offset=$o2[v];\
[0:a][1:a]acrossfade=d=$x[a1];[a1][2:a]acrossfade=d=$x[a]" -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k "$o"
echo "$o: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$o") s"
