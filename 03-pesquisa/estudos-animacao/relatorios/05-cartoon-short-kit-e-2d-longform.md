# Relatório 05: cartoon-short-kit e ReachMora 2D Long-Form

Agente 05 · 01/12/2026 · estudo de técnicas de animação para a skill "diretor de animação" do GE Studio.

**Legenda dos caminhos.** As provas aparecem no formato `prefixo/arquivo:linha`.

| Prefixo | Pasta real |
|---|---|
| `csk/` | `%USERPROFILE%\Downloads\estudos\cartoon-short-kit\` |
| `reach/` | `%USERPROFILE%\Downloads\estudos\Reach\` |
| `rm/` | `…\scratchpad\extraidos\reachmora-2d-longform\reachmora-2d-longform\`, que é o conteúdo do zip `reach/2D-Animation/reachmora-2d-longform.zip`. Conferi as 24 entradas, uma a uma, por SHA-256: são idênticas. As provas `rm/` continuam válidas mesmo se a pasta temporária for apagada. |

**Convenções.**
- **q** = quadro (30 por segundo).
- **"derivado"** = conta minha, sempre com a fórmula e as linhas de origem.
- **"Avaliação:"** = opinião minha, com o critério usado.
- **"(não verificado)"** = sem prova no material.
- Nenhum código do material foi executado. Usei apenas leitura, listagem, `sha256sum`, `cmp`, `unzip -v/-p`, `file`, `strings`, `wc` e `awk` para as contas.

---

## 0. Resumo executivo

- **O que é.** Três conjuntos. **(1) cartoon-short-kit** (skill "cartoon-audio-short"): short vertical 1080×1920 a 30 q/s com personagens 2D "bean-head" em cartões dentro de um mundo 3D Three.js com nanquim, textura pintada, desfoque e câmera deslizando, no tempo da voz do usuário; trilha e efeitos sintetizados em Python (`csk/SKILL.md:8`). **(2) `reach/`**: só cópias (SKILL.md idêntico byte a byte; zip = pasta sem o SKILL.md). **(3) ReachMora 2D Long-Form**: motor Python (skia-python, numpy, ffmpeg) que transforma `story.json` + voz em vídeo 16:9 de 1920×1080 a 30 q/s, com 3–15 min e 14 tipos de plano (`rm/SKILL.md:3,10`; `rm/engine/kit.py:7`).
- **O melhor de cada um.** Kit: o look da família A mais rico e sincronia de 0–3 q antes da palavra. ReachMora: vídeo longo barato e declarativo (só o `story.json`), com cache e retomada por plano.
- **Lição 1.** O kit não roda como foi entregue: falta o `mix.py`, e o `toon.ts` e o three.js r160 só vêm baixando da internet. O áudio real (duck + `tanh` no `audio.py`, `loudnorm` dinâmico no `finish.sh`) contradiz o SKILL ("sem duck, ganho linear + limitador"). Essa mixagem existe de verdade no ReachMora (`rm/engine/audio.py:158-169,177-183`).
- **Lição 2.** O motor do kit já desenha cada quadro como função pura do número do quadro (`window.renderFrame(f)` + `story.js`; `csk/engine/main.js:401-429`). A ponte para o HyperFrames é curta: ligar o `hf-seek` a `renderFrame(round(t·30))`.
- **Lição 3.** O ReachMora é um "motor de storyboard": planos que disparam na palavra (`at`) e regras de ritmo com números — 3–8 s por plano, nunca dois do mesmo tipo seguidos, todo número na tela, re-hook a cada 60–90 s (`rm/references/story-format.md:117-127`).
- **Lição 4.** Os dois só funcionam em inglês no alinhamento e nos números (Whisper `base.en`; `norm()` remove acentos; milhar com vírgula e "$"). Antes de narrar em pt-BR, é preciso adaptar.
- **Lição 5.** O código próprio dos dois não tem licença declarada. Só as fontes (OFL/Apache) e, segundo o material, o three.js e o `toon.ts` (MIT) têm licença clara. O resto: reescrever ou pedir permissão.

---

## 1. Inventário de leitura

A ordem é a mesma de `inventario/agente-05.txt`. Li os **42 de 42** arquivos.

| # | Arquivo | Bytes | Como foi lido | O que tem (1 linha) |
|---|---|---|---|---|
| 1 | `rm/CREDITS.md` | 624 | inteiro | Créditos: ReachMora; o `kit.py` foi adaptado da skill de aivxer; fontes OFL/Apache; sherpa-onnx (Apache 2.0) com o modelo Parakeet (CC-BY-4.0). |
| 2 | `rm/SKILL.md` | 12848 | inteiro | Skill reachmora-2d-longform: ideias → duração → roteiro → voz → MP4 16:9; regras; mapa do motor; guia de estilo. |
| 3 | `rm/engine/__init__.py` | 0 | inteiro (vazio, 0 bytes) | Marca o pacote Python `engine`. |
| 4 | `rm/engine/__main__.py` | 5713 | inteiro | Linha de comando: `sentences`, `join`, `align`, `plan`, `stills`, `render`, `audio`, `final`, `all`. |
| 5 | `rm/engine/audio.py` | 14057 | inteiro | 5 climas de trilha sintetizada, 11 efeitos, trava de nível pelo RMS da voz, duck, −14 LUFS e mux. |
| 6 | `rm/engine/fx.py` | 5004 | inteiro | Rótulo pop, carimbo, tag, lower third, texto datilografado, anel, balão e selo numerado. |
| 7 | `rm/engine/kit.py` | 26520 | inteiro | Constantes (1920×1080, 30 q/s, traço de 6 px #18161B), curvas de easing, luz noturna, pós-processo em numpy e o boneco `draw_char`. |
| 8 | `rm/engine/props.py` | 15380 | inteiro | 7 documentos de mesa e 23 ícones vetoriais. |
| 9 | `rm/engine/render.py` | 12109 | inteiro | Boca que segue a voz, whip, shake, polaroid, render paralelo por plano com cache, concatenação e folhas de contato. |
| 10 | `rm/engine/sets.py` | 21358 | inteiro | 9 cenários (office, home, street, skyline, board, table, void, black, map) e objetos de cena. |
| 11 | `rm/engine/shots.py` | 32009 | inteiro | Classe `Actor` e 14 chaves de tipo de plano (13 classes). |
| 12 | `rm/engine/timeline.py` | 4724 | inteiro | Frases → tempos dos planos; cortes; pausas de cartão mudo; gatilhos por palavra. |
| 13 | `rm/engine/timing.py` | 6870 | inteiro | Divide o roteiro em frases; reconhece a fala com sherpa-onnx + difflib; tem plano B por energia e sílabas. |
| 14 | `rm/examples/marshmallow/README.md` | 888 | inteiro | Exemplo testado: 2:21, 31 planos, todos os tipos menos `map`; nota sobre os fatos. |
| 15 | `rm/examples/marshmallow/script.txt` | 1828 | inteiro | Roteiro de 35 linhas, 323 palavras (`wc`) e 41 frases. |
| 16 | `rm/examples/marshmallow/story.json` | 6479 | inteiro (pequeno) | Storyboard de 31 planos, 4 personagens, clima `mystery`. |
| 17 | `rm/fonts/CaveatBrush-Regular.ttf` | 295568 | binário: só metadados | TrueType versão 1.096; © 2015 Google Inc.; Pablo Impallari; **OFL 1.1** na tabela de nomes. |
| 18 | `rm/fonts/Kalam-Bold.ttf` | 460896 | binário: só metadados | TrueType 2.001; © 2014 Indian Type Foundry; "Kalam" é marca da ITF; **OFL 1.1**. |
| 19 | `rm/fonts/LICENSE-Apache.txt` | 11358 | inteiro | Texto da Apache License 2.0. |
| 20 | `rm/fonts/OFL.txt` | 4444 | inteiro | SIL OFL 1.1. Só tem o cabeçalho "Copyright 2015 Google Inc." (da Caveat Brush). |
| 21 | `rm/fonts/PermanentMarker-Regular.ttf` | 74632 | binário: só metadados | TrueType 1.001; © 2010 Font Diner, Inc.; "Permanent Marker" é marca; **Apache 2.0**. |
| 22 | `rm/references/ideas-and-scripts.md` | 6382 | inteiro | Público, 7 nichos, como responder com 10 ideias, tamanhos, estruturas, regras de frase e de gravação. |
| 23 | `rm/references/story-format.md` | 10477 | inteiro | Referência do `story.json`: gatilhos, elenco, campos, tipos de plano e regras de ritmo. |
| 24 | `rm/scripts/setup.sh` | 1230 | inteiro | Instala os pacotes Python e baixa o modelo de fala (~460 MB) do GitHub. |
| 25 | `reach/2D-Animation/reachmora-2d-longform.zip` | 451558 | binário: só metadados (`unzip -v` + SHA-256 de cada entrada) | 24 arquivos, todos idênticos à cópia `rm/`. |
| 26 | `reach/SKILL.md` | 14934 | inteiro, por comparação | SHA-256 `2ac0bf5f…4cfc2ed` e `cmp` idênticos ao `csk/SKILL.md`, que li inteiro. Não repeti a análise. |
| 27 | `reach/cartoon-short-kit.zip` | 444936 | binário: só metadados (`unzip -v` + SHA-256 de cada entrada) | 19 entradas, sendo 14 arquivos. Os 14 são idênticos à pasta `csk/`. O zip **não traz** o SKILL.md. |
| 28 | `csk/README.md` | 956 | inteiro | Resumo do kit; diz que é baseado em mromidev/claude-animated-shorts (MIT). |
| 29 | `csk/SKILL.md` | 14934 | inteiro | Skill cartoon-audio-short: regras, 4 estágios, armadilhas do motor e arquitetura. |
| 30 | `csk/engine/index.html` | 361 | inteiro | Canvas de 1080×1920, captura de erro e carregamento do `main.js`. |
| 31 | `csk/engine/main.js` | 31418 | inteiro | Renderizador Three.js: materiais toon, mundo da ponte, cartões, nanquim, grade, DOF e `renderFrame(f)`. |
| 32 | `csk/engine/motion.js` | 3826 | inteiro | Curvas de easing, spline Catmull-Rom, câmera por chaves com creep e kicks, idle, piscada, caminhada e `q()`. |
| 33 | `csk/engine/paint.js` | 11477 | inteiro | 12 pintores de textura em Canvas2D, todos determinísticos, mais o `radial`. |
| 34 | `csk/engine/roman.js` | 18980 | inteiro | Elenco romano: 8 figurinos, capacete galea, 14 poses de braço, 3 expressões e efeitos 2D. |
| 35 | `csk/example/soldier/audio.py` | 9194 | inteiro | Trilha de marcha a 104 BPM, 15 efeitos sintetizados, tabela de gatilhos, mix com duck e `tanh` → `mix_raw.wav`. |
| 36 | `csk/example/soldier/stills.jpg` | 406429 | binário: olhei a imagem | Folha de contato com 14 quadros do exemplo, 1890×960 (descrição abaixo). |
| 37 | `csk/example/soldier/story.js` | 14033 | inteiro | Plano do vídeo de 19,72 s: 8 planos, luzes, câmeras, DOF, mundo, atores e efeitos. |
| 38 | `csk/tools/finish.sh` | 888 | inteiro | `loudnorm`, encode H.264 CRF 17 + AAC, QA de congelamento, tela preta e volume, e folha de QA. |
| 39 | `csk/tools/render.mjs` | 2163 | inteiro | Playwright + Chromium SwiftShader; `renderFrame` gera um JPEG por quadro; aceita `RESUME`. |
| 40 | `csk/tools/setup.sh` | 2085 | inteiro | Cria o projeto, copia o motor e o exemplo, baixa three.js r160 e `toon.ts`, gera o `toon.js`. |
| 41 | `csk/tools/sheet.py` | 516 | inteiro | Folha de contato em PIL: quadros de 270×480 em 7 colunas. |
| 42 | `csk/tools/timing.py` | 5983 | inteiro | Tempos das palavras: Whisper `base.en`, ou alinhamento DP por silêncio e sílabas. |

**Como descrevi o `stills.jpg`.** Abri a imagem com a ferramenta Read. É uma folha de 1890×960: 7 colunas × 2 linhas de 270×480, que é o formato do `csk/tools/sheet.py:5-8`.

*Linha de cima:*
1. Close médio do legionário bean-head: elmo de crista vermelha, testa franzida, escudo vermelho com raios amarelos e lança; casas de telha desfocadas ao fundo.
2. e 3. Plano aberto e nítido da ponte de madeira sobre um rio azul com listras brancas: pilar de pedra, colinas, ciprestes e uma casa no morro.
4. O soldado no tablado, com um portão de pedra e uma figura de toga roxa cortada na borda.
5. Luz dourada: prédio de colunas (estilo romano) no morro sob céu laranja, com o soldado desfocado na frente (troca de foco).
6. Close dourado do soldado.
7. Soldado ao fundo e civis desfocados na frente.

*Linha de baixo:*

8. Velho soldado de barba branca dormindo ("Z"), com teia de aranha na lança, entre dois operários de boné.
9. O elmo sobe acima da cabeça (é um cartão separado) e os operários sorriem.
10. e 11. Vista de cima do interior do elmo com o texto entalhado "THE BRIDGE IS NOT SAFE", ferrugem e aro dourado; depois a câmera se aproxima girando.
12. Choque: os operários de boca aberta.
13. e 14. Embaixo do tablado: estacas com musgo e fungos, travessas diagonais, o rio ao fundo e uma travessa caindo.

*O que se vê em toda a folha:*
- contorno escuro fino nas bordas do 3D;
- sombra em 2 tons;
- tábuas com frestas escuras;
- vinheta (bordas escurecidas);
- desfoque de fundo nos planos médios.

**Conferências feitas.**
- O SHA-256 dos dois SKILL.md é `2ac0bf5f2ab7a689b3751050df664920d7763392a9287b0ce8d7254ea4cfc2ed`, e o `cmp` confirma que são idênticos.
- **Zip do kit:** as 14 entradas são idênticas à pasta. Nenhum dos dois tem `kit/`, `vendor/`, `lib/three.module.js`, `toon.ts` ou `mix.py`.
- **Zip do ReachMora:** as 24 entradas são idênticas à cópia extraída.
- **Fontes:** busquei nomes de glifos (`ccedilla`, `atilde`, `eacute`…) com `strings`. Não apareceram nas três fontes, então **o suporte a acentos do pt-BR ficou sem verificação** (ver seção 7).

---

## 2. Fichas de técnica/estilo

Ao todo são 11 fichas:
- as fichas 1 e 8 são de **estilo** e vêm completas;
- as outras 9 são de **técnica**.

Depois das fichas vêm 4 anexos (A a D): esquema do `story.json`, sincronia medida, portabilidade para o HyperFrames, e dependências, Windows e licenças.

#### Ficha 1: Short cartoon "bean-head" em mundo 3D com nanquim (cartoon-audio-short)

- **Família:** A · **Fonte:** `csk/` (SKILL.md, engine/, example/soldier/, tools/)

- **Como reconhecer:**
  - Personagens 2D chapados, com cabeça de feijão e contorno ameixa. São desenhados em canvas e ficam em pé como cartões num mundo 3D colorido (`csk/SKILL.md:8`; `csk/engine/main.js:248-266`).
  - O mundo 3D tem contorno quase preto nas bordas de profundidade e nos vincos. A sombra toon tem 2 degraus. As texturas são pintadas com frestas escuras, e a neblina tem a cor do horizonte (`main.js:19,276-303`; `SKILL.md:88`).
  - A câmera nunca para. Closes e planos médios têm desfoque de lente; planos abertos ficam nítidos. Saltos de tempo ganham um flash branco (`SKILL.md:104-110`; `csk/example/soldier/story.js:98,106-119`).
  - Formato vertical, sem legenda. Só aparece texto que faz parte da cena, como entalhes e placas (`SKILL.md:8,13`).

- **Motor:** Three.js r160 (WebGL) numa página HTML. O Chromium roda headless (sem janela) pelo Playwright, com WebGL na CPU (SwiftShader) (`SKILL.md:62,67`; `csk/tools/render.mjs:10`).
- **HyperFrames:** **dá para portar, com pouca mudança.** O motor já expõe `window.renderFrame(f)`, e tudo no `story.js` depende só do número do quadro (`main.js:401-429`; `SKILL.md:144`). Ver o Anexo C.

- **Pipeline do pedido ao MP4:**
  1. **Entrada.** Pergunta "Where are you starting from?" (voz pronta, roteiro sem voz ou precisa de ideias). Duração padrão de 20–30 s; 45–60 s é permitido (`SKILL.md:18-24`).
  2. **Ideias.** Exatamente 10, numeradas (`SKILL.md:26-40`). Cada uma tem:
     - título de 5–8 palavras;
     - gancho;
     - reviravolta;
     - 2–3 grandes momentos visuais;
     - "verdade ou lenda".

     As 10 devem variar entre épocas e temas: antigo, medieval, 1800s, moderno, ciência, animais, invenções, desastres, leis estranhas e acidentes de sorte (`SKILL.md:38`).
  3. **Roteiro.** Dimensionado a 3,7 palavras/s. Vem com a fórmula, as dicas de gravação e o pedido de upload da voz (`SKILL.md:42-56`).
     - Dicas de gravação (`SKILL.md:54`): um narrador firme e caloroso; mp3 ou wav; pausas naturais no fim das frases; exportar sem música.
     - Na ElevenLabs, sugere velocidade ~1,05–1,1 e estabilidade ~45–55%. No estúdio, são os parâmetros de referência para a VoxCPM2.
  4. **Setup.** `bash tools/setup.sh ~/shorts/<slug>` cria `web/`, `work/`, `stills/` e `out/`, copia o motor, o `story.js` e o `audio.py` do exemplo, e baixa o three.js e o `toon.ts` (`csk/tools/setup.sh:6-21`).
  5. **Timing.** `python3 timing.py voice.mp3 script.txt --out work` gera `work/words.json` e `work/phrases.json`. O total de quadros é round(duração × 30) (`SKILL.md:70-74`; `timing.py:110-113`).
  6. **Plano de planos.** `work/PLAN.md` tem uma linha por plano com: quadros, palavras, cenário, luz, câmera, personagens, efeitos e som (`SKILL.md:76-83`).
  7. **Mundo.** Reescrever o trecho entre `// ---------- world ----------` e `// ---------- cards ----------` de `web/main.js` (`SKILL.md:86`; `main.js:90-245`).
  8. **Elenco.** Editar `web/roman.js`, depois rodar `cat web/toonbase.js web/roman.js > web/toon.js`. Antes de usar desenho novo, fazer uma folha de teste do personagem (`SKILL.md:93-101`; `setup.sh:19`).
  9. **Movimento.** No `web/story.js`: câmeras, DOF, `worldAt`, `actorsAt` e `fxAt` (`SKILL.md:103-110`).
  10. **Conferência visual.** `node render.mjs stills/a "5,40,..."` e depois `python3 sheet.py stills/a stills/sheet_a.jpg`. Olhar a folha, corrigir e enviá-la ao usuário (`SKILL.md:112-119`).
  11. **Som.** Reescrever a tabela de gatilhos do `audio.py` e mixar. Ver Ficha 6: o `mix.py` não existe (`SKILL.md:121-126`).
  12. **Render.** `node render.mjs frames "0-<N-1>"` em segundo plano. `RESUME=1` retoma de onde parou (`SKILL.md:129`; `render.mjs:18`).
  13. **Final.** `bash finish.sh "Title"` gera `out/<Title>.mp4` e `out/qa_sheet.jpg` (`csk/tools/finish.sh:3-9`).

