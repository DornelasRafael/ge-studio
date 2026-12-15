# Conferência 1 — relatórios 01, 02, 03, 04, 05 e 06

Conferente S1 · 01/12/2026 · somente leitura. O pedido deste lote cobre **6 relatórios** (o modelo prevê 3). Ninguém executou código dos materiais. Para as contas próprias usei só `sed`, `grep`, `wc`, `awk`, `sha256sum`, `diff`/`comm` e `git log -1`.

**Como li as provas.** Cada linha da tabela foi aberta no arquivo e na linha citados (script de leitura com `sed -n`, 3 linhas por citação, mais uma conferência manual quando o trecho mostrado não bastava). Quando o relatório cita só `arquivo:linha` sem prefixo, resolvi pelo prefixo da seção; quando havia dois arquivos de mesmo nome (`audio.py`, `frases.json`) conferi o certo à mão.

**Rubrica da nota de confiança (0–10), definida uma vez:**
`nota = 10 × (CONFIRMADO + 0,5 × IMPRECISO) ÷ N − 1 × (ERRADO ou SEM PROVA) − 0,5 por repositório ou pasta importante que ficou sem leitura − 0,5 por contradição relevante não sinalizada no próprio relatório`, com teto de 9,8 porque conferi uma amostra e não o relatório inteiro.
N é o número de afirmações conferidas. Notas acima de 9 não significam "perfeito": só que não achei afirmação errada.

## Veredito rápido

| Relatório | Cobertura (ok/falhas) | Provas: conf./impr./errado/sem prova | Nota de confiança (0–10) | Usar como? |
|---|---|---|---|---|
| 01 regras do claude-animated-shorts | ok: 18/18 arquivos, nomes e bytes iguais ao inventário | 29 / 1 / 0 / 0 (N = 30) | **9,8** | fonte principal para números de referência `[ref]` da família A |
| 02 código do claude-animated-shorts | ok: 26/26 | 28 / 1 / 0 / 0 (N = 29) | **9,3** (−0,5: não sinaliza que 5,1→3,3 px é o dobro da referência) | fonte principal para o código; ler junto com o 01 por causa do nanquim |
| 03 kit WillianIA | ok: 81/81 | 29 / 0 / 0 / 0 (N = 29) | **9,8** | fonte principal para a família B (3D de processo) |
| 04 kit Fabiano (Ricks Clips) | ok: 53/53 | 26 / 0 / 0 / 0 (N = 26) | **9,8** | fonte principal para a família A com regras medidas |
| 05 cartoon-short-kit + ReachMora | ok: 42/42 | 29 / 2 / 0 / 0 (N = 31) | **9,7** | fonte principal para as famílias A e C |
| 06 repositórios de motores e render | **falhas:** 4 dos 11 repositórios só com licença e listagem (pixelfx, reanimate, argo, video-use) | 28 / 0 / 0 / 0 (N = 28) | **7,8** (−2,0: 4 repositórios sem leitura) | licenças, three.js, Remotion, GSAP, lygia: confiável. Para pixelfx, argo, video-use e reanimate usar o relatório 13 |

**Resumo.** Nenhuma afirmação com `arquivo:linha` estava **errada**: o rigor dos 6 relatórios é alto. Os problemas são (a) uma tensão não explicada entre o relatório 02 (nanquim 5,1→3,3 px) e o 01 (referência ~3 px), (b) citações com prefixo omitido ou número de linha ligeiramente fora, (c) a cobertura incompleta do 06, e (d) omissões pequenas de números de áudio e câmera.

---

## Contradições entre os relatórios 01, 02 e 04 (o mesmo estilo: 2D chapado em mundo 3D com nanquim)

Todas as linhas abaixo foram resolvidas abrindo os materiais. "Sustenta" diz qual valor o material suporta e para que uso.

| Ponto | Relatório 01 | Relatório 02 | Relatório 04 | Qual versão o material sustenta |
|---|---|---|---|---|
| **Espessura do nanquim** | referência **~3 px a 1080 de largura**, quase constante com a distância; por tipo de borda 3,09 (salto de profundidade), 3,04 (silhueta contra o céu), 2,17 (quina), 2,42 (contato) (`references/reports/outlines.md:31-34`); série limpa 3,36 → 2,82 → 2,15 px (`outlines.md:46-49`); receita da v1 3,4 → 2,2 px (`outlines.md:207`) | **5,1 → 3,3 px** entre 6 e 90 m (a 1080×1920) (`templates/bridge/ink.ts:52-53`; `SKILL.md:94`) | **raio de amostra 1,3 px** (`motor/web/visual.js:7`) | Os três números são de coisas diferentes. **Referência medida = ~3 px** (`outlines.md:31-34`). O template final do 02 é **~1,5× mais grosso de propósito**: o comentário do próprio código diz "Round 2: widths x1.5 (5.1 -> 3.3 px from 6 to 90 m)" (`ink.ts:4`). O 04 usa o **raio de amostragem do detector** (não é largura de linha): `smoothstep` sobre salto de profundidade 0,045 a 0,11 e normais 0,32 a 0,70 (`visual.js:53-68`); a largura visível não foi medida. **Para a skill: alvo ~3 px; 5,1→3,3 só se se quiser o look mais pesado do 02.** O relatório 02 não diz que 5,1→3,3 é o dobro da referência (o 01 diz, na linha 1060). |
| **Cor do nanquim** | quase preto `#0b0a0c` (`SKILL.md:108`; `outlines.md:31-34`); nanquim dos cartões ameixa `#241726` (relatório 01:414) | `#030303`, puro quase-preto (`ink.ts:52`) | **azul-marinho `#2a2246`**, "nunca preto puro" (`visual.js:8`; `REGRAS.md:31`) | Referência medida = quase-preto `#0b0a0c`. O 04 segue a regra do kit "menos de 0,2 % dos pixels abaixo de luma 16" (`REGRAS.md:31`), que mexe no piso de preto do **vídeo todo**, não só da linha. Os dois são válidos; não são a mesma medida. Escolher uma cor por estilo e dizer que a outra é variante. |
| **Porcentagem de bordas com nanquim** | **74 %** das bordas de geometria escaneadas (36 de 49) (`outlines.md:8`) e **45,1 %** das bordas fortes na imagem toda (`outlines.md:73`) | não mede; dá o algoritmo (limiar por 2ª diferença de 1/z e ângulo 35–50°) | headline "~44 %" (`REGRAS.md:35`) contra o vídeo-tutorial "3 de cada 4" (`ANALISE.md:148`) | Compatível. **74 % = bordas de geometria examinadas; ~45 % = todas as bordas fortes** (`outlines.md:8,73`). O "~44 %" do 04 é a segunda métrica; o "3 de cada 4" do tutorial é a primeira. Quem escrever regra deve dizer qual métrica usa. |
| **Cabeças de altura (adulto)** | **~3,5** (3,3–3,7); criança 2,7–3,0 (`characters.md:9-15`; relatório 01:382-383); nossa ponte tinha 2,7 | não cita | **4,2 medidas, kit usa 4,1** (`REGRAS.md:42`; `personagens.js:9`); o vídeo-tutorial diz **~3,5** (`ANALISE.md:145,183`) | **Conflito dentro do próprio material do Fabiano**: `ANALISE.md:145` diz 3,5 e `REGRAS.md:42` diz 4,2. O 01 mediu 3,5 no short original (n= 539 quadros de 20 vídeos, `depth.md` cabeçalho) e o `ANALISE.md` concorda. O 04 sinaliza a diferença (04:246, 1166). Sem remedir, usar **3,5 para cartão-adulto "palito"**; 4,1 é o que o kit do Fabiano realmente entrega. |
| **Cabeça altura/largura** | **0,93** (0,83–1,01) medido na referência (`characters.md:41`); receita 0,94 | não cita | **1,04**, "quase redonda" (`REGRAS.md:42`; `personagens.js:8`) | O 01 tem faixa e amostra; o 1,04 do 04 está **fora** da faixa 0,83–1,01 do 01. Sustenta o 01 (0,93). O 04 conserta para "quase redonda" (v1 era 1,49, "ovo"). |
| **Membros** | "5× grossos demais" no nosso; da ref, traço fino de tinta (`characters.md`) | não cita | **0,053** da largura da cabeça no kit (v1 0,121, ou 2,3×) (`REGRAS.md:43`); tutorial diz "5 vezes mais grossos" (`ANALISE.md:184`) | Os "5×" do tutorial e do 01 são para o desenho do agente; o 04 corrigiu para 0,053. Não é conflito, é antes/depois. |
| **LUFS** | referência **−14 LUFS** integrado, LRA ~2,4 LU (`references/STYLE_BIBLE.md:8`); a ponte entregue −15 LUFS, −1,2 dBTP (`audio/cues.md:13`) | master **−15 LUFS**, teto −1,2 dBTP (`templates/audio/mix.py:2-3`; `TARGET_LUFS = -15.0`, `CEIL_DBTP = -1.2`) | **−13 LUFS** (`loudnorm I=-13 TP=-1`, `scripts/mixar.py:28`), meta "−13 a −14" (`SKILL.md:94`) | Referência medida = **−14**. O kit ponte (01/02) entrega −15 e o kit Fabiano mira −13. Para vídeos verticais (Shorts/Reels): **−14 LUFS, pico ≤ −1 dBTP** (também o padrão de `short-form.md` do OpenMontage e `loudnorm` do ReachMora, `rm/engine/audio.py:177`). |
| **Palavras por segundo** | mediana **3,7** (3,5–4,1) (`STYLE_BIBLE.md:7`) ; vídeo-tutorial 3,78 (3,32–4,13) (`ANALISE.md:111`) ; o 2º exemplo em PT a ~3,0 (209 palavras em 69,2 s) | o código não tem regra de palavras/s (02:1101) | **3,8** (3,3–4,1) (`REGRAS.md:17`; `SKILL.md:48`); ponte 3,785 p/s medido (177 palavras / 46,765 s) | Compatível: 3,7–3,8. O valor correto para pt-BR não foi testado (01:1161). O 03 mostra que vozes TTS reais ficam em 2,89–3,02 p/s (`docs/roteiro-viral.md:17`; contas em `voz.json:4-5`). **Regra do seletor: roteiro escrito a 3,7 p/s só vale se a voz fala nesse ritmo; medir a voz do VoiceStudio.** |
| **Câmera parada** | referência tem "idle em pausas: nenhum" (`motion.md:121`) | câmera de chaves (`story.ts:198-261`) | "mexe em ~96 % dos quadros a ~3,5 px/quadro" (`REGRAS.md:49-50`), contra o "~65 %" do vídeo-tutorial (`ANALISE.md:188`) | O 04 explica: a ferramenta antiga usava correlação de fase e errava; o fluxo óptico (`scripts/medir.py:86-89`) dá 96 %. Sustenta o 04. |
| **FOV** | ref **não medível**; manter 34–46° (`depth.md:250-256`) | 38 a 42 nos planos citados (`story.ts:142-143`) | 36 a 52 na ponte (`historia.js:22-50`, conferido: 36, 38, 40, 42, 44, 46, 48, 50, 52) | Não há conflito: o 01 não mede; o 04 abre mais que a faixa sugerida (52 > 46). |

