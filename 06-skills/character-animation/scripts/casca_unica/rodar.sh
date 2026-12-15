#!/bin/bash
# Casca única, do rig até a conferência, com UM Blender por vez (nunca em paralelo).
# uso: bash rodar.sh <config.json> [etapa ...]      (sem etapa = todas, nesta ordem)
#   etapas: prep dados medir rotular limpeza pintar empacotar casca tom cabelo conferir rig
#   FORCAR=1 bash rodar.sh ...  deixa refazer casca/cabelo por cima de uma rodada anterior desta MESMA pasta de trabalho.
#   O rig de saída (rig_saida) nunca é sobrescrito.
set -e -o pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"; command -v cygpath >/dev/null && AQUI="$(cygpath -m "$AQUI")"
CONF="$1"; shift || true
[ -f "$CONF" ] || { echo "uso: rodar.sh <config.json> [etapa ...]"; exit 1; }
CONF="$(cd "$(dirname "$CONF")" && pwd)/$(basename "$CONF")"; command -v cygpath >/dev/null && CONF="$(cygpath -m "$CONF")"
PY="C:/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe"; [ -f "$PY" ] || PY=python
c(){ "$PY" "$AQUI/cfg.py" "$CONF" "$1"; }
c trab >/dev/null   # valida o config (pasta de trabalho dentro de modular_v1/casca/, nada de scratchpad)
B="$(c blender)"; T="$(c trab)"
# trava global "um Blender por vez" (entre todos os agentes); sem ela, chama o Blender direto
FILA="C:/GE_Studio/05-ferramentas/blender-fila/blender1.sh"
blender_b(){ if [ -f "$FILA" ]; then bash "$FILA" "$@"; else "$B" -b "$@"; fi; }; NOMES="$(c cabecas)"; MOD="$AQUI/../modular.py"
RIG="$(c rig_entrada)"; RIGOUT="$(c rig_saida)"
ETAPAS="${*:-prep dados medir rotular limpeza pintar empacotar casca tom cabelo conferir}"
mkdir -p "$T/prep" "$T/dat" "$T/logs"
# um Blender por vez: cada chamada espera a anterior terminar (nada de &); erro de Python faz o Blender sair com erro
bl(){ local log="$1"; shift; echo ">> $(date +%H:%M:%S) blender $(basename "${@: -1}" 2>/dev/null) ... (log: $log)"
      blender_b "$@" > "$log" 2>&1 || { echo "ERRO (veja $log)"; tail -20 "$log"; exit 1; }; }