- **Ferramentas e dependências:**
  - Node ≥ 22.6, Python 3 com numpy e Pillow, ffmpeg/ffprobe, git, Playwright com Chromium (`SKILL.md:65`; `setup.sh:3`).
  - three.js r160 e `toon.ts`, os dois MIT segundo o próprio material (`SKILL.md:62`; `README.md:12`).
  - Opcional: faster-whisper ou openai-whisper (`timing.py:41-54`).
  - Windows: ver o Anexo D.

- **LOCAL_GPT:**
  - O kit sugere ElevenLabs para gravar (`SKILL.md:54`) → usar a voz clonada local VoxCPM2 ou a voz do próprio usuário.
  - A checagem de fatos usa busca web (`SKILL.md:39`). É serviço de nuvem, mas sem custo extra: pode manter.
  - O setup baixa pacotes do npm e do GitHub (`setup.sh:13-17`), e o modelo Whisper é baixado na primeira execução (`timing.py:44`) → baixar uma vez e guardar localmente.
  - O render não usa nenhuma API paga.

- **Regras medidas (números):**
  - **Roteiro:**
    - 3,7 palavras/s: 20 s ≈ 75, 30 s ≈ 110 e 60 s ≈ 220 palavras. Frases de 8–15 palavras. Números por extenso (`SKILL.md:43,49`).
    - Medido no exemplo: **56 palavras em 19,72 s = 2,84 palavras/s**. São 2,89 palavras/s se contar só o trecho falado, de 0 a 19,39 s. Derivado: frases de `story.js:2-5` contadas com `wc`.
    - Ou seja, o exemplo ficou 23–25% abaixo da regra.
    - O exemplo escreve "30" em algarismos (`story.js:2`), contra a regra.
  - **Duração:**
    - 20–30 s por padrão (`SKILL.md:24`).
    - Exemplo: 592 q, 8 planos (`story.js:6-16`).
    - Média de 74 q, ou 2,47 s, por plano. Derivado de `story.js:8-15`.
  - **Cortes:**
    - um plano por frase, juntando frases curtas (`SKILL.md:79`);
    - corte seco só em mudança de lugar ou tempo, com flash (`SKILL.md:105`);
    - flash branco de 6 q no salto de tempo: começa em 0,85 e cai linearmente (`SKILL.md:82`; `story.js:98`).
  - **Câmera:**
    - sequência de tamanhos: MCU no gancho → revelação aberta → dois personagens → close do objeto → reação → movimento de cenário no desfecho (`SKILL.md:81`);
    - deslizamentos de 18–45 q; rolagem de 3–5° nos momentos dramáticos; tremida de 7 q nos impactos (`SKILL.md:104`).
  - **Lente:**
    - desfoque (`cInf`) de 8–14 px em closes e planos médios, com foco nos olhos; planos abertos nítidos; troca de foco em ~14 q (`SKILL.md:110`);
    - no exemplo, o desfoque vai de 0 (no plano aberto do gancho, que zera de 13 para 0 entre os quadros 16 e 46) até 14 px (`story.js:109-116`).
  - **Quadro vertical:**
    - meia-largura visível = d·tan(hfov/2), com hfov = 2·atan(tan(vfov/2)·0,5625);
    - a 4 m com fov 40° dá ±0,8 m (`SKILL.md:114`);
    - derivado: hfov = 23,14°, meia-largura de ±0,819 m.
  - **Cor e luz:** dia no normal, dourado no declínio ou drama, azul-noite na explicação (`SKILL.md:82`). Presets (`story.js:26-32`):
    - `day`: sol em azimute 140°, elevação 46°, intensidade 2,5; saturação 1,1; vinheta 0,2;
    - `golden`: azimute 8°, elevação 9°, intensidade 2,9; saturação 1,12; vinheta 0,26; ganho #fff2e2.
  - **Legenda:**
    - nenhuma, salvo pedido do usuário;
    - texto da cena sempre legível, nunca espelhado (`SKILL.md:13,91,116`).
  - **Áudio:** ver Ficha 6 (o SKILL e o código divergem).

- **Roteiro (fórmula e ganchos):** 5 partes (`SKILL.md:44-48`).
  1. **Gancho.** O fato absurdo, sem preparação.
  2. **Cenário.** 1–2 linhas: quando, onde, quem e um detalhe concreto.
  3. **Escalada.** 2–4 batidas, cada uma maior. Os outros duvidam ou zombam. Uma piada de exagero.
  4. **Virada.** "But when…" ou "You see," e uma analogia do dia a dia.
  5. **Reviravolta.** Curta e irônica; são as últimas palavras do vídeo.

  Regras do gancho e do texto:
  - o gancho é um paradoxo dito como fato: "A man sold the Eiffel Tower. Twice." (`SKILL.md:29`);
  - nunca descrever o que o espectador já está vendo (`SKILL.md:49`).

- **Áudio:**
  - Música curta tipo marcha: bumbo e caixa, baixo dedilhado e metais. Para na linha da reviravolta e dá lugar a um drone grave (`SKILL.md:123`; `audio.py:42-84`).
  - Efeitos em cada evento (`SKILL.md:124`).
  - Detalhes e níveis na Ficha 6.

- **QA automático:**
  - **`finish.sh`** (`finish.sh:6-9`):
    - `ffprobe` confere duração, tamanho e taxa de quadros;
    - `freezedetect` (n=0.0005, d=0.4 s) acha imagem congelada;
    - `blackdetect` (d=0.05 s) acha tela preta;
    - `ebur128` mede o volume integrado;
    - gera a folha de QA.
  - **`timing.py`** imprime as frases com os quadros (`timing.py:112-113`).
  - **Modos de depuração do nanquim** pela URL: `#nd` mostra profundidade e normais; `#e` mostra só as bordas (`render.mjs:19`; `main.js:418,421`).
  - **Avaliação:** a folha de QA mostra só os primeiros 20 s (`fps=2` + `tile=10x4` + `-frames:v 1` = 40 amostras) (`finish.sh:9`). Para shorts de 45–60 s, ela não serve.
  - **Avaliação:** o `freezedetect` só pega imagem parada a partir de 0,4 s (12 q). A regra "nada parado por 4 q ou mais" (`SKILL.md:104`) fica sem fiscalização.

- **Melhor para:**
  - Curiosidades históricas e lendas com causa e efeito físico e reviravolta irônica. Cenários típicos: cidades, pontes, navios, castelos, desertos, laboratórios e palácios (`SKILL.md:34-38`).
  - **Avaliação:** encaixa bem em vídeos de curiosidades.
  - **Avaliação:** os personagens "fofos" servem ao conteúdo infantil.
  - **Por que prende a atenção:**
    - o gancho já está na imagem do quadro 0 (`SKILL.md:78`);
    - a câmera nunca para;
    - há colapsos e revelações físicas;
    - o desfecho físico cai na última palavra (`SKILL.md:83`).

  **Pior para:**
  - dados e explicações abstratas (não há gráficos);
  - vídeos longos, pelo custo de render;
  - pessoas reais, o que é proibido;
  - temas que pedem legenda ou tipografia.

- **Custo de produção:**
  - **Autoria:** alta. Cada vídeo pede código novo de mundo (~155 linhas no exemplo, `main.js:90-245`), plano de câmera, atores e efeitos (`story.js`, 234 linhas) e uma nova tabela de gatilhos de som (`audio.py:151-169`). O tempo de autoria não aparece no material (não verificado).
  - **Render:** 3–10 s por quadro na CPU (`SKILL.md:67`).
    - Short de 20 s (592 q): 30–99 min.
    - Short de 60 s (1800 q): 90–300 min.
    - Derivado: quadros × s/q.
  - **Risco:** alto, porque o kit está incompleto.

- **Código reaproveitável** (licença própria não declarada em nenhum):
  | Caminho | O que faz | Dependências |
  |---|---|---|
  | `csk/engine/main.js` | Renderizador completo | three.js r160, `toon.js`, `story.js` |
  | `csk/engine/motion.js` | Movimento | ver Ficha 3 |
  | `csk/engine/paint.js` | Texturas pintadas | ver Ficha 4 |
  | `csk/engine/roman.js` | Elenco romano | ver Ficha 5 |
  | `csk/tools/render.mjs` | Servidor HTTP local + Playwright → um JPEG por quadro, com `RESUME` | Playwright |
  | `csk/tools/finish.sh` | Encode + QA | ffmpeg |
  | `csk/tools/sheet.py` | Folha de contato | Pillow |
  | `csk/tools/timing.py` | Tempos das palavras | ver Ficha 7 |

- **Armadilhas e lições:**
  - **O kit não roda como entregue.**
    - O `main.js` importa `./lib/three.module.js`, `./toon.js` e `./story.js` (`main.js:1-4`).
    - O three.js e o `toon.ts` vêm da internet pelo `setup.sh` (`setup.sh:12-17`).
    - O SKILL diz que o kit vem numa pasta `kit/`, com tudo incluso e "sem precisar de rede" (`SKILL.md:62,64`). Não há `kit/` nem `vendor/` na pasta nem no zip.
  - **Símbolos usados que não estão no material** (vêm do `toon.ts`):
    - `Pen`, `fxCloud` (`main.js:227-228,265`);
    - `fxPuff`, `fxCreak`, `fxSplash` (`story.js:209,224,230`);
    - `FACE`, `SKIN`, `INK`, `ellPts`, `mul`, `rrect`, `lidOf`, `headBlob`, `thickAngle`, `mix`, `curve`, `rad`, `blobPts`, `SH_CLOTH`, `rotAbout`, `SH_SKIN`, `hatOn`, `faceFront` (`roman.js:1-3,8,23,26,30,64-70,83,92,134,183,189,200,211`).
  - **Armadilhas do motor que o próprio SKILL lista:**
    - `#include <fog_*>` em linha própria;
    - `linearToOutputTexel` no fim;
    - troca de material na passada de normal e profundidade;
    - nanquim só do lado de perto do salto de profundidade;
    - desfoque com 48 amostras, testando o círculo de confusão em cada uma;
    - sombra centrada na ação (`SKILL.md:134-139`).
  - **Armadilhas do quadro vertical** (`SKILL.md:114-118`):
    - grade ou poste na frente do rosto;
    - câmera atravessando casas;
    - objetos a menos de ~2 m da câmera;
    - herói escondido atrás de uma coluna;
    - texto espelhado;
    - peça destacada (como o elmo) desalinhada;
    - grupos de material do extrude: 0 = tampas, 1 = lados e topo;
    - nanquim sumido: depurar pela saída que mostra só as bordas.
  - **Arredondar os valores na chave do cartão com `q()`.** Assim o canvas só é redesenhado quando a mudança é visível (`SKILL.md:100`; `motion.js:49`; `main.js:262-263`).

#### Ficha 2: Nanquim, grade e lente (pós-processo do `main.js`)

- **Família:** A (serve também à B) · **Fonte:** `csk/engine/main.js:39-56,270-318,387-427`
- **Como reconhecer:**
  - contorno quase preto (rgb .012/.010/.014) só nas silhuetas e nos vincos do 3D: mais grosso perto, mais fino longe, e some na distância;
  - os cartões não ganham esse contorno, porque já têm o deles;
  - saturação levemente alta e vinheta oval;
  - desfoque redondo que não "vaza" o primeiro plano.
- **Motor:** shaders GLSL no Three.js, com 3 render targets e 2 cenas de tela cheia · **HyperFrames:** roda (é WebGL na mesma página).
- **Pipeline (por quadro):**
  1. **Cor.** Desenha em `rtColor`, com MSAA 4 e HalfFloat (`main.js:271,413`).
  2. **Normal e profundidade.** Desenha em `rtNd`, sem neblina e sem sombras, trocando os materiais (`main.js:41-55,387-399,415-417`):
     - mundo → material de normal e profundidade;
     - cartões → máscara de alfa (rgb 0, alfa = profundidade);
     - céu, nuvens e sombras-borrão → escondidos;
     - água → normal plana.
  3. **Nanquim e grade.** Vai para `rtInk` (`main.js:278-303,420-422`).
  4. **Desfoque.** Vai para a tela, com `linearToOutputTexel` (`main.js:305-316,424-425`).
