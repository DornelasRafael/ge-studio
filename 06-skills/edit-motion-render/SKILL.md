---
name: edit-motion-render
description: "Fluxo de edição de gravação, etapa motion-render: constrói e renderiza as animações em Remotion. Só quando a pessoa digitar /edit-motion-render."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-motion-render

Leia `~/.claude/skills/editar/delegar.md` e siga: esta etapa (`motion-render`) roda no agente `edit-motion`, no Opus.
Enquanto a etapa estiver `aguardando_aprovacao`, **todo** ajuste pedido pela pessoa segue o mesmo caminho, sem precisar repetir o comando.
Aprovado: marque `concluido` e sugira `/clear` + `/edit-camera`.
