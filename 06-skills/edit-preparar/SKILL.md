---
name: edit-preparar
description: "Fluxo de edição de gravação, etapa preparar: inventário, transcrição por palavra e notas faladas. Só quando a pessoa digitar /edit-preparar."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-preparar

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-iniciar-preparar.md (seção Preparar).
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
ffprobe, áudio 16 kHz, transcrição por palavra e por frase, silêncios. Confira trechos com som e sem palavra.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-cortes`.
