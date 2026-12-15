---
name: edit-entrega
description: "Fluxo de edição de gravação, etapa entrega: MP4 final e XML do Premiere. Só quando a pessoa digitar /edit-entrega."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-entrega

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: entrega-no-editor.md.
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
MP4 em `out/<projeto>-vN.mp4` mais XML. Confira quadros, áudio (-14 LUFS) e duração. Atualize ficha.md e INDICE.md.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/editar aprendizados`.
