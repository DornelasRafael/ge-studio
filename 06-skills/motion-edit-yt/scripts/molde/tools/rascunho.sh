#!/bin/bash
# rascunho.sh <versao> : prévia rápida a 30 qps (qualidade draft) com o mix de som por cima (voz + trilha + efeitos), para a
# pessoa ver e ouvir a edição ANTES do render final. Saída: out/<projeto>-rascunho-<versao>.mp4
# Rode depois de montar.py + snap.sh e de tools/local/mixar_audio.py. Só depois do OK da pessoa: ./tools/render_final.sh <versao>
v=$1
if [ -z "$v" ]; then echo "uso: rascunho.sh <versao>   (ex.: v1)"; exit 2; fi
source "$(dirname "$0")/_comum.sh"
[ -s work/audio/mix_final.wav ] || { echo "falta work/audio/mix_final.wav: rode tools/local/mixar_audio.py antes"; exit 1; }
mkdir -p work/render out
DESLOC=0 python3 tools/build.py >/dev/null || exit 1
npx --yes $HF render --quality draft -o "work/render/rascunho-$v-sem-som.mp4" > "work/render/rascunho_$v.log" 2>&1 \
  || { echo "o render do rascunho falhou"; tail -8 "work/render/rascunho_$v.log"; exit 1; }
ffmpeg -v error -y -i "work/render/rascunho-$v-sem-som.mp4" -i work/audio/mix_final.wav -map 0:v -map 1:a \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart "out/$NOME-rascunho-$v.mp4" || exit 1
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration -of compact "out/$NOME-rascunho-$v.mp4"
CAMINHO=$(cygpath -w "$PWD/out/$NOME-rascunho-$v.mp4" 2>/dev/null || echo "$PWD/out/$NOME-rascunho-$v.mp4")
echo "rascunho: $CAMINHO  (mande o caminho para a pessoa e espere o OK antes do render_final.sh)"