- **Ferramentas:** three.js r160. Windows: ok, roda no navegador.
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**
  - **Raio do nanquim:**
    - 2,5 px em 1080 (`main.js:421`; `SKILL.md:118`);
    - multiplicado por clamp(7/d, 0,62, 1,25) conforme a profundidade (`main.js:282`).
  - **Amostras:** 16, sendo 8 no raio r e 8 em 0,5r, defasadas 0,39 rad (`main.js:283-284`).
  - **Salto de profundidade:** smoothstep(0,006; 0,02; (ds−d)/d), só do lado de perto (`main.js:289`).
  - **Vinco:** quando |ds−d|/d < 0,06, aplica smoothstep(0,88; 0,72; n·ns)·0,9 (`main.js:290`).
  - **Esmaecimento com a distância:** ×(1 − smoothstep(140; 520; d)·0,8). Longe, o traço fica a 20% (`main.js:292`).
  - **Vizinhos:** cartões vizinhos são ignorados, e o céu conta como profundidade 1e4 (`main.js:286-287`).
  - **Grade de cor** (`main.js:277,299-302`):
    - saturação padrão de 1,08, com luma .299/.587/.114;
    - ganho e lift por cor;
    - vinheta de 0,22 com 1 − vig·|q·(1; 0,75)|²·2,2;
    - flash = mistura com branco.
  - **Sombreamento toon:** 2 degraus de luz, 90/255 e 255/255 (`main.js:19`).
  - **Desfoque de lente** (`main.js:307-315`):
    - 48 amostras em espiral de ângulo áureo (2,39996 rad), no raio √((i+0,5)/48);
    - CoC atrás do foco = cinf·(1 − foco/d); na frente, o teto é cinf·1,4;
    - cada amostra tem peso por smoothstep, para não vazar o primeiro plano;
    - pula o pixel quando cinf < 0,5 ou CoC < 0,6.
  - **Sombra:**
    - mapa de 2048², PCF suave, bias −0,0006, normalBias 0,03, raio 2 (`main.js:86`);
    - câmera de sombra de ±`shadowExt` centrada na ação (`main.js:330-336`);
    - `shadowExt` vale 18 no preset, e de 8 a 45 no gancho (`story.js:27-35`).
- **Roteiro e áudio:** não se aplicam.
- **QA:** modos `#nd` e `#e` na URL (`render.mjs:19`; `main.js:418,421`).
- **Melhor para:** qualquer cena 3D com cara de desenho (A e B) · **Pior para:** fotorrealismo (K).
- **Custo:** a passada pesa: 16 + 48 amostras por pixel em 1080×1920. Com GPU (não verificado).
- **Código reaproveitável:**
  - `main.js:39-56` (materiais de normal e profundidade);
  - `main.js:270-318` (cenas de nanquim e de desfoque);
  - `main.js:387-399` (troca de materiais);
  - `main.js:401-427` (ordem das passadas).

  Depende do three.js. Licença não declarada.
- **Armadilhas:**
  - **Material do cartão na passada de profundidade.** O cartão precisa do material próprio (descarta alfa < 0,5). Sem isso, ele ganha o contorno do mundo (`main.js:46-51`).
  - **Sombra do cartão.** Usa `customDepthMaterial` com `alphaTest` 0,5 (`main.js:257`).
  - **Saída final.** Os render targets lineares em HalfFloat exigem `linearToOutputTexel` no fim (`SKILL.md:135`).

#### Ficha 3: Movimento vivo e sincronia de 0 a 3 quadros (`motion.js` + `story.js`)

- **Família:** A (vale também para B, C e D) · **Fonte:** `csk/engine/motion.js`; `csk/example/soldier/story.js`; `csk/SKILL.md:103-110`
- **Como reconhecer:**
  - nada fica parado;
  - a câmera desliza sem nunca travar e, nas pausas, faz um empurrão lento;
  - tremidas curtas e alternadas nos impactos;
  - personagens respiram, balançam e piscam;
  - as ações têm antecipação e passam um pouco do ponto;
  - cada reação acontece junto com a palavra, ou um pouco antes.
- **Motor:** JavaScript puro, com funções do número do quadro · **HyperFrames:** **roda como está**. É um módulo ES sem dependências; só precisa receber o quadro `f`.
- **Pipeline:**
  1. Converter frases em quadros (Ficha 7).
  2. Definir as chaves de câmera de cada plano: `{f, pos, look, fov, roll, ease, path}` (`motion.js:21-37`; `story.js:44-84`).
  3. Colocar kicks nos quadros de impacto (`story.js:85`).
  4. Aplicar `idle` e `blinkAt` em todo cartão.
  5. Fazer as ações com rampas `smooth`.
  6. Conferir na folha de contato.
- **Ferramentas:** nenhuma.
- **LOCAL_GPT:** não se aplica.
- **Regras medidas — curvas do `motion.js`:**
  - `smooth` é a smootherstep: 6t⁵ − 15t⁴ + 10t³ (L8).
  - `easeOut` = 1 − (1−t)³ (L9); `easeIn` = t³ (L10).
  - `back`: passa do ponto, com s = 1,7 (L11).
  - `anticip`: nos primeiros 25% recua até −0,12 em senoide, depois segue como `back` (L12).
  - `spring`: 3 Hz, amortecimento 5, com t em segundos (L13).
- **Regras medidas — `spline` (L16-20):**
  - É uma Catmull-Rom.
  - O comentário diz "centripetal", mas a fórmula é a **uniforme** (L19).
  - O parâmetro u é dividido igualmente entre os trechos, então a velocidade não é constante.
- **Regras medidas — `camFromKeys`:**
  - easing por trecho, `smooth` por padrão (L29);
  - **só usa spline quando a chave tem `path`** (L30-31), embora o comentário prometa spline automática com 3 ou mais chaves (L21);
  - **creep (empurrão lento):** fov × (1 − 0,0012·Δf·0,15), ou seja, −0,018% por quadro, ≈ −1,6% em 90 q (L34; derivado);
  - **kicks (tremidas):** duram 7 q, alternam o sinal e decaem linearmente. Somam ±3a ao look.y, ±2a ao look.z e ±20a graus à rolagem (L35);
  - com os a = 0,03–0,06 do exemplo, a rolagem fica entre 0,6° e 1,2° (`story.js:85`; derivado).
- **Regras medidas — personagem parado e piscada:**
  - **`idle`** (L39-43; períodos derivados):
    - balanço vertical = 0,006·sin((f+11·seed)·0,11), período de 57 q = 1,9 s;
    - inclinação do corpo = 1,2°·sin(…·0,05), período de 4,2 s;
    - inclinação da cabeça = 1,5°·sin(…·0,037+1), período de 5,7 s.
  - **`blinkAt`** (L45): uma piscada a cada 38 + (17·seed mod 31) quadros, ou seja, a cada 38–68 q = 1,27–2,27 s.
    - Cada piscada tem 2 q com a pálpebra meio fechada e 2 q fechada.
    - O comentário diz "0.5-2.3 s" (L44), mas o mínimo real é 1,27 s.
- **Regras medidas — caminhada:**
  - `walk`: 1,1 m/s com passada de 0,8 m (L47);
  - derivado: um ciclo cobre 1,6 m e dura 1,45 s.
- **Regras do SKILL** (`SKILL.md:104-110`):
  - deslizamentos de 18–45 q;
  - nada parado por 4 q ou mais;
  - rolagem de 3–5° no drama;
  - tremida de 7 q;
  - ação = antecipação → passa do ponto → assenta com mola;
  - pisão = mergulho de 2 q + nuvem de poeira + kick;
  - risada = inclinação alternada + balanço;
  - caminhada com balanço de 3–7%;
  - troca de foco em ~14 q.
- **Exemplos no `story.js`:**
  - **Gancho.** Abre em MCU com fov 34, fica 16 q quase parado e recua 44 q até um plano aberto com fov 46 (L45-50).
  - **Colapso.** Teleobjetiva com fov 22; depois a câmera troca o foco para o soldado em 18 q (L56-58).
  - **Elmo.** Aproximação com fov de 40 → 33 e rolagem de −3° → −4,5° (L70-74).
  - **Debaixo do tablado.** Grua de 39 q e final com rolagem de 3° (L80-83).
  - **Personagens:**
    - "não" com a cabeça: 7°·sin ao longo de 20 q (L152);
    - pisão nos quadros 117–121 (L153);
    - risadas: balanço de |sin((f+s)·0,55)|·0,025 (L166);
    - mão que alcança em 14 q e elmo que sobe em 27 q (L173-174);
    - tremor de choque: ±0,01 m, alternando a cada quadro (L182).
- **Sincronia medida:** ver o Anexo B.
  - 6 dos 7 cortes caem a menos de 1 q do início da frase.
  - Exceção: o corte do plano "crazy" vem 3 q **depois** do início da frase.
- **Roteiro:** não se aplica.
- **Áudio:** os gatilhos de som usam a mesma escala de quadros (`F = f/30`) (`audio.py:151`).
- **QA:** só visual (folha de contato). Não há teste automático de sincronia.
- **Melhor para:** qualquer família com câmera virtual (A, B) ou personagens (C) · **Pior para:** estética que pede poses seguradas.
- **Custo:** baixo, são 49 linhas.
- **Código reaproveitável:** `csk/engine/motion.js`. Contém easings, spline, câmera por chaves com creep e kicks, `idle`, `blinkAt`, `walk` e `q`. Não depende de nada. Licença não declarada.
- **Armadilhas:**
  - O `story.js` do exemplo **não importa** o `motion.js`. Ele reimplementa `smooth`, `lerp`, `blinkAt`, `q` e os kicks (`story.js:19-23,85-96,134-136`).
  - O easing por trecho para em cada chave (velocidade zero). Para curvas contínuas, usar `path`.
  - Os comentários divergem do código nos três pontos acima: spline centrípeta, spline automática e intervalo da piscada.

#### Ficha 4: Texturas pintadas por código (`paint.js`)

- **Família:** A (serve também à B) · **Fonte:** `csk/engine/paint.js`
- **Como reconhecer:**
  - superfícies chapadas com frestas escuras;
  - veios de madeira em curvas de Bézier;
  - pedra em fiadas, com luz em cima e sombra embaixo;
  - musgo, hera e grama com flores;
  - tudo com cara de "pintado à mão", mas limpo e repetido em blocos (`stills.jpg`; `SKILL.md:87`).
- **Motor:** Canvas2D → `THREE.CanvasTexture`, com `RepeatWrapping`, sRGB e anisotropia 4 (`paint.js:6-9`) · **HyperFrames:** roda como está.
- **Pipeline:**
  1. Chamar o pintor com uma `seed`.
  2. `tex(c, rx, ry)` vira textura.
  3. `toon({map})` vira material.
  4. `tbox(w,h,d,t)` aplica a textura mantendo a densidade de pixels: um bloco a cada t metros (`main.js:21,63-69`).
- **Ferramentas:** navegador; three.js para virar textura.
- **LOCAL_GPT:** não usa imagem gerada.
- **Regras medidas:** o sorteio é determinístico, um LCG com 1664525 e 1013904223 (`paint.js:4`).

  | Pintor | Linhas | Tamanho e números |
  |---|---|---|
  | `planks` (tábuas) | L13-25 | 512²; 8 tábuas em HSL(30–36°, 42%, 52–62%); 14 veios por tábua; corte de 4 px; pregos de raio 2,6; frestas de 3 px; nó em 50% das tábuas |
  | `beam` (viga) | L26-31 | 40 veios |
  | `rotten` (madeira podre) | L33-51 | 256×1024; degradê de #6b4a2e a #22231a; 260 manchas de musgo abaixo de y 650; 9 buracos com rachaduras; 40 fungos |
  | `stone` (pedra) | L52-64 | blocos de 128×64 em amarração; canto de 6; luz de 5 px em cima e sombra de 5 px embaixo |
  | `mossy` (musgo) | L65-74 | 500·amt manchas nos 60% de baixo; 8·amt ramos de hera com 40 folhas cada |
  | `grass` (grama) | L75-82 | base #6fa04a; 1400 folhas; 30 flores |
  | `dirt`, `plaster`, `roof`, `marble` | L83-112 | terra, reboco, telha 8×8, mármore com 8 caneluras e 10 veios |
  | `banner` (estandarte) | L113-123 | "SPQR"; franja recortada com `destination-out` |
  | `helmetInside` (elmo entalhado) | L125-149 | 1024²; texto em 3 camadas (borda clara deslocada +3/+4 px, sulco, sombra −2/−3 px); cada letra treme ±0,06 rad e ±5 px |

  No `main.js`, as repetições são: grama 40×40, terra 6×30 e tábua 1×6 (`main.js:23-27`).
- **QA:** visual.
- **Melhor para:** mundos de época ou rurais (madeira, pedra, telha) · **Pior para:** cidades modernas e vidro (não há pintor para isso).
- **Custo:** baixo. As texturas são geradas uma vez, no carregamento.
- **Código reaproveitável:** `csk/engine/paint.js` (154 linhas). Depende do three.js. O arquivo se diz "our own" (`paint.js:1`), mas a licença não está declarada.
- **Armadilhas:**
  - **Fonte do sistema.** Os textos usam 'DejaVu Serif' (`paint.js:118,134`). No Windows, provavelmente cai numa serifada genérica (não verificado).
  - **Texto em superfície curva.** Usa UV planar. Conferir se não está espelhado (`SKILL.md:91,116`; `main.js:237-239`).

#### Ficha 5: Elenco bean-head desenhado em canvas (`roman.js` sobre o `toon.ts`)

- **Família:** A (como cartão) e C (o desenho) · **Fonte:** `csk/engine/roman.js`. Depende do `toon.ts`, que é externo e não veio no material.
- **Como reconhecer:**
  - cabeça grande de feijão, olhos de ponto e contorno ameixa;
  - corpo pequeno e pernas de palito com sandálias;
  - figurinos de época: legionário com galea (crista vermelha) e escudo com raios, toga, túnicas, avental e bonés;
  - efeitos 2D: "Z", folhas, poeira e gotas (`stills.jpg`).
- **Motor:** Canvas2D, pela API `Pen` do `toon.ts`. O desenho é feito num canvas de 1200×2000, que vira a textura do cartão (`main.js:248-266`) · **HyperFrames:** roda, depois de obter o `toon.ts`.
- **Pipeline:**
  1. `romanFront(p, figurino, opts)` desenha num canvas de projeto de 600×1000, com as solas em y = 975.
  2. O cartão tem 2,25 m de altura, então 1 unidade = 0,00225 m (`SKILL.md:94`; `roman.js:61-67`; `main.js:248-249`).
  3. O cartão gira só em torno do eixo vertical (yaw), tem um borrão de contato no chão e sombra por alfa (`main.js:367-380`).
- **Ferramentas:** `toon.ts`, de github.com/mromidev/claude-animated-shorts (`templates/bridge/toon.ts`). Os tipos são removidos pelo Node (`setup.sh:17-19`).
- **LOCAL_GPT:** não se aplica.
- **Regras medidas:**
  - **Opções disponíveis:**
    - 8 figurinos: legion, old, toga, civA, civB, civC, workA e workB (`roman.js:7-16`);
    - 14 poses de braço, além de `hang` (L96-111);
    - 3 expressões novas: snore, stubborn e squint (L1-3).
  - **Proporções e cores:**
    - torso de 1,08 vezes a altura da cabeça (1,12 no robusto); pernas de 1,38 (L66-68);
    - contorno de 5u, sendo u = largura da cabeça / 100 (L69);
    - cor das pernas misturada 62% com nanquim; braços 50% (L70);
    - o passo levanta 30 px (L81).
  - **Acessórios:**
    - armadura em 5 faixas (L145-150);
    - escudo de 0,36W × 0,78HH (L170);
    - espiral de "doido" com 40 pontos em 2 voltas (L217-221).
  - **Efeitos:**
    - os "Z" sobem 500 px, com escala de 0,5 → 1,2 (L239-247);
    - a poeira some com alfa 1−k² (L251-256).
  - **Peça destacada** (como o elmo): y = DECK + (partY − hc)·0,00225 (`SKILL.md:101`; `story.js:177`; `roman.js:260`).
- **QA:** fazer uma folha de teste do personagem antes de usar desenho novo (`SKILL.md:98`).
- **Melhor para:** histórias de época. **Avaliação:** dá para reaproveitar quase direto em conteúdo infantil. · **Pior para:** pessoas reais e marcas, que são proibidas.
- **Custo:** médio. Cada figurino novo exige código.
- **Código reaproveitável:** `csk/engine/roman.js` (260 linhas). Depende do `toon.ts`, MIT segundo `README.md:12`. O código próprio não tem licença declarada ("our own designs", `roman.js:5`).
- **Armadilhas:**
  - **Sem o `toon.ts`, nada é desenhado** (ver a lista de símbolos na Ficha 1).
  - **Peça destacada** do lado errado (`SKILL.md:116`).
  - **O "Z" usa 'Arial Black'** (`roman.js:240`). **Avaliação:** essa fonte existe no Windows.

#### Ficha 6: Trilha e efeitos sintetizados, com trava de nível

