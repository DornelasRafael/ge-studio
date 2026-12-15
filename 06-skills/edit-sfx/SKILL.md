---
name: edit-sfx
description: "Fluxo de edição de gravação, etapa sfx: efeitos sonoros da biblioteca local. Só quando a pessoa digitar /edit-sfx."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-sfx

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-sfx.md.
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
Nível sempre abaixo da voz.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-entrega`.
