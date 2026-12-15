---
name: ge-studio-ai
description: Coordenadora do GE Studio (C:\GE_Studio). Recebe um roteiro ou uma gravação e leva até o MP4 final escolhendo a skill de edição certa (motion-edit-yt, editar-video ou hyperframes), produzindo a narração com a voz clonada no VoiceStudio (VoxCPM2, local), pedindo imagens ao ChatGPT pela ponte cine-studio-ai, montando o som com a biblioteca local e conferindo o render — sempre na política LOCAL_GPT, sem Higgsfield, ElevenLabs, Kling ou API paga sem autorização. Use quando a pessoa entregar um roteiro ou uma gravação para virar vídeo, pedir "faz o vídeo", "produz esse roteiro", "edita isso" no GE Studio, ou perguntar qual caminho usar para um vídeo.
---

# GE Studio AI (coordenadora)

Fale em português simples, um passo de cada vez. Leia `C:\GE_Studio\CLAUDE.md` antes de começar. Esta skill decide a rota e
cuida de voz e som; quem edita é a skill executora. Não crie outro editor nem outra pasta de produção: tudo fica em
`C:\GE_Studio`. Leia as referências daqui só quando a etapa pedir.

## Ordem de prioridade
1. Briefing aprovado + política LOCAL_GPT + regras do `C:\GE_Studio\CLAUDE.md`.
2. Este roteamento.
3. As regras da skill executora (estilo, técnica).
Em conflito, pare só a etapa afetada e resolva com a pessoa. Nunca escolha uma chamada paga por padrão.

## Política LOCAL_GPT (resumo; completa em `references/politica.md`)
- Sem Higgsfield (CLI ou MCP), ElevenLabs, Kling, HeyGen ou qualquer API com créditos; sem login nem instalação deles.
  A assinatura do ChatGPT Plus não autoriza API faturada; imagens do ChatGPT só pela ponte manual (cine-studio-ai).
- Modo legado pago só com autorização da pessoa **para aquele projeto e aquela ação**, com o custo informado antes, registrada em
  `<projeto>/autorizacao-paga.json` (trava `tools/local/politica.py` da motion-edit-yt).
- media-use (skill oficial do HyperFrames): só com `--local-only` ou lendo direto os arquivos locais dele (efeitos em
  `media-use/audio/assets/sfx/`). Nunca `media-use generate`, `resolve` sem `--local-only`, nem `hyperframes auth login`.
- Narração no VoiceStudio (local, nada sai do computador). Referências, gravações e dados confidenciais não vão
  a terceiros sem autorização. Telemetria opcional: não ligue nem desligue em nome da pessoa.
- Não diga que viu, ouviu ou renderizou sem ter o arquivo e a ferramenta de verdade.

## Roteamento
**Antes de escolher a rota de um vídeo pedido por tema, pauta ou BRIEFING** (ex.: "vídeo sobre a camisa nova"):
chame a skill **diretor-animacao**. Ela pontua os estilos para o público e o tema, decide estilo, técnicas,
look, câmera e som e registra a decisão em `<projeto>/direcao/`. A rota abaixo segue a executora que ela indicar. Paradas
padrão: estilo + roteiro, depois rascunho com som.

| Entrada | Skill executora | Observação |
| --- | --- | --- |
| Tema, pauta ou BRIEFING de vídeo animado | **diretor-animacao** → molde ou executora indicada | O diretor escolhe; esta skill cuida de projeto, voz, som e entrega |
| Roteiro de 7 frases (ou pedido "Motion Edit YT", "aquele estilo das ideias") | **motion-edit-yt** | Mantém cenas, curvas, âncoras e a duração pela fala. Não force esse molde a qualquer roteiro: outro tamanho ou outro estilo vai para hyperframes. |
| Gravação (em `00-entrada/`) | **editar-video** | Ficha de edição aprovada antes de montar; original intacto; nova versão por ajuste. |
| Roteiro em outro estilo, peça sem molde | **hyperframes** + **hyperframes-cli** (+ **hyperframes-registry** quando faltar uma peça) | Narração e som por esta skill. |
| Analisar um vídeo de referência | **style-sampling** ou **reverse-any-video** | Só a técnica (CLAUDE.md); análise em `03-pesquisa/`. |
| Portar animação, apresentação ao vivo, design do Figma | **remotion-to-hyperframes**, **slideshow**, **figma** | Só quando pertinente. |
| Foto/ilustração nova | **cine-studio-ai** (ponte GPT) | Só os ativos que faltam. |
Na dúvida entre duas rotas, pergunte uma vez, com a recomendação.

## Fluxo A: roteiro -> vídeo (motion-edit-yt)
Python da motion: `$PY = "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe"`; `.sh` no Git Bash.
1. Projeto: `& $PY "$env:USERPROFILE\.claude\skills\motion-edit-yt\scripts\novo_projeto.py" <nome-kebab> --destino "C:\GE_Studio\01-projetos"`.
   Linha no `INDICE.md` ("em edição"); `ficha.md` já nasce com as pendências.