**Duas outras divergências entre relatórios, fora desses três (01, 02 e 04):**
- **Licença do Remotion**: o 02 diz "pode exigir licença paga... (não verificado)" (02:168, 1098); o 06 verifica e diz "grátis até 3 funcionários, paga acima" (`rem:LICENSE.md:18-23`; conferido: "a for-profit organization with up to 3 employees"). Vale o 06.
- **Áudio do cartoon-short-kit (05)**: o `audio.py` do kit duck 45 % + `tanh` e o `finish.sh` `loudnorm=I=-14:TP=-1.5:LRA=7` contradizem o SKILL do mesmo kit ("Use no ducking... only one linear gain plus a peak limiter", `csk/SKILL.md:15`). Conferido (`example/soldier/audio.py:172-176`, `tools/finish.sh:4`). O 05 acertou.

---

## Relatório 01 — claude-animated-shorts: regras, medições e pipeline

### Cobertura
- Seção 1 contra `inventario/agente-01.txt`: **18 de 18** arquivos; nome e bytes batem (`comm` entre as duas listas sem diferença).
- Arquivos "inteiro" sem sinais de leitura: **nenhum**. Os arquivos grandes (`outlines.md` 36 391 B, `textures.md` 67 164 B, `lighting.md` 42 547 B) têm dezenas de citações com linha.
- Não há pasta "fora"/"amostra" neste relatório.
- Ressalva honesta do 01: os scripts de medição citados nos relatórios não estão no repositório (01:81). Conferi: verdadeiro (as ferramentas ficam em `compare/`, ausente).

### Provas conferidas (30)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Ordem do composer: ink → lens pre → lens main → bloom → tone NEUTRAL → grade, MSAA 4; px × altura/1920 (01:133) | `SKILL.md:64-66` | CONFIRMADO | texto igual |
| 2 | 2º exemplo: oscilação de brilho 0,21 % (01:174) | `exemplo-2/NOTAS.md:15` | CONFIRMADO | "oscilação média de brilho entre quadros de 0,21 %" |
| 3 | Pintores Canvas2D no apêndice (01:218) | `reports/textures.md:492-957` | CONFIRMADO | código dos pintores começa em 492 |
| 4 | Dia: sombra ≈ 0,5× a luz mantendo o matiz (01:280) | `lighting.md:138-142` | CONFIRMADO | "Shadow = about 0.5 × lit, keeping the surface's own hue" |
| 5 | Metal como matcap com faixa clara em 25–30 % da área (01:331) | `textures.md:163-164` | CONFIRMADO | idem |
| 6 | Meia-lua no rosto ×0,88–0,89; tronco 1,0 → 0,55–0,66 (01:400) | `characters.md:70`, `:126` | CONFIRMADO | idem |
| 7 | Rolagem 0,06–0,14 rad (3,6–8°) com `dur` ≥ 18 (01:460) | `motion.md:200-201` | CONFIRMADO | idem |
| 8 | Pulso de desfoque sigma 3,6–5 por 0,3–1 s (01:481) | `depth.md:14`, `:103-106` | CONFIRMADO | idem |
| 9 | Escolher vista por chave e não por quadro (01:519) | `motion.md:128`, `:236-245` | CONFIRMADO | seção "Stable views for billboards" |
| 10 | Pôr do sol: sombra = substituição violeta-azul (01:585) | `lighting.md:139-140` | CONFIRMADO | idem |
| 11 | Mixar com `mix.py`; música −9,5 a −12 LU sob a voz (01:658) | `audio/cues.md:15`, `:52-54` | CONFIRMADO | tabela por seção −9,5, −10,5 … −12,0 |
| 12 | `whoosh_cam` a −17/−18 (01:692) | `audio/cues.md:95` | **IMPRECISO** | a linha mostra −18,0; o −17 não aparece nessa linha |
| 13 | Vídeo diz "sem música sobre a fala"; a referência tem cama 5–10 dB abaixo (01:728) | `VIDEO-ANALISE.md:140`, `STYLE_BIBLE.md:8` | CONFIRMADO | idem; o 01 resolve a contradição certo ("vale o medido") |
| 14 | Mistério ~1 por vídeo (01:755) | `STYLE_BIBLE.md:18` | CONFIRMADO | idem |
| 15 | 2º exemplo: render 2K de 69 s ~12 min, ≈4 fps (01:192) | `README.md:52-60` | CONFIRMADO | idem |
| 16 | (prova retirada junto com a ficha que ela conferia) | — | — | — |
| 17 | 7 agentes de medição, `numbers, not adjectives` (01:816) | `SKILL.md:131` | CONFIRMADO | idem |
| 18 | Roteiro PT v3 (01:875) | `exemplo-2/SCRIPT_PT.md:1-2` | CONFIRMADO | "Roteiro PT-BR v3 (2026-11-06)" |
| 19 | Grade de dia: Y' 0,436 → 0,577 (ref 0,571); colorido 66 → 86 (01:965) | `grade.md:374-376` | CONFIRMADO | idem |
| 20 | Céu de dia topo `#5e93d9`, razão 1,28 (01:1004) | `depth.md:143-145` | CONFIRMADO | tabela: Upper sky `#5e93d9`; Low/upper 1.28 |
| 21 | Legenda a ~75 % da altura na ref; regra "sem legenda"; faixa 60–74 % (01:1023) | `VIDEO-ANALISE.md:141`; `SKILL.md:19`; `CONTEXT.md:18` | CONFIRMADO | idem |
| 22 | Teste de 5 s antes do render longo (01:1083) | `VIDEO-ANALISE.md:52-55` | CONFIRMADO | "Passo 6 — Teste rápido de 5 segundos" |
| 23 | Larguras: 3,09 / 3,04 / 2,17 / 2,42 px (01:286) | `outlines.md:31-34` | CONFIRMADO | tabela idêntica |
| 24 | Largura vs distância: 3,36 → 2,82 → 2,15 px (01:296) | `outlines.md:46-49` | CONFIRMADO | idem |
| 25 | Narrador 3,5–4,1 palavras/s, mediana 3,7 (01:251) | `STYLE_BIBLE.md:7` | CONFIRMADO | idem |
| 26 | −14 LUFS, LRA ~2,4 LU, cama 5–10 dB abaixo (01:671) | `STYLE_BIBLE.md:8` | CONFIRMADO | idem |
| 27 | Nanquim ~3 px, 74 % (36 de 49) das bordas (01:98) | `outlines.md:8-11`, `:52-54` | CONFIRMADO | idem |
| 28 | Nanquim: ~3 px `#0b0a0c` (ref) × 3,4→2,2 (receita) × 5,1→3,3 `#030303` (final) (01:998) | `SKILL.md:108`, `outlines.md:31-34`, `:207`, `SKILL.md:94` | CONFIRMADO | os quatro trechos existem; e `templates/bridge/ink.ts:4,52-53` confirma o final |
| 29 | Ritmo 3,78 (3,32–4,13) palavras/s; 55–78 s (01:1022) | `VIDEO-ANALISE.md:111-113` | CONFIRMADO | idem |
| 30 | 2º exemplo PT ~3,0 palavras/s (209 palavras em 69,2–70,0 s) (01:990) | conta própria | CONFIRMADO | 209 ÷ 69,2 = 3,02 (`SCRIPT_PT.md:3` registra 69,2 s) |

