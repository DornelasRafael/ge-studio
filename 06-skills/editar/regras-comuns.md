# Regras comuns do fluxo de edição

## Escolhas do usuário (02/12/2026)
- Formato inicial: **reels 9:16**, pessoa falando para a câmera (depois tutorial e YouTube). Use o fps real do material.
- Revisão no **Premiere** (ainda instalando; a pessoa está aprendendo: explique cada clique). Entrega: **MP4 pronto + XML** (FCP7).
  O XML só vale depois de um teste curto que a pessoa abriu e confirmou.
- Animação: **Remotion** (uso pessoal ou até 3 pessoas, licença grátis; se mudar, avisar). Guia: `guias/remotion.md`.
- Câmera: zoom seguindo o rosto (YuNet, local). Som: só a biblioteca local (`02-biblioteca/` e media-use); nada pago.
- Transcrição: faster-whisper local (venv `%USERPROFILE%\.motion-edit-yt\venv`; reaproveite
  `06-skills\diretor-animacao\scripts\alinhar_palavras.py`). No 1º vídeo, confira se as hesitações ("ééé", recomeços) aparecem.
- Política LOCAL_GPT do `C:\GE_Studio\CLAUDE.md`. Português simples. Pronome neutro.

## Pastas
- Vídeo: `C:\GE_Studio\01-projetos\<assunto>-<formato>\` com `gravacao/`, `pecas/`, `out/`, `ficha.md` e `_CLAUDE/` (estado).
- Scripts e perfil: `C:\GE_Studio\05-ferramentas\edicao\` (`scripts/`, `perfis/reels/`).

## Segurança e estado
- Nunca mover, renomear ou apagar a gravação original. Nunca sobrescrever entrega: `_v01`, `_v02`.
- O estado fica em `_CLAUDE/projeto.json` (modelo em `guias/principios-do-fluxo.md`); leia e grave por script, não o arquivo inteiro.
- Scripts nascem no primeiro vídeo real, testados, e ficam em `05-ferramentas\edicao\scripts\`. Não escreva scripts especulativos.

## Parar e aprovar
Cada etapa termina pedindo aprovação. Não encadeie etapas. Depois de aprovada: sugerir `/clear` e o comando da próxima.

## Modelo e esforço
O chat roda em Sonnet médio. `motion-mapa` e `motion-render`, inclusive os ajustes, vão para o agente `edit-motion` (Opus alto), seguindo
`delegar.md`: perguntar antes se o limite de 5 horas passou de 75 % ou o semanal de 90 %.

## Aprendizados
Correção ou preferência que vale para outros vídeos vira linha em `_CLAUDE/aprendizados.md`: `- [ ] <etapa> · <pedido> · <data>`.
Só mude skills ou perfil quando a pessoa pedir "aplica os aprendizados", mostrando antes onde cada um entra.

## Regras aprendidas (02/12/2026)
- Próximos vídeos: usar **WhisperX** (no lugar do faster-whisper), YuNet, MediaPipe, BEN2, Depth Anything, CLAP (categorizar áudio) e SAM 2 (recortar objetos). Conferir a licença e pedir OK antes de instalar.
