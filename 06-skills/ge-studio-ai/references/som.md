# Som (trilha, efeitos e mixagem)

## Onde procurar
1. `C:\GE_Studio\02-biblioteca\trilhas\` e `02-biblioteca\efeitos\` (material da pessoa; confira origem e licença).
2. Efeitos do media-use: `%USERPROFILE%\.claude\skills\media-use\audio\assets\sfx\` (19 MP3, Pixabay Content License: uso
   comercial sem atribuição; `CREDITS.md` e `manifest.json` com duração e uso recomendado).
3. Trilhas novas: **Openverse** (API pública oficial, grátis, sem login), pela ferramenta
   `C:\GE_Studio\05-ferramentas\openverse\buscar_trilhas.py` (`--busca <clima>` lista; `--id <id>` baixa). Ela só aceita CC0,
   domínio público e **CC BY** (recusa NC, ND e SA), baixa para `02-biblioteca\trilhas\`, confere se abre e grava
   `<arquivo>.licenca.json` + uma linha em `CREDITOS.md`. Prefira instrumental (sem voz brigando com a narração).
Não presuma licença: registre origem e licença no `sfx_fontes.json` (use o `credito` e a `pagina_da_faixa` da ficha). Se a pessoa
pedir só as gravações dela, não gere nem baixe substitutos. Trilha CC BY: o crédito vai na legenda/descrição do post.
Trilhas já baixadas (26/11/2026, todas CC BY 3.0, Jamendo): inspiradora ("Inspiring Soft Background", "Future Inspiration"),
animada/corporativa ("Upbeat Corporate", "The Corporate Upbeat"), calma ("Deep Study of a Calm Mind", "nuage").

## Sound design
Assista ao corte e ouça antes de decidir. Efeito é biblioteca, não checklist: clique no contato, whoosh no pico da velocidade,
impacto na chegada; agrupe animações que são um gesto só. Sutil, panorâmica discreta, fala sempre na frente.

## motion-edit-yt: mapa de fontes
O `mixar_audio.py` usa 8 nomes de efeito (`whoosh_curto`, `whoosh_transicao`, `pop`, `swish`, `digitacao`, `tique`, `caneta`,
`brilho`) com janelas medidas nos efeitos originais da Higgsfield. Com arquivos da biblioteca:
1. Copie `references/sfx_padrao.json` para `<projeto>/hf/audio/sfx_fontes.json` e ajuste a trilha.
2. `trecho`: `"inteiro"` (efeito curto), `"ativo"` (encaixa a duração de cada evento no trecho do arquivo que tem som; medido
   sozinho ou dado em `"ativo": [ini, fim]`), `[ini, fim]` fixo, ou `"evento"` (as janelas originais; só para os arquivos
   originais). Não basta renomear: as janelas do `EV` (ex.: swish 0,75–1,35 s, transição 0,75–1,90 s, digitação com
   deslocamentos) não cabem nos arquivos da biblioteca.
3. Sem equivalente: `{"omitir": true, "motivo": "..."}` (fica no log). `caneta` (lápis no papel) não tem equivalente no media-use.
4. `mixar_audio.py` para com erro claro se faltar trilha (sem `--sem-trilha` ou `omitir`), se um efeito faltar, estiver vazio,
   em silêncio ou com trecho fora do arquivo (sem `--permitir-sfx-ausente`). O log `work/audio/mix_log.json` traz fontes,
   licenças, eventos, omitidos e o ganho.

Medidas dos efeitos do media-use (26/11/2026): whoosh-short e whoosh 0,57 s (som 0,07–0,30, pico 0,16); whoosh-cinematic 5,54 s
(som 1,55–4,29, pico 2,55); pop 0,72 s (pico 0,12); click-soft 0,37 s; key-press 0,40 s; typing 1,50 s (som 0,43–1,48);
sparkle 1,80 s (som 0,02–1,18); chime 2,50 s.

## Alvos (preservar)
Mix 48 kHz estéreo; trilha ~15 dB abaixo da voz com abaixamento enquanto fala; efeitos 23–29 dB abaixo (momentâneo); mestre
-14 LUFS integrado; pico <= -1,5 dBFS quando viável (não sacrificar o limite de pico para bater o alvo). Stems em
`work/audio/{voz,trilha,efeitos}.wav`. Narração sozinha é modo de teste, não entrega final quando trilha/efeitos são exigidos.
Silêncio não é ativo aprovado sem decisão registrada.

## Depois do mix (motion)
```bash
ffmpeg -y -i work/audio/mix_final.wav -c:a aac -b:a 256k assets/audio-final.m4a
ffmpeg -y -i out/<nome>-v1.mp4 -i assets/audio-final.m4a -map 0:v -map 1:a -c:v copy -c:a copy -movflags +faststart out/<nome>-v2.mp4
```
Sem `-shortest`; depois confira no ffprobe que a duração do áudio não passa da do vídeo (se passar, corte o áudio no mix, não o
vídeo).
