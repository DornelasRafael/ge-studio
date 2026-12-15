#!/bin/bash
# previa.sh <versao> [video.mp4] : prévia lado a lado (réplica | referência), metade do tamanho, com o áudio da réplica
v=$1
if [ -z "$v" ]; then echo "uso: previa.sh <versao> [video.mp4]"; exit 2; fi
source "$(dirname "$0")/_comum.sh"
src=${2:-out/$NOME-$v.mp4}
IFS=x read w h < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$src" | tr -d '\r')
w=$((w/2/2*2)); h=$((h/2/2*2))
ffmpeg -v error -y -i "$src" -i refs/referencia.mp4 -filter_complex \
"[0:v]scale=$w:$h,setsar=1[a];[1:v]scale=$w:$h,setsar=1[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
-map "[v]" -map "0:a?" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart "out/previa-lado-a-lado-$v.mp4"
ls -la "out/previa-lado-a-lado-$v.mp4"
