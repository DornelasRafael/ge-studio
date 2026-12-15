#!/bin/sh
# Fila de render das animações v01 (Remotion 4.0.548). Sobreposições em ProRes 4444 com alfa; telas cheias opacas em H.264.
# Não sobrescreve: o remotion.config.ts proíbe sobrescrever saída.
set -e
cd "$(dirname "$0")"
OUT="../out/motion_v01"; mkdir -p "$OUT"; V=v01; C=14
alfa() { npx remotion render "$1" "$OUT/Tendencia_Esportiva_$1_$V.mov" --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png --concurrency=$C --log=error; echo "ok $1"; }
opaco() { npx remotion render "$1" "$OUT/Tendencia_Esportiva_$1_$V.mp4" --codec=h264 --crf=16 --pixel-format=yuv420p --image-format=jpeg --jpeg-quality=95 --concurrency=$C --log=error; echo "ok $1"; }
alfa mo01; opaco mo02; alfa mo03; alfa mo04; alfa mo05; alfa mo06; opaco mo07; alfa lg01
echo FILA_OK