- **Família:** vale para todas (A e C) · **Fonte:** `csk/example/soldier/audio.py`; `csk/tools/finish.sh`; `csk/SKILL.md:15,121-126,130`; `rm/engine/audio.py`
- **Como reconhecer:**
  - música curta e original, sintetizada;
  - no kit: marcha de metais que para seco na reviravolta e vira um drone;
  - efeitos "de desenho animado" sintetizados;
  - a voz sempre por cima, sem edição.
- **Motor:** Python com numpy (mais scipy, no ReachMora) e ffmpeg · **HyperFrames:** **precisa de outro motor**. É uma etapa anterior que gera o WAV, e o HyperFrames só recebe o áudio pronto. Portar para WebAudio `OfflineAudioContext` (não verificado).
- **Pipeline do kit, como está no código:**
  1. Reescrever a tabela de gatilhos (`audio.py:151-169`).
  2. `python3 audio.py` grava `mix_raw.wav` (mono, 16 bits, 48 kHz) (`audio.py:171-181`).
  3. `bash finish.sh` aplica `loudnorm`, gera `mix.wav` estéreo e depois o MP4 (`finish.sh:4-5`).
- **Pipeline do kit, como o SKILL descreve:**
  1. O `audio.py` grava **só** os stems, `music.wav` e `sfx.wav` (`SKILL.md:122`).
  2. `python3 mix.py voice.mp3 music.wav sfx.wav` faz a mixagem (`SKILL.md:125`).
  3. O `finish.sh` aplica um ganho linear e um limitador (`SKILL.md:130`).

  **Código ausente no material: o `mix.py` não existe nem na pasta nem no zip.**
- **Pipeline do ReachMora:**
  1. `python3 -m engine audio <P>` grava `work/mix_raw.wav` e os stems.
  2. A função `loudness` gera `work/mix.wav`.
  3. `final` junta áudio e vídeo (`rm/engine/__main__.py:81-89`; `audio.py:133-192`).
- **Ferramentas:** kit: numpy e ffmpeg. ReachMora: numpy, scipy, soundfile e ffmpeg.
- **LOCAL_GPT:** tudo é local e sintetizado.
- **Regras medidas — o que o SKILL do kit manda (não implementado):**
  - música = 50% do RMS da voz com gate (RMS medido só onde há fala), ou −6 dB;
  - efeitos ≤ 50%, com picos ≤ 0,7× o pico da voz (−3,1 dB, derivado);
  - "sem duck ou compressão", só um ganho linear e um limitador (`SKILL.md:15,125`);
  - final em ~−14 LUFS, com limitador em −1 dBFS (`SKILL.md:130`).
- **Regras medidas — o que o código do kit faz (contradiz o SKILL):**
  - **duck:** 1 − 0,45·clip(env/(máx·0,25)), com envelope de 50 ms (`audio.py:173-174`);
  - **mix:** voz + música·duck·**1,4** + efeitos·**0,5** (`audio.py:175`);
  - **saturação:** `tanh`(mix·0,95)/`tanh`(0,95) (`audio.py:176`);
  - **saída:** `finish.sh` usa `loudnorm` I=−14, TP=−1,5, LRA=7 em **uma passada**. Isso é um ajuste dinâmico, sem limitador separado. O áudio sai em AAC 192k (`finish.sh:4-5`).
- **Regras medidas — música do kit:**
  - 104 BPM; acordes Lá menor, Fá, Sol e Mi (`audio.py:42-43`);
  - ganhos: metais 0,10; bumbo 0,55; caixa 0,32; baixo 0,35; arpejo 0,13; fanfarra 0,07 a cada 2 compassos (`audio.py:65-77`);
  - para em 14,15 s, com queda ^8 que começa 80 ms antes (`audio.py:63,79`);
  - depois vem um drone em 55, 82,4 e 110,3 Hz, com passa-baixa de 600 Hz e ganho 0,09 (`audio.py:81-84`).
- **Regras medidas — efeitos do kit:** 15 sintetizadores (`audio.py:87-149`) e 18 gatilhos, com ganhos de 0,35 a 1,0 (`audio.py:151-169`).
- **Regras medidas — mixagem do ReachMora:**
  - **Trava de nível da música:** fica a −17 dB do RMS com gate da voz, antes do duck. É o padrão da linha de comando (`__main__.py:83`; `audio.py:158-162`).
  - **Duck:** até 45% (−5,2 dB, derivado) durante a fala (`audio.py:163-164`). Com isso, o SKILL espera −18 a −21 dB na fala (`rm/SKILL.md:84`).
  - **Efeitos:** a −9 dB, com teto de 0,7× o pico da voz (`audio.py:166-168`).
  - **Gate:** envelope com passa-baixa de 6 Hz > 0,5 × percentil 40 (`audio.py:159`).
  - **Fades da música:** entra em 0,4 s e sai em 1,2 s (`audio.py:165`).
  - **Volume final:** mede com `loudnorm` e aplica um **ganho linear** até −14 LUFS, mais `alimiter limit=0.84` (≈ −1,5 dBFS, derivado), com `level=false` (`audio.py:177-183`).
  - **Áudio final:** AAC 256k (`audio.py:191`).
- **Regras medidas — trilha e efeitos do ReachMora:**
  - **5 climas:** mystery 104 BPM, upbeat 112, dramatic 84, calm 76 e tense 96 (`audio.py:52-74`).
  - **Arranjo:** muda a cada 8 compassos, num ciclo de 6 seções (`audio.py:81`).
  - **11 efeitos** (`audio.py:105-130`):
    - passos a cada 0,285 s;
    - 18 tiques a cada 0,07 s no contador;
    - "boom" com ganho 0,6 sob os cartões de capítulo;
    - whoosh 0,3 s antes do fim de um plano com whip (`audio.py:144-156`).
- **Roteiro:** não se aplica.
- **QA:**
  - O SKILL do kit pede para conferir o −6,0 dB impresso (`SKILL.md:125`), mas não há código que imprima.
  - O `ebur128` do `finish.sh` mede o volume final (`finish.sh:8`).
  - O ReachMora imprime:
    - o nível da voz em dBFS;
    - a música em dB relativo à voz;
    - o pico dos efeitos relativo ao pico da voz (`audio.py:172-173`);
    - o ganho aplicado (`audio.py:183`).
- **Melhor para:** produções sem biblioteca de música, com trilha que acompanha a estrutura do vídeo · **Pior para:** quem quer timbre rico (a síntese é simples).
- **Custo:** baixo (não medido).
- **Código reaproveitável:**
  - `rm/engine/audio.py:158-169` (trava de nível) e `177-183` (ganho linear + limitador). Dependem de numpy, scipy, soundfile e ffmpeg.
  - `csk/example/soldier/audio.py:15-149` (sintetizadores). Dependem de numpy e ffmpeg.
  - Licença não declarada nos dois.
- **Armadilhas:**
  1. O `mix.py` não existe.
  2. O `audio.py` e o `finish.sh` do kit seguem uma versão antiga (duck + `tanh` + `loudnorm` dinâmico) que conflita com as regras do próprio SKILL.
  3. Os gatilhos são números fixos. Qualquer mudança no timing exige refazer o áudio (`SKILL.md:126`).

#### Ficha 7: Timing pela voz (roteiro → palavras → quadros)

- **Família:** vale para todas · **Fonte:** `csk/tools/timing.py`; `rm/engine/timing.py`; `rm/engine/timeline.py`; `rm/engine/render.py:12-34` (boca)
- **Como reconhecer:**
  - cortes e reações caem na fala;
  - no ReachMora, a boca dos personagens abre com a voz.
- **Motor:** Python com ffmpeg, mais Whisper ou sherpa-onnx · **HyperFrames:** **precisa de outro motor** (etapa anterior). O JSON com os tempos alimenta a composição. **Avaliação:** o estúdio já usa Whisper (skill `editar-video`).
- **Pipeline do kit:**
  1. `timing.py` tenta primeiro o Whisper `base.en` com tempos por palavra (`timing.py:41-54`).
  2. Se não houver Whisper, detecta silêncio com `silencedetect` (−35 dB, 0,12 s) e alinha por DP (`timing.py:29-30,56-90`).
  3. Grava `words.json` e `phrases.json`, com o total de quadros em `frames30` (`timing.py:110-111`).
  4. Sem reconhecimento de fala e sem roteiro, sai com código 2 (`timing.py:109`).
- **Pipeline do ReachMora:**
  1. `sentences` numera as frases (`__main__.py:46-49`).
  2. `align` gera o `timing.json`, com o método e a % de palavras casadas (`__main__.py:50-57`).
  3. `plan` imprime a tabela e os avisos (`__main__.py:59-73`).
- **Ferramentas:**
  - ffmpeg;
  - faster-whisper ou openai-whisper (opcionais);
  - sherpa-onnx com Parakeet TDT 0.6B v2 int8, ~460 MB (`rm/scripts/setup.sh:7,11-15`).
- **LOCAL_GPT:** tudo local depois de baixar os modelos uma vez.
- **Regras medidas — DP do kit:**
  - custo = (d − s)²/max(d; 0,3) + 0,35 por fim de frase dentro do segmento + 1,5 × segundos de silêncio dentro de uma frase (`timing.py:75-78`);
  - aceita **até 4 frases** por segmento e **até 3 segmentos** por grupo (`timing.py:71-72`). O comentário diz 1–3 e 1–2;
  - descarta segmentos menores que 0,08 s (`timing.py:35,37`);
  - um número em algarismos conta como 2 sílabas (`timing.py:18`).
- **Regras medidas — alinhamento do ReachMora:**
  - **Detecção de fala:** máscara a cada 10 ms, com limiar = max(p95 − 32 dB; p10 + 6 dB); fecha buracos de até 120 ms (`timing.py:49-60`).
  - **Reconhecimento:** em blocos de 16–24 s, cortados no silêncio (`timing.py:77-84`).
  - **Casamento com o roteiro:** `difflib`. Se casar menos de 35%, usa o plano B (`timing.py:109-115`).
  - **Plano B:** distribui as palavras por sílabas ao longo do tempo de fala (`timing.py:116-120`). Também encaixa os inícios de frase em ataques de fala a até ±0,6 s (`timing.py:144-152`).
  - **Início e fim de frase:** início = primeira palavra − 0,06 s; fim = fim da fala + 0,05 s (`timing.py:136-142`).
  - **Limites do SKILL:** 85% de palavras casadas ou mais é normal. Abaixo de 70%, pedir o texto final (`rm/SKILL.md:60`).
- **Regras medidas — linha do tempo do ReachMora:**
  - **Corte entre planos:** se a pausa for menor que 0,1 s, corta 0,03 s antes da frase; senão, no maior entre o meio da pausa e início − 0,35 s (`timeline.py:36-38`).
  - **Pausas e duração:** cartão mudo insere 1,6 s (`timeline.py:44-46`); cauda final de 1,0 s (`timeline.py:8`); plano com menos de 6 q gera aviso (`timeline.py:56`).
  - **Gatilho por palavra** (`timeline.py:71-80`):
    1. palavra exata;
    2. prefixo de 5 letras;
    3. se nada casar, 40% do plano, com aviso.
  - **Boca:** RMS por quadro. Aberta acima de 0,45·p97; meia acima de 0,14·p97; só troca de forma depois de 3 q (`render.py:18-28`).
- **Roteiro:** o texto final é obrigatório nos dois (`csk/SKILL.md:56`; `rm/SKILL.md:25`).
- **QA:**
  - o kit imprime as frases;
  - o ReachMora imprime o método, a % casada e as frases curtas (< 0,25 s) (`__main__.py:54-57`).
- **Melhor para:** todo vídeo narrado · **Pior para:** pt-BR sem adaptação.
- **Custo:** baixo (não medido).
- **Código reaproveitável:**
  - `rm/engine/timing.py` + `rm/engine/timeline.py` (corte, gatilho e pausas). Dependem de numpy, ffmpeg e sherpa-onnx.
  - `csk/tools/timing.py` (DP sem reconhecimento de fala). Depende de ffmpeg.
  - Licença não declarada.
- **Armadilhas para o pt-BR:**
  - **Fato:** o Whisper é `base.en`, só inglês (`csk/tools/timing.py:44,51`).
  - **Fato:** as sílabas são contadas por [aeiouy] depois de apagar tudo o que não é a–z, então "ação" vira "ao" (`csk/tools/timing.py:16,19`; `rm/engine/timing.py:28,39`).
  - **Fato:** as abreviações são inglesas (`rm/engine/timing.py:8`).
  - **(não verificado):** o idioma do Parakeet v2 não está no material. **Avaliação (conhecimento externo):** é um modelo só de inglês. Para pt-BR, usar Whisper multilíngue local.

#### Ficha 8: Cartoon 2D longform ReachMora (`story.json` → MP4 16:9)

- **Família:** C, com elementos de E (gráficos e dados) e D (tipografia) · **Fonte:** `rm/`

- **Como reconhecer:**
  - **Bonecos:** cabeça redonda (raio de 100 px no plano aberto), corpo em pílula e pernas de traço (`rm/engine/kit.py:216,290`).
  - **Traço e cor:** um contorno uniforme quase preto, #18161B de 6 px em 1080p. Cores chapadas com **uma** sombra dura deslocada (`kit.py:24,292,330`; `rm/SKILL.md:104`).
  - **Luz:** noite azul-marinho com poças de luz quente, ou dia creme.
  - **Grafismos:** letras à mão em lima e creme com contorno grosso; anéis e carimbos vermelhos; cartões pretos com letra branca à mão.
  - **Câmera:** sempre aproximando devagar.
  - **Formato:** 16:9 (`rm/SKILL.md:10,104`).

- **Motor:** Python 3 com skia-python (na CPU), numpy, scipy e ffmpeg.
  - **Não usa PIL nem cairo.** As importações de `rm/engine` são só skia, numpy, scipy (`gaussian_filter`, `butter`), soundfile, sherpa_onnx e bibliotecas padrão. O ffmpeg é chamado por `subprocess` (busca por `^import` e `^from` nos 10 módulos).
  - O PIL aparece apenas no `csk/tools/sheet.py:4`.
- **HyperFrames:** **precisa de outro motor como está.** Portar é possível, ver o Anexo C.

- **Pipeline do pedido ao MP4:**
  1. **10 ideias** (`rm/SKILL.md:26`). Cada uma tem:
     - título;
     - texto de thumbnail;
     - gancho;
     - payoff;
     - por que performa;
     - melhor duração;
     - status do fato.
  2. **Duração:** pergunta 3, 5, 10 ou 15 min (`SKILL.md:29-31`).
  3. **Roteiro** em `<P>/script.txt`: ~150 palavras/min, um parágrafo por linha; linhas com "# " viram cartões de capítulo.
     - Rodar `python3 -m engine sentences <P>` até ficar a ±5% da meta (`SKILL.md:35-38`).
  4. **Voz:** salvar em `<P>/voice.(mp3|wav|m4a)`. Se vier em partes, `join` junta com 0,45 s de pausa (`SKILL.md:59`; `__main__.py:34-45`).
  5. **Instalação:** `setup.sh`, uma vez só (`SKILL.md:55`).
  6. **Alinhamento:** `align` gera o `timing.json` (`SKILL.md:60`).
  7. **Storyboard:** escrever o `story.json` (`SKILL.md:62-68`):
     - 2 a 4 personagens no `cast`;
     - cada frase coberta uma vez só;
     - 1 plano a cada 3–8 s;
     - gatilhos por palavra;
     - `mood` (clima da trilha).
  8. **Plano:** rodar `plan` e corrigir os avisos. Dividir planos com mais de ~10 s; juntar os com menos de 1,5 s (`SKILL.md:70-71`).
  9. **Conferência visual:** `stills` gera `<P>/work/sheet_N.jpg` com 24 planos por folha. Olhar, corrigir e enviar (`SKILL.md:73-76`).
  10. **Render:** em segundo plano, paralelo e retomável. `--res 720` é opcional.
      - Saída: `work/segs/NNNN.mp4`, depois juntados em `work/video.mp4` (`SKILL.md:78-81`; `render.py:149-193`).
  11. **Áudio:** `audio` gera `work/mix.wav` (`SKILL.md:84`).
  12. **Final:** `final` gera `<P>/out/<title>.mp4`. Atalho: `all` faz tudo depois do storyboard (`SKILL.md:85-86`).
  13. **Verificação** (`SKILL.md:89-90`):
      - `ffprobe` deve mostrar 1920×1080, 30 q/s, duração = voz + cartões + ~1 s;
      - olhar 6–8 quadros nos momentos dos gatilhos.