### Omissões importantes (cinco achadas em `references/reports/`)
1. `depth.md:222-224`: distância de fundo na referência: parede próxima 58 %, média 23 %, longe 20 %. O relatório não traz esses números (nenhum "58 %").
2. `depth.md:224`: horizonte em y = 0,45 (IQR 0,39–0,50): regra de enquadramento que o seletor usaria; ausente.
3. `depth.md:225`: inclinação holandesa só em 2 % dos planos (11 de 530); ausente. Ajuda a descartar "dutch tilt" como técnica.
4. `motion.md:121`: "Idle in holds: nenhum" na referência; só o dorminhoco da v20 balança a cabeça 10–15° em 8–10 q, segura ~20 q e volta. O relatório não registra a regra de "congelar" os personagens parados (o único "idle" no 01 é uma menção de medição, 01:929).
5. `grade.md:18`: vinheta: nossos cantos eram 1,46 mais claros que o centro contra o 0,86 de escurecimento da referência. O 01 cita o 0,86 (3 vezes), mas não o 1,46 que mostra o defeito.

### Contradições
- Dentro do 01: nenhuma. Ele **sinaliza sozinho** a divergência de nanquim (linha 1060: "o final é ~1,5× mais grosso e mais preto, sem justificativa") e a de legenda e LUFS (1138).
- Com 02 e 04: ver a tabela de contradições acima.

### Licenças e custos
- Licença MIT, Copyright (c) 2026 Mr omi (`LICENSE:1-3`, conferido). Certo.
- Pagos/nuvem: o relatório marca edge-tts como nuvem da Microsoft (01:159) e ElevenLabs do tutorial como pago (01:160). Falta marcar que o Remotion tem licença própria (01 usa Remotion como hospedeiro; ver 06).

### Correções obrigatórias
1. Linha 694: trocar "−17/−18" por "−18,0 (cues.md:95)" ou citar a linha do −17.
2. Acrescentar as 5 omissões acima (principalmente 58 %/23 %/20 % e horizonte 0,45).
3. Na síntese, dizer explicitamente que o alvo de nanquim é **~3 px** e que 5,1→3,3 é decisão de estilo do template.

---

## Relatório 02 — claude-animated-shorts: o código (`templates/`)

### Cobertura
- Seção 1 contra `inventario/agente-02.txt`: **26 de 26** arquivos, nome e bytes iguais. (Há uma linha vazia a mais na tabela: o cabeçalho, sem arquivo.)
- Arquivos "inteiro" sem sinais de leitura: **nenhum**: `build.ts` (45 312 B), `cast.ts` (29 380 B), `ink.ts`, `grade.ts`, `lensblur.ts` têm citações com número de linha por toda a ficha.
- O 02 deixa explícito o que não está no repositório (GLB Kenney, `kit.ts` do `reel-kit`) e que os scripts de medição também não.

### Provas conferidas (29)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Só `Bridge.tsx` e um `staticFile` dependem de Remotion; 2,4 % dos bytes (02:14, 124) | `world.ts:6`; contas | CONFIRMADO | `import { staticFile } from "remotion"`; 7 252 ÷ 297 722 = 2,44 % |
| 2 | Disco cheio, bundles em D: (02:132) | `scripts/bridge-stills.mjs:4` | CONFIRMADO | "C: is full, so keep bundles on D:" |
| 3 | Mux com `-map 0:v:0 -map 1:a:0` por causa do áudio mudo (02:160) | `SKILL.md:77`, `:150` | CONFIRMADO | idem |
| 4 | Virada de roll −0,04 → +0,04 = 4,6° (02:196) | `story.ts:142-143`, `:202` | CONFIRMADO | `roll: -0.04` / `0.04`; comentário "(4.6 deg)" |
| 5 | Stills vazios: `Settle` avança de novo; `delayRender` só liberado depois (02:236) | `Bridge.tsx:42-53`, `:59-60` | CONFIRMADO | idem |
| 6 | Profundidade pela 2ª diferença de 1/z, `eD = smoothstep(...)` (02:261) | `ink.ts:171-173` | CONFIRMADO | `s = (1.0/z1 + 1.0/z2 - 2.0*Wc)/Wc` |
| 7 | Céu de 5 paradas por elevação (02:304) | `world.ts:115-146` | CONFIRMADO | comentário "sky: 5 colour stops by elevation" |
| 8 | Espaço 600×1000, sola em y=975; 1000 unidades = 2,16 m (02:367) | `toon.ts:5`, `:452`; `cast.ts:61-63` | CONFIRMADO | `SU = 0.00216` |
| 9 | Aro dourado interno (0,95; 0,52; 0,16) (02:405) | `cardshade.ts:38-55` | CONFIRMADO | `vec3(0.95, 0.52, 0.16) * rim` |
| 10 | Tijolos ±24 %, 1 em 8 escuro, 1 em 10 desbotado (02:453) | `paint.ts:124-129` | CONFIRMADO | idem |
| 11 | Lente: `maxCoC 24`, `nearScale 1,2`, escala altura/1920 (02:498) | `lensblur.ts:23-27,32`; `Bridge.tsx:72` | CONFIRMADO | idem |
| 12 | Tint em 3 vias (Cb, Cr) sem mexer na luminância (02:549) | `grade.ts:59`, `:67-71` | CONFIRMADO | base BT.709 de croma zero-luma |
| 13 | Grua de 93 q (02:611) | `story.ts:193` | CONFIRMADO | `glide((f-1932)/93)` |
| 14 | `cast.ts` usa three + canvas DOM (02:108) | `cast.ts:6`, `:23` | CONFIRMADO | idem |
| 15 | `SHOTS`, `CAMS`, `KICKS` (02:155) | `story.ts:46-65`, `:198-261`, `:266` | CONFIRMADO | idem |
| 16 | Grua `cut: true` no q 1932 mas sem corte visível (02:182) | `story.ts:190-196`, `:259` | CONFIRMADO | comentário "starts where S15b is" |
| 17 | 5 impulsos com ganho 0,5–1,6 (02:199) | `story.ts:266` | CONFIRMADO | `KICKS` 1; 1,6; 0,5; 0,5; 0,7 |
| 18 | Balança com uma corda parecia enforcamento: duas cordas (02:247) | `toon.ts:733-734` | CONFIRMADO | idem |
| 19 | Sem tinta onde o buffer principal está mais perto (02:266) | `ink.ts:146-154` | CONFIRMADO | idem |
| 20 | Tufos de grama viram "caixas verdes" (02:295) | `build.ts:694` | CONFIRMADO | idem |
| 21 | Sol por plano: 2 az 120; 11 −70/8; 12 −30/18 (02:320) | `world.ts:65-67` | CONFIRMADO | `SUN_SHOT` |
| 22 | Névoa `Fog("#bccbec", 25, 420)` sobrescrita por quadro (02:355) | `world.ts:98`, `:378` | CONFIRMADO | idem |
| 23 | 14 expressões; 10 tipos de olho e 12 de boca (02:386) | `toon.ts:228-249` | CONFIRMADO | `Expr` 14; `EyeK` 10; `MouthK` 12 (linha 232) |
| 24 | Efeitos desenhados em `toon.ts:748-909` (02:414) | idem | CONFIRMADO | `fxNote` começa em 748 |
| 25 | RNG com semente derivada da chave da textura (02:450) | `paint.ts:5-8`, `:15` | CONFIRMADO | idem |
| 26 | `waterMarks`: 1024 = 8 m, R crista, G cavado, B reflexo (02:465) | `paint.ts:622-658` | CONFIRMADO | idem |
| 27 | `lensblur` sai cedo com `cInf < 0,25` (02:533) | `lensblur.ts:31` | CONFIRMADO | idem |
| 28 | `GRADE_STRENGTH` 1 e 1 (02:561) | `grade.ts:173` | CONFIRMADO | idem |
| 29 | Nanquim 5,1→3,3 px entre 6 e 90 m; master −15 LUFS, teto −1,2 dBTP (02:15, 18) | `ink.ts:4,52-53`; `mix.py:2-3` | CONFIRMADO (mas ver contradição) | `widthNear: 5.1, widthFar: 3.3`; `#030303`; `TARGET_LUFS = -15.0`; `CEIL_DBTP = -1.2` |

