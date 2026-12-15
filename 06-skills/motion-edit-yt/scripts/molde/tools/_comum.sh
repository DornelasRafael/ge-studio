# carregado pelos .sh daqui: entra na raiz do projeto e define NOME, DUR, HF e PY
cd "$(dirname "$0")/.." || exit 1
NOME=$(basename "$PWD")
HF=${HF:-hyperframes@0.9.27}
if [ -z "$PY" ]; then
  if [ -n "$MOTION_EDIT_PY" ]; then PY="$MOTION_EDIT_PY"
  elif [ -x "$HOME/.motion-edit-yt/venv/bin/python" ]; then PY="$HOME/.motion-edit-yt/venv/bin/python"
  elif [ -x "$HOME/.motion-edit-yt/venv/Scripts/python.exe" ]; then PY="$HOME/.motion-edit-yt/venv/Scripts/python.exe"
  else PY=python3; fi
fi
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*)
    # Windows (Git Bash): "python3" é o atalho da Microsoft Store. Aqui ele vira o Python da skill, em UTF-8 e sem o \r
    # que o Windows põe no fim das linhas (o \r quebraria as contas e os números lidos com $(...)).
    [ "$PY" = "python3" ] && PY=python
    export PYTHONUTF8=1
    python3() { "$PY" "$@" | tr -d '\r'; return "${PIPESTATUS[0]}"; } ;;
esac
DUR=$(python3 -c "import json;print(json.load(open('src/projeto.json'))['duracao'])")