py(){ local log="$1" sc="$2"; shift 2; bl "$log" --factory-startup --python-exit-code 1 --python "$AQUI/$sc" -- "$CONF" "$@"; }
resumo(){ grep -hE "$1" "$2" || true; }
for E in $ETAPAS; do
 echo "===== etapa $E"
 case $E in
 prep)
  [ -f "$RIG" ] || { echo "rig_entrada não existe: $RIG"; exit 1; }
  for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z')
   bl "$T/logs/prep1_$n.txt" --python-exit-code 1 --python "$MOD" -- preparar_pintura --entrada "$RIG" --cabeca $N --saida "$T/prep/p1_$n.blend" --png "$T/prep/Head_${N}_orig.png"
   bl "$T/logs/prep2_$n.txt" --python-exit-code 1 --python "$MOD" -- refazer_uv --entrada "$T/prep/p1_$n.blend" --cabeca $N --saida "$T/prep/p2_$n.blend" --png "$T/prep/Head_${N}_v2.png" $(c args.refazer_uv)
  done ;;
 dados)
  for N in $NOMES; do n=$(echo $N | tr 'A-Z' 'a-z')
   py "$T/logs/dados_$n.txt" dados.py $N; py "$T/logs/dados4_$n.txt" dados4.py $N
  done ;;
 medir)
  py "$T/logs/medir.txt" medir.py; resumo "MEDI|CONFIG|CORES|^   " "$T/logs/medir.txt" ;;
 rotular)
  py "$T/logs/rotular.txt" rotular.py; resumo "molde|rotulada" "$T/logs/rotular.txt" ;;
 limpeza)
  if [ "$(c tem_bone)" = 1 ]; then   # só personagem com boné/tira/ilhós
   py "$T/logs/so_tira.txt" so_tira.py $(c args.so_tira); resumo "tira|pintas|pontas" "$T/logs/so_tira.txt"
   py "$T/logs/furo.txt" furo.py; resumo "furo" "$T/logs/furo.txt"
  fi
  py "$T/logs/limpar.txt" limpar.py $(c args.limpar); resumo "limpa" "$T/logs/limpar.txt"
  if [ "$(c tem_bone)" = 1 ]; then py "$T/logs/abrir_azul.txt" abrir_azul.py; resumo "abre|soltos" "$T/logs/abrir_azul.txt"; fi ;;
 pintar)
  for N in $NOMES; do py "$T/logs/pintar_$N.txt" pintar.py $N $(c args.pintar); resumo "pintada|PALETA" "$T/logs/pintar_$N.txt"; done ;;
 empacotar)
  for N in $NOMES; do py "$T/logs/empacotar_$N.txt" empacotar.py $N; done ;;
 casca)
  if ls "$T/casca_unica/"pintar_*.blend >/dev/null 2>&1 && [ "$FORCAR" != 1 ]; then echo "já existe $T/casca_unica (use FORCAR=1 para refazer)"; exit 1; fi
  py "$T/logs/casca.txt" casca.py $(c args.casca); resumo "QUEIXO|faixa|apagadas|dobraram|CASCA|FIM" "$T/logs/casca.txt" ;;
 tom)
  py "$T/logs/tom.txt" tom.py; resumo "TOM|LIMPA" "$T/logs/tom.txt" ;;
 cabelo)
  if [ "$(c cabelo_separado)" = 1 ]; then
   if ls "$T/final/"pintar_*.blend >/dev/null 2>&1 && [ "$FORCAR" != 1 ]; then echo "já existe $T/final (use FORCAR=1 para refazer)"; exit 1; fi
   py "$T/logs/cabelo.txt" cabelo.py; resumo "faces|CABELO|recuados|FIM" "$T/logs/cabelo.txt"
  else echo "cabelo_separado desligado no config: pulei"; fi ;;
 conferir)
  bash "$AQUI/conferir.sh" "$CONF" ;;
 rig)
  [ -n "$RIGOUT" ] || { echo "rig_saida vazio no config"; exit 1; }
  [ -e "$RIGOUT" ] && { echo "rig_saida já existe, não sobrescrevo: $RIGOUT"; exit 1; }
  if [ "$(c cabelo_separado)" = 1 ]; then P="$T/final"; X=(--cabelo "$T/final/Cabelo.blend"); else P="$T/casca_unica"; X=(); fi
  bl "$T/logs/trocar_malhas.txt" --python-exit-code 1 --python "$MOD" -- trocar_malhas --entrada "$RIG" --pasta "$P" --cabecas "$(c cabecas_virgula)" --saida "$RIGOUT" "${X[@]}"
  resumo "TROCADA|CABELO|PRONTO" "$T/logs/trocar_malhas.txt"
  bl "$T/logs/conferir_cabecas.txt" --python-exit-code 1 --python "$MOD" -- conferir_cabecas --entrada "$RIGOUT" --saida "$T/conferencia/pulo" \
     --ref "$(c ref_conferencia)" --faixa "$(c conf.faixa)" --limite "$(c conf.limite)" --faixa-baixo "$(c conf.faixa_baixo)" --limite-baixo "$(c conf.limite_baixo)"
  sed -n '/CONFERENCIA/,$p' "$T/logs/conferir_cabecas.txt" ;;
 *) echo "etapa desconhecida: $E"; exit 1 ;;
 esac
done
echo "PRONTO ($ETAPAS) em $T"
