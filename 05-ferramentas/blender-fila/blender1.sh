#!/bin/bash
# Roda o Blender sem janela com TRAVA: só um "blender -b" por vez entre todos os agentes (regra "um Blender por vez").
# Uso: bash "C:/GE_Studio/05-ferramentas/blender-fila/blender1.sh" --python script.py -- args...
TRAVA="/c/GE_Studio/05-ferramentas/blender-fila/trava"
until mkdir "$TRAVA" 2>/dev/null; do
  # trava velha (mais de 40 min) é removida
  if [ -n "$(find "$TRAVA" -maxdepth 0 -mmin +40 2>/dev/null)" ]; then rmdir "$TRAVA" 2>/dev/null; fi
  sleep 5
done
echo "$$ $(date +%T) $*" > "$TRAVA/quem"
trap 'rm -rf "$TRAVA"' EXIT
"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b "$@"
