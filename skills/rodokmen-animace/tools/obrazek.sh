#!/usr/bin/env bash
# Obrázek před spuštěním videa: bash obrazek.sh <video.mp4> <vteřina> "<Rod a číslo>" "<Název dílu>" <výstup.jpg>
set -euo pipefail
[ $# -eq 5 ] || { echo 'Použití: bash obrazek.sh <video.mp4> <vteřina> "<Rod a číslo>" "<Název dílu>" <výstup.jpg>' >&2; exit 2; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
ffmpeg -v error -y -ss "$2" -i "$1" -frames:v 1 "$tmp/zaber.png"
[ -s "$tmp/zaber.png" ] || { echo "CHYBA: ve vteřině $2 video žádný snímek nemá" >&2; exit 1; }
im=$(command -v magick || command -v convert)
"$im" "$tmp/zaber.png" -fill '#3b2e24' -draw 'rectangle 0,0 1280,180' \
  \( -background none -fill '#f0c36a' -font DejaVu-Sans-Bold -size 1200x45 -gravity center "caption:$3" \) -gravity North -geometry +0+22 -composite \
  \( -background none -fill white -font DejaVu-Sans-Bold -size 1200x90 -gravity center "caption:$4" \) -gravity North -geometry +0+74 -composite \
  -quality 88 "$5"
