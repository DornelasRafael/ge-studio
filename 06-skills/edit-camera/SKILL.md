---
name: edit-camera
description: "Fluxo de edição de gravação, etapa camera: zoom e acompanhamento do rosto. Só quando a pessoa digitar /edit-camera."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-camera

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-camera.md.
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
Rosto por YuNet local. Keyframes no XML e no MP4.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-sfx`.
