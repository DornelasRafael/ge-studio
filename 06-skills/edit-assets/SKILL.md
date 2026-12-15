---
name: edit-assets
description: "Fluxo de edição de gravação, etapa assets: busca logos, ícones e prints que faltam. Só quando a pessoa digitar /edit-assets."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-assets

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-assets.md.
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
Só fontes com licença clara. Se nada faltar, marque como nao_precisa.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-motion-render`.

## Regras aprendidas (02/12/2026)
- O Remotion (4.0.548, com three/R3F/drei) já fica instalado uma vez na raiz `C:\GE_Studio\node_modules`: no vídeo, só um `package.json` mínimo (`{ "private": true, "type": "module" }`), sem `npm install`. Se faltar a pasta da raiz: `npm ci` em `C:\GE_Studio`.