- **Ferramentas e dependências:**
  - Python 3, skia-python, numpy, scipy, soundfile, sherpa-onnx e ffmpeg;
  - modelo Parakeet de ~460 MB do GitHub (`rm/scripts/setup.sh:7-15`);
  - fontes já incluídas (`kit.py:21-23`).
  - Windows: ver o Anexo D.

- **LOCAL_GPT:**
  - ElevenLabs sugerido (`SKILL.md:10,44`; `ideas-and-scripts.md:75`) → usar VoxCPM2.
  - Busca web para checar fatos (`SKILL.md:17,26`) → manter.
  - Downloads do pip e do GitHub → uma vez só.

- **Regras medidas (números):**
  - **Roteiro** (`rm/references/ideas-and-scripts.md`):
    - ~150 palavras/min;
    - meta por duração (L42-47):

      | Duração | Palavras | Planos | Capítulos |
      |---|---|---|---|
      | 3 min | 430–470 | 30–40 | 0–1 |
      | 5 min | 720–780 | 50–65 | 1–2 |
      | 10 min | 1.450–1.550 | 100–130 | 3–4 |
      | 15 min | 2.200–2.300 | 150–190 | 4–6 |

    - frases de 6–14 palavras, média ~9 (L63);
    - todo número grande vem com uma comparação do dia a dia (L65);
    - um momento "você" a cada 30–45 s (L66);
    - re-hook a cada 60–90 s (L67).
  - **Exemplo medido:** 323 palavras, 41 frases, 31 planos e 2:21 de vídeo (`wc`; `story.json`; `README.md:1`).
    - Derivado: 4,5 s por plano e ~137 palavras/min sobre o total.
    - O total inclui 2 cartões mudos de 1,6 s e a cauda de 1 s.
  - **Planos** (`story-format.md:117-127`, salvo onde indicado):
    - 3–8 s cada;
    - nunca dois do mesmo tipo seguidos;
    - todo número aparece na tela;
    - close de reação depois de toda afirmação grande;
    - `tag` no primeiro plano de cada lugar ou época;
    - `lower_third` na primeira aparição de cada pessoa;
    - termina na polaroid;
    - rótulos: no máximo 3 por plano, com 1–4 palavras cada (`story-format.md:62`);
    - carimbo: no máximo 1 por plano (`story-format.md:63`);
    - nos planos abertos, personagens entre x 250 e x 1670 (`rm/SKILL.md:75`).
  - **Câmera:**
    - aproximação padrão de 1,0 até 1,03–1,10, conforme o tipo de plano, com easing cosseno ao longo do plano inteiro (`shots.py:168-173`; `default_zoom` de cada classe);
    - evitar rotação em planos de mundo, porque fica 3× mais lento (`story-format.md:69`);
    - whip só quando o lugar muda entre planos de mundo (`render.py:66-76`).
  - **Cor e luz:**
    - ambiente: noite #4C5CA0, entardecer #9C7FA6, dia #F2EEE8 (`sets.py:7`);
    - paleta: GOLD #F2C14E, RED #C8242C, LIME #B8F04A, CREAM #FFF6DC, SKY #7FC8F8, PINK #FF6FA0 (`kit.py:25-26`);
    - grade: contraste 0,97; lift 0,012; bloom 0,40 (`kit.py:191`);
    - vinheta de 0,64, que cai para 0,45–0,6 nos planos de gráfico (`shots.py:76,204,252,293,336,385,418,444,471,506`).
  - **Legenda:** não há legenda corrida. O texto na tela vem dos rótulos, carimbos, tags, lower thirds e cartões.
  - **Saída:**
    - 1920×1080, ou 1280×720 com `--res 720`, a 30 q/s (`kit.py:7-9`);
    - segmentos em H.264 CRF 18 `veryfast` (`render.py:155-156`).
  - **Render:**
    - 3–4 min de render por minuto de vídeo em 1080p com 8 núcleos;
    - ~2 min/min em 720p;
    - com 2 núcleos, 3–4× mais lento (`SKILL.md:80`);
    - o pós-processo leva ~90 ms por quadro em 1080p (`kit.py:192`).

- **Roteiro (fórmula e ganchos)** (`ideas-and-scripts.md:51-59`):

  | Duração | Estrutura |
  |---|---|
  | 3 min | gancho (10 s) → setup → 3 batidas → reviravolta → payoff + lição → teaser |
  | 5 min | gancho → promessa → capítulo 1 → capítulo 2 → payoff → lição → teaser |
  | 10 min | cold open de 30–45 s → 4 capítulos de ~2 min, cada um com mini-gancho e loop aberto → virada ~6 min → final que volta ao cold open |
  | 15 min | 5–6 capítulos, virada ~7 min, 2–3 esquetes, "você" a cada ~45 s |

  Regras do gancho e dos re-hooks:
  - nunca abrir com "In this video" (L30);
  - re-hooks prontos: "Here's the strange part.", "But that's not the crazy bit.", "And then it got worse." (L67).

  **Regras das 10 ideias** (`rm/references/ideas-and-scripts.md`):

  | Regra | Valor | Prova |
  |---|---|---|
  | Título | 4–9 palavras, com lacuna de curiosidade | `:28` |
  | Texto da thumbnail | 2–4 palavras, sem repetir o título | `:29` |
  | Gancho | paradoxo ou fato chocante, sem "In this video" | `:30` |
  | Status do fato | documentado, disputado ou lenda; checar na web antes | `:34` |
  | Mistura das 10 | ≥ 4 nichos, ≥ 3 formatos (história, explicação, lista ou versus) e durações variadas | `:36` |
  | Público | YouTube geral, a maioria de 18–44 anos | `:5` |
  | Tema | causa e efeito físico, que dá para desenhar; evitar o só abstrato | `:23` |
  | Linha de inscrição | opcional, natural e específica | `:70` |

  **Gravação** (`ideas-and-scripts.md:74-77`):
  - uma voz, um arquivo, sem música;
  - pausa de **0,3–0,6 s** no fim de cada frase. Serve direto para configurar a VoxCPM2;
  - na ElevenLabs: estabilidade 45–55%, similaridade ~75%, estilo 0–15%, velocidade 1,0;
  - voz própria: sala quieta, microfone a 15–20 cm.

- **Áudio:**
  - O clima (`mood`) é escolhido pelo tema (`story-format.md:14`):

    | `mood` | Tema |
    |---|---|
    | mystery | dinheiro e crime |
    | upbeat | vitórias |
    | dramatic | ascensão e queda, desastres |
    | calm | lições de vida e psicologia |
    | tense | golpes, sobrevivência, contagens |

  - Níveis na Ficha 6.

- **QA automático:**
  - **Alinhamento:** % de palavras casadas (`__main__.py:54-57`).
  - **`plan`:**
    - cobertura das frases;
    - gatilhos não encontrados;
    - planos com menos de 6 q;
    - monta cada plano para pegar parâmetro errado (`timeline.py:28-30,56,79`; `__main__.py:67-72`).
  - **Nomes inexistentes:**
    - personagem desconhecido (`render.py:42-45`);
    - tipo de plano desconhecido (`shots.py:544`);
    - ícone desconhecido (`props.py:255`).
  - **Volume:** níveis impressos (`audio.py:173`).
  - As folhas de contato e os quadros de conferência são verificados à mão.

- **Melhor para:**
  - canais de vídeo longo sem apresentador (só narração) sobre golpes, negócios, psicologia, autoaperfeiçoamento, finanças, história estranha e true crime leve (`ideas-and-scripts.md:13-21`);
  - **por que prende a atenção:** planos de 3–8 s com rodízio de tipos, números animados, carimbos com tremida, re-hooks e final em polaroid com o payoff.

  **Pior para:**
  - Shorts verticais, porque a área de desenho é fixa em 1920×1080 (`kit.py:7`);
  - ação física complexa;
  - temas que pedem cenários fora dos 9 disponíveis.

- **Custo de produção:**
  - **Autoria:** baixa a média. Só o `story.json`: o exemplo de 31 planos tem 6.479 bytes.
  - **Render:** 10 min de vídeo levam ≈ 30–40 min com 8 núcleos (derivado de `SKILL.md:80`).
  - **Risco:** médio, por causa do pt-BR e da licença.

- **Código reaproveitável:**
  - `rm/engine/*` (2.370 linhas de Python, contadas com `wc`).
  - Dependências: skia-python (BSD), numpy, scipy, soundfile, sherpa-onnx (Apache 2.0) e ffmpeg (`CREDITS.md:6-7`).
  - **A licença do código do motor não está declarada.** O `CREDITS` só dá crédito. Parte do `kit.py` foi adaptada da skill de aivxer (`CREDITS.md:4`).
  - As fontes são OFL/Apache e podem ser embutidas.

- **Armadilhas:**
  - **Números em formato inglês.** Milhar com vírgula e "$" (`shots.py:376-381,398`).
  - **Textos fixos em inglês nos props:** "SIGN HERE", "RECEIPT", "TOTAL", "SALE" e "VS" (`props.py:61,69,73,245`; `shots.py:498`).
  - **Regra de desempenho.** Nada de degradê, blend, desfoque ou rotação de tela cheia em cada quadro: tudo o que é fixo vai para o cache do `prepare()` (`SKILL.md:102`; `shots.py:109-122`).
  - **O tipo `map` não foi testado** no exemplo (`README.md:3`).

#### Ficha 9: Biblioteca de planos, cenários e objetos do ReachMora (`shots.py`, `sets.py`, `props.py`)

- **Família:** C/E · **Fonte:** `rm/engine/shots.py`, `rm/engine/sets.py`, `rm/engine/props.py`; `rm/references/story-format.md:74-115`
- **Como reconhecer:** cada plano é um "tipo" com cara própria (tabela abaixo).
- **Motor:** skia · **HyperFrames:** **portar** para Canvas2D (Anexo C).
- **Pipeline:**
  1. O campo `kind` aponta para uma classe em `KINDS` (`shots.py:538-545`).
  2. O `prepare()` guarda em cache o fundo, o mapa de luz e o mapa de brilho, numa tela com sobra de 2760×1600 (`shots.py:10,109-122`).
  3. A cada quadro: `world()` → luz → `over()` → `finish` → `screen()` (`render.py:106-115`).

**Os 14 tipos de plano:**

| Tipo | O que mostra | Quando usar (doc) | Números do código |
|---|---|---|---|
| `wide` / `dialogue` | cenário + 1–3 personagens de corpo inteiro | cenas | x padrão: 1000; 700/1250; 520/960/1400. Zoom 1,07 (`shots.py:179-191,173`) |
| `walk` | personagem atravessando a rua | passagem de tempo, jornadas, finais | caminho [80; 1700]; passos automáticos (`shots.py:194-200`) |
| `closeup` | 1 personagem grande sobre o cenário desfocado | reações, falas, momentos "você", depois de afirmações grandes | escala 2,15; pés em y 1390; x 840/1080; fundo desfocado σ 13 e ampliado 1,5×; zoom 1,05 (`shots.py:203-223`) |
| `title` | cartão preto com letra à mão "datilografada" | frases de efeito faladas; capítulos mudos | mudo = 1,6 s com boom; zoom 1,03 (`shots.py:226-239`; `audio.py:144,147`) |
| `skyline` | cidade para situar o lugar | primeiro plano numa cidade ou salto de tempo | zoom 1,10 (`shots.py:242-248`) |
| `table` | mesa vista de cima, com documentos deslizando | provas, documentos, saldos, mensagens | 1–3 itens; entrada `back`(0,5 s; 1,3); manga empurra por 2,2 s; papéis giram ±0,8° (`shots.py:251-289`) |
| `map` | rota pontilhada entre lugares | jornadas | arco de 190 px; trem, avião, navio ou carro; 1,2–2,6 s (`shots.py:292-332`) |
| `chart` | barras ou linha em quadro-negro ou branco | dados reais, nunca inventados | barras crescem em 0,7 s, uma a cada 0,18 s; linha em até 2,4 s (`shots.py:335-373`) |
| `counter` | número grande contando | todo número grande | conta em 1,3 s com `ease_out`; fonte de até 240 px; caixa de comparação (`shots.py:384-414`) |
| `icon` | 1–3 ícones sobre papel | ideias e conceitos | flutuam ±8 px; entrada `back`(0,4 s; 1,6) (`shots.py:417-440`) |
| `list` | número + texto à mão | listas | selo "#N"; sublinhado cresce em 0,5 s (`shots.py:443-467`) |
| `versus` | tela dividida, A contra B | comparações de psicologia e autoaperfeiçoamento | lados em x 520/1400; divisória em zigue-zague; selo "VS" (`shots.py:470-502`) |
| `crowd` | multidão pequena | "milhões de pessoas", "todo mundo" | 9–30 pessoas (padrão 21) em 3 fileiras; escala 0,42 + 0,1 por fileira; anel no destaque (`shots.py:505-535`) |

**Cenários e objetos:**
- **9 cenários** (`sets.py:153-322`):
  - office (opções `era`, `wall`, `calendar`);
  - home;
  - street (opções `shop`, `awning`);
  - skyline;
  - board (`chalk` ou `white`);
  - table;
  - void;
  - black;
  - map.

  Há 8 cores de parede (`sets.py:149-150`). Cada cenário traz suas luzes (poças, ovais e recortes) e lâmpadas.
- **Objetos:**
  - 7 documentos: newspaper, letter, contract, receipt, photo, cash e phone (`props.py:100`);
  - 23 ícones de ~300 px na escala 1 (`props.py:1-2,248-251`).

**O boneco:**
- **Opções:**
  - 17 poses (`kit.py:228-231`);
  - 16 emoções, algumas com suor ou brilho (`kit.py:232-240`);
  - 6 tons de pele (`kit.py:241-242`);
  - roupas: suit, hoodie, tshirt, sweater e dress;
  - 7 cabelos; chapéus fedora e cap; óculos, bigode e barba (`kit.py:245-259,275-400`).
- **Troca de pose ou emoção (beat):** 0,3 s, passando do ponto com fator 1,6 e "squash" de 0,06 (`shots.py:46-48,64`).
- **Parado:** balanço de 2+2·sin(3t) px e inclinação de 1,4°·sin(2,2t) (`shots.py:49`).
- **Piscada:** a cada 2,5 s (`shots.py:62`).
- **Caminhada:** fase de 11 rad/s e balanço de 7·|sin| px (`shots.py:58`).

**Demais campos da ficha:**
- **Ferramentas e LOCAL_GPT:** iguais aos da Ficha 8.
- **Regras medidas:** estão na tabela acima.
- **Roteiro:** "uma ideia por frase, porque cada frase vira uma batida de plano" (`ideas-and-scripts.md:63`).
- **Áudio:** cada tipo dispara seus próprios efeitos:
  - pop nos rótulos;
  - thud no carimbo;
  - papel na mesa;
  - tiques no gráfico e no contador;
  - rabisco no anel;
  - passos na caminhada (`shots.py:88-96,191,258-260,300,344,391,424,451,481,522`).
- **QA:** é o mesmo da Ficha 8.
- **Melhor para:** explicações e histórias com dinheiro, documentos e comparações · **Pior para:** natureza, ação física e fantasia (não há cenário para isso).
- **Custo:** baixo, porque é declarativo.
- **Código reaproveitável:** os três arquivos. Dependem do skia. Licença não declarada.
- **Armadilhas:**
  - O SKILL diz que todo cenário tem versão noite, entardecer e dia (`rm/SKILL.md:96`). Isso só vale para office, home, street, skyline e board. Os cenários table, void, black e map ignoram o horário (`sets.py:275-318`).
  - Para crianças, usar escala `s` de 0,75–0,85 (`story-format.md:42`).

#### Ficha 10: Grafismos de retenção do ReachMora (`fx.py` + `render.py`)

- **Família:** D/E, dentro de C · **Fonte:** `rm/engine/fx.py`; `rm/engine/render.py:66-136`
- **Como reconhecer:**
  - palavras que pulam na tela no instante em que são ditas;
  - carimbo com tremida de câmera;
  - plaquinha de lugar e época; cartela de nome;
  - cartão com letra à mão escrita palavra por palavra;
  - anel vermelho desenhado à mão;
  - balões de pensamento;
  - whip pan com desfoque;
  - final congelado numa polaroid.