(A linha 29 é CONFIRMADA no número, mas a nota perde 0,5 pela contradição não sinalizada: o relatório não diz que a referência mede ~3 px. A contagem do veredito usa 28 CONFIRMADO + 1 IMPRECISO, porque o contexto perdido torna a afirmação "5,1→3,3 é o nanquim do material" IMPRECISA como regra de estilo.)

### Omissões importantes
1. `templates/audio/cues.md:193`: o efeito `chain_groan` (correntes da suspensão gemem, subindo de altura e força a cada passada, a partir de 28,9 s). O relatório não cita `chain_groan` (0 ocorrências).
2. `cues.md:88,90,...`: o efeito `stomp` (74 botas em compasso, com ganho ×1,41–1,46 conforme a câmera esteja a 15 m ou 7 m). Nenhuma menção a `stomp`.
3. `cues.md:43`: tabela de nível por trecho (ex.: "snap+fall 32,90–37,80 s: −15,1 LUFS"). O relatório não traz essa tabela.
4. `templates/audio/music.py:246`: seção de tensão 29–33 s com pedal de dominante, subida cromática, rufo de caixa e **parada seca em 33,0 s**; o relatório fala da parada de 10,4 s mas não registra o ponto 33,0.
5. `templates/audio/instruments.py:199`: `snare_roll(t_start, t_end, v0, v1, r, rate=28.0)`: o rufo de caixa a 28 batidas/s, que cria a tensão antes da queda; "snare" tem 0 ocorrências no relatório.

### Contradições
- Dentro do 02: o resumo (02:15) apresenta 5,1→3,3 px como "o" nanquim do material; a ficha do nanquim (a partir da linha 261) cita corretamente `ink.ts`. Não há conflito interno, só ausência da comparação com o ~3 px da referência (relatório 01).
- Com 01/04: ver a tabela acima.

### Licenças e custos
- MIT, Copyright (c) 2026 Mr omi (`LICENSE:1-3`) ✔. Kenney GLB: CC0 (`build.ts:3`) ✔ ("CC0 Kenney props").
- Remotion: o relatório diz "pode exigir licença paga... (não verificado no material)" (02:168, 1098). O 06 fecha: grátis até 3 funcionários (`rem:LICENSE.md:18-23`). A recomendação do 02 (portar para HyperFrames) elimina o problema.
- Nada de nuvem paga no código (som sintetizado em Python/numpy) ✔.

### Correções obrigatórias
1. No resumo, lição 2: acrescentar "a referência mede ~3 px (`outlines.md:31-34`); o template final é 1,5× (`ink.ts:4`)".
2. Trocar "licença do Remotion não verificada" pelo resultado do relatório 06.
3. Acrescentar as 5 omissões de áudio acima (principalmente `chain_groan`, `stomp`, rufo de caixa a 28/s).

---

## Relatório 03 — kit de vídeo 3D (WillianIA)

### Cobertura
- Seção 1 contra `inventario/agente-03.txt`: **81 de 81**, nomes e bytes iguais.
- Arquivos "inteiro" sem sinais de leitura (menos de 2 menções no corpo e mais de 1,5 KB): `assets/scenery/buildings.js` (8 465 B), `cenario.js` (8 918 B), `houses.js` (6 716 B), `props.js` (9 292 B), `roads.js` (6 169 B) aparecem **só na seção 1**, com uma linha de resumo ("5 assets: prédio de apartamentos...", "16 objetos de rua e obra..."). A contagem de 57 assets é conferível, mas não há fichas por asset. `catalog.json` (60 106 B) foi "esquema + amostra" com motivo declarado (gerado por `tools/build-catalog.mjs`, repetido em CATALOG.md e RESUMO.md) — motivo razoável.
- O 03 diz que conferiu o inventário "mesmos nomes e mesmos bytes" — confirmado.

### Provas conferidas (29)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Voz: `voz.mjs gerar`; aceite ±15 % e `coberturaTempos` ≥ 0,9 (03:137) | `docs/voz.md:36-48`; `AGENTE.md:79` | CONFIRMADO | idem |
| 2 | Capa com até 5–6 palavras, `surprised`, `close` (03:153) | `postagem.md:13` | CONFIRMADO | idem |
| 3 | Fundo inválido vira `campo` (03:204) | `player.js:923-924` | CONFIRMADO | `if (fundo === 'colinas' \|\| !FUNDOS[fundo]) fundo = 'campo'` |
| 4 | Horários dia/tarde/nublado (03:213) | `assets/scenery/kit.js:211-215` | CONFIRMADO | `SKIES` com 3 chaves |
| 5 | Sugere `winget install ffmpeg` (03:227) | `render.mjs:41` | CONFIRMADO | idem |
| 6 | Densidade de animação em `validar.mjs:186-249` (03:244) | idem | CONFIRMADO | bloco `kinds = new Set()` |
| 7 | Sol 2,2 e hemisfério 1,1 no dia; ×0,8 = 0,88 (03:259) | `kit.js:212`; `player.js:939` | CONFIRMADO | `env.hemi.intensity *= 0.8` |
| 8 | Proibido abrir com "oi pessoal" (03:291) | `roteiro-viral.md:35` | CONFIRMADO | idem |
| 9 | Casa: "Uma casa pequena pode pesar dezenas de toneladas" + pergunta aos 3,4 s (03:309) | `exemplo-casa/frases.json:4,10-11` | CONFIRMADO | frase 4 e "Então por que ela não afunda no chão?" com `inicio: 3.4` |
| 10 | Sem licença declarada (03:347) | `package.json:4` | CONFIRMADO | `"private": true`; sem campo `license`; sem LICENSE na pasta |
| 11 | 20 clipes (03:383) | `clips.js:93-399` | CONFIRMADO | 20 chaves entre as linhas 93 e 399 (contagem própria) |
| 12 | Fade de 0,2 s ao andar (03:410) | `player.js:677` | CONFIRMADO | `fade: 0.2` |
| 13 | Partículas: até 1 600 por fluxo; função pura de `t` (03:449) | `fluxos.js:71`, `:2` | CONFIRMADO | `Math.min(1600, ...)`; comentário "função pura do tempo t" |
| 14 | Escavadeira: ciclo de 6 s (03:487) | `generico.js:260` | CONFIRMADO | `ciclo: [6, ...]` |
| 15 | Título 58u, destaque 64u, pergunta 50u (03:539) | `player.css:26-33` | CONFIRMADO | idem |
| 16 | `seta` para direção/força (03:566) | `AGENTE.md:108` | CONFIRMADO | idem |
| 17 | Kokoro quebra frases em 260 caracteres (03:597) | `kokoro_tts.py:13-25` | CONFIRMADO | `dividir(frase, limite=260)` |
| 18 | `--velocidade 0,95` ou `1,05` (03:644) | `voz.md:50` | CONFIRMADO | idem |
| 19 | Sobreposição "a"/"rua" e correção de 0,03 s (03:672) | `alinhar.py:91-93` | CONFIRMADO | `+ 0.03` |
| 20 | Falhou 2 vezes: parar e explicar (03:708) | `AGENTE.md:20` | CONFIRMADO | idem |
| 21 | Patinação < 0,2 m/s em walk/push/carry (03:425) | `check.mjs:72-97` | CONFIRMADO | laço sobre `['walk','push','carry']` |
| 22 | Fluxo: `N = min(1600, ceil(taxa·vida)+2)` (03:468) | `fluxos.js:71` | CONFIRMADO | idem |
| 23 | Elementos + efeitos ≤ max(3, duração ÷ 8) (03:552) | `validar.mjs:258` | CONFIRMADO | idem |
| 24 | `voz.json` guarda provedor, duração, contagens (03:607) | `gerar.mjs:99-100` | CONFIRMADO | idem |
| 25 | Pausa de 0,2 s entre frases (03:630) | `kokoro_tts.py:37` | CONFIRMADO | `default=0.2` |
| 26 | Resumo de ~3 mil tokens, lido uma vez por sessão (03:695) | `AGENTE.md:19`; `build-catalog.mjs:244` | CONFIRMADO | idem |
| 27 | Casa: reviravolta 17–21,92 s (53–68 %) (03:779) | `exemplo-casa/frases.json:34-36` | CONFIRMADO | `inicio: 17`, `fim: 21.92` |
| 28 | Legenda por bloco, zonas seguras 9:16 (03:831) | `legendas.js:4-23`; `storyboard.md:229-231` | CONFIRMADO | "legenda em ~68 %" |
| 29 | Taxa real de fala 2,89–3,02 p/s, não 2,6 (03:22, 637-641) | `docs/roteiro-viral.md:17`; `voz.json:4-5` | CONFIRMADO | guia diz 2,6; 364/120,59 = 3,02; 93/32,21 = 2,89 |

