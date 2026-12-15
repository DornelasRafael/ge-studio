# Áudio e QA do molde A (cartoon 3D com nanquim)

Tudo sintetizado por código (numpy/scipy), sem amostras de terceiros. Python: `%USERPROFILE%\.motion-edit-yt\venv\Scripts\python.exe` (numpy, scipy, soundfile; ffmpeg no PATH).
Código-base MIT do claude-animated-shorts (© 2026 Mr omi, ver `..\LICENSE-claude-animated-shorts-MIT.txt`): `dsp.py`, `instruments.py`, `sfx_gen.py` (usados como biblioteca), e o limitador/abaixamento do `mix.py` dentro do `mixar.py`.
`timeline.py`, `music.py`, `sfx.py` e `mix.py` são só referência da ponte (presos àquele vídeo); `cues-referencia-ponte.md` é a folha de cues dela.

## Passo a passo
```
python gerar_cues.py                      # (do projeto) video/historia.json + pecas/palavras.json -> audio/cues.json
python sintetizar.py --cues cues.json --duracao 60 --saida-trilha trilha.wav --saida-sfx sfx.wav [--semente 7]
python mixar.py --voz narracao.wav --palavras palavras.json --trilha trilha.wav --sfx sfx.wav --saida mix.wav [--stems pasta]
python ..\qa\qa_video.py video.mp4 --ritmo legivel [--regua regua.json] [--folha folha.png] [--historia historia.json]
```
`palavras.json`: `[{"palavra": "...", "ini": s, "fim": s}]` (também aceita `s/e`, `start/end`). Mude qualquer tempo da imagem e rode de novo os 3 primeiros comandos.

## cues.json
`{"duracao": s, "musica": [{ini, fim, estilo: bossa|choro|noturno|silencio, bpm, folga_lu, cauda}], "sfx": [{t, tipo, nivel_lu?, pan?, dur?, n?}]}`
Efeitos: bicada, plop, folhas, rodo, fogo, pipoca, colher, carimbo, whoosh, queda, corte, cresce, grao, moeda, impacto, saca, grilos (leitos: folhas, fogo, grilos). Cada um sai com a semente do índice, então a mesma lista dá o mesmo som.
Bloco `silencio`: zera música e deixa só a voz (a piada final). A música anterior termina 0,3 s antes, com cauda de 0,3 s.

## Convenção de nível
- `sintetizar.py` não conhece a voz. Efeito de evento: pico de loudness momentâneo (0,4 s) = -14 + `nivel_lu`; leito: integrado = -14 + `nivel_lu` + 6. Trilha: integrada -20. Referências ficam em `<wav>.meta.json`.
- `mixar.py` mede a voz e aplica: efeitos = referência → voz, **-6 dB**; trilha **-3 dB enquanto há fala** (chaveado pelo `palavras.json`, ataque 70 ms, liberação 450 ms) e, por bloco, a **folga** voz − trilha de 10,5 LU (noturno 11,5), medida em janelas de 3 s com fala e corrigida em 2 passadas. Voz só com ganho, sem compressor.
- Master **-14 LUFS** integrado; limitador de pico a 4x com teto **-2,0 dBTP** (folga para o AAC; o QA mede o MP4). Aviso se a redução passar de 3 dB.
- Saída 48 kHz estéreo 24 bits, comprimento = `--duracao` (ou o da trilha). Voz em qualquer taxa é reamostrada; voz mais longa que o vídeo é cortada com aviso.
- `mix.wav.relatorio.json`: LUFS, pico real (próprio e do ffmpeg), LRA, redução do limitador, folga mediana/p10/p90, ganho por bloco, avisos.

## QA do MP4 (`..\qa\qa_video.py`)
PASSA/FALHA por item, JSON (`<mp4>.qa.json`) e folha de contato de 24 quadros. Código de saída 1 se uma regra falha.
- Regras (régua padrão de Shorts/Reels; outra régua com `--regua arquivo.json`): 1080×1920, 30 qps, ≤ 180 s, áudio presente, cortes por 10 s entre 1,5 e 3,5 no ritmo `legivel` (padrão) ou ≥ 3 no `denso` (nota de cena do FFmpeg ≥ 0,06), -14 ± 1,5 LUFS, pico ≤ -1 dBTP (meta -1,5), sem silêncio > 0,6 s a -35 dB no meio, 1º quadro com luma ≥ 20, sem quadros pretos/brancos, sem trechos congelados ≥ 12 q (inclui o que vai até o último quadro).
- Estilo A (só avisam): pixels com luma < 16 abaixo de 0,2 %, saturação média ~0,44, mediana de luma de dia ~0,57. A faixa da legenda (66–82 % da altura) fica fora dessas contas por causa do contorno preto; a luma de dia só é separada com `--historia`.
- `short_qa.py` e `sbs_sheet.py` são os originais (referência); o `short_qa.py` tem o bug de precedência na linha SPECS, já consertado no `qa_video.py`.