- **Motor:** skia + numpy · **HyperFrames:** **portar** para Canvas2D, CSS ou GSAP. **Avaliação:** quase todos têm parente no `hyperframes-registry` (lower thirds, carimbos), mas não conferi item a item.
- **Pipeline:**
  - Os campos `labels`, `stamp`, `tag`, `lower_third`, `bubble` e `polaroid` são lidos do `story.json`.
  - Cada um dispara pelo gatilho `at` (`shots.py:84-97`).

**Números de cada grafismo** (derivados das linhas citadas):

| Grafismo | Linhas | Números |
|---|---|---|
| **Rótulo pop** | `fx.py:7-12`; `kit.py:45-48`; `shots.py:11` | sobe de 0 a 1,15 e volta a 1 em 0,3 s; inclinação de −5°, 4°, −3° ou 5° conforme a vaga; contorno de 15 px; largura máxima de 900 px |
| **Carimbo** | `fx.py:15-23`; `shots.py:91,146`; `render.py:99-100` | começa em escala 2,6 e cai para 1,0 em **0,18 s** (u = Δt/0,9); aparece em 0,11 s; moldura dupla de 13 e 5 px; tremida de 0,35 s com ±16 px em x e ±12 px em y |
| **Tag de lugar** | `fx.py:26-31` | desliza 50 px em ~0,33 s; barra dourada de 10 px |
| **Lower third (nome)** | `fx.py:34-40` | entra em ~0,38 s com `back` de 1,4; nome de 76 px; subtítulo de 40 px |
| **Texto datilografado** | `fx.py:43-54`; `shots.py:234-235` | palavra por palavra; até 3 linhas, encolhendo 0,88 a cada ajuste. Falado: dura a fala − 0,15 s. Mudo: 0,45 s |
| **Anel** | `fx.py:57-59` | arco de 352° a partir de −110°; desenha em 0,45 s na multidão (`shots.py:532`) |
| **Balão** | `fx.py:62-83` | entra em 0,35 s com `back` de 1,5; pensamento = 10 elipses, fala = retângulo com rabicho; texto de até 3 linhas |
| **Selo numerado** | `fx.py:86-89` | círculo de 120 px; entra em 0,35 s com `back` de 1,6 |
| **Whip** | `render.py:96-97` | saída nos últimos 5 q com deslocamento de (6−Δ)²·34 px e desfoque (6−Δ)·16; entrada nos 4 primeiros q com (4−Δ)²·52 px e desfoque (4−Δ)·18; total de ≈ 9 q ≈ 0,3 s |
| **Polaroid** | `render.py:116-134`; `story-format.md:72` | congela o quadro e solta um flash branco de 0,22 s; o cartão entra em 0,32 s, sobe 56 px, gira −4° e encolhe para 0,67; o anel vermelho começa em +0,3 s e dura 0,4 s; a legenda à mão aparece em +0,68 s, em 0,12 s; o gatilho vai 1–2 s antes do fim |

**Demais campos da ficha:**
- **Ferramentas, LOCAL_GPT e QA:** iguais aos da Ficha 8.
- **Roteiro:** carimbos e títulos falados servem de re-hook (`story-format.md:123`).
- **Áudio:**
  - pop no rótulo;
  - thud no carimbo;
  - obturador + sting na polaroid;
  - whoosh no whip (Ficha 6).
- **Melhor para:** listas, explicações, golpes e true crime · **Pior para:** histórias contemplativas.
- **Custo:** baixo.
- **Código reaproveitável:** `rm/engine/fx.py` (89 linhas) e `rm/engine/render.py:92-136`. Dependem do skia. Licença não declarada.
- **Armadilhas:**
  - `poplabel` e `typed` usam a Kalam e a Caveat Brush. Não sei se essas fontes têm os acentos do pt-BR (seção 7).
  - Texto longo encolhe sozinho com `fit_size`. A regra é usar 1–4 palavras (`rm/SKILL.md:75`).

#### Ficha 11: Luz noturna 2D, bloom e grade em numpy (`kit.py`)

- **Família:** C · **Fonte:** `rm/engine/kit.py:104-212`; `rm/engine/sets.py`; `rm/engine/shots.py:109-127`
- **Como reconhecer:**
  - o cenário escurece em azul-marinho por multiplicação de cor;
  - aparecem "buracos" de luz quente nas lâmpadas e janelas, com halo somado;
  - leve bloom (brilho que vaza) nas partes claras;
  - vinheta forte;
  - cada personagem ganha uma poça de luz e, à noite, uma luz de recorte (rim light) quente.
- **Motor:** skia (o desenho dos mapas) + numpy (a aplicação) · **HyperFrames:** **portar**. O Canvas2D tem os modos `multiply`, `destination-out`, `lighter` e `screen`, e também `ctx.filter = 'blur()'`. **Avaliação:** é API padrão de navegador, mas não testei aqui.
- **Pipeline:**
  1. **Uma vez por plano:** monta o mapa de luz com `night()` e o mapa de brilho com `add_light` (`shots.py:109-122`).
  2. **A cada quadro:** `multiply_into` e `add_into`, com aritmética inteira (`render.py:107-112`; `kit.py:153-158`).
  3. **No fim:** `finish()` (`render.py:114`).
- **Ferramentas e LOCAL_GPT:** iguais aos da Ficha 8.
- **Regras medidas:**
  - **`night()`:** camada de multiplicação com a cor do ambiente, e furos de luz feitos com `dst-out` (`kit.py:105-118`). Tipos de furo:
    - poça: degradê radial em 0 / 0,5 / 1, com 0,75 no meio;
    - oval;
    - recorte (`path`) com desfoque.
  - **Luzes extras:**
    - `add_light` soma com `kPlus` (`kit.py:119-120`);
    - poça por ator de raio 330·s, a 0,55 (`shots.py:124`);
    - luz de recorte #FFE6B0 à noite (`shots.py:71`).
  - **`finish()`** (`kit.py:191-204`), ~90 ms em 1080p:
    - tabela de contraste 0,97 e lift 0,012;
    - bloom em 1/4 da resolução, com limiar de 1,7·v − 0,78 e gaussiana σ 5·escala, misturado em `screen`;
    - vinheta de 0,64 em inteiro de 16 bits.
  - **`hblur`:** desfoque horizontal por caixa, usado nos whips (`kit.py:207-212`).
- **Roteiro:** não se aplica.
- **Áudio:** não se aplica.
- **QA:** visual (folhas).
- **Melhor para:** mistério, crime e dinheiro (clima noir) · **Pior para:** temas infantis e ensolarados (para eles, usar `time: day`).
- **Custo:** baixo, por causa do cache.
- **Código reaproveitável:** `rm/engine/kit.py:104-212`. Depende de skia, numpy e scipy. Licença não declarada, e parte foi adaptada de aivxer (`CREDITS.md:4`).
- **Armadilhas:** no skia rodando na CPU, degradê e blend em tela cheia custam "centenas de ms por quadro". Por isso tudo foi para o numpy (`rm/SKILL.md:102`; `kit.py:134-137`).

#### 2.12 Anexo A: esquema completo do `story.json`

**Como ler.** Os campos com \* o código aceita, mas o `story-format.md` não documenta. As linhas de cada um estão na última coluna.

| Nível | Campos | Provas |
|---|---|---|
| Raiz | `title` (vira o nome do arquivo, limpo para `[A-Za-z0-9_-]`); `mood` (mystery, upbeat, dramatic, calm ou tense); `cast` {id: visual}; `shots` [ ] | `story-format.md:14`; `audio.py:188`; `render.py:41` |
| `cast` | `skin` (light, fair, tan, olive, brown, dark ou cor hex); `outfit` (suit, hoodie, tshirt, sweater, dress); `color`; `shirt`; `tie` ("none" tira); `bowtie`; `hair` (short, slick, bun, long, curly, bald, none); `hair_col`; `glasses`; `moustache`; `beard`; `hat` (fedora ou cap; `true` vale fedora); `hat_col`; \*`suit` (sinônimo de `color`); \*`hat_band`; \*`skin_d`; \*`suit_d`; \*`hanky` | `story-format.md:31-40`; `kit.py:249-258,311` |
| Todo plano | `kind` (padrão `wide`); `s` (número ou [a, b]); `hold` (só em plano mudo; padrão 1,6 s); `time` (night, dusk, day); `set`; `labels`[]; `stamp`; `tag`; `lower_third`; `props`[]; `bubble`; `cam` {`zoom` [z0, z1], `focus` [[x,y],[x,y]] ou [x,y], `rot`}; `whip`; `sfx`[] {`name`, `at`}; `polaroid` {`at`, `who`, `caption`}; `beats`[] (com `who`); `talk` | `story-format.md:15-16,58-72`; `timeline.py:14-18,44`; `shots.py:23-25,81-96,168-171` |
| `labels`[] | `text`, `at`, `color`, `x`, `y`, `size`, `font` ("marker"), \*`rot` | `story-format.md:62`; `shots.py:87,142-143` |
| `stamp` | `text`, `at`, `x`, `y`, `color`, `size`, \*`rot` | `story-format.md:63`; `shots.py:91,145-146` |
| `lower_third` | `name`, `sub`, `at`, \*`x`, \*`y` | `shots.py:155-156` |
| `props`[] | `icon`, `x`, `y`, `s`, `at`, \*`rot`, \*parâmetros extras do ícone (`n`, `color`, `text`, `top`, `screen`) | `shots.py:136-138`; `props.py:134,142,155,176,215,235,242` |
| `bubble` | `who`, `text`, `icon`, `at`, `thought`, \*`x`, \*`y`, \*`w`, \*`h` | `story-format.md:67`; `shots.py:147-151` |
| `chars`[] | `id`, `x`, \*`y`, `s`, `face`, `emotion` (16 opções), `pose` (17 opções), `talk` (`true` ou lista de frases), `enter`, `exit`, `walk` [x0, x1], `beats`[] {`at`, `pose`, `emotion`, `face`} | `story-format.md:44-56`; `shots.py:20-26,190` |
| `wide` | `set` e as opções de cada cenário: office (`era`, `wall`, `calendar`, \*`seed`); home (`wall`, \*`seed`); street (`shop`, `awning`); board (\*`board`, \*`wall`); void (\*`color`, \*`floor`) | `story-format.md:77-78`; `sets.py:154,162-163,171,182,190,219,261,265,285,287` |
| `closeup` | `who`, `side`, `set`, `time`, `emotion`, `pose`, `beats`, `talk`, `bubble`, `labels`; \*`face`, \*`x` (qualquer campo do plano vai para o ator) | `story-format.md:81`; `shots.py:209-212` |
| `walk` / `skyline` | `chars` (caminho padrão [80, 1700]) / `time`, `tag`, \*`seed` | `shots.py:198-199`; `sets.py:247` |
| `crowd` | `count`, `emotion`, `highlight`, `at`, `set`, `time` | `story-format.md:90`; `shots.py:510-523,534` |
| `table` | `items`[] {`type`, `title`, `text`, `at`, `ring_at`, `stamp` {`text`, `at`, \*`x`, \*`y`, \*`size`, \*`color`}, `rows`, `messages`, \*`ink`, \*`scale`}; `hand`; \*`paper`; \*`felt`; `cam.rot` (padrão 1,6) | `story-format.md:93-94`; `shots.py:256-278`; `props.py:51,70,92`; `sets.py:276` |
| `map` | `places`[] {`name`, `x`, `y`}, `vehicle`, `at` | `story-format.md:97`; `shots.py:297-300,318` |
| `chart` | `board`; `chart` {`type`, `values`, `labels`, `title`, `unit`, `suffix`, `highlight`, `trend`, `show_values`, `at`, \*`color`}; `who`; \*`pose`; \*`emotion`; \*`time` | `story-format.md:100`; `shots.py:339-353` |
| `counter` | `value` {`from`, `to`, `prefix`, `suffix`, `at`, `short`, \*`dur`, \*`color`}; `caption`; `icon`; `compare` {`text`, `icon`, `at`}; \*`color` (fundo) | `story-format.md:103`; `shots.py:389-412` |
| `icon` | `icons`[] {`name`, `label`, `at`, `text`, `top`, \*`x`, \*`y`, \*`s`, \*extras}; `chars`; \*`color` (fundo) | `story-format.md:106`; `shots.py:422-434` |
| `list` | `number`, `text`, `who`, `emotion`, `badge`, \*`pose`, \*`char_beats`, \*`color` (fundo) | `story-format.md:109`; `shots.py:448-457` |
| `versus` | `left`/`right` {`who`, `title`, `emotion`, `pose`, `at`, \*`x`, \*`face`, \*`s`}; `colors` | `story-format.md:112`; `shots.py:476-484` |
| `title` | `text`, `sub`, `s`, \*`bg`, \*`size`, \*`color` | `story-format.md:115`; `shots.py:229,236` |

**Valores aceitos** (copiados de `story-format.md`; o `mood` está na primeira linha da tabela acima):

| Campo | Valores | Prova |
|---|---|---|
| `emotion` (16) | neutral, calm, happy, smile, smug, shocked, nervous, sad, angry, thinking, excited, tired, confident, worried, embarrassed, greedy | `:51`; `kit.py:232-240` |
| `pose` (17) | idle, present, present_left, explain, think, pockets, celebrate, shrug, point, hips, hold, tiphat, wave, arms_crossed, facepalm, stressed, push | `:52`; `kit.py:228-231` |
| Cor de rótulo | lime, cream, red, gold, sky, pink, white, green, orange, ou cor hex | `:62`; `kit.py:26` |
| `time` | night (padrão), dusk, day | `:68` |
| `sfx` (11) | pop, thud, whoosh, tick, shutter, scribble, boom, ding, paper, step, sting | `:71`; `audio.py:129-130` |
| Cor de `wall` | green, blue, plum, teal, sand, grey, cream, brick | `:78`; `sets.py:149-150` |
| Tipo de documento (`table`) | newspaper, letter, contract, receipt, photo, cash, phone | `:94`; `props.py:100` |
| `vehicle` (`map`) | train, plane, ship, car | `:97`; `shots.py:319-329` |
| `board` (`chart`) | chalk, white | `:100`; `sets.py:265` |
| Ícones (23) | bulb, brain, clock, moneybag, coins, house, trophy, heart, lock, hourglass, warning, laptop, gift, book, phone, chart_up, chart_down, calendar, target, car, money, marshmallow, shopping | `:106`; `props.py:248-251` |

**Formas do gatilho `at`** (`story-format.md:20-23`; `timeline.py:65-80`):
- palavra ou trecho das frases do próprio plano;
- fração do plano, de 0 a 1;
- número maior que 1 = segundos;
- texto "+1.2" = segundos depois do início do plano.

#### 2.13 Anexo B: sincronia medida no exemplo do soldado

**De onde vêm os números.**
- O alvo é o início de cada frase em quadros: t × 30, com t tirado de `story.js:2-5`.
- O desvio é quadro do evento − alvo. **Negativo significa antes.**

| Evento | Alvo (s → q) | Quadro do evento | Desvio | Prova |
|---|---|---|---|---|
| Corte "refuse" | frase 2, 2,95 → 88,5 | 88 | −0,5 | `story.js:2,9` |
| Corte "collapse" | frase 3, 5,01 → 150,3 | 150 | −0,3 | `story.js:3,10` |
| Corte "crazy" | frase 4, 7,50 → 225,0 | 228 | **+3,0 (depois)** | `story.js:4,11` |
| Corte "workers" + flash de 6 q | frase 5, 9,29 → 278,7 | 278 | −0,7 | `story.js:4,12,98` |
| Whoosh do flash | flash em 278 | 276 | −2 | `audio.py:159` |
| Corte "inside" | frase 6, 11,79 → 353,7 | 354 | +0,3 | `story.js:4,13` |
| Fim da música | frase 7, 14,22 → 426,6 | 424,5 (o fade começa em 422,1) | −2,1 | `audio.py:63,79` |
| Sting da reviravolta | frase 7 → 426,6 | 425,4 | −1,2 | `audio.py:163` |
| Corte "under" | frase 8, 16,10 → 483,0 | 483 | 0 | `story.js:5,15` |
| Whoosh da grua | corte em 483 | 484 | +1 | `audio.py:165` |
| Whoosh da troca de foco | câmera em 196 | 196 | 0 | `story.js:57`; `audio.py:157` |
| Raspagem do elmo | elmo sobe em 318 | 316 | −2 | `story.js:173`; `audio.py:161` |
| Estalo da travessa ("rotting") | queda em 548 | 548, e kick em 548 | 0 | `story.js:85,128`; `audio.py:168` |
| Splash | efeito visual em 578 | 580, e kick em 582 | +2 / +4 | `story.js:85,230`; `audio.py:169` |
| Pisão em "post" | efeito em 117–121, puff em 121 | thunk em 120 | sem prova | `story.js:85,153,208`; `audio.py:154` |