(Também conferido: "não existe trilha, efeito sonoro nem alvo de LUFS no kit" (03:311, 655) → `render.mjs:125` só tem `-c:a aac -b:a 192k -af apad`; busca por `loudnorm|LUFS` em .mjs/.js/.py/.md sem resultado.)

### Omissões importantes
1. `engine/player.js:832`: distâncias de câmera por plano: geral [0,95; 1,5], médio [1,25; 0,85], close [1,5; 0,45], topo [0,9; 1,5]. O relatório lista os planos e a elevação padrão (03:252) mas não esses coeficientes ("0,45" e "1,25" ausentes).
2. `player.js:839`: raio de enquadramento: geral 1,15, médio 0,8, close 0,5, topo 1,2 (multiplicador do plano).
3. `engine/fluxos.js:11-28`: tabela `MATERIAIS` com cor, tamanho, vida, modo e taxa por material (ex.: fumaça `tam 0.8, vida 3.4, sobe 5.5, taxa 6`; fogo `taxa 24`; eletricidade `taxa 28`, modo `caminho`). O relatório descreve os fluxos mas não traz esses números.
4. `assets/animations/animator.js:134-140`: piscada procedural: período 3,4 s, duração 0,16 s, curva seno (`blinkFactor`). "blinkFactor" tem 0 ocorrências.
5. `assets/animations/clips.js:18` e `:31`: `curve(ph, pts)` e `scalePose(pose, k)`, as funções de interpolação dos clipes; 0 ocorrências.

### Contradições
- Dentro do 03: nenhuma. Ele sinaliza a taxa 2,6 × 2,89–3,02 e a falta de licença.
- Com os demais: a taxa de fala do kit (3,0 p/s) é a de vozes TTS; as referências Ricks Clips medem 3,7–3,8 (relatórios 01/04). Não é erro, mas o seletor precisa saber que são regimes diferentes.

### Licenças e custos
- Sem licença declarada: **correto** (`package.json:4`, sem LICENSE). Estudo pode, copiar código exige autorização ✔.
- ElevenLabs marcado como pago, com substituto local (Whisper + VoxCPM2) ✔ (03:597, 1ª lição). `edge-tts` não aparece no 03 (o kit não o usa).

### Correções obrigatórias
Nenhuma que mude conclusões. Recomendado: acrescentar os coeficientes de câmera por plano e a tabela `MATERIAIS`; deixar claro na síntese que "2,6 p/s" do guia é errado para a voz real do kit (já está), e que essa taxa difere da dos shorts de referência.

---

## Relatório 04 — kit "shorts-animados-3d" (Fabiano Carvalho)

### Cobertura
- Seção 1 contra `inventario/agente-04.txt`: **53 de 53**, nomes e bytes iguais.
- As 11 imagens de `referencia-visual/` aparecem na seção 1 como "binário: olhei a imagem" com descrição específica (ex.: `ponte-final-16s.jpg`: "Oficial rindo em close. Linhas do mundo cruzam o rosto dele"), o que indica leitura real. Nenhum arquivo "inteiro" sem sinais de leitura.
- `motor/web/historia.js` = `exemplos/ponte-1831/historia.js` (sha256 `0dd29550c156…`): **confirmado** com `sha256sum` (iguais).

### Provas conferidas (26)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Pipeline do pedido ao MP4 (04:151) | `SKILL.md:20-119` | CONFIRMADO | seção "Antes de começar" |
| 2 | `puppeteer-core` 25.18.0 (04:198) | `motor/package.json:9` | CONFIRMADO | `"puppeteer-core": "25.18.0"` |
| 3 | Efeitos ElevenLabs `sound-generation` (04:217) | `scripts/sfx.py:13` | CONFIRMADO | URL `api.elevenlabs.io/v1/sound-generation` |
| 4 | Luz noite 0,55 entre 4,5 e 5,3 s (casacas); ponte 25,3→26,1; volta ao dia em 40,75 (04:241) | `exemplos/casacas-verdes/historia.js:61`; `historia.js` | CONFIRMADO | `0.55 * smoothstep(t, 4.5, 5.3)`; `T_NOITE0 = 25.3, T_NOITE1 = 26.1, T_DEPOIS = 40.75` |
| 5 | FOV 36–52 na ponte, 36–46 em casacas (04:254) | `historia.js:22-50`; `casacas-verdes/historia.js:17-22` | CONFIRMADO | valores 36, 38, 40, 42, 44, 46, 48, 50, 52 (contagem própria) |
| 6 | Efeitos `{arquivo, em, vol, corte}` (04:294) | `scripts/mixar.py:4` | CONFIRMADO | idem |
| 7 | O kit proíbe rosto real (04:346) | `SKILL.md:122` | CONFIRMADO | "Nada de pessoa real gerada" |
| 8 | Câmera: fluxo óptico em vez de correlação de fase (04:408) | `REGRAS.md:49-50`; `scripts/medir.py:86-89` | CONFIRMADO | "~96 % dos quadros, ~3,5 px/quadro"; `calcOpticalFlowFarneback` |
| 9 | Estacas inclinadas em `pecas.js:180` (04:431) | idem | CONFIRMADO | `rotation.x = .25` |
| 10 | `placa(tipo, alturaM)`: h = alturaM × escala × 1,02, w = h/2 (04:454) | `personagens.js:158-170` | CONFIRMADO | idem |
| 11 | O laço desenha o 3D e a legenda por cima (04:503) | `main.js:43-45` | CONFIRMADO | idem |
| 12 | "Deixar com cara de premium" (04:560) | `PROMPTS.md:26-30` | CONFIRMADO | idem |
| 13 | Altura 4,2 cabeças medidas; kit 4,1; tutorial ~3,5 (04:246) | `REGRAS.md:42`; `personagens.js:9`; `ANALISE.md:145` | CONFIRMADO | idem (o próprio 04 sinaliza a divergência) |
| 14 | Nanquim `#2a2246`, força 1,0, raio 1,3 px; limiares 0,045–0,11 e 0,32–0,70; some entre 30 e 90 m a 10 % (04:242) | `REGRAS.md:35`; `visual.js:6-8,53-68` | CONFIRMADO | idem |
| 15 | Saída 1080×1920, 30 fps, H.264, CRF 17; JPEG 0,93; −13 a −14 LUFS (04:255) | `SKILL.md:94`; `render.mjs:46`; `main.js:56` | CONFIRMADO | idem |
| 16 | Ritmo 3,8 p/s (3,3–4,1); ponte 3,785 (04:234) | `REGRAS.md:17`; `SKILL.md:48`; `ANALISE.md:111` | CONFIRMADO | idem |
| 17 | O render funciona igual (mais lento) sem placa de vídeo (04:626) | `SKILL.md:125` | CONFIRMADO | idem |
| 18 | O passe de normais desenha só a camada 0 (04:678) | `visual.js:109-111` | CONFIRMADO | `cam.layers.set(0)` |
| 19 | Entrada e saída suaves, ~23 quadros (04:761) | `ANALISE.md:162` | CONFIRMADO | idem |
| 20 | Versão antiga do teste de 5 s tinha câmera com paradas (04:805) | `teste5s_blender.py:208-217` | CONFIRMADO | chaves (1, 24, 48...) com paradas |
| 21 | Legenda: palavra a palavra, minúscula, ~75 % da altura (04:856) | `ANALISE.md:141` | CONFIRMADO | idem |
| 22 | Mede LUFS/LRA/pico com `ebur128` (04:928) | `comparar.py:225-240` | CONFIRMADO | idem |
| 23 | O tutorial fala em "38 cabeças" medidas (04:995) | `ANALISE.md:187` | CONFIRMADO | "medindo 38 cabeças" |
| 24 | `main.js` é "laço, não mexa" (04:1035) | `SKILL.md:15` | CONFIRMADO | idem |
| 25 | Versões `<slug>-v1.mp4` → `-final.mp4` (04:1076) | `SKILL.md:92`; `motor/remotion/LEIA.md:11` | CONFIRMADO | idem |
| 26 | Fórmula do roteiro: gancho 10–16 palavras, "Sabe por quê?" em 16 de 20 (04:1130) | `REGRAS.md:11-16`; `ANALISE.md:103-110` | CONFIRMADO | idem |

