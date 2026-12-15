#!/bin/bash
# misturar.sh <versao> <saida.mp4> [obturador=180|360] : junta os 4 passes a 240 qps em 30 qps com desfoque de movimento e o áudio original.
# Se src/projeto.json tiver "eco" {ate, fim, pesos}, a abertura ganha o rastro do original (janela de 16 subquadros que termina
# 1/4 de quadro depois do instante, com peso crescente até o presente), inteiro até o quadro "ate" e sumindo em S até "fim".
v=$1; out=$2; ob=${3:-180}
if [ -z "$v" ] || [ -z "$out" ]; then echo "uso: misturar.sh <versao> <saida.mp4> [180|360]"; exit 2; fi
source "$(dirname "$0")/_comum.sh"
if [ "$ob" = "360" ]; then F="format=gbrp16le,tmix=frames=8:weights='1 2 3 3 3 3 2 1',select='eq(mod(n\,8)\,3)',setpts=N/(30*TB)"
else F="format=gbrp16le,tmix=frames=4:weights='1 2 2 1',select='eq(mod(n\,8)\,1)',setpts=N/(30*TB)"; fi
ECO=$(python3 -c "
import json; e = json.load(open('src/projeto.json')).get('eco')
print('' if not e else '%d %d %d %d %s' % (e.get('de', 0), e.get('cheio', 0), e['ate'], e['fim'], ' '.join(str(p) for p in e['pesos'])))")
A=(); MAPA=()
if [ -f assets/audio-original.m4a ]; then A=(-i assets/audio-original.m4a); MAPA=(-map 4:a -c:a aac -b:a 256k); fi
G="[0:v]split[s0][e0];[1:v]split[s1][e1];[2:v]split[s2][e2];[3:v]split[s3][e3];[s0]$F[a];[s1]$F[b];[s2]$F[c];[s3]$F[d];[a][b][c][d]mix=inputs=4[n]"
if [ -n "$ECO" ]; then
  set -- $ECO; DE=$1; CHEIO=$2; ATE=$3; FIM=$4; shift 4; PESOS="$*"
  FE="trim=end_frame=$(( (FIM + 3) * 8 )),format=gbrp16le,tmix=frames=16:weights='$PESOS',select='eq(mod(n\,8)\,2)',setpts=N/(30*TB)"
  U="clip((T*30-$ATE)/($FIM-$ATE)\,0\,1)"; U0="clip((T*30-$DE)/max($CHEIO-$DE\,0.001)\,0\,1)"
  G="$G;[e0]$FE[ea];[e1]$FE[eb];[e2]$FE[ec];[e3]$FE[ed];[ea][eb][ec][ed]mix=inputs=4[eco];[n][eco]blend=all_expr='A+(B-A)*(1-(3*pow($U\,2)-2*pow($U\,3)))*(3*pow($U0\,2)-2*pow($U0\,3))':enable='lt(t\,$(python3 -c "print(($FIM+1)/30)"))'[m];[m]format=yuv420p[v]"
else
  G="$G;[e0]nullsink;[e1]nullsink;[e2]nullsink;[e3]nullsink;[n]format=yuv420p[v]"
fi
ffmpeg -v error -y -i "work/render/sub240-$v-d0.mp4" -i "work/render/sub240-$v-d1.mp4" -i "work/render/sub240-$v-d2.mp4" -i "work/render/sub240-$v-d3.mp4" "${A[@]}" -filter_complex "$G" \
-map "[v]" "${MAPA[@]}" -r 30 -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -t "$DUR" -movflags +faststart "$out"
ffprobe -v error -show_entries stream=codec_type,r_frame_rate,nb_frames,duration -of compact "$out"
