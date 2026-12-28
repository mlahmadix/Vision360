#!/bin/bash
# Usage, depuis le dossier d'un épisode : bash ../../render.sh ../../../videos/bipo-ep05-titre.mp4
set -e
OUT="$1"; mkdir -p v out "$(dirname "$OUT")"
python3 son.py
ffmpeg -y -v error -i v/mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.8:level=false" -ar 48000 v/final.wav
S=$(python3 -c "from tl import *;print(' '.join(s[1] for s in shots))")
A=""; B=""; i=0; for s in $S; do if [ $((i%2)) = 0 ]; then A="$A $s"; else B="$B $s"; fi; i=$((i+1)); done
python3 draw.py r $A & P1=$!; python3 draw.py r $B & P2=$!; wait $P1; wait $P2
: > list.txt; for s in $S; do echo "file 'out/$s.mp4'" >> list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i v/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_name,width,height,duration:format=size -of compact "$OUT"