### Omissões importantes
Busquei por varredura de números e cores nos arquivos do kit (`visual.js`, `camera.js`, `personagens.js`, `REGRAS.md`, `SKILL.md`) contra o texto do relatório. Os números de câmera, nanquim, piso de preto, legenda e roteiro estão todos cobertos. O que falta são **cores e intensidades**:
1. `motor/web/personagens.js:14`: `TINTA = '#16121e'`, o contorno dos **personagens**, diferente do nanquim do mundo `#2a2246`; o relatório não traz `#16121e`.
2. `personagens.js:18-24`: paleta de roupa por tipo (soldado `#2c6a3a`, oficial com faixa `#c8283a`, mulher `#d2486e`, homem `#7a4a2a`, feirante `#3b78c8`, pai `#c9772e`, criança `#e8c33a` com `escala: 0.62`); o relatório lista os tipos mas não os hexadecimais.
3. `motor/web/visual.js:35`: paleta de **noite**: sol `#a9c2ff` intensidade 1,5; céu topo `#122066`, base `#3d63c4`; hemisfério `#4a6fd6`/`#22306a`, `hemiI 2.0` (0 ocorrências de `#122066`, `#3d63c4`, `hemiI`).
4. `visual.js:34`: paleta de **dia**: `hemiI: 1.6`, `hemiG '#6b5a40'` (só o `#6b5a40` e `#bfe3ff` aparecem no relatório; a intensidade do hemisfério não).
5. `visual.js:10`: comentário "saturação ref 0,44; v1 0,53; correção 1 ficou 0,41" — o relatório traz 0,44 e 0,96, mas não o resultado 0,41 da correção 1, que mostra que ela passou do alvo.
(Os cinco são de cor e intensidade; nenhum muda uma regra de câmera, roteiro ou áudio.)

### Contradições
- Dentro do 04: ele **expõe** as divergências do próprio material: 4,2 × 3,5 cabeças (04:246, 1166), 44 % × "3 de 4" bordas (04:242, 1305) e 5× × 2,3× nos membros (04:1305). Todas conferidas.
- Com 01/02: tabela no início.
- Dentro do material: `ANALISE.md:188` diz "câmera se mexe em ~65 % dos quadros" e `REGRAS.md:49` diz "~96 %". O 04 explica a diferença (ferramenta antiga × fluxo óptico).

### Licenças e custos
- Kit **sem licença declarada** ✔ (não há LICENSE; só README, REGRAS, SKILL, PROMPTS).
- Pago/nuvem marcado: ElevenLabs para narração e efeitos (04:215-217) com substituto local ✔; Remotion e Three.js descritos em "conhecimento geral, conferir" (04:372-376) ✔ coerente com o 06.

### Correções obrigatórias
1. Na síntese, dizer que o raio de nanquim 1,3 px do `visual.js:7` é **raio de amostra** e não largura de linha; comparar largura medida só com o 01 (~3 px).
2. Marcar a escolha entre 3,5 e 4,2 cabeças como "dúvida aberta" (já está em 04:1166) e apontar o 01 como fonte para 3,5.

---

## Relatório 05 — cartoon-short-kit e ReachMora 2D Long-Form

### Cobertura
- Seção 1 contra `inventario/agente-05.txt`: **42 de 42** arquivos, nomes e bytes iguais.
- Zero ocorrências no corpo, mas com motivo: as 3 fontes `.ttf` (`CaveatBrush`, `Kalam-Bold`, `PermanentMarker`), os 2 `.zip`: marcados "binário: só metadados" e "conferi as 24 entradas por SHA-256" (05:header).
- Os 24 arquivos do zip foram cotejados com a pasta extraída (declarado no 05; conferi `ls` da pasta `extraidos`: CREDITS.md, SKILL.md, engine, examples, fonts, references, scripts).

### Provas conferidas (29)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | Cartões 2D de cabeça de feijão em mundo 3D (05:129) | `csk/SKILL.md:8`; `engine/main.js:248-266` | CONFIRMADO | "bean-head cartoon characters (canvas-drawn cards...)"; `CW=1200, CH=2000, CM=2.25` |
| 2 | `setup.sh` cria `web/ work/ stills/ out/` e copia o motor (05:150) | `csk/tools/setup.sh:6-21` | CONFIRMADO | idem |
| 3 | Câmeras: glides 18–45 q; contínuo; personagens nunca congelam (05:358) | `csk/SKILL.md:103-110` | CONFIRMADO | idem |
| 4 | Duck até 45 % durante a fala (−5,2 dB derivado) (05:563) | `rm/engine/audio.py:163-164` | CONFIRMADO | `duck = 1 - .45 * lp(speech, 3, 1)`; 20·log10(0,55) = −5,2 dB |
| 5 | Boca segue a voz, 3 quadros de manutenção (05:599) | `rm/engine/render.py:12-34` | CONFIRMADO | `class Env`: "open/mid/closed held 3 frames" |
| 6 | Texto final obrigatório nos dois (05:638) | `csk/SKILL.md:56`; `rm/SKILL.md:25` | CONFIRMADO | idem |
| 7 | Abreviações inglesas (05:651) | `rm/engine/timing.py:8` | CONFIRMADO | `ABBR = re.compile(r"\b(Mr\|Mrs\|...` |
| 8 | Formato 16:9 (05:664) | `rm/SKILL.md:10` | CONFIRMADO | idem |
| 9 | Modelo Parakeet ~460 MB do GitHub (05:704) | `rm/scripts/setup.sh:7-15` | CONFIRMADO | "downloading speech model (~460 MB, GitHub release)" |
| 10 | Só 5 cenários seguem noite/entardecer/dia (05:920) | `rm/SKILL.md:96`; `sets.py:275-318` | CONFIRMADO | `AMBIENT = dict(night, dusk, day)`; `set_table` etc. |
| 11 | Texto longo encolhe sozinho; regra de 1–4 palavras (05:968) | `rm/SKILL.md:75` | CONFIRMADO | idem |
| 12 | skia na CPU: degradê e blend em tela cheia custam centenas de ms; vai para numpy (05:1005) | `rm/SKILL.md:102`; `kit.py:134-137` | CONFIRMADO | comentário de `kit.py:134-137` |
| 13 | `nohup` e `find /` nos scripts (05:1143) | `rm/SKILL.md:54,79`; `csk/SKILL.md:62`; `csk/tools/setup.sh:21` | CONFIRMADO | `find / -name SKILL.md` (rm:54); `ln -sf` (setup.sh:21) |
| 14 | Modelo em `%USERPROFILE%\models\...` ou `RM_ASR` (05:1150) | `rm/engine/timing.py:63-68` | CONFIRMADO | `find_model()` |
| 15 | `npm i playwright` no lugar do `ln -sf` (05:1156) | `csk/tools/setup.sh:21` | CONFIRMADO | linha do `ln -sf` |
| 16 | Lista de tarefas ao usuário (05:1182) | `csk/SKILL.md:16`; `rm/SKILL.md:21` | CONFIRMADO | idem |
| 17 | Projeto do kit (05:1188) | `csk/tools/setup.sh:6-10` | CONFIRMADO | idem |
| 18 | "O que faz uma ideia perfeita" (05:1203) | `csk/SKILL.md:34-40` | CONFIRMADO | idem |
| 19 | Duração: 4 opções (3, 5, 10, 15 min) (05:1213) | `rm/SKILL.md:31` | CONFIRMADO | idem |
| 20 | Entrega com oferta de ajustes (05:1216) | `csk/SKILL.md:131`; `rm/SKILL.md:91` | CONFIRMADO | idem |
| 21 | Batida → luz: dia, dourado, azul-noite; flash de 6 q (05:1239) | `csk/SKILL.md:82` | CONFIRMADO | idem |
| 22 | Só personagens originais (05:1252) | `rm/SKILL.md:16` | CONFIRMADO | idem |
| 23 | Nunca inventar estatística (05:1255) | `rm/SKILL.md:17` | CONFIRMADO | idem |
| 24 | Kit construído sobre mromidev/claude-animated-shorts (MIT) (05:1268) | `csk/README.md:12` | CONFIRMADO | idem |
| 25 | Roteiro do short: 5 partes, gancho paradoxal (05:1335) | `csk/SKILL.md:44-49` | CONFIRMADO | idem |
| 26 | Ganho linear + limitador, como no ReachMora (05:1369) | `rm/engine/audio.py:177-183` | CONFIRMADO | `loudnorm` só mede; `volume=gain` + `alimiter limit=0.84` |
| 27 | Traço de 6 px `#18161B`; 1920×1080 a 30 q/s (05:46) | `rm/engine/kit.py:7,24` | CONFIRMADO | `W,H,FPS = 1920,1080,30`; `INK=(24,22,27); LW=6.0` |
| 28 | Duck 45 % + `tanh` no kit contradiz o SKILL ("sem duck") (05:26, 554, 595) | `csk/example/soldier/audio.py:172-176`; `csk/SKILL.md:15` | CONFIRMADO | `duck = 1 - 0.45 * ...`; `np.tanh(mix*0.95)`; SKILL: "Use no ducking..." |
| 29 | Regras de ritmo: 3–8 s por plano, nunca dois iguais seguidos, re-hook a cada 60–90 s (05:28) | `rm/references/story-format.md:117-127` | CONFIRMADO | idem |
| — | `mix.py` citado 4 vezes no SKILL (05:1405) | `csk/SKILL.md:15,122,125,146` | **IMPRECISO** | as linhas reais são 15, **121, 125, 126**, 146 |
| — | `tbox` com textura (05:452) | "`main.js:21.63-69`" | **IMPRECISO** | citação com erro de digitação; `tbox` está em `engine/main.js:64` |


