#!/bin/bash
# Conferência da casca única (SEM Blender em paralelo: um por vez).
# uso: conferir.sh <config.json>
# Saídas em <trab>/conferencia/: grade_8vistas.png (cor chapada), grade_luz_esquerda/direita.png (cor com luz),
#   grade_barro_esquerda/direita.png (TESTE DO BARRO: cinza, sem textura, sol rasante de cada lado),
#   troca_frente.mp4, troca_34.mp4, troca_luz_video.mp4, furos.json (+ x_*.png com os furos em verde)
set -e -o pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"; command -v cygpath >/dev/null && AQUI="$(cygpath -m "$AQUI")"
CONF="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; command -v cygpath >/dev/null && CONF="$(cygpath -m "$CONF")"   # absoluto (o script entra na pasta da conferência)
PY="C:/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"; [ -f "$PY" ] || PY=python
c(){ "$PY" "$AQUI/cfg.py" "$CONF" "$1"; }
B="$(c blender)"; T="$(c trab)"
FILA="C:/GE_Studio/05-ferramentas/blender-fila/blender1.sh"
blender_b(){ if [ -f "$FILA" ]; then bash "$FILA" "$@"; else "$B" -b "$@"; fi; }   # trava "um Blender por vez"
NOMES="$(c cabecas)"; NUM=$(echo $NOMES | wc -w)
# cabeças finais: com cabelo separado vêm de final/ (e o Cabelo.blend entra no render); senão, de casca_unica/
if [ "$(c cabelo_separado)" = 1 ]; then O="$T/final"; CAB="$O/Cabelo.blend"; else O="$T/casca_unica"; CAB=""; fi
R="$T/conferencia"; mkdir -p "$R"; cd "$R"
for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z')
  echo ">> renders $N"
  blender_b "$O/pintar_$n.blend" --python-exit-code 1 --python "$AQUI/rend.py" -- "$CONF" "$R" "$n" 1000 "FLAT,cor:esq,cor:dir,barro:esq,barro:dir,furos" "$CAB" > "$R/log_rend_$n.txt" 2>&1 \
    || { echo "ERRO no render de $N (veja $R/log_rend_$n.txt)"; exit 1; }
done
A=""
for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z')
 ffmpeg -y -loglevel error -i ${n}_frente.png -i ${n}_f34e.png -i ${n}_f34d.png -i ${n}_ladoe.png -i ${n}_ladod.png -i ${n}_t34.png -i ${n}_tras2.png -i ${n}_cima.png -filter_complex "hstack=8,scale=2400:-1,drawtext=text='$N':x=10:y=10:fontsize=26:fontcolor=white:box=1:boxcolor=black" l8_$n.png
 A="$A -i l8_$n.png"
done
ffmpeg -y -loglevel error $A -filter_complex "vstack=$NUM" "$R/grade_8vistas.png"
# grades com luz: linhas = cabeças, colunas = frente, 3/4 esq, 3/4 dir, lado esq, lado dir, de baixo, câmera do vídeo
for k in esq_cor dir_cor esq_barro dir_barro; do G=""
 for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z'); I=""; F=""; j=0
  for v in frente f34e f34d ladoe ladod baixo video; do I="$I -i L_${k}_${n}_$v.png"; if [ $v = baixo ]; then F="$F[$j]crop=640:640:180:180,scale=400:400[c$j];"; else F="$F[$j]crop=640:640:180:300,scale=400:400[c$j];"; fi; j=$((j+1)); done
  ffmpeg -y -loglevel error $I -filter_complex "${F}[c0][c1][c2][c3][c4][c5][c6]hstack=7,drawtext=text='$N':x=8:y=8:fontsize=24:fontcolor=white:box=1:boxcolor=black" g_${k}_$n.png
  G="$G -i g_${k}_$n.png"; done
 ffmpeg -y -loglevel error $G -filter_complex "vstack=$NUM" "$R/grade_luz_${k}.png"
done
mv -f grade_luz_esq_cor.png grade_luz_esquerda.png; mv -f grade_luz_dir_cor.png grade_luz_direita.png
mv -f grade_luz_esq_barro.png grade_barro_esquerda.png; mv -f grade_luz_dir_barro.png grade_barro_direita.png
# vídeos de troca: 0,5 s por cabeça, 2 voltas
for vista in frente:troca_frente f34e:troca_34; do v=${vista%%:*}; out=${vista##*:}; i=0; rm -f q_*.png
 for volta in 1 2; do for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z'); cp ${n}_$v.png q_$(printf %02d $i).png; i=$((i+1)); done; done
 ffmpeg -y -loglevel error -framerate 2 -i q_%02d.png -vf "scale=800:800,fps=30,format=yuv420p" -c:v libx264 -crf 18 "$R/$out.mp4"
done
i=0; rm -f q_*.png
for volta in 1 2; do for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z'); cp L_esq_cor_${n}_video.png q_$(printf %02d $i).png; i=$((i+1)); done; done
ffmpeg -y -loglevel error -framerate 2 -i q_%02d.png -vf "scale=800:800,fps=30,format=yuv420p" -c:v libx264 -crf 18 "$R/troca_luz_video.mp4"
rm -f q_*.png
# teste de furos (cabeça inteira, faces de trás escondidas, fundo magenta): conta magenta preso dentro
blender_b --factory-startup --python-exit-code 1 --python "$AQUI/contafuros.py" -- "$CONF" "$R" 2>&1 | grep -E "FUROS|Error|Trace" || true
echo "conferir ok: $R"
