---
name: editar
description: "Ponto de entrada do fluxo de edição de gravações (reels, tutorial, YouTube falando para a câmera): mostra onde o vídeo está e diz qual comando digitar. Só quando a pessoa digitar /editar."
disable-model-invocation: true
model: sonnet
effort: medium
---

# editar

Fluxo: iniciar → preparar → cortes → motion-mapa → assets → motion-render → camera → sfx → entrega.
Antes de tudo, leia `regras-comuns.md` (nesta pasta). A skill `editar-video` continua existindo e é separada: não misture.

1. Sem `_CLAUDE/projeto.json` na pasta atual: o vídeo não começou. Diga para digitar `/edit-iniciar`.
2. Com projeto: mostre em poucas linhas o status, pendências, alertas e quantos aprendizados há (`_CLAUDE/aprendizados.md`).
3. Diga **o comando** do próximo passo (ex.: "digite `/clear` e depois `/edit-cortes`"). Não execute a etapa você mesmo: o modelo e o
   esforço certos só entram quando a pessoa digita o comando da etapa.
4. Etapa aguardando revisão = continuar a mesma etapa. Algo desatualizado (corte mudou depois do plano): mostre antes.

5. Se a etapa atual é `motion-mapa` ou `motion-render` e a pessoa pedir um ajuste, não peça para repetir comando: siga `delegar.md`
   (esta é a exceção ao item 3).

## /editar aprendizados
Seção "Aprendizados" das regras comuns.

Base: github.com/LeiteZ/fluxo-de-edicao (MIT, © 2026 Lucas Leite; ver LICENSE).
