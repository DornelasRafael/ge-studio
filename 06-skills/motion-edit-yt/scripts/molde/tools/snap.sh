#!/bin/bash
# snap.sh <nome> <q1,q2,...> [cenas] [largura]: reconstrói, captura os quadros (números de quadro da referência) e monta a folha nosso | referência.
# A pasta work/snap/<nome> é recriada pelo próprio hyperframes (ele limpa a saída a cada captura).
nome=$1; qs=$2
if [ -z "$nome" ] || [ -z "$qs" ]; then echo "uso: snap.sh <nome> <q1,q2,...> [cenas] [largura]"; exit 2; fi
source "$(dirname "$0")/_comum.sh"
SO=$3 python3 tools/build.py >/dev/null || exit 1
ts=$(python3 -c "print(','.join(f'{int(q)/30+0.0005:.4f}' for q in '$qs'.split(',')))")
mkdir -p "work/snap/$nome"
npx --yes $HF snapshot --at "$ts" --against refs/referencia.mp4 --no-end -o "work/snap/$nome" > "work/snap/$nome.log" 2>&1 || { tail -20 "work/snap/$nome.log"; exit 1; }
"$PY" -I tools/comparar.py "work/snap/$nome" "work/snap/$nome.jpg" "${4:-300}"