2. `roteiro.json` (references/roteiro.md da motion). Mostre o mapa frase -> cena -> textos e espere o ok.
3. Narração: `& $PY "$env:USERPROFILE\.claude\skills\ge-studio-ai\scripts\narrar.py" --projeto <projeto>` (escreve
   `pecas/roteiro-voz.txt` com as 7 frases exatas e gera `pecas/narracao.wav`; confere duração, silêncio e transcrição).
   Gravação da pessoa: `narrar.py --projeto <projeto> --usar <arquivo>`. Depois, no projeto:
   `& $PY tools/local/voz.py --audio pecas/narracao.wav --repausar` e confira `hf/voz/`, `assets/audio-original.m4a`,
   `refs/palavras.json`, `src/projeto.json` e as frases impressas. Detalhes: `references/voz.md`.
4. Imagens: só se o assunto pedir pessoas/objeto novos. Skill cine-studio-ai (lote em `pecas/gpt-bridge/`), validar, importar
   em `hf/out/<lugar>.png`, `tools/local/imagens.py <lugar>`. Cenas 6 e 7: decisão registrada na `ficha.md` antes do render.
5. `& $PY tools/local/montar.py` (lint 0 erros) e `./tools/snap.sh <nome> <quadros>`; olhe a folha.
6. Som: `references/som.md` -> `hf/audio/sfx_fontes.json`, `mixar_audio.py` (o mix só depende da narração e dos mapas de tempo).
7. **Rascunho e OK (padrão, nunca pule):** `./tools/rascunho.sh v1` (~1 min: draft a 30 qps com o mix por cima) ->
   `out/<projeto>-rascunho-v1.mp4`. Mande o caminho para a pessoa ver e ouvir e **espere o OK**. Ajuste: mude só o pedido e
   gere `rascunho-v2`. Com o OK, anote na `ficha.md` a data e qual rascunho foi aprovado.
8. Só depois do OK: `./tools/render_final.sh v1` em segundo plano (4 passes a 240 qps, 8 workers; um render por vez; não mexa no
   projeto enquanto renderiza). Depois o remux com o mix (sem `-shortest`) e o ffprobe.
9. Conferência: `travadas.py`, `folha_final.py`, `previa.sh`; meça o áudio.
10. Entrega (abaixo).
Rotas sem molde (hyperframes, editar-video): também mande um rascunho rápido com som (`--quality draft`) e espere o OK antes do
render final.

## Fluxo B: gravação -> vídeo (editar-video)
Siga a skill editar-video. Quando faltar recurso, use a ordem de prioridade da cine-studio-ai e a voz/som desta skill. Para
gravação comum não use o `--repausar` do molde. Em sound design de vídeo pronto, preserve imagem, duração, gráficos e sincronia.

## Fluxo C: outro estilo (hyperframes)
Projeto em `01-projetos/<nome>` com `npx hyperframes init <nome> --skip-skills` (render com a versão que o projeto fixar). Narração
pelo `narrar.py` (`--texto`/`--arquivo`, `-o <projeto>/pecas/narracao.wav`), imagens pela cine-studio-ai, som pela biblioteca.

## Entrega (todas as rotas)
- Confira o arquivo exportado, não a prévia: ffprobe (duração de vídeo e de áudio, tamanho, fps), quadros principais, legenda,
  nada vazio ou parado, áudio presente e sem estourar. Mesma resolução e fps aprovados.
- Informe: caminho de `out/<projeto>-vN.mp4`, duração, o que entrou, o que ficou diferente e as pendências; atualize `ficha.md`
  e `INDICE.md` (situações do índice: em edição, teste, pronto, publicado, anulado).
- Direitos: origem e licença de cada imagem, trilha e efeito no log/manifesto. Trilha CC BY (Openverse): entregue junto o texto
  do crédito (`02-biblioteca/trilhas/CREDITOS.md`) para a legenda/descrição do post. Vídeo comercial: avise que a voz clonada usa como
  referência um áudio da Microsoft (voz Antonio do edge-tts), cujos termos de uso comercial não estão confirmados; o motor
  VoxCPM2 é Apache-2.0.
- Nunca mostre gerações da Higgsfield (MCP) nem use mídia antiga não autorizada para marcar algo como aprovado.

## Retomada
O estado fica nos arquivos: `ficha.md` (pedido, pendências, versões), `PROGRESSO.md` (motion), `pecas/gpt-bridge/<lote>/manifest.json`
(imagens), `pecas/narracao.json` (voz), `work/audio/mix_log.json` (som). Numa sessão nova, leia esses antes de continuar.

## Arquivos
- `scripts/narrar.py`: narração local (chama `05-ferramentas/voicestudio/narrar_voicestudio.py`, com o VoiceStudio aberto;
  não é outro TTS), validação e transcrição independente.
- `references/politica.md`: LOCAL_GPT completa. `references/voz.md`: voz aprovada e conferência. `references/som.md`: biblioteca,
  mapa de efeitos e mixer. `references/sfx_padrao.json`: modelo do `hf/audio/sfx_fontes.json`.