**Sobre o pisão em "post":** o material não traz o tempo dessa palavra, então o desvio não pode ser medido.

**Leitura dos números.**
- A regra é "toda reação visual cai de 0 a 3 quadros antes da palavra" (`SKILL.md:14`).
- Só dá para medir por frase, porque o material não traz os tempos de cada palavra.
- Entre os cortes, 6 de 7 ficam a menos de 1 q do início da frase. O "crazy" é a exceção (+3 q).
- Os efeitos de som ficam entre −2,1 e +4 q do evento visual.

**Como o ReachMora faz diferente:**
- o corte pode cair até **0,35 s (10,5 q) antes** da próxima frase (`timeline.py:38`);
- o início da frase recua 0,06 s (`timing.py:142`);
- o rótulo nasce **no próprio início** da palavra (`timeline.py:75`; `shots.py:87`) e cresce em 0,3 s (`fx.py:10`).

#### 2.14 Anexo C: portabilidade para o HyperFrames

Pelo `MODELO-RELATORIO.md:21-22`, o HyperFrames roda Three.js, WebGPU, p5 e canvas, desenhando a partir do tempo do quadro (evento `hf-seek`).

| Componente | Situação | O que muda |
|---|---|---|
| `csk/engine/motion.js`, `paint.js`, `roman.js` (+ `toon.ts`) | **roda como está** | Nada. São JS e Canvas2D. O `toon.ts` precisa virar JS (remover os tipos). |
| `csk/engine/main.js` + `story.js` | **portar (pouco)** | Trocar o laço do `render.mjs` (`render.mjs:17-21`) por: ao receber `hf-seek`, f = round(t·30) e `renderFrame(f)`. Manter `preserveDrawingBuffer` (`main.js:8`). Canvas de 1080×1920 (`index.html:2`). Carregar as fontes por `@font-face`. Desligar o SwiftShader se houver GPU (não verificado). A skill `remotion-to-hyperframes` cita Three.js e canvas, e serve para conferir quadro a quadro. |
| `csk/tools/render.mjs`, `finish.sh`, `sheet.py` | **trocar** | O render e o encode passam a ser do HyperFrames. Vale reaproveitar os testes de QA do `finish.sh` (freeze, preto e `ebur128`). |
| Áudio (`csk/.../audio.py`, `rm/engine/audio.py`) | **outro motor** (Python) | Gera o WAV final, que entra como trilha na composição. |
| Timing (`csk/tools/timing.py`, `rm/engine/timing.py`, `rm/engine/timeline.py`) | **outro motor** (Python) | Gera um JSON de tempos para a composição. A lógica de `cut` e `cue` do `timeline.py` (98 linhas) é fácil de portar para JS. |
| Motor do ReachMora (`kit.py`, `sets.py`, `props.py`, `fx.py`, `shots.py`, `render.py`) | **outro motor como está**, ou **portar** | A API do skia é parecida com a do Canvas2D: caminhos, arcos, degradês, `blur` → `ctx.filter`, `multiply`/`dst-out`/`plus` → `globalCompositeOperation`. O pós em numpy vira composição de canvas ou shader. **Falta no Canvas2D:** operações booleanas de caminho (`skia.Op` diferença e união em `kit.py:292,330-331`, `props.py:114`, `fx.py:73,76`). Dá para emular com `clip`: pintar a cor escura, recortar e pintar o deslocado. São ~2.370 linhas de Python. |

**Manter o ReachMora como motor Python à parte.**

*Prós:*
- funciona e foi testado (`README.md:1-3`);
- desenha cada quadro como função do tempo;
- render paralelo por plano, com cache e retomada (`render.py:139-182`);
- só CPU, sem navegador;
- pós-processo já otimizado (~90 ms/q).

*Contras:*
- é outro stack para instalar e manter (Python + skia + sherpa-onnx);
- não aproveita os blocos do `hyperframes-registry`, as legendas e o resto do estúdio;
- só 16:9, com área de desenho fixa em 1920×1080 (`kit.py:7`);
- alinhamento e números só em inglês;
- licença do código não declarada;
- não foi testado no Windows.

**Avaliação.** Critérios: custo de entrada × reuso.
- **Curto prazo:** usar o ReachMora como motor à parte, só para vídeo longo 16:9.
- **Médio prazo:** portar para HyperFrames apenas os grafismos (Ficha 10), os tipos de plano mais úteis (`counter`, `versus`, `table`, `list`, `title`, `polaroid`) e as regras de ritmo, já em layout vertical para os shorts.

#### 2.15 Anexo D: dependências, Windows e licenças

| Item | Versão e origem | Windows | Licença |
|---|---|---|---|
| Node (kit) | ≥ 22.6, que é o que o material diz (`SKILL.md:65`; `setup.sh:3`) | Existe. A versão que traz `module.stripTypeScriptTypes` (`setup.sh:18`) não foi verificada. | MIT (conhecimento externo) |
| Playwright + Chromium (kit) | `npm i -g playwright && npx playwright install chromium` (`SKILL.md:65`) | Existe. As flags do SwiftShader (`render.mjs:10`) são opcionais com GPU (não verificado). | Apache 2.0 (conhecimento externo) |
| three.js r160 (kit) | `npm pack three@0.160.0` ou `git clone --branch r160` (`setup.sh:13-14`) | ok | MIT (`SKILL.md:62`) |
| `toon.ts` (kit) | git clone de mromidev/claude-animated-shorts (`setup.sh:17`) | ok | MIT, segundo `README.md:12` (não conferi no repositório) |
| Python + numpy + Pillow (kit) | `SKILL.md:65` | ok. No Windows, `python3` costuma ser `python` ou `py`. | BSD/HPND (conhecimento externo) |
| faster-whisper / openai-whisper (kit, opcional) | modelo `base.en` (`timing.py:44,51`) | ok (não verificado) | MIT (conhecimento externo) |
| skia-python (ReachMora) | pip (`rm/scripts/setup.sh:7`) | Pacote pronto para Windows não verificado | BSD (`CREDITS.md:7`) |
| numpy, scipy, soundfile (ReachMora) | pip | ok (não verificado) | `CREDITS.md:7` |
| sherpa-onnx + Parakeet TDT 0.6B v2 int8 (ReachMora) | pip + ~460 MB do GitHub, descompactado com `tar xjf` (`setup.sh:7,11-15`) | Pacote para Windows e suporte a bz2 no `tar` do Windows não verificados | Apache 2.0 + CC-BY-4.0 (`CREDITS.md:6`) |
| ffmpeg/ffprobe (os dois) | sistema (`rm/scripts/setup.sh:6`) | ok | (conforme a build) |
| Fontes (ReachMora) | Caveat Brush, Kalam Bold, Permanent Marker (`kit.py:21-23`) | embutidas | OFL 1.1 / OFL 1.1 / Apache 2.0 (metadados + `CREDITS.md:5`) |
| Fontes do sistema (kit) | 'DejaVu Serif' (`paint.js:118,134`); 'Arial Black' (`roman.js:240`) | A DejaVu Serif não vem no Windows (não verificado); a Arial Black vem | do sistema |
| Scripts `setup.sh` (os dois) | bash | Rodar no Git Bash ou reescrever em PowerShell. `ln -sf` (`csk/tools/setup.sh:21`) pode virar cópia no Git Bash (não verificado). `nohup` e `find /` (`rm/SKILL.md:54,79`; `csk/SKILL.md:62`) não existem. O `multiprocessing` com `spawn` (`render.py:176`) funciona no Windows (Avaliação). | — |
| **Código próprio** do kit e do ReachMora | — | — | **Não declarada.** O kit diz "our own" (`paint.js:1`; `roman.js:5`). O ReachMora pede para manter o crédito (`rm/SKILL.md:8`), e parte do `kit.py` vem de aivxer (`CREDITS.md:4`). → Reescrever ou pedir permissão. |

**Receita sugerida para Windows (não testada; usa só o que o código mostra).**
- **Nos dois:** o ffmpeg e o ffprobe precisam estar no PATH.
- **ReachMora:**
  - `python -m pip install skia-python numpy scipy soundfile sherpa-onnx`, no lugar do `setup.sh` (`rm/scripts/setup.sh:7`);
  - modelo em `%USERPROFILE%\models\sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8`, ou na pasta da variável `RM_ASR` (`rm/engine/timing.py:63-68`);
  - extrair o `.tar.bz2` com `tar.exe` ou 7-Zip;
  - rodar `python -m engine <comando> <P>` de dentro da pasta da skill (`rm/SKILL.md:56`).
- **Kit:**
  - baixar uma vez o `three.module.js` r160 e o `toon.ts` e guardar localmente (`csk/tools/setup.sh:12-17`);
  - gerar o `toonbase.js` com o Node, como faz a linha 18;
  - `npm i playwright` dentro do projeto, no lugar do `ln -sf` (`csk/tools/setup.sh:21`), e depois `npx playwright install chromium`;
  - usar `python` ou `py` no lugar de `python3`.

**Observação sobre as fontes.**
- O `OFL.txt` só traz o copyright da Google (Caveat Brush).
- O copyright da Kalam (Indian Type Foundry) está só nos metadados da própria fonte.
- A OFL aceita isso: permite o aviso "em campos de metadados legíveis por máquina" (`OFL.txt:56-61`).
- Kalam e Permanent Marker são **marcas registradas**, segundo os metadados das fontes.
  - **Permanent Marker (Apache 2.0):** a licença não dá direito de uso da marca (`LICENSE-Apache.txt:139-142`).
  - **Kalam (OFL):** versões modificadas não podem usar "Reserved Font Names" (`OFL.txt:63-66`). O `OFL.txt` do pacote não lista nenhum nome reservado.

---

## 3. Padrões de "empresa de edição"

### 3.1 Etapas, papéis e uso de agentes

- **Estrutura.** Os dois kits têm 4 estágios e começam por um roteador de entrada (`csk/SKILL.md:18-131`; `rm/SKILL.md:23-91`):
  - **cartoon-short-kit:** entrada → 10 ideias → roteiro → construção;
  - **ReachMora:** ideias → duração → roteiro → construção.
- **Papéis:**
  - o Claude faz tudo;
  - o usuário só escolhe a ideia (e a duração, no ReachMora), grava a voz e recebe o MP4.
- **Agentes:**
  - nenhum dos dois usa subagentes;
  - os trabalhos longos rodam em segundo plano, com um Monitor no kit (`csk/SKILL.md:129`) e checagem periódica no ReachMora (`rm/SKILL.md:79`).
- **Andamento:** os dois mandam manter o usuário informado com uma lista de tarefas (`csk/SKILL.md:16`; `rm/SKILL.md:21`).
- **Autonomia:** depois que a voz chega, a ordem é trabalhar até o fim "sem parar". Só se pergunta algo se o timing ou o texto não fecharem (`csk/SKILL.md:59`; `rm/SKILL.md:51`).

### 3.2 Divisão de arquivos

- **Motor separado do projeto, nos dois kits.** A pasta da skill é tratada como somente leitura, e cada vídeo tem uma pasta de projeto própria (`csk/SKILL.md:62`; `rm/SKILL.md:54,56`).
- **Projeto do kit** (`csk/tools/setup.sh:6-10`; `render.mjs`; `finish.sh`):
  - `web/`: `index.html`, `main.js`, `motion.js`, `paint.js`, `roman.js`, `toonbase.js`, `toon.js`, `story.js`, `lib/three.module.js`;
  - `work/`: `words.json`, `phrases.json`, `PLAN.md`;
  - `stills/`, `frames/`, `out/`;
  - mais `audio.py`, `timing.py`, `render.mjs`, `sheet.py` e `finish.sh`.
- **Projeto do ReachMora** (`render.py`; `audio.py`):
  - na raiz `<P>`: `script.txt`, `voice.*`, `timing.json`, `story.json`;
  - `work/`: `mouth.json`, `segs/NNNN.mp4` com `.ok`, `list.txt`, `video.mp4`, `sheet_N.jpg`, `mix_raw.wav`, `stem_voice.wav`, `stem_music.wav`, `stem_sfx.wav`, `mix.wav`;
  - `out/<title>.mp4`.

### 3.3 Checklists

- **Kit:**
  - armadilhas do quadro vertical (`csk/SKILL.md:114-118`);
  - armadilhas do motor (`csk/SKILL.md:133-139`);
  - "o que faz uma ideia perfeita" (`csk/SKILL.md:34-40`).
- **ReachMora:**
  - correções comuns na conferência visual (`rm/SKILL.md:75`);
  - regras de ritmo (`story-format.md:117-127`);
  - lista "Never" (`ideas-and-scripts.md:38`);
  - avisos automáticos do `plan`.

### 3.4 Pontos de aprovação com o usuário

1. **Escolha da ideia:** o usuário responde com um número, "more" ou um tema próprio (`csk/SKILL.md:27`; `rm/SKILL.md:27`).
2. **Duração (só no ReachMora):** 4 opções, com a recomendada primeiro (`rm/SKILL.md:31`).
3. **Roteiro:** a aprovação é implícita. O usuário grava, e se mudar o texto, envia a versão final (`csk/SKILL.md:56`; `rm/SKILL.md:47`).
4. **Folha de contato:** é enviada antes do render longo, mas **sem esperar resposta** (`csk/SKILL.md:119`; `rm/SKILL.md:76`).
5. **Entrega:** vem com oferta de ajustes ("change any shot by number") ou da próxima ideia (`csk/SKILL.md:131`; `rm/SKILL.md:91`).

### 3.5 Versionamento e QA

- **ReachMora:**
  - cada plano tem um hash (md5 de: spec, quadros, whips e `VERSION "rm3"`) e um arquivo `.ok`;
  - só o plano que mudou é renderizado de novo (`render.py:139-152`);
  - `--shots 12,13` refaz esses planos e junta de novo (`rm/SKILL.md:81`).
- **Kit:**
  - `RESUME=1` pula os quadros que já existem (`render.mjs:18`);
  - "qualquer mudança de timing → refazer `audio.py` e `mix.py`" (`csk/SKILL.md:126`).
- **Nenhum dos dois** usa git nem pastas de versão.
- O QA automático de cada kit está nas Fichas 1 e 8.

### 3.6 Lógica de escolha de estilo

Nenhum dos dois kits escolhe **entre estilos**: cada um é um estilo fixo. O que existe são pequenos seletores **internos**, úteis para o "diretor de animação":

| Seletor | Regra | Prova |
|---|---|---|
| Tema → trilha (ReachMora) | mystery = dinheiro e crime; upbeat = vitórias e autoaperfeiçoamento; dramatic = ascensão e queda, desastres; calm = lições e psicologia; tense = golpes, sobrevivência, contagens | `story-format.md:14` |
| Conteúdo → tipo de plano (ReachMora) | número → `counter`, `chart` ou rótulo; prova ou documento → `table`; comparação → `versus`; "milhões de pessoas" → `crowd`; jornada → `map` ou `walk`; afirmação grande → `closeup` de reação; lugar ou época novos → `tag` (+ `skyline`); fim → `polaroid` | `story-format.md:76-127` |
| Nicho → formato (ReachMora) | 7 nichos, cada um com seu formato forte (história, linha do tempo, explicação, lista, versus) | `ideas-and-scripts.md:11-21` |
| Batida → luz (kit) | normal = dia; declínio ou drama = dourado; explicação = azul-noite; salto de tempo = flash de 6 q | `csk/SKILL.md:82` |
| Ordem dos planos (kit) | MCU no gancho → revelação aberta → dois personagens → close do objeto → reação → cenário no desfecho | `csk/SKILL.md:81` |
| "Anima bem?" (kit) | causa e efeito físico, protagonista comum, aposta que sobe, reviravolta, cenário de formas simples | `csk/SKILL.md:34-37` |

### 3.7 Regras de originalidade e de conteúdo

