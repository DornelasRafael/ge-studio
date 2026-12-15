---
name: edit-cortes
description: "Fluxo de edição de gravação, etapa cortes: primeiro corte limpo (takes, erros e pausas). Só quando a pessoa digitar /edit-cortes."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-cortes

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-cortes.md e entrega-no-editor.md.
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
Entregue MP4 de rascunho e XML, com marcadores de dúvida. Depois de aprovado, o corte trava.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-motion-mapa`.
