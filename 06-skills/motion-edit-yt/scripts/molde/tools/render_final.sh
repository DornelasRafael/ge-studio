#!/bin/bash
# render_final.sh <versao> : 4 renders a 240 qps defasados em 1/4 de subquadro (32 amostras por quadro de 30 qps),
# média ponderada (desfoque de movimento, obturador de 180°) e o áudio original -> out/<projeto>-<versao>.mp4
# Não editar src/ enquanto roda (cada passe remonta as cenas).
# Workers: 8 sem o modo de pouca memória (testado em 26/11/2026 num i7 de 16 núcleos e 32 GB: passe de 4m20s -> 1m31s, mesmos
# 456 quadros, travadas.py igual, PSNR 53 dB contra o render com 1 worker). 12 workers ficou mais lento. Em máquina com pouca
# RAM (<= 8 GB) use RENDER_OPCOES="--low-memory-mode" ./tools/render_final.sh <versao>.
RENDER_OPCOES=${RENDER_OPCOES:---no-low-memory-mode --workers 8}
set -e
v=$1
if [ -z "$v" ]; then echo "uso: render_final.sh <versao>"; exit 2; fi
source "$(dirname "$0")/_comum.sh"
mkdir -p work/render out
for i in 0 1 2 3; do
  if [ -s "work/render/sub240-$v-d$i.mp4" ]; then echo "d$i já existe"; continue; fi
  DESLOC=$(python3 -c "print($i/4)") python3 tools/build.py >/dev/null
  npx --yes $HF render --fps 240 --quality delivery --crf 12 $RENDER_OPCOES -o "work/render/sub240-$v-d$i.mp4" > "work/render/render_$v-d$i.log" 2>&1 || true
  if [ ! -s "work/render/sub240-$v-d$i.mp4" ]; then echo "falhou d$i"; tail -8 "work/render/render_$v-d$i.log"; exit 1; fi
  echo "d$i ok"
done
DESLOC=0 python3 tools/build.py >/dev/null
./tools/misturar.sh "$v" "out/$NOME-$v.mp4" 180