- **Kit** (`csk/SKILL.md`):
  - histórias, personagens e planos sempre originais;
  - **nunca** recriar o vídeo de outro criador plano a plano; oferecer uma versão original da mesma ideia (L11);
  - nada de pessoas reais e vivas com nome como personagem; nada de mascotes ou logos de marca (L12);
  - nada de pessoas vivas como alvo de piada; nada gráfico; nada político (L40);
  - checar fatos na web; lenda viral não é apresentada como fato, e sim como "legend says" (L39).
- **ReachMora:**
  - só personagens originais; copiar o **estilo**, nunca personagens, logos, thumbnails, nomes de série ou vídeos plano a plano de outro canal (`rm/SKILL.md:16`);
  - pessoa real vira boneco genérico com cartela de nome, nunca um retrato (`rm/SKILL.md:16`; `story-format.md:29`);
  - nada de mascotes de marca (`rm/SKILL.md:16`);
  - nunca inventar estatística para gráfico ou contador (`rm/SKILL.md:17`; `story-format.md:100`);
  - avisar o usuário sobre os fatos que não foram checados (`rm/SKILL.md:17`).
  - Também é proibido (`ideas-and-scripts.md:38`):
    - conselho médico, jurídico ou financeiro pessoal;
    - indivíduos privados reais;
    - zombar de pessoas vivas;
    - violência gráfica;
    - política partidária;
    - copiar vídeo ou nome de série de outro canal.

    Para dicas de dinheiro, usar a linha "this isn't financial advice".
- **Crédito:**
  - o ReachMora pede "Keep this credit when sharing the skill" (`rm/SKILL.md:8`);
  - o kit cita que foi construído sobre mromidev/claude-animated-shorts (`csk/README.md:12`).

### 3.8 Instruções embutidas nos SKILL.md

Estas instruções foram **registradas como dado**. **Nada foi executado nem seguido.**

- **Kit:**
  - perguntar com AskUserQuestion "Where are you starting from?" e a duração (L20,24);
  - checar fatos na web (L39);
  - recomendar ElevenLabs (L54);
  - "Do everything from here without stopping" (L59);
  - `find / -name SKILL.md -path "*cartoon-audio-short*"` (L62);
  - `bash <skill>/kit/tools/setup.sh` (L64);
  - `npm i -g playwright && npx playwright install chromium` (L65);
  - "Never disable TLS or route around the proxy" (L66);
  - `run_in_background` + Monitor (L129);
  - SendUserFile (L131).
- **ReachMora:**
  - "Keep this credit" (L8);
  - AskUserQuestion com 4 durações (L31);
  - `find / -name SKILL.md -path "*reachmora-2d-longform*"` (L54);
  - `bash <skill>/scripts/setup.sh` (L55);
  - `nohup … &` (L79);
  - "start the render without waiting" (L76);
  - SendUserFile (L91);
  - ElevenLabs (L10,44);
  - `pip --break-system-packages` (`rm/scripts/setup.sh:8`).

---

## 4. Comparação interna

| Critério | cartoon-short-kit (A) | ReachMora (C+E) | Quem ganha e por quê |
|---|---|---|---|
| **Qualidade visual** | 3D com profundidade, nanquim, desfoque, textura pintada e luz por preset (`stills.jpg`; Ficha 2) | 2D chapado, um traço, uma sombra dura, luz noturna com poças (Fichas 8 e 11) | **Kit.** Critério: camadas de acabamento por quadro (4 passadas na GPU contra 1 desenho vetorial + pós). |
| **Retenção** | gancho no quadro 0, reviravolta na última palavra, câmera que nunca para, sincronia de ±1 q | rodízio de 14 tipos de plano, rótulo na palavra, contador, carimbo, re-hook a cada 60–90 s, polaroid; regras com números | **ReachMora** em quantidade de mecanismos com regra escrita. Para shorts de 20–30 s, o kit basta. Nenhum dos dois traz métricas reais de retenção (não verificado). |
| **Custo** | código novo por vídeo (mundo, câmeras, atores, gatilhos de som); 90–300 min de render por minuto de vídeo, num só processo (derivado) | só o `story.json`; 3–4 min de render por minuto com 8 núcleos (`rm/SKILL.md:80`) | **ReachMora**, de 22 a 100× mais barato por minuto de render (derivado: 90/4 a 300/3; o kit roda em 1 processo e o ReachMora em 7). |
| **Robustez** | incompleto (sem `mix.py`, `toon.ts` e three.js); comentários errados; áudio contraditório; QA curto | completo; exemplo testado; avisos automáticos; cache, retomada e ETA | **ReachMora.** Critério: roda do zero com o que veio no material. |
| **Portar para HyperFrames** | já é JS/WebGL, com `renderFrame(f)` puro | 2.370 linhas de Python com skia; faltam operações booleanas de caminho no Canvas2D | **Kit.** Critério: linhas a reescrever. |

**Dentro de cada material.**
- **Kit:**
  - **melhor:**
    - o pós de nanquim e desfoque (Ficha 2);
    - o `motion.js` (Ficha 3);
    - o checklist do quadro vertical;
  - **pior:**
    - a camada de áudio (contradiz o SKILL);
    - a dependência de código externo;
    - a folha de QA, que só cobre 20 s.
- **ReachMora:**
  - **melhor:**
    - o formato declarativo com gatilho por palavra;
    - as regras de ritmo;
    - a trava de nível do áudio;
  - **pior:**
    - só inglês e só 16:9;
    - o `map` não foi testado;
    - licença indefinida.

---

## 5. Recomendações para a skill seletora

### Levar

1. **As regras de roteiro dos dois**, e o seletor escolhe pela duração:
   - **short (kit):** fórmula em 5 partes, gancho = paradoxo dito como fato, reviravolta nas últimas palavras (`csk/SKILL.md:44-49`);
   - **vídeo longo (ReachMora):** estrutura por duração, re-hook a cada 60–90 s, "você" a cada 30–45 s, uma comparação do dia a dia para cada número (`ideas-and-scripts.md:51-70`).
2. **As regras de ritmo do ReachMora** como checklist do seletor (`story-format.md:117-127`):
   - 3–8 s por plano;
   - nunca 2 do mesmo tipo seguidos;
   - todo número na tela;
   - reação depois de afirmação;
   - `tag` em cada lugar novo;
   - final com payoff.
3. **O motor do kit como base da família A no HyperFrames**:
   - `renderFrame(f)`, `motion.js`, `paint.js` e o pós de nanquim e desfoque;
   - mais o checklist do quadro vertical (`csk/SKILL.md:114-118`) e a fórmula de meia-largura.
4. **A trava de nível do ReachMora como mixagem padrão do estúdio** (`rm/engine/audio.py:158-169,177-183`), com os parâmetros por estilo:
   - **short:** música a −6 dB, sem duck, como pede o SKILL do kit;
   - **vídeo longo:** −17 dB com duck de 45%.
5. **O padrão de "gatilho por palavra" (`at`) e o storyboard declarativo** como interface entre o seletor e a produção. O seletor escreve dados, não código.
6. **Os mapas de decisão já prontos** (seção 3.6): tema → clima da trilha, conteúdo → tipo de plano e batida → luz.
7. **As regras de originalidade** da seção 3.7, integralmente.

### Adaptar

- **Timing em pt-BR:**
  - Whisper multilíngue local (o estúdio já usa);
  - `norm()` que preserve acentos (normalização Unicode em vez de `[^a-z0-9']`);
  - contagem de sílabas para o português;
  - abreviações em português (Sr., Sra., Dr.).

  Calibrar as palavras/s com uma narração real do VoxCPM2, porque o exemplo deu 2,84 palavras/s contra a regra de 3,7.
- **Números e textos em pt-BR:** "R$", milhar com ".", e os textos fixos dos props (Ficha 8).
- **Fontes:** testar "ação, coração, São João" nas 3 fontes antes de usar.
- **Kit:**
  - obter e guardar localmente o three.js r160 e o `toon.ts`;
  - escrever o `mix.py` com a lógica do ReachMora;
  - corrigir o `finish.sh`:
    - ganho linear + limitador, como no `rm/engine/audio.py:177-183`;
    - folha de QA que cubra o vídeo inteiro;
    - congelamento medido a partir de ~0,13 s (4 q).
- **ReachMora para shorts verticais:** levar para 1080×1920 só os tipos de plano úteis (`counter`, `versus`, `table`, `list`, `title`, `polaroid`) e os grafismos. Esse conjunto atende curiosidades com números.
- **LOCAL_GPT:** trocar a ElevenLabs pela VoxCPM2 em todas as dicas de gravação.

### Descartar

- **A mixagem com duck + `tanh` do `audio.py` do exemplo** (`csk/example/soldier/audio.py:172-176`) e o `loudnorm` dinâmico de uma passada (`finish.sh:4`). Contradizem a própria regra do kit e alteram a relação entre voz e música.
- **Os comandos de sandbox Linux:** `find /`, `nohup` e `pip --break-system-packages`. Não servem para a máquina de produção no Windows.
- **Copiar código sem licença.** Usar o material como referência de números e regras e reescrever o código, ou pedir permissão.

---

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| F1 Short bean-head em mundo 3D com nanquim (kit) | A | curiosidades históricas e lendas com reviravolta; época romana ou antiga (Avaliação); infantil (Avaliação) | imagem-gancho no quadro 0; câmera sempre em movimento; colapso ou revelação física; reviravolta na última palavra | alto | autoria (não verificado) + render de 30–99 min por 20 s na CPU (`csk/SKILL.md:67`) | Three.js r160 + Chromium/Playwright | **Não**: faltam `toon.ts`, three.js e `mix.py`; timing só em inglês |
| F2 Nanquim + grade + desfoque | A/B | qualquer cena 3D "desenhada" | contorno de desenho com profundidade | médio | incluso no F1 | GLSL/Three.js | Sim como código, depois do F1 rodar · HyperFrames: roda |
| F3 Movimento vivo + sincronia | A (C, D) | todos | nada parado; reação na palavra | baixo | — | JavaScript | **Sim** (49 linhas, sem dependência) |
| F4 Texturas pintadas | A/B | época, rural, madeira e pedra | riqueza de superfície | baixo | — | Canvas2D | **Sim** |
| F5 Elenco bean-head romano | A/C | Roma e antiguidade; infantil (Avaliação) | personagens expressivos | médio | — | Canvas2D + `toon.ts` | Não (depende do `toon.ts`) |
| F6 Trilha e efeitos sintetizados + trava de nível | transversal | produções sem biblioteca de música | trilha que para na reviravolta; efeito em cada evento | baixo | minutos (não medido) | Python/numpy | Parcial: ReachMora pronto; kit contraditório |
| F7 Timing pela voz | transversal | todo vídeo narrado | corte e reação na fala | baixo | segundos a minutos (não medido) | Python + ffmpeg + reconhecimento de fala | Não para pt-BR |
| F8 Cartoon 2D longform (ReachMora) | C + E (D) | golpes, negócios, psicologia, autoaperfeiçoamento, finanças, história estranha, true crime leve (16:9 longo) | rótulo na palavra, contadores, carimbos, re-hook a cada 60–90 s, polaroid | médio | `story.json` + render de 3–4 min por minuto (8 núcleos) | Python + skia + numpy + ffmpeg | **Quase**: completo e testado em inglês; faltam pt-BR, vertical e licença |
| F9 Planos, cenários e objetos | C/E | explicações com dinheiro, documentos e comparações | rodízio de tipos de plano | baixo | — | skia | Sim no ReachMora · HyperFrames: portar |
| F10 Grafismos de retenção | D/E | listas, explicações, true crime | pop na palavra; carimbo com tremida; polaroid final | baixo | — | skia | Sim no ReachMora · HyperFrames: portar |
| F11 Luz noturna 2D + bloom | C | mistério, crime e dinheiro (clima noir) | poças de luz quente na noite azul | baixo | ~90 ms por quadro de pós (`kit.py:192`) | numpy + skia | Sim no ReachMora · HyperFrames: portar |

---

## 7. Lacunas e dúvidas

### 1. Peças ausentes

- **`mix.py`:** o SKILL do kit o cita 4 vezes (`csk/SKILL.md:15,122,125,146`), mas ele não está na pasta nem no zip.
- **Código externo:** o `toon.ts` e o three.js r160 não vieram. Por isso:
  - não vi o código de `Pen`, `faceFront`, `fxPuff` e afins;
  - não conferi a licença MIT;
  - não sei o tamanho do `toon.ts`.

  O relatório 01 desta pasta trata do claude-animated-shorts e pode cobrir isso, mas não o li.
- **Vozes dos exemplos:** o `voice.mp3` do soldado e o `voice.wav` do marshmallow não vieram, então nenhum exemplo pode ser reproduzido.

### 2. Nada foi executado

- Os tempos de render são alegações do material:
  - 3–10 s por quadro no kit (`csk/SKILL.md:67`);
  - 3–4 min por minuto no ReachMora (`rm/SKILL.md:80`).
- Também não medi: a velocidade com GPU, a velocidade dentro do HyperFrames e os detalhes da API do HyperFrames.

### 3. pt-BR

- Os três pontos abaixo pedem teste com uma narração real em pt-BR:
  - **reconhecimento de fala:** o idioma do Parakeet v2 não está no material;
  - **porcentagem de casamento:** quanto o `align` acerta com voz em português;
  - **acentos nas 3 fontes:** a checagem por nome de glifo não achou nada; precisa de um render de teste.
- **Ritmo de fala:** a regra do kit (3,7 palavras/s) não bate com o exemplo (2,84). A VoxCPM2 em português pode ter outro ritmo.

### 4. Windows

Não verifiquei:
- pacotes prontos para Windows do skia-python e do sherpa-onnx;
- se o `tar` do Windows abre `.tar.bz2`;
- o comportamento do `ln -sf` no Git Bash;
- a versão do Node que traz `stripTypeScriptTypes`;
- a ausência da DejaVu Serif no Windows;
- o caminho com barra invertida dentro de `file '…'` no concat do ffmpeg (`__main__.py:42`).

### 5. Contradições encontradas no material

- **Áudio do kit:** o SKILL diz "sem duck, ganho linear + limitador de −1 dBFS", mas o código faz duck + `tanh` + `loudnorm` com TP de −1,5 (Ficha 6).
- **Ritmo e números do roteiro:** a regra é 3,7 palavras/s e números por extenso, mas o exemplo tem 2,84 palavras/s e escreve "30" em algarismos.
- **Comentários do `motion.js`:** spline centrípeta, spline automática e intervalo de piscada de 0,5 s não batem com o código.
- **Qualidade do JPEG:** o SKILL diz 0,95 (`csk/SKILL.md:145`), mas o `render.mjs:3` usa 0,96.
- **DP do `timing.py`:** o comentário diz 1–3 frases e 1–2 segmentos, mas o código aceita até 4 e 3.
- **Cenários do ReachMora:** o SKILL diz que todos têm noite, entardecer e dia, mas 4 deles ignoram o horário.
- **Pasta do kit:** o SKILL fala em `kit/` com tudo incluso, mas a pasta é plana e depende de download.

### 6. Não dá para verificar com o material

- **Sincronia por palavra:** a regra "0–3 q antes da palavra" não pode ser conferida, porque só há tempos por frase.
- **Retenção:** não há métricas de retenção, CTR nem RPM dos estilos.
- **Tipo `map`:** está documentado, mas não foi testado (`rm/examples/marshmallow/README.md:3`).
- **Licença do motor ReachMora:** não está declarada, e a da skill de aivxer que ele adapta também é desconhecida.

### 7. Testes práticos sugeridos (fora do escopo deste estudo)

1. **Montar o kit completo no Windows:**
   - obter o three.js r160 e o `toon.ts`;
   - renderizar 30 quadros;
   - medir o tempo por quadro com GPU e com SwiftShader.
2. **Portar o `renderFrame` para HyperFrames:** comparar quadro a quadro com a skill `remotion-to-hyperframes`.
3. **Rodar o ReachMora com uma voz VoxCPM2 em pt-BR:** registrar o método, a % casada e os avisos do `plan`, com Whisper multilíngue no lugar do Parakeet.
4. **Testar os acentos:** renderizar "ação, coração, São João, R$ 1.200" nas 3 fontes.
5. **Medir as mixagens:** LUFS e a relação música/voz das duas mixagens (kit atual × trava do ReachMora), com `ebur128` e o RMS com gate.