### Omissões importantes
1. `rm/references/story-format.md:124`: cartões de capítulo (`title`) em silêncio a cada 2–3 min em vídeos de 10–15 min (3–6 no total), 1–2 em 5 min, 0–1 em 3 min. Nenhuma menção a "2–3 min".
2. `story-format.md:109`: o tipo de plano de lista usa `text` de 2–6 palavras, um por item. Nenhum "2–6 palavras".
3. `rm/SKILL.md:68`: em vídeos de 10–15 min, escrever os planos em pedaços (um capítulo por vez) e rodar `plan` depois de cada pedaço. O relatório não registra essa regra de processo (0 ocorrências de "pedaços/por capítulo").
Os demais números testados (duck 45 %, loudnorm −14, 6 px, 3–8 s, 30–45 s "você", estabilidade 45–55 %, velocidade de render 3–4 min por minuto) **estão no relatório**. Só 3 omissões firmes, em vez de 5: o relatório é muito denso.

### Contradições
- Dentro do 05: ele **aponta** a contradição entre o `audio.py`/`finish.sh` do kit (duck + `tanh` + `loudnorm`) e o SKILL do mesmo kit (05:26, 595). Conferido (`audio.py:172-176`; `finish.sh:4`; `SKILL.md:15`).
- Alvo de loudness: `finish.sh:4` usa `loudnorm=I=-14:TP=-1.5:LRA=7`; o ReachMora `audio.py:177` usa `target=-14.0`, `TP=-1.5`, `LRA=11`: mesmo alvo, LRA diferente. O 05 cita só −14.

### Licenças e custos
- Kit e ReachMora: código próprio **sem licença declarada** (confirmado: a pasta `cartoon-short-kit` não tem LICENSE; `README.md:12` diz "Built on ... (MIT)" só para `toon.ts`/regras). `rm/CREDITS.md` diz Parakeet CC-BY-4.0 e sherpa-onnx Apache 2.0. Dependências baixadas da internet (three.js r160, `toon.ts`, modelo Parakeet): corretamente marcadas ("só vêm baixando da internet").
- Nada de API paga obrigatória; ElevenLabs aparece como recomendação de voz em `ideas-and-scripts.md:75` e o 05 marca (05:149, 792).

### Correções obrigatórias
1. 05:1405: trocar as linhas do `mix.py` por 15, 121, 125, 126 e 146.
2. 05:452: `main.js:21.63-69` → `engine/main.js:64` (e conferir 63-69).
3. 05:563: o `audio.py:163-164` é do **`rm/`**; sem prefixo, o leitor resolve para o `audio.py` do kit (que tem outras linhas).
4. Acrescentar as 3 omissões acima.

---

## Relatório 06 — repositórios de motores, render e efeitos

### Cobertura
- 11 repositórios prometidos; os 11 aparecem com ficha ou licença. O 06 declara parada por ordem (08, FALTOU LER). A tabela de contagem de arquivos (6102, 14930, 180, 144, 121, 320, 2871, 313, 378, 319, 36) bate com `find` nos quatro que reconferi (313, 378, 319, 36) e os commits HEAD batem (`git log -1`: pixelfx `5294518` 12/11/2026, reanimate `3f7a55a` 31/10/2026, argo `5f71549` 27/10/2026, video-use `43cfc56` 08/10/2026, lygia `aa7580b` 24/10/2026).
- **Três pastas "fora" ou "amostra" com conteúdo importante para animação** (a pedido do modelo):
  1. `patch-gg__pixelfx`: ficou só com licença e listagem. Tem 244 efeitos pixel art em código, **puros e determinísticos** (`pfx:README.md:202`, `:207`), prontos para o `hf-seek`: é a descoberta mais útil que faltou. Ver relatório 13.
  2. `shreyaskarnik__argo`: só licença e listagem. O spec `docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md:9-13` mostra que o argo **já consome blocos do HyperFrames** (142 itens) e porta 13 shaders de transição Apache-2.0. Ver relatório 13.
  3. `browser-use__video-use`: só licença e listagem. `SKILL.md:22-33` traz 12 regras duras de corte (fade de 30 ms, margem 30–200 ms, legenda por último), `:279` o master a −14 LUFS: aproveitáveis na skill `editar-video`. Ver relatório 13.
  (`NiazMorshed2007__reanimate` também ficou sem leitura: limiares de QA `verify.md:21-30` úteis para `reverse-any-video`.)
- O 06 não esconde isso: "pixelfx, reanimate, argo e video-use ficaram só com licença e listagem" (06:63). Por isso a nota não é baixa, mas há **lacuna relevante de cobertura (−2,0: 4 repositórios, 0,5 cada)**.

