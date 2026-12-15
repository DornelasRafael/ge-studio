---
name: edit-motion-mapa
description: "Fluxo de edição de gravação, etapa motion-mapa: plano das animações, sem animar. Só quando a pessoa digitar /edit-motion-mapa."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-motion-mapa

Leia `~/.claude/skills/editar/delegar.md` e siga: esta etapa (`motion-mapa`) roda no agente `edit-motion`, no Opus.
Enquanto a etapa estiver `aguardando_aprovacao`, **todo** ajuste pedido pela pessoa segue o mesmo caminho, sem precisar repetir o comando.
Aprovado: marque `concluido` e sugira `/clear` + `/edit-assets`.
