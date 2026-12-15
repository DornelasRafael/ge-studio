---
name: edit-iniciar
description: "Fluxo de edição de gravação, etapa iniciar: abre o projeto e pega o briefing. Só quando a pessoa digitar /edit-iniciar."
disable-model-invocation: true
model: sonnet
effort: medium
---

# edit-iniciar

Leia `~/.claude/skills/editar/regras-comuns.md` e, em `~/.claude/skills/editar/guias/`: etapa-iniciar-preparar.md (seção Iniciar).
Nos guias, onde diz HyperFrames, use Remotion. Perfil: `C:\GE_Studio\05-ferramentas\edicao\perfis\reels\`.
Se a etapa anterior não estiver concluída em `_CLAUDE/projeto.json`, pare e diga qual comando digitar.

## O que fazer
Crie a pasta do vídeo e `_CLAUDE/`. Faça uma entrevista curta (AskUserQuestion, até 2 rodadas) sobre objetivo, público, duração e o que não pode entrar; grave em `_CLAUDE/briefing.md` sem inventar.

Ao terminar: resumo curto, caminho do arquivo, marcar `aguardando_aprovacao`. Aprovado: `concluido` e sugerir `/clear` + `/edit-preparar`.
