#!/bin/bash
# instalar.sh: prepara o Mac para a skill Motion Edit YT. Rode uma vez no Terminal:
#     bash ~/.claude/skills/motion-edit-yt/scripts/instalar.sh
# Instala (se faltar): ffmpeg, Node e Python 3.12 (Homebrew), o ambiente Python da skill em ~/.motion-edit-yt/venv
# (WhisperX e cia.), a CLI da Higgsfield e o HyperFrames; recompila as ferramentas de rosto/recorte se o Mac não for Apple Silicon.
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"
L="$AQUI/molde/tools/local"
echo "== Motion Edit YT: preparando o computador"
[ "$(uname)" = "Darwin" ] || { echo "Esta skill roda no macOS."; exit 1; }
command -v brew >/dev/null || { echo "Instale o Homebrew primeiro (https://brew.sh) e rode este script de novo."; exit 1; }
for p in ffmpeg node; do command -v "$p" >/dev/null || brew install "$p"; done
command -v python3.12 >/dev/null || brew install python@3.12

V="$HOME/.motion-edit-yt/venv"
[ -x "$V/bin/python" ] || python3.12 -m venv "$V"
"$V/bin/pip" install --upgrade pip >/dev/null
echo "== instalando o Python da skill (WhisperX baixa uns 2 GB na primeira vez)"
"$V/bin/pip" install numpy scipy opencv-python pillow librosa fonttools faster-whisper whisperx

if ! command -v higgsfield >/dev/null; then
  echo "== instalando a CLI da Higgsfield"
  curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh
fi

if [ "$(uname -m)" != "arm64" ]; then
  command -v swiftc >/dev/null || xcode-select --install || true
  echo "== compilando as ferramentas de rosto e recorte para este Mac"
  swiftc -O "$L/rosto.swift" -o "$L/rosto"
  swiftc -O "$L/lift.swift" -o "$L/lift"
fi
chmod +x "$L/rosto" "$L/lift"

echo "== conferindo o HyperFrames"
npx --yes hyperframes@0.9.27 --version >/dev/null && echo "HyperFrames ok"

echo
echo "Pronto. Falta só entrar na sua conta da Higgsfield (uma vez):"
echo "    higgsfield auth login"
echo "Depois, no Claude Code, peça: \"Motion Edit YT\" e mande o seu roteiro de 7 frases."