### Provas conferidas (28)
| # | Afirmação | Evidência citada | Marca | O que o material diz |
|---|---|---|---|---|
| 1 | three.js MIT, © 2010–2026 (06:47) | `three:LICENSE:1-13` | CONFIRMADO | idem |
| 2 | react-three-rapier MIT (06:51) | `r3r:LICENSE:1-13` | CONFIRMADO | "MIT License, Copyright (c) 2022 Poimandres" |
| 3 | reanimate MIT (repositório e skill) (06:55) | `rean:LICENSE:1-3`; `rean:skills/reanimate/LICENSE:1-3` | CONFIRMADO | "Copyright (c) 2026 Niaz Morshed" |
| 4 | Remotion: grátis até 3 funcionários, sem fins lucrativos; Company License acima (06:48, 71, 332, 335) | `rem:LICENSE.md:18-23` | CONFIRMADO | "an individual / a for-profit organization with up to 3 employees / a non-profit ... / evaluating" |
| 5 | GSAP: "Standard 'no charge' license", texto não está no repositório (06:49, 446) | `gsap:package.json:66` | CONFIRMADO | idem; `ls` da pasta não tem LICENSE |
| 6 | Spark MIT (World Labs) (06:53) | `spark:LICENSE:1-13` | CONFIRMADO | "MIT ... WORLD LABS TECHNOLOGIES, INC." |
| 7 | lygia: Prosperity 3.0.0; comercial só 30 dias (06:54, 71) | `lygia:LICENSE.md:1,9,21` | CONFIRMADO | idem |
| 8 | lygia dupla: Prosperity + Patron License (06:546) | `lygia:README.md:216-220`; `package.json:47` | CONFIRMADO | idem |
| 9 | pixelfx MIT; fonte Patch Pixel "All rights reserved" (06:55-56, 551) | `pfx:LICENSE:1-4`; `pfx:gallery/fonts/NOTICE.md:3-4` | CONFIRMADO | idem |
| 10 | gsap 3.15.1 (06:154) | `gsap:package.json:3` | CONFIRMADO | `"version": "3.15.1"` |
| 11 | OutlineEffect: espessura 0,003, preto, alfa 1 (06:66, 217) | `three:examples/jsm/effects/OutlineEffect.js:39-42` | CONFIRMADO | idem |
| 12 | Presets de grade (LUT_PRESETS) em `LUTMath.js:711-788` (06:67) | idem | CONFIRMADO | `export const LUT_PRESETS = {` |
| 13 | three.js é WebGL/WebGPU (06:210) | `three:README.md:9-11` | CONFIRMADO | idem |
| 14 | `MeshToonMaterial`: `gradientMap` precisa de `NearestFilter` (06:216) | `three:src/materials/MeshToonMaterial.js:62-73` | CONFIRMADO | "It's required to set minFilter and magFilter to NearestFilter" |
| 15 | `BokehShader2`: fstop 0,9; distância focal 24; threshold 0,5; gain 2; fringe 0,7; pentágono (06:239) | `three:examples/jsm/shaders/BokehShader2.js:25-55` | CONFIRMADO | `focalLength 24, fstop 0.9, threshold 0.5, gain 2.0, fringe 0.7, pentagon 0` |
| 16 | Anéis 3 × 4 amostras no exemplo (06:239) | `webgl_postprocessing_dof2.html:48-51` | CONFIRMADO | `rings: 3, samples: 4` |
| 17 | `dof()` WebGPU: CoC = smoothstep(0, focalLength, abs(−viewZ − focus)) (06:240) | `three:examples/jsm/tsl/display/DepthOfFieldNode.js:370-371` | CONFIRMADO | idem |
| 18 | `AnimationMixer.setTime(t)` para render determinístico (06:272) | `three:src/animation/AnimationMixer.js:722-733` | CONFIRMADO | `setTime( time )` |
| 19 | Gerador com semente via `MeshSurfaceSampler.setRandomGenerator` (06:278) | `three:examples/jsm/math/MeshSurfaceSampler.js:162-164` | CONFIRMADO | idem |
| 20 | Mapa de sombra 512×512; `PCFSoftShadowMap` obsoleto desde r186 (06:286) | `three:src/constants.js:57-84` | CONFIRMADO | `LightShadow.js:126` 512×512; "@deprecated since r186" |
| 21 | Remotion: cada quadro é uma página em Chrome sem janela (06:326) | `rem:README.md:19-27` | CONFIRMADO | os três "Make videos agentically/interactively/programmatically" |
| 22 | `RapierPhysics.js` baixa Rapier 0.21.0 de CDN e usa `setInterval` (06:516) | `three:examples/jsm/physics/RapierPhysics.js:3-5` | CONFIRMADO | `RAPIER_PATH = 'https://cdn.jsdelivr.net/...@0.21.0'`, `frameRate = 60` |
| 23 | react-postprocessing: invólucro da `postprocessing` (06:480) | `rpp:README.md:9-14` | CONFIRMADO | idem |
| 24 | Bloom: limiar 0,9 (06:498) | `docs/effects/bloom.mdx:58` | CONFIRMADO | "luminanceThreshold ... 0.9" |
| 25 | Kuwahara.tsx e Linocut.tsx em GLSL (06:493) | `rpp:src/effects/Kuwahara.tsx:8-79`; `Linocut.tsx:8-39` | CONFIRMADO | idem |
| 26 | r3r: versão 2.2.0 (06:504) | `r3r:packages/react-three-rapier/package.json:3` | CONFIRMADO | idem |
| 27 | Spark 2.4.0, MIT, renderizador de Gaussian Splatting (06:524) | `spark:README.md:6`; `package.json:3` | CONFIRMADO | idem |
| 28 | lygia: fbm 4 oitavas; Gray-Scott 9 iterações (06:544) | `lygia:generative/fbm.glsl:10-15`; `simulate/grayscott.glsl:13-14` | CONFIRMADO | `FBM_OCTAVES ... 4`; `GRAYSCOTT_ITERATIONS 9` |

### Omissões importantes (cinco achadas nos repositórios que o 06 não leu)
1. `pfx:README.md:202,207`: efeitos puros `draw(p, t, o)` em função só de `t` e "seeded everything": prova direta de compatibilidade com o `hf-seek`.
2. `argo:docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md:9-11`: argo e HyperFrames "convergiram no mesmo primitivo" (GSAP pausado sob `data-*`); 142 itens no registry; 13 shaders de transição portados.
3. `vuse:SKILL.md:22-33`: as 12 regras duras do video-use; `:279` loudnorm de 2 passagens a −14 LUFS / −1 dBTP.
4. `rean:skills/reanimate/references/verify.md:21,22,30`: limiares de aprovação: erro de tempo ≤ 0,08 s, RMSE de easing ≤ 0,05, incompatibilidade média de pixels ≤ 2 %.
5. `pfx:README.md:120`: hit-stop de 0,14 s com shake de 0,18 no golpe (parâmetros de "atuação" do efeito).

### Contradições
- Dentro do 06: nenhuma encontrada. O 06 trata lygia com cuidado (Prosperity + Patron), conferido.
- Com o 02: a licença do Remotion (ver acima); o 06 está certo.

### Licenças e custos
- Tabela de licenças (06:47-57): **todas conferidas** (three MIT, Remotion própria, GSAP "no charge", react-postprocessing MIT, r3r MIT, Spark MIT, lygia Prosperity, pixelfx MIT com fonte à parte, reanimate MIT, argo MIT, video-use MIT).
- Custos marcados: argo "motores de voz em nuvem opcionais" ✔ (`argo:package.json` peerDependencies: elevenlabs, openai, gemini, sarvam); video-use "transcrição em nuvem" ✔ (`helpers/transcribe.py:1` "ElevenLabs Scribe"). O relatório cita o custo, mas sem o detalhe: o único substituto local é Whisper.
- Remotion: o relatório acerta o alerta de licença e recomenda evitar o uso comercial pela empresa sem a licença paga se houver mais de 3 funcionários.

### Correções obrigatórias
1. Substituir "ficaram só com licença e listagem" por referência ao relatório 13 para pixelfx, argo, video-use e reanimate.
2. Acrescentar as 5 omissões acima à síntese (principalmente pixelfx: pronto para HyperFrames).
3. Nenhuma correção de licença é necessária.

---

## Resumo das correções obrigatórias mais graves (antes da síntese)
1. **Nanquim**: o seletor deve usar **~3 px (referência medida, `outlines.md:31-34`)** como alvo; 5,1→3,3 px (`ink.ts:4,52-53`) é a escolha mais pesada do template; 1,3 px do kit do Fabiano é raio de amostra. Os relatórios 02 e 04 precisam dizer isso (hoje só o 01 diz).
2. **Cabeças de altura**: 3,5 (01 e `ANALISE.md:145`) × 4,2 (`REGRAS.md:42`): conflito aberto no material do Fabiano; registrar como dúvida, não resolver por escolha.
3. **Licença do Remotion**: 02 diz "não verificado"; o 06 prova (grátis até 3 funcionários). Substituir.
4. **Relatório 06 incompleto** em pixelfx, argo, video-use, reanimate: usar o relatório 13.
5. **Citações com número de linha ou prefixo inexato** (05:1405, 05:452, 05:563, 01:692): corrigir antes de citar em contrato de direção.

---

## FALTOU CONFERIR (encerrado por ordem do coordenador)

Os itens abaixo ficaram pendentes. O que está acima foi conferido, mas **esta lista corrige ou ressalva o texto acima**.

**Relatório 05**
- Só 3 omissões firmes (o mínimo é 5). Candidatas achadas na última varredura, não verificadas contra o relatório: `csk/example/soldier/story.js:57,59` (FOV 20,5 e 28,5 em chaves de câmera) e `:30` (`sunSize 0.0035`, `sat 1.12`).
- A linha 4 da tabela de provas cita `audio.py:163-164` sem o prefixo `rm/` (como no relatório). Deve contar como IMPRECISO: totais 28 / 3 e nota ≈ 9,5, não 9,7.

**Relatório 06 e Parte 1 (argo)**
- Contagem de shaders do argo: a listagem tem **16 arquivos `.glsl`** e o `README.md` do argo diz "16 shaders" (cinco de gl-transitions, 11 portados do HyperFrames). O spec dizia meta de ~18 (`design.md:21`) e ~13 portados (`:40`). A frase "18 shaders" no arquivo 13 (§3.3) e "13 portados" na omissão 2 do 06 aqui estão imprecisas. Valem 16, com 11 portados.

**Tabela de contradições (01/02/04)**
- Linha "Câmera parada", célula do 01: `motion.md:121` trata de personagens parados, não da câmera. Leia como "o 01 não cita um número de câmera parada".
- Linha "Cabeça altura/largura" e "Cabeças": o "n = 539 quadros de 20 vídeos" vem do cabeçalho de `depth.md`, não de `characters.md`. A amostra da medição de personagens não foi verificada.
- A seção "Contradições entre os relatórios" deveria vir depois do relatório 06 (ordem do modelo); ficou no início.

**Arquivo 13 (Parte 1)**
- Nenhuma citação `:29` do `ANIMATION_GUIDE.md` (BOIL) pode ter ficado sem corrigir: o certo é `:30`.
- O trecho "não revalidado aqui" sobre `lygia:README.md:216-220` e a lacuna 7 ficaram desatualizados: a linha foi confirmada na conferência do relatório 06.
- Não conferidos: relatórios 01 a 06, omissões além das listadas; leitura dos 5 arquivos de cenário do 03 (`buildings.js` etc.), apenas listados.
