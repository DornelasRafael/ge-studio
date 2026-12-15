# Relatório 02 — claude-animated-shorts: o CÓDIGO (`templates/`)

- **Agente:** 02 · **Data:** 01/12/2026 · **Família principal:** A (2D chapado em mundo 3D, estilo "Ricks Clips")
- **Material:** `%USERPROFILE%\Downloads\estudos\MC agente e dicas\claude-animated-shorts-main\templates\` — 26 arquivos, 420.341 bytes, 7.457 linhas (inventário `inventario/agente-02.txt`; bytes conferidos com `wc -c`).
- **Licença do material:** MIT, "Copyright (c) 2026 Mr omi" (`LICENSE:1-3`). O README credita o original de Mr omi e diz que este repositório é uma adaptação brasileira (`README.md:14-17`).
- **Convenção de prova:** toda prova é `caminho:linha` (ou `caminho:início-fim`), com o caminho relativo à raiz do repositório `claude-animated-shorts-main/`. Exemplo: `templates/bridge/ink.ts:53` é o arquivo `templates/bridge/ink.ts`, linha 53.
- **Regras seguidas:** somente leitura nos materiais; nada foi instalado nem executado. Os números marcados como "cálculo meu" saem de contas feitas sobre o código citado. Opinião vem marcada como **Avaliação:** com o critério.

## 0. Resumo executivo

É o código completo de um short vertical de 67,5 s ("The Bridge That Fell for a Song", 2025 quadros a 30 fps). Uma única cena three.js (cidade, rio e uma ponte que balança e cai) é posada a cada quadro a partir da linha do tempo de `story.ts`. Os personagens são desenhos Canvas2D colados como cartões, e o pós segue nanquim → desfoque de lente → bloom → tone map Neutral → grade. A trilha e os efeitos são sintetizados em Python (numpy/scipy), sem nenhum sample, e mixados a −15 LUFS. Há também scripts de QA quadro a quadro. Nenhuma linha do código acessa a rede.
O que o material faz de melhor é o pós-processamento com cara de desenho e o som amarrado ao movimento.
As 5 lições mais valiosas:
1. Só 2,4 % dos bytes de `templates/bridge/` dependem de Remotion ou React: `Bridge.tsx` e um `staticFile`. O resto é three.js + `postprocessing` puro. Como `world.update(id, f)` é função pura do quadro, o port para HyperFrames troca só o "hospedeiro".
2. O nanquim é um passe próprio, ANTES do desfoque. Ele re-renderiza só o mundo e acha as bordas pela 2ª diferença de 1/z e pelo ângulo das normais (35–50°), com linha de 5,1 → 3,3 px entre 6 e 90 m. Os cartões ficam numa camada sem nanquim e trazem o próprio contorno ameixa.
3. Todo parâmetro em pixel é definido a 1080×1920 e multiplicado por altura/1920. Assim, stills a 0,5× e o final 1440×2560 têm o mesmo visual.
4. A música segue o ritmo do que está na tela: marcha a 120 bpm = 2 passos/s; ponte balançando a 0,7 Hz = 84 bpm; valsa de 1 compasso por balanço. No clímax, a música para seco por 10,4 s.
5. A mixagem segue números fixos: a voz recebe só ganho; a música desce −3 dB sob a fala e fica 9,5 a 12 LU abaixo da voz; os SFX ficam −6 dB; o master sai a −15 LUFS com pico real ≤ −1,2 dBTP.

## 1. Inventário de leitura (obrigatório)

Todo o código foi lido inteiro. Nos arquivos grandes, a leitura foi feita com Read em partes (offset/limit) até a última linha.

| Arquivo | Bytes | Como foi lido | O que tem (1 linha) |
|---|---|---|---|
| `templates/bridge/Bridge.tsx` | 7.252 | inteiro | Composição Remotion: hospeda o mundo three.js, monta a cadeia de pós (nanquim → lente → bloom → tone → grade → grão), as fusões e o flash |
| `templates/bridge/build.ts` | 45.312 | inteiro | Cenário estático: lotes por material, strands (correntes e corrimãos), vegetação cartoon, casas, prédio com torre e relógio, moinho, colinas, adereços Kenney e corte por linha de visão (lido em 2 partes) |
| `templates/bridge/cardshade.ts` | 6.380 | inteiro | Shader dos cartões de personagem (tinta da luz, piso claro na sombra, gradiente lateral, aro interno dourado) e material da sombra de contato |
| `templates/bridge/cast.ts` | 29.380 | inteiro | Elenco na cena: pool de canvas, resolução por distância, piscadas, expressões por fala, coluna marchando, multidão, efeitos e sombras de contato |
| `templates/bridge/grade.ts` | 10.019 | inteiro | Efeito de color grade (curva de 7 nós, saturação em 3 zonas, tint em 3 vias, vinheta) e presets dia/dourado |
| `templates/bridge/ink.ts` | 20.875 | inteiro | Passe de contorno de nanquim do mundo 3D (profundidade + normais) e camada NOINK |
| `templates/bridge/lensblur.ts` | 7.962 | inteiro | Desfoque de lente fina em 2 passes (16 + 64 amostras + 32 de primeiro plano) e grão de filme determinístico |
| `templates/bridge/lights.ts` | 4.247 | inteiro | Presets de luz dia/dourado: sol relativo à câmera, cores aceso/sombra, céu, névoa, água e nuvens |
| `templates/bridge/paint.ts` | 43.718 | inteiro | Texturas "pintadas à mão" procedurais em Canvas2D: tábuas, pedra, paralelepípedo, telhado, grama, fachadas, marcas d'água, nuvens, corrente (lido em 2 partes) |
| `templates/bridge/shade.ts` | 5.385 | inteiro | Sombreamento de dois tons por patch no shader do three, e `untone()` (inversão do tone map Neutral) |
| `templates/bridge/story.ts` | 23.869 | inteiro | Linha do tempo: 15 planos, física da ponte, câmera (chaves, deslizes, empurrões, sacudidas), tabela de desfoque e adereços de primeiro plano |
| `templates/bridge/toon.ts` | 54.503 | inteiro | API de desenho `Pen`, construção dos personagens (cabeça-feijão, 14 expressões, chapéus), poses de frente/lado/balanço e efeitos desenhados (lido em 3 partes) |
| `templates/bridge/world.ts` | 38.820 | inteiro | O mundo three.js: céu, sol, sombras, rio (shader), ponte deformável, fumaça, nuvens e `update(id, f)` por quadro |
| `templates/sandbox_index_example.tsx` | 450 | inteiro | Entrada Remotion de uma cópia "sandbox" do short |
| `templates/scripts/bridge-stills.mjs` | 1.782 | inteiro | Renderiza quadros avulsos em JPEG com `@remotion/renderer` |
| `templates/scripts/bridge_merge.py` | 1.398 | inteiro | Junta no projeto principal os arquivos-fonte de cada sandbox, por dono, com backup |
| `templates/scripts/bridge_shots.py` | 1.430 | inteiro | Extrai de `story.ts` (regex) planos, fusões, flash, cortes e sacudidas planejados → `shots.json` |
| `templates/scripts/sbs_sheet.py` | 1.108 | inteiro | Folha lado a lado: linha "nossos" × linha "referência" |
| `templates/scripts/short_qa.py` | 4.727 | inteiro | QA quadro a quadro do MP4: specs, loudness, silêncios, quadros pretos/brancos/congelados/saltos, estatística por plano, folhas de contato |
| `templates/audio/dsp.py` | 11.468 | inteiro | Kit DSP próprio: filtros, ruído colorido, envelopes, STFT, síntese modal, pan, reverb sintético, loudness BS.1770-4, pico real, WAV |
| `templates/audio/instruments.py` | 13.122 | inteiro | Instrumentos sintetizados: metais (4 timbres), glockenspiel, vibrafone, caixa de música, triângulo, pífano, assobio, caixa-clara, prato, tímpano, vassourinha, pizzicato, pad |
| `templates/audio/mix.py` | 15.925 | inteiro | Mixagem final: voz + música (ducking por `words.json`, automação por seção) + SFX; master −15 LUFS, limitador −1,2 dBTP; stems e `cues.md` |
| `templates/audio/music.py` | 20.211 | inteiro | Composição e arranjo da marcha original (Si♭, 120 bpm) por seção da imagem, equilíbrio interno e reverbs |
| `templates/audio/sfx.py` | 19.826 | inteiro | Lista de cues de SFX e ambiências cronometrados à imagem, níveis relativos à voz e render do stem |
| `templates/audio/sfx_gen.py` | 25.699 | inteiro | ~30 geradores procedurais: rangidos, botas, correntes, estalo de metal, splash, água, vozes por formantes, aplauso, pássaros, vento (lido em 2 partes) |
| `templates/audio/timeline.py` | 5.473 | inteiro | Espelho manual das constantes de `story.ts`/`cast.ts` para o som: planos, passos, distância da câmera, efeito de distância |
| **Total** | **420.341** | **26 de 26 inteiros** | 4.799 linhas TS/TSX em `bridge/`, 2.471 linhas Python em `audio/`, 180 em `scripts/`, 7 no sandbox |

**Fora do inventário:**
- Lidos só como contexto (quem relata é o agente 01): `SKILL.md` (15.131 bytes), `README.md` (4.212) e `LICENSE` (1.063). Quando cito esses arquivos, é só para dar contexto ao código.
- Não lidos, por não estarem no meu inventário: `templates/audio/cues.md` (50.339 bytes, a tabela de cues gerada por `mix.py`), `templates/SCRIPT_example.md`, `README.en.md`, `references/**` e `exemplos/**`.

## 2. Fichas de técnica/estilo

### 2.0 Arquitetura comum (vale para todas as fichas)

**Motor.** O motor é three.js rodando dentro do Remotion. Isso passa por `ThreeCanvas` (`@remotion/three`), React Three Fiber (`useThree`) e `EffectComposer` de `@react-three/postprocessing` (`templates/bridge/Bridge.tsx:9-15`). Os efeitos em si não são componentes React. São classes da biblioteca `postprocessing` (pmndrs) e entram no compositor como `<primitive object=…>` (`templates/bridge/Bridge.tsx:81-87`; `templates/bridge/ink.ts:26`; `templates/bridge/lensblur.ts:13`; `templates/bridge/grade.ts:15`).

**Como o tempo de cada quadro é controlado:**
1. `useCurrentFrame()` entrega o quadro inteiro `f`. O projeto roda a 30 fps (`templates/bridge/story.ts:5`), e o tempo do quadro é t = f/30 (`templates/bridge/world.ts:350`).
2. `layersAt(f)` escolhe o que desenhar: o plano base e, durante uma fusão, também o plano seguinte, com alpha = (f − (a − x/2) + 1)/(x + 1) (`templates/bridge/story.ts:67-75`). Cada camada é um `ThreeCanvas` próprio, com `opacity` no DOM (`templates/bridge/Bridge.tsx:111-119`, `templates/bridge/Bridge.tsx:128`).
3. Em cada camada, `world.update(id, f, cam, scene)` posa tudo:
   - a câmera, por `camAt(id, f)`;
   - a física da ponte, por `bridgeState(id, t)`;
   - o elenco, por `stage(id, t, …)`;
   - a fumaça, as bandeiras, a água e as piscadas.
   O cabeçalho declara "pure function of id + f" (`templates/bridge/world.ts:3`, `templates/bridge/world.ts:349-459`).
4. Cada plano tem um "tempo da história" `tau(t)` próprio. Isso permite flash-forward: o plano 1 mostra tau = 29,5 + t, e o plano 13 mostra t − 31 (`templates/bridge/story.ts:47`, `templates/bridge/story.ts:59`).
5. O caminho do render não usa `Math.random`, `Date.now` nem acumula estado entre quadros. Os aleatórios são hashes ou geradores com semente fixa (`templates/bridge/paint.ts:5-8`; `templates/bridge/toon.ts:38`; `templates/bridge/cast.ts:121`; `templates/bridge/build.ts:589`).
   - Grep feito em `templates/`: o único relógio é `performance.now()`, usado no "avanço" extra do R3F (`templates/bridge/Bridge.tsx:49`). Ele não altera o conteúdo.
6. `delayRender`/`continueRender` seguram a captura em dois momentos: até o kit GLB carregar (`templates/bridge/Bridge.tsx:55-62`) e até o compositor desenhar. O R3F avança uma vez a mais depois do commit, porque sem isso os stills headless saíam vazios (`templates/bridge/Bridge.tsx:42-53`).

**Ordem dos passes (por camada, a cada quadro)** — `templates/bridge/Bridge.tsx:79-88`:
1. **Render da cena.**
   - Canvas 1080×1920; câmera fov 40, near 0,2, far 1500; sombras ligadas; `antialias: false`, `preserveDrawingBuffer: true` (`templates/bridge/Bridge.tsx:113-114`).
   - O compositor usa MSAA 4 (`templates/bridge/Bridge.tsx:80`) e buffers HalfFloat (`templates/bridge/ink.ts:23`).
2. **`InkPass`**, uma classe `Pass` em passe próprio: re-render só do mundo → máscara → composição → cópia de volta no buffer de entrada (`templates/bridge/ink.ts:324-368`).
3. **`lens.pre`.**
4. **`lens.main`.** Os passes 3 e 4 viram EffectPass separados porque são efeitos de convolução, o tipo que lê pixels vizinhos e por isso não pode ser mesclado com outros efeitos num mesmo passe (`templates/bridge/lensblur.ts:12`, `templates/bridge/lensblur.ts:78`).
5. **EffectPass mesclado:** Bloom (soma ADD) → ToneMapping NEUTRAL → Grade → Grão. O grão vem desligado (`templates/bridge/Bridge.tsx:3-4`, `templates/bridge/Bridge.tsx:27`, `templates/bridge/Bridge.tsx:84-87`).
6. **DOM:** a camada da fusão (por `opacity`) e, por cima, o flash branco de 4 quadros (`templates/bridge/Bridge.tsx:125-130`).

O autor justifica essa ordem assim: o nanquim vem antes do desfoque para as linhas desfocarem junto com o objeto; o bloom vem depois do desfoque para o brilho acompanhar a fonte; o grade vem depois do tone map porque trabalha sobre valores de tela (`templates/bridge/Bridge.tsx:5-7`).

**Escala por resolução.** Todo tamanho em pixel é especificado a 1080×1920 e multiplicado por altura/1920:
- o nanquim, por `pxScale` (`templates/bridge/ink.ts:321`);
- a lente, por `s` (`templates/bridge/lensblur.ts:32`);
- o aro do cartão, por `uPx` (`templates/bridge/cast.ts:79`);
- o grão (`templates/bridge/lensblur.ts:119`);
- o bloom, cuja cadeia MIP fica presa em 1920 de altura (`templates/bridge/Bridge.tsx:35-36`).

Os stills são feitos a escala 0,5, e o final é 1440×2560 com `--scale 1.3333` (`SKILL.md:24`). Como o R3F não deixa o dpr ficar abaixo de 1, os stills usam o override `post.dpr` (`templates/bridge/Bridge.tsx:109-110`).

**Mapa de módulos e portabilidade para HyperFrames** (linhas medidas com `wc -l`; imports levantados com Grep `from "…"`):

| Módulo | Linhas | Imports externos | Remotion/React? | HyperFrames | O que muda |
|---|---|---|---|---|---|
| `templates/bridge/Bridge.tsx` | 132 | react, remotion, @remotion/three, @react-three/fiber, @react-three/postprocessing, postprocessing, three (`templates/bridge/Bridge.tsx:9-15`) | sim, inteiro | **reescrever** (é o hospedeiro) | Montar à mão um `WebGLRenderer` e um `EffectComposer` do `postprocessing`. No `hf-seek`: f = round(t·30) → `world.update` → foco/cInf/grade → `composer.render()`. Fusões: 2 canvases com opacity, ou 2 alvos misturados. Flash: uma div. Ver §5 |
| `templates/bridge/world.ts` | 578 | three, GLTFLoader, `staticFile` de remotion (`templates/bridge/world.ts:5-6`) | só `staticFile` (`templates/bridge/world.ts:6`, `templates/bridge/world.ts:24`) | **portar (1 linha)** | Trocar `staticFile("bridge/kenney/<n>.glb")` por URL relativa e esperar `loadKit()` antes do 1º quadro |
| `templates/bridge/build.ts` | 703 | three, BufferGeometryUtils (`templates/bridge/build.ts:4-5`) | não | **roda** | — |
| `templates/bridge/paint.ts` | 720 | three + `document.createElement("canvas")` (`templates/bridge/paint.ts:3`, `templates/bridge/paint.ts:13`) | não | **roda** | — |
| `templates/bridge/toon.ts` | 909 | nenhum (Canvas2D puro) | não | **roda** | — |
| `templates/bridge/cast.ts` | 473 | three + canvas DOM (`templates/bridge/cast.ts:6`, `templates/bridge/cast.ts:23`) | não | **roda** | — |
| `templates/bridge/cardshade.ts` | 85 | three (`templates/bridge/cardshade.ts:9`) | não | **roda** | Fixar a versão do three (patch de shader) |
| `templates/bridge/shade.ts` | 77 | three (`templates/bridge/shade.ts:5`) | não | **roda** | Fixar a versão do three: o patch lança erro se o chunk do shader mudar (`templates/bridge/shade.ts:25`) |
| `templates/bridge/lights.ts` | 63 | nenhum | não | **roda** | — |
| `templates/bridge/story.ts` | 348 | nenhum | não | **roda** | Fica preso a 30 fps (ver ficha 8) |
| `templates/bridge/ink.ts` | 393 | three, postprocessing `Pass` (`templates/bridge/ink.ts:25-26`) | não | **roda** | Adicionar ao compositor manual como passe próprio |
| `templates/bridge/lensblur.ts` | 139 | three, postprocessing `Effect` (`templates/bridge/lensblur.ts:13-14`) | não | **roda** | Cada estágio num `EffectPass` próprio (convolução) |
| `templates/bridge/grade.ts` | 179 | three, postprocessing `Effect` (`templates/bridge/grade.ts:15-16`) | não | **roda** | Mesclar com bloom e tone no mesmo `EffectPass` |
| `templates/sandbox_index_example.tsx` | 7 | react, remotion (`templates/sandbox_index_example.tsx:2-3`) | sim | **descartar** | — |
| `templates/scripts/bridge-stills.mjs` | 21 | @remotion/bundler, @remotion/renderer (`templates/scripts/bridge-stills.mjs:7-8`) | sim | **substituir** | Usar a captura de quadros do HyperFrames (skill `hyperframes-cli`) |
| `templates/scripts/bridge_shots.py` | 19 | stdlib | não | **roda** | Só funciona se `story.ts` mantiver o mesmo formato de texto (regex) |
| `templates/scripts/bridge_merge.py` | 30 | stdlib | não | **adaptar** | `ROOT` é um texto-modelo (`templates/scripts/bridge_merge.py:6`) |
| `templates/scripts/sbs_sheet.py` | 32 | Pillow | não | **roda** | — |
| `templates/scripts/short_qa.py` | 78 | numpy, Pillow, ffmpeg/ffprobe | não | **roda** | — |
| `templates/audio/*.py` (7 arquivos) | 2.471 | numpy, scipy, ffmpeg (opcional) | não | **independente** | Gera `mix.wav` para o mux. Ver ficha 10 |

Medida do acoplamento: em `templates/bridge/`, o que depende de Remotion/React é `Bridge.tsx` (7.252 de 297.722 bytes = 2,4 %; 132 de 4.799 linhas = 2,8 %) mais duas linhas de `world.ts`. É cálculo meu sobre os números do inventário.

**Dependências e versões.** O repositório não tem `package.json` nem `requirements.txt`, então as versões ficam "(não verificado)", salvo onde indicado.

| Dependência | Onde é usada | Versão citada no material | Windows |
|---|---|---|---|
| three | todo `templates/bridge/` | Nenhuma. **Inferência:** ≥ r154, pelo chunk `colorspace_fragment` (`templates/bridge/ink.ts:218`), pela varying `vMapUv` (`templates/bridge/cardshade.ts:28`) e por `mergeGeometries` (`templates/bridge/build.ts:5`). Limite superior desconhecido (o patch de `templates/bridge/shade.ts:21-25` depende do texto exato do shader) | sim |
| postprocessing (pmndrs) | `Bridge.tsx`, `ink.ts`, `lensblur.ts`, `grade.ts` | "postprocessing 6.37" (`templates/bridge/grade.ts:6`) | sim |
| react, remotion, @remotion/three, @react-three/fiber, @react-three/postprocessing | `templates/bridge/Bridge.tsx`, `templates/bridge/world.ts:6`, `templates/sandbox_index_example.tsx` | nenhuma | sim: o autor rodou no Windows ("C: is full, so keep bundles on D:", `templates/scripts/bridge-stills.mjs:4`) |
| @remotion/bundler, @remotion/renderer | `templates/scripts/bridge-stills.mjs:7-8` | nenhuma | sim |
| Chrome headless + GPU | `templates/scripts/bridge-stills.mjs:11-12` (gl `angle`, chrome-headless-shell do Remotion) | — | Recomenda placa dedicada (`README.md:54`) |
| WebGL2 | arrays GLSL `vec2[4](…)` e `textureLod` em laço (`templates/bridge/ink.ts:124-129`); `uint` e deslocamento de bits (`templates/bridge/lensblur.ts:116`) | — | sim, no Chrome |
| 26 modelos GLB da Kenney | `templates/bridge/world.ts:17-19`, carregados de `public/bridge/kenney/` | Licença CC0 (`templates/bridge/build.ts:3`). **Não estão no repositório** | — |
| Python 3, numpy, scipy (`signal`, `ndimage`) | `templates/audio/*.py` ("numpy + scipy only", `templates/audio/dsp.py:1`) | nenhuma | sim (Avaliação: puro Python, com rodas oficiais para Windows) |
| Pillow | `templates/scripts/sbs_sheet.py:4`, `templates/scripts/short_qa.py:8` | nenhuma | sim |
| ffmpeg / ffprobe no PATH | `templates/scripts/short_qa.py:22`, `templates/scripts/short_qa.py:28`, `templates/scripts/short_qa.py:32`, `templates/scripts/short_qa.py:36`; `templates/audio/mix.py:189` (só conferência) | nenhuma | sim |

#### Ficha 1: Short completo "Ricks Clips" (cartões 2D em mundo 3D com nanquim)
- **Família:** A · **Fonte:** `templates/bridge/*`, `templates/audio/*`, `templates/scripts/*`
- **Como reconhecer:**
  - Personagens chapados, com cabeça de feijão, rosto impassível ("deadpan") e contorno ameixa mais grosso de um lado (#241726). São cartões que giram para a câmera.
  - Ficam numa cidade 3D colorida com contorno quase preto (#030303) só nas silhuetas e quinas.
  - A luz tem dois tons: lado aceso quente e sombra azul-violeta. O céu é um degradê saturado, a névoa tem a cor do horizonte e o fundo fica macio nos closes.
  - A câmera nunca fica parada (empurrão lento constante), corta seco nos saltos grandes, e os impactos tremem a imagem trocando de lado a cada quadro.
- **Motor:** three.js + Remotion (R3F + `postprocessing`) · **HyperFrames:** portar. É preciso reescrever só `Bridge.tsx` e trocar um `staticFile` (ver 2.0 e §5).
- **Pipeline do pedido ao MP4:**
  1. Fatos e roteiro em `SCRIPT.md`. Isso fica fora do código (`SKILL.md:30-41`; relatório 01).
  2. Voz em `voice/voice.wav`, **obrigatoriamente 48 kHz**: `mix.py` interrompe com assert se não for (`templates/audio/mix.py:61-62`).
     - As marcações de cada palavra vão em `voice/words.json`, uma lista de `{"s": início, "e": fim}` em segundos (`templates/audio/mix.py:69-72`).
     - A estrutura esperada é `<pasta-do-som>/audio/*.py` + `<pasta-do-som>/voice/` (`templates/audio/mix.py:16-17`, `templates/audio/mix.py:61`, `templates/audio/mix.py:208`).
  3. Copiar `templates/bridge/` para `src/videos/<nome>/` de um projeto Remotion e registrar a composição (`SKILL.md:45`). O `Root.tsx` e o `src/index.ts` não estão no repositório.
  4. Escrever o plano em `story.ts`: `SHOTS`, `XFADE`, `FLASH_AT`, `CAMS`, `KICKS`, `DOF` e `FOREGROUND` (`templates/bridge/story.ts:46-65`, `templates/bridge/story.ts:198-261`, `templates/bridge/story.ts:266`, `templates/bridge/story.ts:299-321`, `templates/bridge/story.ts:339-348`). Depois, o lugar em `build.ts`/`world.ts` e o elenco em `cast.ts`/`toon.ts`.
  5. Gerar stills com `node scripts/bridge-stills.mjs out/<nome>/x_ 100,400 0.5`. Saem em JPEG qualidade 88, escala 0,5 (`templates/scripts/bridge-stills.mjs:1`, `templates/scripts/bridge-stills.mjs:10`, `templates/scripts/bridge-stills.mjs:18`).
  6. Comparar com a referência: `python scripts/sbs_sheet.py out.jpg --ours a.jpg b.jpg --ref r1.jpg r2.jpg` (`templates/scripts/sbs_sheet.py:2`).
  7. Travar os tempos da imagem e copiá-los à mão para `audio/timeline.py` (`templates/audio/timeline.py:1-3`). Compor em `music.py`, listar os cues em `sfx.py` e rodar `python mix.py`, que gera `mix.wav`, `stem_voice/music/sfx.wav` e `cues.md` (`templates/audio/mix.py:259-262`, `templates/audio/mix.py:280`).
  8. Render: `npx remotion render src/index.ts <Comp> out/<nome>/video.mp4 --codec h264 --crf 16 --scale 1.3333` (`SKILL.md:76`).
  9. Juntar o som no ffmpeg com `-map 0:v:0 -map 1:a:0`, porque o Remotion grava uma trilha de áudio muda (`SKILL.md:77`, `SKILL.md:150`). O comando completo não está no código.
  10. QA:
      - `python scripts/bridge_shots.py src/videos/<nome>/story.ts` gera `out/bridge/shots.json` (`templates/scripts/bridge_shots.py:3`, `templates/scripts/bridge_shots.py:18`);
      - em seguida, `python scripts/short_qa.py final.mp4 out/<nome>/qa out/bridge/shots.json` (`templates/scripts/short_qa.py:4`).
- **Ferramentas e dependências:** ver a tabela em 2.0. Em resumo: Node + Remotion + three + `postprocessing`; Python 3 + numpy + scipy + Pillow; ffmpeg. Tudo funciona no Windows: o autor usou drives C:/D: (`templates/scripts/bridge-stills.mjs:4`).
- **LOCAL_GPT:**
  - O código é 100 % local: um grep por `fetch`/`http` em `templates/` não acha nada.
  - Itens pagos ou de nuvem:
    - **Remotion** tem licença própria, que pode exigir licença paga para empresas (não verificado no material) → substituto: HyperFrames.
    - **Voz do exemplo em português feita com edge-tts**, serviço online da Microsoft (`README.md:57-58`) → substituto: VoiceStudio VoxCPM2, reamostrado para 48 kHz.
    - **Verificador "Opus max"** (`SKILL.md:25`, `SKILL.md:74`), que é um modelo na nuvem → substituto: revisão humana ou agente local com folhas lado a lado.
  - Os modelos Kenney são CC0 e gratuitos, mas não vêm no repositório (`templates/bridge/build.ts:3`).
- **Regras medidas:**
  - **Duração:** 2025 quadros = 67,5 s (`templates/bridge/story.ts:5-6`). São 15 planos (`templates/bridge/story.ts:46-62`) com média de 135 q = 4,5 s. O menor tem 78 q (plano 9) e o maior 209 q (plano 12). Cálculo meu sobre `templates/bridge/story.ts:46-62`.
  - **Cortes** (cálculo meu sobre `templates/bridge/story.ts:46-64` e `templates/bridge/story.ts:198-261`):
    - **16 cortes secos visíveis:**
      - 6 nas fronteiras de plano (q 283, 444, 534, 643, 823, 987);
      - 1 sob o flash (q 130);
      - 9 chaves `cut: true` (q 497, 717, 871, 925, 1039, 1062, 1099, 1685, 1770).
    - **6 fusões de 6–8 q** (q 1134, 1303, 1411, 1620, 1735, 1863; `templates/bridge/story.ts:64`).
    - **14 movimentos:**
      - 12 deslizes com chave;
      - a grua de 93 q (`templates/bridge/story.ts:190-196`). Ela é marcada `cut: true` no q 1932, mas começa exatamente onde a câmera estava, então não aparece corte (`templates/bridge/story.ts:259`);
      - um tilt de 22 q dentro do S8b (`templates/bridge/story.ts:167`).
    - Na fronteira 9→10 não há corte: as duas usam a mesma câmera (`templates/bridge/story.ts:170`, `templates/bridge/story.ts:262`).
    - **Total:** 22 cortes/fusões, ou 1 a cada 3,1 s. Contando os movimentos, são 36 mudanças de enquadramento, ou 1 a cada 1,9 s.
  - **Câmera:**
    - **Deslize:** curva smootherstep x³(6x² − 15x + 10) (`templates/bridge/story.ts:98-99`), com 24 q de duração padrão (`templates/bridge/story.ts:110`).
    - **Regra do autor:** 18–40 q, com pico de velocidade = 1,875 × distância/duração. Reenquadre maior que ½ largura de tela ou que 40 % de zoom vira corte seco (`templates/bridge/story.ts:89-91`).
    - **Centro do deslize** fica na chave antiga, onde o whoosh do som tem pico (`templates/bridge/story.ts:91-92`).
  - **Empurrão contínuo em todo plano:**
    - taxas de 0,001–0,003 por quadro, ou 0,1–0,3 %/q (`templates/bridge/story.ts:141-189`);
    - "punch" de 0,4–0,6 %/q por 24–35 q, com bordas suaves de 8 q, nas palavras de efeito (`templates/bridge/story.ts:116-122`, `templates/bridge/story.ts:147`, `templates/bridge/story.ts:153`, `templates/bridge/story.ts:166`, `templates/bridge/story.ts:186`, `templates/bridge/story.ts:189`);
    - há dois jeitos de empurrar: "dolly", em que a câmera anda, e "zoom" (fov), quando a lente está colada numa parede (`templates/bridge/story.ts:123-128`).
  - **Roll** (inclinação lateral da câmera):
    - ±0,02 a 0,04 rad, ou seja ±1,1 a 2,3°;
    - a virada −0,04 → +0,04 soma 4,6° (`templates/bridge/story.ts:142-143`, `templates/bridge/story.ts:202`);
    - a inclinação mantida é de no máximo 0,07 rad (`templates/bridge/story.ts:94`).
  - **Sacudida de impacto:**
    - 5 eventos com ganho 0,5–1,6 (`templates/bridge/story.ts:266`);
    - a imagem desloca 3 px a 720p por unidade de ganho (4,5 px a 1080p, cálculo meu);
    - troca de sinal a cada quadro e decai por (1 − n/7)^1,5 em 7 q;
    - o roll da sacudida é de 0,004 rad por unidade, cerca de 0,23° (`templates/bridge/story.ts:264-282`).
  - **Fala → imagem:** expressões e ações mudam 2 q antes da palavra (`templates/bridge/cast.ts:169-170`). A referência citada no código é de 0 a 3 q.
  - **Flash:** 4 q com opacidade 1; 0,75; 0,45; 0,2 no q 130 (`templates/bridge/Bridge.tsx:125`; `templates/bridge/story.ts:65`).
  - **Primeiro plano:** adereços a 0,3–0,5 × a distância de foco, cobrindo 10–25 % de uma borda, nunca um rosto (`templates/bridge/story.ts:335-337`).
  - **Cor:** alvo de mediana de luma ~0,57 no dia (`templates/bridge/grade.ts:155`) e ~0,52 no dourado (`templates/bridge/grade.ts:171`). Luz: ficha 3. Grade: ficha 7. Desfoque: ficha 6 (58 % dos quadros). Personagens: ficha 4.
  - **Legenda:** nenhuma. O código não desenha texto; até a placa da regra é um pictograma "text-free" (`templates/bridge/toon.ts:828-829`). Isso segue a regra do usuário "No captions" (`SKILL.md:20`).
- **Roteiro:** a fórmula de batidas está em `SKILL.md:32-41` (relatório 01). No código aparecem três recursos:
  - o gancho é um flash-forward do clímax, com o plano 1 mostrando tau 29,5–33,8 s (`templates/bridge/story.ts:47`; `templates/audio/sfx.py:63`, `templates/audio/sfx.py:81`);
  - o gancho termina num flash branco;
  - as palavras de efeito ganham "punch" de câmera, como "pride of the whole town", "every boot", "bouncing", "a single bolt" e "best drilled" (`templates/bridge/story.ts:144`, `templates/bridge/story.ts:148`, `templates/bridge/story.ts:151`, `templates/bridge/story.ts:165`, `templates/bridge/story.ts:187`).
- **Áudio:** ficha 10. Em resumo: marcha original a 120 bpm no passo dos soldados, SFX em cada ação, a música para no clímax e o master sai a −15 LUFS.
- **QA automático:** ficha 11.
- **Melhor para / Pior para.** **Avaliação** — critério: o que o código já faz sem mexer no motor (multidões de cartões, física simples de cena, 14 expressões sincronizadas à fala, cenários de época ao ar livre).
  - **Melhor para:**
    - curiosidades: histórias reais de causa e efeito físico (o exemplo é uma ponte derrubada por soldados marchando no passo);
    - cenas com multidão e cenário de época (ex.: torcida num jogo, feira ou cidade antiga);
    - infantil: cores saturadas, personagens simples e humor visual.
  - **Por que prende a atenção:**
    - a câmera nunca para; o QA trata como congelado qualquer trecho de 12 q ou mais sem mudança (`templates/scripts/short_qa.py:50-56`);
    - o enquadramento troca a cada ~1,9 s;
    - os rostos reagem 2 q antes da palavra;
    - o clímax ganha contraste com o silêncio da música.
  - **Pior para:**
    - dados, gráficos e texto na tela (não há tipografia);
    - temas que pedem foto real;
    - roteiros com muitos lugares diferentes, porque cada lugar exige escrever um mundo novo em código;
    - produção diária em volume.
- **Custo de produção:**
  - Complexidade: 4.799 linhas TS e 2.471 Python (`wc -l`). **Avaliação:** os arquivos que mudam a cada história são justamente os maiores: `world.ts`, `cast.ts`, a cidade de `build.ts`, `story.ts`, `music.py`, `sfx.py` e `timeline.py`.
  - Render: ~4 fps em 2K, cerca de 10 min para 67 s (`SKILL.md:153`). Um 2K de 69 s levou ~12 min com `--concurrency=3` (`README.md:53`). Stills levam 3–8 s cada, depois de um bundle de ~40 s (`SKILL.md:153`).
  - Risco de disco: cada bundle do Remotion copia `public/` (~1,3 GB) para a pasta temporária (`templates/scripts/bridge-stills.mjs:4-6`). O SKILL relata 60+ GB ocupados (`SKILL.md:148`).
  - Esforço de ajuste: o visual final saiu depois de 4 rodadas de verificador (`SKILL.md:82-85`). Os comentários "round 2/3/4" aparecem em `ink.ts`, `build.ts`, `paint.ts` e `cast.ts`.
- **Código reaproveitável:** `templates/bridge/` inteiro como projeto-modelo · o short completo · three, `postprocessing`, Remotion/R3F (só no hospedeiro), GLB Kenney (CC0, ausentes) · MIT (`LICENSE:1-3`). As peças isoladas estão nas fichas 2 a 11 e na §5.
- **Armadilhas e lições** (todas registradas no código, com o conserto):
  1. **Stills headless vazios.** O R3F avançava antes de o compositor desenhar. Conserto: `Settle` avança de novo depois do commit, e o `delayRender` do kit só é liberado depois que a árvore monta (`templates/bridge/Bridge.tsx:42-53`, `templates/bridge/Bridge.tsx:59-60`).
  2. **dpr travado em ≥ 1 no R3F.** Stills a 0,5 continuavam renderizando 1080×1920. Conserto: override `post.dpr` (`templates/bridge/Bridge.tsx:109-110`).
  3. **Bloom com mistura SCREEN** escurece valores acima de 1. Conserto: mistura ADD (`templates/bridge/Bridge.tsx:31`).
  4. **Alpha-to-coverage + MSAA** deixavam costuras de 1 px de céu nos cartões desfocados. Conserto: desligado (`templates/bridge/cast.ts:74`, `templates/bridge/cast.ts:92`).
  5. **Albedo neutro fica lilás** na sombra azul-violeta. Conserto: paletas quentes com −35 % de saturação (`templates/bridge/paint.ts:346-348`; `templates/bridge/build.ts:475-478`).
  6. **Faixa de pedra de 8 cm** virava uma linha tracejada acesa no sol baixo. Conserto: faixa quase rente, com 1 cm (`templates/bridge/world.ts:186`).
  7. **Placa pintada iluminada de lado** ficava cinza-azulada e ilegível. Conserto: material sem iluminação (`templates/bridge/world.ts:309-310`).
  8. **Bandeira vermelha com losango amarelo** lembrava a do Vietnã. Conserto: cruz de São Jorge, correta para a Inglaterra de 1831 (`templates/bridge/build.ts:576`).
  9. **Carrinho desfocado na borda** parecia um "cogumelo". Conserto: movido 3,5 m (`templates/bridge/build.ts:678-680`).
  10. **Bandeirolas tapavam os chapéus** nas câmeras laterais. Conserto: retiradas onde a corrente passa a menos de 3,3 m do tabuleiro (`templates/bridge/world.ts:488-494`).
  11. **Objetos boiando a 0,7–1,5 m da lente** viravam manchas cortadas. Conserto: removidos (`templates/bridge/cast.ts:312-315`).
  12. **Balanço com uma corda só** parecia enforcamento. Conserto: duas cordas, com a criança entre elas (`templates/bridge/toon.ts:733-734`).
  13. **Plano parado entre marteladas** era lido como "congelado" no QA. Conserto: empurrão contínuo de 0,25 %/q (`templates/bridge/story.ts:186`).
  14. **Sol baixo à frente** deixava o parque inteiro na sombra. Conserto: sol próprio para aquele plano (`templates/bridge/world.ts:66-67`).

#### Ficha 2: Contorno de nanquim em pós-processamento (`InkPass`)
- **Família:** A (também B) · **Fonte:** `templates/bridge/ink.ts`
- **Como reconhecer:** linhas quase pretas (#030303) só em silhuetas, saltos de profundidade e quinas vivas do cenário 3D. A espessura é quase constante e afina um pouco ao longe. Não há linha na junta parede/chão nem no horizonte. As linhas desfocam junto com o fundo.
- **Motor:** three.js + `postprocessing` (classe `Pass`) · **HyperFrames:** roda. Não usa React; precisa só de um `EffectComposer` do `postprocessing` montado à mão.
- **Pipeline (algoritmo, a cada quadro):**
  1. **Re-render só do mundo.**
     - A câmera desliga a camada `NOINK` = 3, e a cena recebe `overrideMaterial` = um shader que grava a normal em espaço de visão.
     - O alvo é HalfFloat, sem MSAA, com textura de profundidade. O mapa de sombras não é refeito (`templates/bridge/ink.ts:29`, `templates/bridge/ink.ts:62-91`, `templates/bridge/ink.ts:247-251`, `templates/bridge/ink.ts:332-345`).
     - Planos com recorte por alpha (como placa e relógio) mantêm o recorte copiado do material original (`templates/bridge/ink.ts:265-275`).
  2. **Máscara em tela cheia.** São 4 direções (x, y e as 2 diagonais), com passos r = 1…9 px (RMAX 9) (`templates/bridge/ink.ts:124-126`, `templates/bridge/ink.ts:163-177`).
     - **Profundidade:** s = (1/z₁ + 1/z₂ − 2/z₀)/(1/z₀), a 2ª diferença de 1/z, que dá zero em qualquer plano e por isso não gera linha falsa em ângulo rasante. Força eD = smoothstep(0,01; 0,03; −s) × cobertura. Só o lado PERTO do salto recebe tinta (`templates/bridge/ink.ts:171-173`).
     - **Vinco:** acontece quando o ângulo entre a normal do pixel e a de um vizinho na mesma profundidade (|Δz| < 1 % de z) passa de 35° (início) até 50° (força total). Em vinco côncavo, a força cai para × 0,7 (`templates/bridge/ink.ts:133-139`).
     - **Largura da linha:** w = mix(5,1; 3,3; t) × altura/1920, com t = log(z/6)/log(90/6) (`templates/bridge/ink.ts:156-157`). O vinco tem meia-largura 0,5·w·0,8 (`templates/bridge/ink.ts:158`).
     - **Cobertura contínua** clamp(w + 0,5 − d; 0; 1): a largura não "pula" quando a câmera anda, e o antisserrilhado já vem embutido (`templates/bridge/ink.ts:166-168`).
     - **Opacidade** = 1,0 × mix(1; 0,95; t) × (1 − smoothstep(150; 450; z)) (`templates/bridge/ink.ts:179`).
     - Não há tinta onde o buffer principal tem algo mais perto que o mundo, como os personagens (`templates/bridge/ink.ts:146-154`).
  3. **Composição.**
     - Filtro tenda 3×3 (pesos 1-2-1) faz o antisserrilhado (`templates/bridge/ink.ts:197-199`).
     - A mistura é feita em gama 2,2, "como o Canvas2D". Uma mistura linear deixava a linha ~30 % mais fina (`templates/bridge/ink.ts:203-210`).
     - Depois de 60 m, a tinta puxa 0,3 da cor da névoa (`templates/bridge/ink.ts:180-182`, `templates/bridge/ink.ts:286`, `templates/bridge/ink.ts:291`).
  4. **Cópia de volta** no buffer de entrada, mantendo a profundidade do compositor. O passe roda ANTES do desfoque (`templates/bridge/ink.ts:357-365`; `templates/bridge/Bridge.tsx:5`).
  5. **Rede de segurança:** `noInkFallback` põe na camada NOINK todo sprite, cartão com recorte ou objeto que não grava profundidade, a cada quadro (`templates/bridge/ink.ts:378-393`; `templates/bridge/Bridge.tsx:92`).
- **Ferramentas e dependências:** three (≥ r154, inferido) e `postprocessing`. Exige WebGL2 (`templates/bridge/ink.ts:124-129`).
- **LOCAL_GPT:** nada pago.
- **Regras medidas** — valores ativos em `DEF` (`templates/bridge/ink.ts:49-56`):

  | Parâmetro | Valor |
  |---|---|
  | cor / força | #030303 / 1,0 |
  | largura | 5,1 px a 6 m → 3,3 px a 90 m (em 1080×1920) |
  | creaseScale | 0,8 |
  | depthLo/Hi | 0,01/0,03 |
  | angleLo/Hi | 35°/50° |
  | concaveGain | 0,7 |
  | farOpacity | 0,95 |
  | some entre | 150 → 450 m |
  | névoa na tinta | 0,3 a partir de 60 m |

  Os personagens não entram neste passe: têm contorno próprio, #241726 (`templates/bridge/toon.ts:6`).
- **Roteiro / Áudio:** não se aplica (ver ficha 1).
- **QA automático:** `debug = 1` mostra a máscara, `debug = 2` mostra as normais (`templates/bridge/ink.ts:201-202`, `templates/bridge/ink.ts:222-223`).
- **Melhor para / Pior para** (**Avaliação**, critério: o tipo de geometria que gera borda limpa):
  - Melhor para qualquer cena 3D que precise parecer desenho (A, B low-poly toon, mapas 3D). Por ser pós, não depende do modelo.
  - Pior para geometria com normais facetadas: cada face vira um vinco. Por isso o `build.ts` troca as árvores facetadas por esferas lisas (`templates/bridge/build.ts:257-260`).
  - Pior também para tufos de grama, que viram "caixas verdes" (`templates/bridge/build.ts:694`).
- **Custo:** um render extra da cena, mais uma máscara com até 4 × 9 × 2 amostras de profundidade e normais por pixel, mais composição e cópia. Não medido; **Avaliação:** junto com a lente, é dos passes mais caros.
- **Código reaproveitável:** `templates/bridge/ink.ts` (inteiro: `InkPass`, `NOINK`, `noInkFallback`, ajuste ao vivo por `set()` em `templates/bridge/ink.ts:299-309`) · three + `postprocessing` · MIT.
- **Armadilhas e lições:**
  - Nanquim no MESMO EffectPass do desfoque é sobrescrito. Por isso ele é um `Pass` próprio, rodando antes (`templates/bridge/ink.ts:20-22`; `SKILL.md:146`).
  - **Comentário desatualizado:** o cabeçalho (`templates/bridge/ink.ts:14-17`) e a medição de `templates/bridge/ink.ts:24` (3,4→2,2 px, vinco 0,64, opacidade 0,75, ~50°) são da versão anterior. Valem os valores de `DEF`.
  - **Divergência proposital:** a referência mede ~3 px quase constantes (`SKILL.md:108`), mas o final ficou 1,5× mais grosso, a pedido do revisor (`templates/bridge/ink.ts:4`, `templates/bridge/ink.ts:50-51`).

#### Ficha 3: Luz em dois tons, sol relativo à câmera e inversão do tone map
- **Família:** A, B · **Fonte:** `templates/bridge/shade.ts`, `templates/bridge/lights.ts`, `templates/bridge/world.ts:115-146` e `templates/bridge/world.ts:328-397`
- **Como reconhecer:** cada superfície tem só dois estados: "aceso" quente e "sombra" azul-violeta, com transição curta entre eles. As sombras projetadas são nítidas. Céu, névoa e rio saem exatamente na cor medida.
- **Motor:** three.js, com patch `onBeforeCompile` em materiais Lambert/Phong · **HyperFrames:** roda. É preciso fixar a versão do three, porque o patch lança erro se o shader mudar (`templates/bridge/shade.ts:25`).
- **Pipeline (algoritmo):**
  1. **Dois tons** (`templates/bridge/shade.ts:27-43`):
     - sunTerm = visibilidade da sombra × smoothstep(0; uTerm; N·L);
     - aceso = uLitCol × mix(1; N·L; 0,35);
     - skyK = mix(uSideK; 1; 0,5 + 0,5·N·cima);
     - o albedo é ressaturado por uSat em volta da luminância Rec.709;
     - difusa = alb × (mix(uShadeCol; aceso; sunTerm) × skyK + bounce) + uShadeLift × LIFT_K × (1 − sunTerm);
     - a luz indireta é zerada.
  2. **"Rampa":** NÃO existe textura de rampa. A rampa é um smoothstep de largura `term`: 0,2 de dia e 0,07 no dourado (`templates/bridge/lights.ts:18`, `templates/bridge/lights.ts:27`). Ferro, aço e corrente usam LIFT_K 0,15 (`templates/bridge/world.ts:165-166`, `templates/bridge/world.ts:276`).
  3. **Visibilidade do sol:** é capturada dentro do laço de luz do próprio three. Uma substituição de texto no chunk `lights_fragment_begin` guarda a sombra do sol em `sunVis` (`templates/bridge/shade.ts:19-25`).
  4. **Sol relativo à câmera e congelado por plano:**
     - o código tira a média da direção de olhar da câmera ao longo do plano, a cada 3 q;
     - gira essa direção `az` graus para a direita da tela e a eleva `el` graus (`templates/bridge/world.ts:328-344`);
     - exceções por plano: plano 2 com az 120; 11 com −70/8; 12 com −30/18 (`templates/bridge/world.ts:65-67`).
  5. **Sombras** (`templates/bridge/world.ts:141-143`, `templates/bridge/world.ts:361-366`):
     - DirectionalLight com mapa de 4096²;
     - caixa ±Rr, com Rr = clamp(1,15 × distância + 7; 12; 95), no mínimo 30 no dourado;
     - near 20, far 480; sol a 220 m do ponto de foco;
     - bias −0,00025/−0,0006 e normalBias 0,015/0,03 × Rr/12 (`templates/bridge/lights.ts:23`, `templates/bridge/lights.ts:32`).
  6. **`untone()`:** 60 iterações que acham o valor linear que o tone map PBR Neutral transforma na cor-alvo (ombro 0,76, dessaturação 0,15). Assim céu, névoa e rio saem na cor medida (`templates/bridge/shade.ts:59-77`; `templates/bridge/world.ts:374`, `templates/bridge/world.ts:378`, `templates/bridge/world.ts:395-396`).
  7. **Céu:** esfera de raio 1100 m com 5 paradas de cor por elevação, misturadas por smoothstep (`templates/bridge/world.ts:118-134`).
  8. **Névoa:** linear, com a cor do horizonte (`templates/bridge/world.ts:378`).
  9. **Sol visível** (só no dourado):
     - disco com 1,7° de raio angular e cor HDR (6,0; 4,4; 2,4), que alimenta o bloom;
     - halo aditivo de 24° (`templates/bridge/world.ts:135-139`, `templates/bridge/world.ts:380-387`).
  10. **Personagens:**
      - sempre ganham uma sombra de contato multiplicativa;
      - de dia, ganham também uma "cauda" de sombra para longe do sol, com comprimento clamp(1,6/tan(el); 0,5; 2,4) m;
      - no dourado, o cartão projeta sombra de verdade (`templates/bridge/cast.ts:203-222`; `templates/bridge/lights.ts:20`, `templates/bridge/lights.ts:29`).
- **Ferramentas:** só three.
- **LOCAL_GPT:** nada pago.
- **Regras medidas** (`templates/bridge/lights.ts:16-33`, `templates/bridge/lights.ts:45-62`):

  | Preset | sol az/el | aceso (lit) | sombra (shade) | lift | sideK | céu topo → horizonte | névoa | saturação |
  |---|---|---|---|---|---|---|---|---|
  | dia | 75°/48° | [1,58; 1,5; 1,33] | [0,30; 0,29; 0,36] | [0,05; 0,06; 0,11] | 0,84 | paradas #b8d0ec → #3373cc a 0/3/8/16/40° | #b8d0ec, 25 → 300 m | 1,08 |
  | dourado | 6°/7° (contraluz) | [1,5; 0,68; 0,24] | [0,15; 0,15; 0,30] | [0,04; 0,06; 0,17] | 0,82 | paradas #ffc47c → #8a6f8a a 0/4/10/20/40° | #efb489, 50 → 380 m | 1,1 |

  Rio de dia: perto #22a7b6, meio #167fb2, longe #1a5596. No dourado: #1e3a6e / #355f96 / #d4a48e (`templates/bridge/lights.ts:49`, `templates/bridge/lights.ts:58`).
- **Roteiro / Áudio:** não se aplica.
- **QA automático:** nenhum específico.
- **Melhor para / Pior para** (**Avaliação**, critério: o look que a técnica produz):
  - Melhor para qualquer cena 3D com cara de livro ilustrado (A, B).
  - Pior para fotorrealismo (K) e para cenas noturnas com muitas luzes: há um único sol que projeta sombra, e a indireta é zerada.
- **Custo:** baixo. É um patch por material e uma sombra de 4096².
- **Código reaproveitável:** `templates/bridge/shade.ts` (`twoTone`, `untone`, `LFB`, `TONE`, `CHAR`) + `templates/bridge/lights.ts` (presets) + `World.shotSun` (`templates/bridge/world.ts:328-344`) · three · MIT.
- **Armadilhas e lições:**
  - Albedo neutro fica lilás na sombra violeta (ficha 1, item 5).
  - A névoa inicial `new THREE.Fog("#bccbec", 25, 420)` (`templates/bridge/world.ts:98`) é sobrescrita a cada quadro pelo preset (`templates/bridge/world.ts:378`).
  - **Contradição:** os alvos medidos na referência (dia 25 → 420 m, dourado 20 → 360 m, `SKILL.md:115`) não são os valores implementados (25 → 300 e 50 → 380).

#### Ficha 4: Personagens-cartão desenhados por código (`toon.ts` + `cast.ts` + `cardshade.ts`)
- **Família:** A (o desenho em si também serve a C) · **Fonte:** `templates/bridge/toon.ts`, `templates/bridge/cast.ts`, `templates/bridge/cardshade.ts`
- **Como reconhecer:**
  - Cabeça "feijão" (uma superelipse), tronco também em feijão e membros de traço único, com a mão representada por um ponto de tinta.
  - Contorno ameixa mais grosso do lado oposto à luz.
  - Olhos de pálpebra baixa, sem brilho; sem blush.
  - O cartão gira só no eixo vertical para encarar a câmera e recebe a luz da cena: um lado mais escuro, puxado para lavanda, e no dourado um aro quente por dentro da borda.
- **Motor:** Canvas2D para o desenho, three.js para o cartão · **HyperFrames:** roda (Canvas2D e three são nativos do navegador).
- **Pipeline (algoritmo):**
  1. **Espaço de desenho:** 600×1000 unidades, com a sola em y = 975 (`templates/bridge/toon.ts:5`, `templates/bridge/toon.ts:452`). 1000 unidades = 2,16 m, e o plano do corpo fica com a sola na origem (`templates/bridge/cast.ts:61-63`).
  2. **Cabeça** (`templates/bridge/toon.ts:198-222`):
     - superelipse com expoente 1,75 no topo e 2,3 no queixo;
     - forma de ovo −0,12 (queixo mais estreito), saliência de 6–10 % para o lado em que olha;
     - rotação ±4°, ruído 0,008;
     - a = 118 e b = a × (0,94 ± 0,04).
     Cada personagem tem semente própria, e há 7 formatos de cabeça (`templates/bridge/cast.ts:127-128`).
  3. **Proporções:** altura = (1 + tronco + pernas) × altura da cabeça (HH) (`templates/bridge/toon.ts:429-433`, `templates/bridge/toon.ts:452`):
     - adulto: tronco 1,1, pernas 1,4 → 3,5 HH;
     - robusto: 1,15 / 1,32;
     - criança: 0,85 / 1,0, com cabeça a = 112.
     As espessuras usam u = 1 % da largura da cabeça: pernas 5,8u, pés 7,5u, braços 5,2u, mão 5,5u (`templates/bridge/toon.ts:459`, `templates/bridge/toon.ts:533`).
  4. **Contorno grosso-fino:** w(θ) = w₀ · (1 + 0,45 · cos(θ − θ_grosso)), com θ_grosso = atan2(−sen(luz) + 0,8; −cos(luz)), ou seja, longe da luz e puxado para o chão.
     - w₀ = 5u, e a cor é #241726 (`templates/bridge/toon.ts:6`, `templates/bridge/toon.ts:144-161`, `templates/bridge/toon.ts:224-225`, `templates/bridge/toon.ts:457`).
     - A luz-padrão vem de −120° (`templates/bridge/toon.ts:226`).
  5. **Sombra pintada no próprio desenho:**
     - pele: gradiente radial deslocado 0,45 R em direção à luz, liso até 1,05/1,25 do raio e depois passando à cor de sombra (`templates/bridge/toon.ts:122-132`);
     - roupa: gradiente linear liso nos primeiros 22 % (`templates/bridge/toon.ts:133-143`);
     - razão sombra/luz: pele [0,96; 0,86; 0,84], pano [0,64; 0,66; 0,74], feltro [0,62; 0,62; 0,70] (`templates/bridge/toon.ts:12-14`).
  6. **Rosto:** 14 expressões (neutral, stern, grin, laugh, whistle, nervous, shock, relief, relief_open, dazed, pained, smile, smile_closed, lick), combinando 10 tipos de olho e 12 de boca (`templates/bridge/toon.ts:228-249`).
     - Olhos a 26u um do outro, sobrancelhas 20u acima (17u com aba de chapéu) e boca 20u abaixo, tudo deslocado para o lado em que o personagem olha (`templates/bridge/toon.ts:306-320`).
  7. **Animação de frente** (`templates/bridge/toon.ts:453-454`, `templates/bridge/toon.ts:494`):
     - marcha: o corpo sobe e desce 2,5 % da altura (5 % de pico a pico), mais baixo no contato do pé, e balança 1,6°;
     - passeio: 1,5 % e 1,0°.
  8. **Animação de lado** (`templates/bridge/toon.ts:638-652`; IK de 2 ossos em `templates/bridge/toon.ts:615-620`):
     - passo de 370u (0,8 m) × encurtamento da vista;
     - o pé de apoio fica plantado e desliza para trás exatamente na velocidade da caminhada;
     - o pé no ar segue uma cicloide, saindo e pousando com velocidade zero;
     - o corpo inclina 4 + 3·cos, ou seja 1–7°.
     A vista de lado entra quando o cosseno entre o rumo da caminhada e a câmera fica abaixo de 0,57 (`templates/bridge/cast.ts:161-166`).
  9. **Iluminação do cartão — `cardShade`** (`templates/bridge/cardshade.ts:12-15`, `templates/bridge/cardshade.ts:19-59`, `templates/bridge/cardshade.ts:64`):
     - a cor da luz entra com peso 0,55, normalizada pela luminância^0,7 para a pele ter o mesmo valor de dia e no dourado;
     - na sombra o cartão não escurece abaixo de 0,86–0,88;
     - gradiente lateral: na cabeça, charGrad × 5,5 (no máximo 0,4); no tronco, bodyGrad × 1,6. O lado oposto ao sol puxa para lavanda;
     - ganho final 1,03.
  10. **Aro interno dourado:**
      - cerca de 2 px na largura de 1080, só na borda voltada para o sol;
      - só em pele e tronco (pula chapéus, pernas e fuzis);
      - cor (0,95; 0,52; 0,16), e só quando a luz é quente (`templates/bridge/cardshade.ts:38-55`).
  11. **Pool de canvas:**
      - uma textura para cada desenho distinto. A chave é o JSON das opções, com números quantizados em 1/120 (`templates/bridge/cast.ts:19-57`, `templates/bridge/cast.ts:122`, `templates/bridge/cast.ts:186`);
      - a direção da luz no desenho é arredondada a passos de 45°, para economizar texturas (`templates/bridge/cast.ts:155-159`);
      - a resolução depende da distância: abaixo de 3,2 m, 1800×3000; abaixo de 6,5 m, 1080×1800; abaixo de 16 m, 480×800; acima disso, 240×400. Os tamanhos são pensados para o final 1440×2560 (`templates/bridge/cast.ts:129-131`).
  12. **Piscadas** (`templates/bridge/cast.ts:171-185`):
      - 4 q: meia, fechada, fechada, meia;
      - intervalo de 15 a 69 q (0,5–2,3 s) por personagem;
      - uma piscada esconde cada troca de expressão.
  13. **Efeitos desenhados** (`templates/bridge/toon.ts:748-909`): notas musicais, estrela de impacto, coroa de splash, estrelinhas de tontura, risquinhos de rangido, anéis d'água, placa-pictograma, sombras, prancha e tambor.
- **Ferramentas:** Canvas2D (navegador) + three.
- **LOCAL_GPT:** nada pago. Os personagens são vetores gerados por código, sem imagem do ChatGPT.
- **Regras medidas:**
  - 3,5 alturas de cabeça; cabeça com altura/largura de 0,94.
  - Contorno de 5u com variação de ±45 %.
  - Piscada de 4 q a cada 0,5–2,3 s; reação 2 q antes da palavra.
  - Multidão: 74 soldados em 4 filas, com 1,3 m entre fileiras (`templates/bridge/story.ts:9-11`).
- **Roteiro:** as expressões são trocadas por tempo de fala, escrito no código (ex.: `exprMarch`, `templates/bridge/cast.ts:227-239`; `SWAPS` em `templates/bridge/cast.ts:174`).
- **Áudio:** não se aplica.
- **QA automático:** não há teste automático de personagem. As regras de legibilidade estão nos comentários (ficha 1, item 12).
- **Melhor para / Pior para** (**Avaliação**, critério: o que a API `Pen` + `bodyFront`/`bodySide` já desenha):
  - Melhor para gente de época, multidões em movimento sincronizado e humor de reação.
  - Pior para bichos (personagens não humanos), roupas muito diferentes ou ações complexas com as mãos. Cada novidade é código Canvas2D novo. Os figurinos atuais são soldado, oficial, criança, pai e mãe, e populares (`templates/bridge/toon.ts:53-70`).
- **Custo:** médio. A API de desenho é genérica, mas figurinos, papéis e marcações de tempo são específicos da história (`templates/bridge/cast.ts:224-453`).
- **Código reaproveitável:**
  - `templates/bridge/toon.ts`: `Pen`, `blobPts`, `headBlob`, `inkRing`, `shadedFill`, `gradFill`, `bodyFront`, `bodySide`, `FACE` e os efeitos;
  - `templates/bridge/cast.ts`: `Pool`, `tier`, `light2D`, `viewOf`, `lidAt`, `blob`;
  - `templates/bridge/cardshade.ts`: `cardShade`, `blobMaterial`.
  Dependências: three e Canvas2D · Licença MIT.
- **Armadilhas e lições:**
  - Aro dourado feito como cópia deslocada do contorno transformava todo chapéu numa moldura. Conserto: só o aro interno (`templates/bridge/cardshade.ts:40-42`; `SKILL.md:164`).
  - Com mipmaps, a sombra de contato vista de raspão se misturava ao branco em volta e sumia. Conserto: sem mipmaps (`templates/bridge/cast.ts:104-105`).
  - Código morto: `fxPuff`, `fxCloud` e `fxBlob` (`templates/bridge/toon.ts:790`, `templates/bridge/toon.ts:855`, `templates/bridge/toon.ts:902`). `fxBlob` é importado em `templates/bridge/cast.ts:8`, mas nunca chamado (grep).
  - Linha morta: `templates/bridge/world.ts:434` ainda trata do cartão "emissivo legado", que o `cardShade` já zera (`templates/bridge/cardshade.ts:68`).

#### Ficha 5: Texturas "pintadas à mão" procedurais (`paint.ts`)
- **Família:** A, B · **Fonte:** `templates/bridge/paint.ts`, mais a vegetação e o estandarte em `templates/bridge/build.ts:257-422`
- **Como reconhecer:**
  - Tábuas com veios longos e juntas quase pretas.
  - Pedras com chanfro claro em cima e sombra embaixo; telhas sem contorno.
  - Grama com manchas largas e tufos esparsos.
  - Fachadas com venezianas e vidro azul-violeta com dois reflexos diagonais.
  - Árvores feitas de "bolas" lisas; nada fotográfico.
- **Motor:** Canvas2D → `THREE.CanvasTexture` em sRGB, anisotropia 8, com repetição (`templates/bridge/paint.ts:9-23`) · **HyperFrames:** roda.
- **Pipeline (algoritmo):**
  1. **Gerador aleatório com semente:** a semente vem da chave da textura, e a textura fica em cache pela chave. Resultado determinístico (`templates/bridge/paint.ts:5-8`, `templates/bridge/paint.ts:15`).
  2. **Repetição sem costura:** toda marca que atravessa a borda é desenhada de novo do outro lado (`wrapX`/`wrap2`, `templates/bridge/paint.ts:213-225`).
  3. **Variação por peça** contra a repetição visível: ±10 % de luminosidade, ±5° de matiz, ±15 % de saturação (`jit`, `templates/bridge/paint.ts:31-38`).
     - Nos tijolos, a variação é de ±24 %, com 1 em cada 8 escuro e 1 em cada 10 desbotado (`templates/bridge/paint.ts:124-129`).
  4. **Pintores HD:**

     | Textura | Tamanho e escala | O que tem | Prova |
     |---|---|---|---|
     | `planksHD` (tábuas) | 2048 px = 2 m (1024 texels/m) | 8 tábuas de 0,25 m; junta de 12 px #1c0c05 + aro de 3 px; 18 veios + 4 linhas de figura por tábua; nó em ~35 % | `templates/bridge/paint.ts:264-316` |
     | `beamHD` (vigas) | 1024×512 = 3 m × 1 m | 7 vigas de 0,143 m | `templates/bridge/paint.ts:318-340` |
     | `stoneHD` (pedra) | 1024 ou 2048 px | fiadas de 128 px, junta de 7 px, 16 pintas por bloco, rachadura em 15 %, sujeira e escorridos | `templates/bridge/paint.ts:358-415` |
     | `cobbleHD` (paralelepípedo) | 2048 px = 8 m (repetição 0,5) | 48 fiadas, junta de 5 px, 40 manchas, 260 pedrinhas | `templates/bridge/paint.ts:420-464` |
     | `roofHD` (telhado) | 1024 = 4 m | fiada de 64 px; telha de 77 px (ardósia 52); junta fina, sem nanquim | `templates/bridge/paint.ts:466-493` |
     | `grassHD` (grama) | 1024 = 4 m | 16 manchas, 1400 tufos (~90/m²), 12 flores | `templates/bridge/paint.ts:495-520` |
     | `facadeHD` (fachada) | 72 px/m (máx. 2048) | janelas em grade de 2,2 m, andares de 2,8 m; vidro #8d9cdb → #5761a8; cortina em 35 % das janelas | `templates/bridge/paint.ts:525-620` |
     | `waterMarks` (marcas d'água) | 1024 = 8 m, textura de DADOS (R crista, G cavado, B reflexo) | 28 cristas/5 reflexos perto; 220/30 longe | `templates/bridge/paint.ts:622-658` |
     | `cloudHD` (nuvem) | 1024×512 | 3 camadas com blur de 6/8/10 px; base plana | `templates/bridge/paint.ts:660-692` |

  5. **Vegetação:** as árvores e arbustos facetados da Kenney são trocados por grupos de esferas lisas ("lobos"), com textura de folha. Tipos: redonda, gorda, alta, cone, arbusto e cerca viva arredondada. O sol em dois tons dá a cada lobo um topo aceso e uma "barriga" fria (`templates/bridge/build.ts:257-366`).
  6. **Estandarte:** pano com dobras de verdade na geometria (período de 0,27 m), barra em rabo de andorinha e textura de dobras em fase com a geometria (`templates/bridge/build.ts:368-422`).
- **Ferramentas:** Canvas2D + three.
- **LOCAL_GPT:** nada pago. É o substituto local para "textura feita por IA".
- **Regras medidas:** os alvos de cor estão nos comentários. Por exemplo, tábuas ocre com Lab L 61–69 e C* 31–35, que viram ~C* 45 na tela depois do grade (`templates/bridge/paint.ts:271-274`); vidro de referência #6670b0 (`templates/bridge/paint.ts:600`).
- **Roteiro / Áudio / QA:** não se aplica.
- **Melhor para / Pior para** (**Avaliação**, critério: os materiais que já existem prontos):
  - Melhor para vilas, cidades antigas, natureza e madeira.
  - Pior para materiais modernos (vidro, metal polido, plástico) e interiores. Não há pintor de interior.
- **Custo:** baixo para reaproveitar. Textura 2048² em Canvas2D: tempo de geração não medido; vai para cache.
- **Código reaproveitável:**
  - `templates/bridge/paint.ts`: `ctex`, `rng`, `jit`, `wrapX`, `wrap2`, `blotch`, `grain`, `nail` e os pintores HD;
  - `templates/bridge/build.ts`: `addVeg`, `hedgeGeo`, `bannerProp`.
  Dependências: three · Licença MIT.
- **Armadilhas e lições:**
  - Tijolos, paralelepípedos e blocos repetidos → `jit` (`templates/bridge/paint.ts:31-32`).
  - Cinzas neutros ficam lilás na sombra → paletas quentes (`templates/bridge/paint.ts:346-348`).
  - O grade puxou o tabuleiro para "limão" → albedos ocre (`templates/bridge/paint.ts:272-274`).
  - **Comentário errado:** `facadeHD` diz "96 px/m" (`templates/bridge/paint.ts:522`), mas o código usa no máximo 72 px/m (`templates/bridge/paint.ts:526`).
  - **Código morto** (grep): `grass`, `cobble`, `stone`, `planks`, `water`, `roof`, `chainTex` e `facade` (`templates/bridge/paint.ts:40-205`) não são usados. Só `beam`, `bed` e `brick` (desta parte antiga) continuam em uso (`templates/bridge/world.ts:167-168`; `templates/bridge/build.ts:511`, `templates/bridge/build.ts:647`).

#### Ficha 6: Desfoque de lente fina + bloom (grão desligado)
- **Família:** A, B, K · **Fonte:** `templates/bridge/lensblur.ts`, `templates/bridge/Bridge.tsx:29-38` e `templates/bridge/Bridge.tsx:93-98`, `templates/bridge/story.ts:290-327`
- **Como reconhecer:**
  - Fundo macio nos closes e médios, com o personagem de borda nítida.
  - Objetos de primeiro plano desfocados que "vazam" por cima do fundo.
  - Só o sol brilha (bloom); os planos abertos ficam nítidos.
- **Motor:** `postprocessing` (Effect com DEPTH e CONVOLUTION) · **HyperFrames:** roda.
- **Pipeline (algoritmo):**
  1. **Raio do círculo de confusão** (o tamanho do borrão, em px a 1080×1920): CoC = cInf × (1 − foco/d).
     - À frente do plano de foco, é multiplicado por 1,2. O limite é 24 px, e tudo é escalado por altura/1920 (`templates/bridge/lensblur.ts:23-27`, `templates/bridge/lensblur.ts:32`; `templates/bridge/Bridge.tsx:72`).
  2. **Passe "pre":** 16 amostras sobre 0,287 × CoC.
  3. **Passe "main":** 64 amostras num disco de Vogel (ângulo áureo 2,39996) sobre 0,958 × CoC, mais 32 amostras de primeiro plano. Juntos, os dois passes somam ~1024 amostras efetivas, num padrão fixo: sem ruído e sem cintilação entre quadros (`templates/bridge/lensblur.ts:5-11`, `templates/bridge/lensblur.ts:21`, `templates/bridge/lensblur.ts:38-66`, `templates/bridge/lensblur.ts:70-72`).
  4. **Oclusão** (`templates/bridge/lensblur.ts:9-11`, `templates/bridge/lensblur.ts:44-45`, `templates/bridge/lensblur.ts:59`):
     - uma amostra só conta se o próprio CoC alcança o pixel;
     - o fundo nunca se espalha sobre um pixel mais perto;
     - o primeiro plano só aceita o que está à frente.
  5. **Foco:** distância ao longo do eixo da câmera até o ponto de foco (olhos, botas ou um ponto fixo), com mínimo de 0,3 m (`templates/bridge/Bridge.tsx:93-98`; `templates/bridge/story.ts:297-298`).
  6. **Tabela por batida:** `DOF` define cInf de 0 a 16 em cada trecho. Entradas com `dur` fazem rampa linear junto com o deslize de câmera (`templates/bridge/story.ts:296-327`).
  7. **Bloom** (`templates/bridge/Bridge.tsx:29-38`):
     - limiar 1,0 (só valores HDR), intensidade 0,5, suavização 0,2;
     - mipmap com 6 níveis, raio 0,6, mistura ADD;
     - a cadeia MIP é presa em 540×960, então o brilho mantém o tamanho relativo em qualquer resolução (queda a 1/e em ~30 px a 1080p).
  8. **Grão:**
     - hash PCG com semente = número do quadro; desvio de 2,5 %, célula de 1,5 px; menos grão no preto e no branco;
     - **desligado por padrão** (`templates/bridge/lensblur.ts:106-128`; `templates/bridge/Bridge.tsx:27`, `templates/bridge/Bridge.tsx:76`, `templates/bridge/Bridge.tsx:100`).
- **Ferramentas:** `postprocessing` + three (WebGL2).
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**
  - **Valores de cInf por tipo de plano** (`templates/bridge/story.ts:299-321`):
    - gancho e rio: 15–16;
    - closes: 12–14;
    - médios: 10–12;
    - parque: 7;
    - balanço dourado: 5;
    - abertos, aéreos e multidão: 0.
  - **Cobertura** (cálculo meu, aplicando `dofAt` de `templates/bridge/story.ts:322-327` aos 2025 quadros):
    - desfoque ativo (cInf ≥ 0,25, abaixo disso o shader não faz nada, `templates/bridge/lensblur.ts:31`): 1174 q = **58,0 %**;
    - cInf ≥ 10 px: 794 q = **39,2 %**.
    - Na referência medida, o desfoque aparece em "about 1/3 of screen time" (`SKILL.md:113`). O comentário do código fala em "~1/3 of shots", isto é, de planos (`templates/bridge/story.ts:292`). Em tempo de tela, o short usa quase o dobro: 58 %.
- **Roteiro:** o desfoque marca a batida. Planos abertos e de estabelecimento ficam nítidos; closes em rostos e insertos (o parafuso) desfocam o fundo.
- **Áudio / QA:** não se aplica.
- **Melhor para / Pior para** (**Avaliação**, critério: separação figura/fundo):
  - Melhor para closes e médios de personagem e para insertos de objeto.
  - Pior para planos com muito texto ou dados, que precisam de leitura nítida.
- **Custo:** 16 + 64 + 32 amostras de profundidade e cor por pixel quando cInf > 0. Com cInf < 0,25 o passe sai cedo e não custa nada (`templates/bridge/lensblur.ts:31`).
- **Código reaproveitável:** `templates/bridge/lensblur.ts` (`LensBlur`, `LensBlurEffect`, `GrainEffect`) + `makeBloom` (`templates/bridge/Bridge.tsx:32-38`) + `dofAt`/`focusAt` (`templates/bridge/story.ts:322-332`) · `postprocessing`, three · MIT.
- **Armadilhas e lições:**
  - Grão de 2,5 % fez o 2K saltar de ~250 MB para 910 MB (`SKILL.md:154`; `templates/bridge/Bridge.tsx:76`). Por isso fica desligado.
  - O desfoque usa a profundidade do compositor, e é por isso que o nanquim devolve só a cor e mantém a profundidade intacta (`templates/bridge/ink.ts:244`, `templates/bridge/ink.ts:357`).

#### Ficha 7: Color grade paramétrico (`GradeEffect`)
- **Família:** A (transversal: serve a qualquer família) · **Fonte:** `templates/bridge/grade.ts`
- **Como reconhecer:** curva em S suave, médios um pouco mais claros, leve violeta nas sombras e vinheta discreta (12–20 %).
- **Motor:** `postprocessing` Effect · **HyperFrames:** roda (é shader GLSL puro).
- **Pipeline (algoritmo)** (`templates/bridge/grade.ts:7-14`, `templates/bridge/grade.ts:18-65`):
  1. A entrada chega linear e já tone-mapeada; é convertida para sRGB.
  2. **Curva RGB:** Hermite monotônica com 7 nós em x = 0; 0,1; 0,25; 0,5; 0,75; 0,9; 1. As tangentes seguem Fritsch–Carlson, um método que impede a curva de ondular (`templates/bridge/grade.ts:35-47`, `templates/bridge/grade.ts:73-85`).
  3. **Saturação em 3 zonas** em volta da luminância Y′ (pesos Rec.709):
     - peso de sombra wS = 1 − smoothstep(0; 0,55; Y′);
     - peso de altas wH = smoothstep(0,45; 1; Y′) (`templates/bridge/grade.ts:52-58`).
  4. **Tint em 3 vias:** deslocamentos (Cb, Cr) que não mexem na luminância, em sombras, médios e altas (`templates/bridge/grade.ts:59`, `templates/bridge/grade.ts:67-71`).
  5. **Vinheta:** × (1 − k · smoothstep(r₀; 1; r)), com r elíptico e cantos = 1 (`templates/bridge/grade.ts:60-62`).
  6. Volta para linear. `amount` mistura o resultado com a entrada (`templates/bridge/grade.ts:64`).
- **Ferramentas:** `postprocessing` + three.
- **LOCAL_GPT:** nada pago.
- **Regras medidas** — presets **ativos** (`templates/bridge/grade.ts:157-169`):

  | Preset | Nós da curva (`ky`) | Saturação sombra/médio/alta | Tint sombra (Cb, Cr) | Tint alta (Cb, Cr) | Vinheta k / r₀ |
  |---|---|---|---|---|---|
  | dia (`GRADE_DAY2`) | `[0, .1, .28, .6, .835, .945, 1]` | 1,0 / 1,05 / 1,0 | (0,01; 0,002) | (0,006; 0) | 0,12 / 0,45 |
  | dourado (`GRADE_GOLDEN2`) | `[0, .09, .245, .54, .8, .93, 1]` | 1,0 / 1,12 / 1,15 | (0,02; 0,002) | (−0,012; 0,006) | 0,2 / 0,4 |

  - Força 1 nos dois (`templates/bridge/grade.ts:173`).
  - O grade é o último passe, depois do tone map Neutral (`templates/bridge/grade.ts:7`; `templates/bridge/Bridge.tsx:85-86`).
  - O preset só é trocado quando a luz do plano muda (`templates/bridge/grade.ts:174-179`).
  - Alvos citados: mediana de Y′ ~0,57 no dia e ~0,52 no dourado (`templates/bridge/grade.ts:155`, `templates/bridge/grade.ts:171`).
- **Roteiro / Áudio:** não se aplica.
- **QA automático:** nenhum aqui. O `short_qa.py` mede média, p2, p98 e saturação por plano, mas não compara com os alvos (ficha 11).
- **Melhor para / Pior para** (**Avaliação**, critério: é um grade genérico):
  - Melhor para dar uma cor única a qualquer família, com um preset por luz.
  - Pior para looks com troca de matiz forte: não há rotação de matiz nem LUT 3D.
- **Custo:** muito baixo (um passe).
- **Código reaproveitável:** `templates/bridge/grade.ts` (`GradeEffect`, `monoTangents`, `tintRGB`, `gradeFor`) · `postprocessing`, three · MIT. Para vídeo comum, o mesmo GLSL serve como filtro de canvas.
- **Armadilhas e lições — contradições internas:**
  - Os presets "ajustados" `GRADE_DAY`/`GRADE_GOLDEN` (`templates/bridge/grade.ts:95-112`) estão sem uso.
  - O comentário de `templates/bridge/grade.ts:3-5` ("vão corrigir demais depois da luz") está velho.
  - O comentário de força (`templates/bridge/grade.ts:170-172`) recomenda 0,65/0,45, mas o valor é 1/1 (`templates/bridge/grade.ts:173`).
  - As ferramentas de ajuste citadas (`scripts/grade.py`, `fit2.py`, `emit_ts.py`, em `templates/bridge/grade.ts:9`, `templates/bridge/grade.ts:73`, `templates/bridge/grade.ts:94`) não estão no repositório.

#### Ficha 8: Gramática de câmera e linha do tempo (`story.ts`)
- **Família:** A (transversal a qualquer cena 3D: B, K) · **Fonte:** `templates/bridge/story.ts`
- **Como reconhecer:**
  - Câmera que sempre desliza, com entrada e saída simétricas.
  - Corte seco nos saltos grandes e tremida de 7 q nos impactos.
  - Inclinação leve nas falas de efeito.
  - Um adereço desfocado na borda em alguns planos.
- **Motor:** TypeScript puro, sem imports · **HyperFrames:** roda como está.
- **Pipeline (algoritmo):**
  1. **`SHOTS`**: cada plano tem id, quadros a–b, luz, tipo de multidão e `tau(t)`, o tempo da história (`templates/bridge/story.ts:42-62`). `XFADE` e `FLASH_AT` ficam em `templates/bridge/story.ts:63-65`.
  2. **Câmera por chaves** `{f, dur?, cut?, s(f)}` (`templates/bridge/story.ts:95-113`):
     - cada chave corta, ou mistura posição, alvo, fov e roll com glide((f − k.f)/dur);
     - todo enquadramento já é uma função de `f`, com empurrão embutido.
  3. **Ferramentas de enquadramento** (`templates/bridge/story.ts:116-130`, `templates/bridge/story.ts:190-196`):
     - `pushK` = exp(−taxa · x), com "punch" de bordas suaves de 8 q;
     - `dolly`: a câmera desliza em direção ao alvo;
     - `zoom`: muda o fov, com a lente parada, quando está encostada em torre ou parede;
     - `rolled`: só a inclinação;
     - grua em Bézier quadrática, passando 1,2 m acima da corrente para não atravessar os tirantes.
  4. **Sacudida e câmera final:**
     - `kickAt(t)` soma impulsos que trocam de sinal a cada quadro;
     - `camAt` desloca o ponto de olhar o equivalente a 3 px a 720p por unidade e soma 0,004 rad de roll (`templates/bridge/story.ts:264-282`).
  5. **`keyEnd`:** a vista do cartão (frente ou lado) é escolhida por chave, não por quadro, para não "piscar" (`templates/bridge/story.ts:283-288`).
  6. **`DOF`/`dofAt`** e **`FOREGROUND`:** ver ficha 6 e as regras em `templates/bridge/story.ts:334-348`.
  7. **Física da história** (`templates/bridge/story.ts:28-40`):
     - a frente da coluna anda a z = 26 − 1,6 · (tau − 4,4), ou seja 1,6 m/s;
     - marcha de 1 Hz = 2 passos/s;
     - o balanço da ponte cresce de 0 até 0,55 m no estalo e acompanha a força da pisada;
     - a queda é quadrática em 0,6 s (DROP0 36,35 → DROP1 36,95).
- **Ferramentas:** nenhuma.
- **LOCAL_GPT:** nada pago.
- **Regras medidas:** ver a ficha 1 (cortes, deslizes, empurrões, roll, sacudidas).
  - Comentário-regra do autor: "every move is a symmetric smootherstep glide of 18-40 f… a reframe bigger than about half a frame width or 40 % zoom is a hard cut… Holds push in… 0.15-0.35 %/f, ~0.6 %/f for ~35 f on the punch words. Rolls of 4-8 deg over >= 18 f" (`templates/bridge/story.ts:89-94`).
  - Exceção à regra de duração: a grua final tem 93 q (`templates/bridge/story.ts:193`).
- **Roteiro:** os comentários de cada chave dizem em que palavra ela cai. Exemplos: "centred on 48 ('knock down')", "cut on 'Halfway'", "cut on 'chains'" (`templates/bridge/story.ts:201`, `templates/bridge/story.ts:214`, `templates/bridge/story.ts:230`).
- **Áudio:** os deslizes ficam centrados na chave antiga, onde o whoosh do mix tem pico (`templates/bridge/story.ts:91-92`; `templates/audio/sfx.py:96-105`).
- **QA automático:** `bridge_shots.py` lê `story.ts` por regex para dizer ao QA o que é planejado: cortes, fusões, flash e sacudidas de 8 q (`templates/scripts/bridge_shots.py:4-17`).
- **Melhor para / Pior para** (**Avaliação**, critério: as funções são genéricas e a tabela é por vídeo):
  - Melhor para qualquer narrativa 3D com câmera virtual.
  - Pior para motion 2D de tela (tipografia/explainer), que não tem câmera.
- **Custo:** as funções custam zero. A tabela `CAMS` tem 14 tabelas para 15 planos (o 10 reaproveita o 9, `templates/bridge/story.ts:262`) e 36 chaves (contagem minha em `templates/bridge/story.ts:198-261`), com coordenadas escritas à mão: é a parte mais demorada de cada vídeo (Avaliação).
- **Código reaproveitável:** `templates/bridge/story.ts`: `glide`, `pushK`, `dolly`, `zoom`, `rolled`, `run`, `kickAt`, `camAt`, `keyEnd`, `layersAt`, `dofAt`, `focusAt` · sem dependências · MIT.
- **Armadilhas e lições:**
  - Tudo é medido em quadros a **30 fps fixos** (`templates/bridge/story.ts:5`). A sacudida troca de sinal a cada quadro (`templates/bridge/story.ts:270-271`) e a piscada dura 4 q (`templates/bridge/cast.ts:173`). Render a outra taxa muda esses efeitos.
  - O som copia essas constantes à mão (`templates/audio/timeline.py:7-27`): mudou a imagem, tem que refazer o som.

#### Ficha 9: Construção do mundo por código (`build.ts` + `world.ts`)
- **Família:** A, B · **Fonte:** `templates/bridge/build.ts`, `templates/bridge/world.ts`
- **Como reconhecer:**
  - Cidade de casas de empena (o telhado de duas águas) com rodapé, cornija, peitoris, frontões e chaminé com pote.
  - Prédio com torre, pináculo e relógio, moinho com chaminés fumegando, colinas em semiesferas.
  - Árvores de bolas e um rio com degradê pelo ângulo de visão.
  - A ponte se deforma a cada quadro.
- **Motor:** three.js (+ GLTFLoader, BufferGeometryUtils) · **HyperFrames:** roda. Basta trocar `staticFile` por uma URL relativa (`templates/bridge/world.ts:6`, `templates/bridge/world.ts:24`).
- **Pipeline (algoritmo):**
  1. **Lotes:** um só Mesh mesclado por material (`templates/bridge/build.ts:87-116`).
  2. **Strands:** tubos de seção quadrada (corrimãos) ou elos de corrente de verdade (16 × 6 vértices por elo, até 440 elos, alternando o plano do elo), refeitos a cada quadro sobre uma polilinha (`templates/bridge/build.ts:118-236`).
  3. **Corte por linha de visão:**
     - para cada câmera do filme, a cada 2 q e com 8 q de folga antes e depois de cada plano, o código lança 5 raios: centro, ±0,6 em x, +0,6/−0,4 em y;
     - toda casa, árvore ou adereço que cruza um raio é omitido;
     - os adereços pequenos só testam o raio central (`templates/bridge/world.ts:73-86`; `templates/bridge/build.ts:238-255`, `templates/bridge/build.ts:433`, `templates/bridge/build.ts:443`, `templates/bridge/build.ts:494`).
  4. **Casas** (`templates/bridge/build.ts:479-555`, `templates/bridge/build.ts:598`):
     - largura 7 ou 9 m, profundidade 8 m, altura 7/8,4/9,8 m;
     - cumeeira a 0,42 × a profundidade, beiral de 0,35 m;
     - 8 paletas de parede, janela e telhado;
     - relevo 3D: rodapé, cornija, peitoris, frontões, degrau e chapéu de chaminé.
  5. **Cidade:** gerada com semente fixa `rng(11)`. Inclui casas na beira do rio, rua principal, fileiras de trás, prédio com torre e relógio, moinho, 8 colinas, até ~230 árvores e o mobiliário do cais (`templates/bridge/build.ts:588-703`). As árvores são cálculo meu: 22 no cais + 140 espalhadas + 60 no anel + 7 no parque = 229 tentativas, menos as que caem nas zonas proibidas ou nas linhas de visão.
  6. **Ponte** (`templates/bridge/world.ts:30-43`):
     - 121 amostras do tabuleiro, uma a cada 0,5 m;
     - 41 postes, 35 tirantes, 73 amostras de corrente;
     - catenária y = 8,5 + 8,1 · (z/27)².
     - A deformação é o balanço × cos(πz/54), menos a queda (`templates/bridge/story.ts:34-40`).
     - O parafuso quebrado voa em balística, com g = 9,8 (`templates/bridge/world.ts:518-530`).
  7. **Rio** (`templates/bridge/world.ts:221-245`, `templates/bridge/world.ts:543-559`):
     - cor pelo ângulo de depressão do olhar: perto, meio e longe;
     - marcas de dados em ladrilhos de 8 m e de 40 m;
     - deriva de 0,35 m/s.
  8. **Fumaça, bandeiras e nuvens:** dependem só de t (`templates/bridge/world.ts:403-408`, `templates/bridge/world.ts:531-539`, `templates/bridge/world.ts:388-392`).
  9. **Kit Kenney:** 26 GLB vindos de `public/bridge/kenney/` (`templates/bridge/world.ts:16-28`). São convertidos para Lambert de dois tons e recoloridos, porque o kit vem verde-azulado (`templates/bridge/build.ts:31-46`).
- **Ferramentas:** three + modelos Kenney (CC0, ausentes do repositório).
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**
  - Altura do tabuleiro D0 = 6 m; vão de 54 m (`templates/bridge/story.ts:7-8`).
  - Sombra e luz: ficha 3. Adereços de primeiro plano: ficha 1.
- **Roteiro / Áudio:** não se aplica (o mundo serve à história).
- **QA automático:** não há. O corte por linha de visão faz o papel de checagem automática.
- **Melhor para / Pior para** (**Avaliação**, critério: o que já está modelado):
  - Melhor para vilas e cidades europeias de época, rios, pontes e parques.
  - Pior para interiores, natureza selvagem e cenários modernos: é preciso escrever geradores novos.
- **Custo:** alto. Ponte, cidade e parque são específicos (`templates/bridge/world.ts` inteiro; `templates/bridge/build.ts:583-703`). Ficam como base reaproveitável `Batch`, `Strand`, `inTheWay`, `house`/`houseDetail` e `addVeg`.
- **Código reaproveitável:**
  - `templates/bridge/build.ts`: `Batch`, `Strand`, `linkTemplate`, `inTheWay`, `prop`, `kitClone`, `house`, `houseDetail`, `addVeg`, `bannerProp`;
  - `templates/bridge/world.ts`: `sightLines`, o shader de água em `templates/bridge/world.ts:543-559` e o céu em `templates/bridge/world.ts:118-134`.
  Dependências: three · Licença MIT.
- **Armadilhas e lições:**
  - Câmera dentro das casas → corte por linha de visão.
  - Kit verde-azulado → recolorir pelo nome do material (`templates/bridge/build.ts:32-35`).
  - **GLB ausente é engolido em silêncio:** o `.catch` devolve `null` e o adereço some sem aviso (`templates/bridge/world.ts:24-25`; `templates/bridge/build.ts:438-439`). Árvores, arbustos, cercas vivas e estandartes não precisam de GLB, porque são procedurais (`templates/bridge/build.ts:429-437`). Lampiões, carrinhos, barracas, moinho, canoa, nenúfares e flores precisam.

#### Ficha 10: Trilha e efeitos sintetizados por código (`templates/audio/`)
- **Família:** A (transversal: serve a qualquer família) · **Fonte:** `templates/audio/dsp.py`, `instruments.py`, `music.py`, `sfx_gen.py`, `sfx.py`, `timeline.py`, `mix.py`
- **Como reconhecer:**
  - Uma marcha de banda (tuba, trompas no contratempo, caixa-clara, glockenspiel, pífano e um coro de assobios) que anda exatamente no passo dos personagens.
  - Efeitos de foley "cartoon realista": botas em tábua, rangidos, correntes, estalo de metal, splash, "oof" de multidão, aplausos.
  - Silêncio musical no clímax.
- **Motor:** Python 3 + numpy + scipy · **HyperFrames:** independente. Gera `mix.wav` (48 kHz, estéreo, 24 bits) para juntar ao vídeo.
- **Pipeline do pedido ao `mix.wav`:**
  1. `timeline.py` espelha, só para leitura, os tempos da imagem: planos, tau, passos a cada 0,5 s, amplitude, estalo, marteladas, empurrões do balanço, passos dos turistas e distância câmera→coluna (`templates/audio/timeline.py:1-3`, `templates/audio/timeline.py:20-27`, `templates/audio/timeline.py:74-85`).
  2. `music.py` → `build()` compõe seção por seção e devolve faixas por instrumento e a lista de cues musicais (`templates/audio/music.py:172-358`).
     - `render()` normaliza cada faixa para −20 LUFS integrados + o alvo relativo dela.
     - Depois soma uma sala sintética (tempo de reverberação RT60 de 1,5 s; mix 0,7) e um pátio (RT60 0,9 s, reflexões aos 110 e 190 ms; mix 0,8, só para o assobio), e passa um corte de graves em 30 Hz (`templates/audio/music.py:361-389`).
  3. `sfx.py` → `cues()` lista eventos e ambiências presos à imagem (`templates/audio/sfx.py:25-187`). Em `render()`:
     - cada evento é normalizado pelo pico de loudness momentâneo, e cada ambiência pelo loudness integrado, relativo à voz;
     - aplica o passa-baixa da distância;
     - envia para o reverb "vale" (RT60 1,1 s, 3 reflexões, mix 0,55);
     - passa um corte de graves em 25 Hz (`templates/audio/sfx.py:316-348`).
  4. `mix.py` → `main()` (`templates/audio/mix.py:206-281`):
     - carrega a voz;
     - abaixa a música −3 dB sob a fala;
     - aplica os ganhos por seção e os "rides";
     - soma voz + música + SFX;
     - acha o ganho de master com o limitador (até 5 iterações, tolerância 0,02 LU);
     - grava `mix.wav`, os stems e o `cues.md`.
     Os stems renderizados ficam em cache em `_cache/`, para uma queda não custar o render inteiro (`templates/audio/mix.py:48-56`).
- **Como sintetiza sem samples** (o autor declara "no third-party audio code", `templates/audio/dsp.py:1-4`):
  - **DSP base:**
    - filtros Butterworth e biquads RBJ (pico e prateleiras);
    - ruído colorido em f^−inclinação;
    - moldagem espectral por STFT;
    - síntese modal (soma de senos com decaimento exponencial);
    - pan de potência constante;
    - alargamento por atrasos de 11 ms;
    - resposta de impulso de reverb sintética (ruído com decaimento exp(−6,91 t/RT60), em que os agudos morrem mais rápido) (`templates/audio/dsp.py:29-245`).
  - **Instrumentos** (`templates/audio/instruments.py`):
    - **metais aditivos:** até 48 harmônicos, brilho que cresce com a força da nota, formante por instrumento (tuba 420 Hz, trompa 900, stab 1100), ataque de 12–90 ms, "scoop" de lábio de −22 cents (`templates/audio/instruments.py:24-47`);
    - **glockenspiel:** parciais 1 : 2,756 : 5,404 : 8,933 (`templates/audio/instruments.py:51-57`);
    - **vibrafone:** 1 : 3,98 : 9,9, com tremolo de 5,2 Hz (`templates/audio/instruments.py:60-70`);
    - **caixa de música:** 1 : 2 : 6,27 : 17,55 (`templates/audio/instruments.py:73-79`);
    - **pífano:** vibrato de 11 cents a 5,6 Hz depois de 0,18 s (`templates/audio/instruments.py:92-105`);
    - **assobio humano por frase** (`templates/audio/instruments.py:108-176`):
      - portamento de 16 ms;
      - ataque de 12 ms e soltura de 35 ms;
      - entrada de −70 cents;
      - vibrato de 16 cents a 5,7 Hz;
      - deriva de ±5 cents;
      - sopro moldado em volta da nota;
      - "falter": a nota cai de tom e o assobio morre;
    - **caixa-clara:** pele a 196 Hz com modos 1/1,593/2,136/2,296/2,653, esteira em 1,7–10,5 kHz, rufo de 28 batidas/s (`templates/audio/instruments.py:180-210`);
    - **prato:** 150 parciais inarmônicos entre 380 e 12.500 Hz (`templates/audio/instruments.py:213-226`);
    - **tímpano:** modos 1/1,504/1,742/2,0/2,245/2,494 (`templates/audio/instruments.py:229-235`);
    - **pizzicato:** ponto de dedilhado 0,17 (`templates/audio/instruments.py:251-264`);
    - **pad:** 3 vozes dente-de-serra desafinadas ±7 cents (`templates/audio/instruments.py:267-291`).
  - **Efeitos** (`templates/audio/sfx_gen.py`):
    - **rangido:** trem de impulsos de atrito ("stick-slip") excitando um banco de ressonadores de madeira, viga, corrente ou metal pequeno (`templates/audio/sfx_gen.py:18-52`);
    - **bota:** baque de 78–118 Hz com queda de tom, modos de tábua, tapa e clique (`templates/audio/sfx_gen.py:82-93`);
    - **coluna marchando:** 30 botas com espalhamento de 7 ms, boom do tabuleiro em 47–56 Hz e chacoalho do equipamento (`templates/audio/sfx_gen.py:96-116`);
    - **água:** bolhas de Minnaert (senos que sobem de tom) (`templates/audio/sfx_gen.py:244-262`), splash com baque, tapa, corpo, bolhas e respingo (`templates/audio/sfx_gen.py:265-280`), cama de rio (`templates/audio/sfx_gen.py:283-306`);
    - **vozes por formantes:** tabela de vogais F1–F4 e larguras de 85/110/160/220 Hz → "oof/ugh/oh/ow", "hurrah", murmúrio de multidão (`templates/audio/sfx_gen.py:309-441`);
    - **outros:** aplauso (`templates/audio/sfx_gen.py:444-466`), pássaros, grilos, vento e bandeira (`templates/audio/sfx_gen.py:470-526`), martelo em placa (`templates/audio/sfx_gen.py:550-559`).
- **Ferramentas e dependências:**
  - numpy; scipy (`signal`, `ndimage`); `wave`, `json`, `subprocess` da biblioteca padrão;
  - ffmpeg só para conferir o loudness (`templates/audio/mix.py:187-202`).
  - Windows: ok (**Avaliação**: puro Python).
- **LOCAL_GPT:** tudo local.
  - Voz VoxCPM2 → reamostrar para 48 kHz. O `mix.py` interrompe se a taxa for outra (`templates/audio/mix.py:62`); a taxa nativa do VoxCPM2 está "(não verificado)".
  - Marcações de palavra: o Whisper costuma entregar `start/end`, e o código lê `s/e` (`templates/audio/mix.py:72`, `templates/audio/mix.py:174`) → é preciso um adaptador.
- **Regras medidas (dB/LUFS):**
  - **Master:** −15 LUFS integrado; teto do limitador −1,2 dBTP (especificação ≤ −1 dBTP); 48 kHz, estéreo, 24 bits, comprimento exato de 3.240.000 amostras (`templates/audio/mix.py:2-3`, `templates/audio/mix.py:19-21`, `templates/audio/mix.py:296`).
  - **Limitador:** detecção de pico com sobreamostragem 4×, olhar à frente de 3 ms, soltura de 80 ms (`templates/audio/mix.py:131-160`).
  - **Voz:** só ganho — "no EQ, no compression, no pitch" (`templates/audio/mix.py:291`).
  - **Ducking:** −3 dB, chaveado por `words.json`. Pausas abaixo de 0,3 s são juntadas; pré 80 ms, pós 120 ms, ataque 70 ms, soltura 450 ms (`templates/audio/mix.py:22`, `templates/audio/mix.py:69-93`).
  - **Música abaixo da voz, por seção** (LU): gancho −9,5 · cidade −10,5 · marcha −10 · balanço −10 · assobio −9,5 · tensão −10 · sway −12 · balanço do parque −11,5 · marcha2 −10,5 · regra −11,5 · turistas −11 (`templates/audio/mix.py:27-28`).
    - O "padrão +3 dB de música" do usuário = cama em −10 em vez de −13 (`templates/audio/mix.py:24-26`).
    - Os degraus entre seções são suavizados em 0,4 s, menos no flash e em 43,1 s, onde a troca é seca (`templates/audio/mix.py:117-122`).
  - **Rides:** −2 a −4 dB sob as palavras finais de frase (`templates/audio/mix.py:31-34`).
  - **SFX:** evento = nível "ingênuo" − 6 dB + ajustes; ambiências não levam o −6 (`templates/audio/sfx.py:2-4`, `templates/audio/sfx.py:13`, `templates/audio/sfx.py:21`).
    - Ambiências: −30, −19 (água em volta), −29, −26 e −29 LU (`templates/audio/sfx.py:44-54`).
    - Exemplos de evento (ingênuo): passo da coluna −8, estalo do parafuso 0, splash −2, whoosh de câmera −11/−12, martelada −5/−4 (`templates/audio/sfx.py:70-71`, `templates/audio/sfx.py:119-120`, `templates/audio/sfx.py:133-134`, `templates/audio/sfx.py:85-86`, `templates/audio/sfx.py:101-102`, `templates/audio/sfx.py:171-172`).
  - **Distância:** ganho = −14 · log10(d/3,5) dB; passa-baixa = 17 kHz · (3,5/d)^0,55, entre 1,8 e 17 kHz; envio de reverb de 0,06 a 0,51 (`templates/audio/timeline.py:102-108`).
  - **Equilíbrio dentro da banda** (LU): assobio 0, pífano −3, glock −6, tuba −2,5, trompas −7,5, caixa −5,5, prato −11, stab −3, tímpano −5, pad −3,5, vibrafone −2, caixa de música −1,5, pizzicato −4, vassourinha −13, triângulo −15 (`templates/audio/music.py:361-364`).
  - **Medidor próprio:** BS.1770-4, com filtro K para 48 kHz e portas de −70/−10, LRA e pico real com sobreamostragem 4× (`templates/audio/dsp.py:248-306`). É conferido contra o `ebur128` do ffmpeg (`templates/audio/mix.py:187-202`).
- **Sincronia com a fala e a imagem:**
  - **Grade de passos:** 1 semínima = 1 passo = 0,5 s, em Si♭ maior a 120 bpm (`templates/audio/music.py:1-2`, `templates/audio/music.py:13`). São 78 passos da coluna, cada um com som próprio (cálculo meu sobre `templates/audio/timeline.py:111-123`).
  - **Ponte balançando sozinha (0,7 Hz):** acordes e vibrafone a 84 bpm, batendo nos extremos do balanço, com rangidos nos mesmos instantes (`templates/audio/music.py:273-283`; `templates/audio/sfx.py:146-151`).
  - **Valsa em 3/4 do parque:** 1 compasso por ciclo do balanço de 1,55 s (116 bpm), com o tempo forte em cada empurrão (`templates/audio/music.py:285-308`).
  - **Parada seca:** em 32,985 s, rampa de 12 ms, e silêncio até 43,43 s, cobrindo estalo, queda e piada (`templates/audio/music.py:42-46`, `templates/audio/music.py:261-270`).
  - **Flash do gancho:** a banda é cortada 30 ms antes do flash, e um acorde de Si♭ (metais + tuba + glock + prato) cai em cima dele (`templates/audio/music.py:191-202`).
  - **Turistas:** os 24 passos usam o mesmo hash do `cast.ts`, então o som bate com o pé de cada um (`templates/audio/timeline.py:63-66`, `templates/audio/timeline.py:126-146`).
  - **Ligação automática com a fala:** só o ducking e a tabela de margens, via `words.json` (`templates/audio/mix.py:208-209`). O resto são segundos fixos, alinhados à mão às palavras (ex.: `templates/audio/mix.py:31-34`; `templates/bridge/cast.ts:371-374`).
- **Roteiro:** a música segue as batidas do roteiro: gancho tutti → marcha → assobio → tensão cromática → parada → retorno quente → valsa → regra com stabs nas marteladas → versão preguiçosa "swing" no fim (`templates/audio/music.py:1-6`).
- **QA automático:** o `cues.md` gerado traz I, pico real, LRA, máximos momentâneo e de curto prazo, redução do limitador e uma tabela por seção. Nela aparecem voz, música, SFX, cama, a margem voz − cama, e a mediana e o p10 dessa margem só nas janelas com fala (`templates/audio/mix.py:164-184`, `templates/audio/mix.py:266-278`, `templates/audio/mix.py:284-350`).
- **Melhor para / Pior para** (**Avaliação**, critério: o que os geradores já fazem):
  - Melhor para humor, infantil e histórias com ação física (passos, impactos, água, multidão).
  - Pior para trilhas "cinemáticas" modernas (sintetizadores, graves eletrônicos) e para fala sintética: os formantes só fazem interjeições.
- **Custo:** alto para criar. `music.py` é uma partitura escrita à mão, e `sfx.py` uma lista de cues à mão; DSP, instrumentos e geradores são reaproveitáveis. O tempo de render não é informado. O cache sugere que é longo (`templates/audio/mix.py:4-5`).
- **Código reaproveitável:**
  - `templates/audio/dsp.py` (biblioteca: filtros, reverb, loudness, WAV);
  - `templates/audio/instruments.py`;
  - `templates/audio/sfx_gen.py`;
  - `templates/audio/mix.py` (ducking por palavras, automação por seção, limitador, relatório).
  Dependências: numpy, scipy · Licença MIT.
- **Armadilhas e lições:**
  - **Duas fontes da verdade:** `timeline.py` é cópia manual de `story.ts`, e qualquer mudança de tempo na imagem obriga a refazer o som (`templates/audio/timeline.py:1-3`; `SKILL.md:70`).
  - A câmera dos turistas é aproximada (`templates/audio/timeline.py:149-159`).
  - **Código morto:** `_whoas` (`templates/audio/sfx.py:270-275`) e `late = {}` (`templates/audio/music.py:271`). O `import sys` em `templates/audio/mix.py:7` não é usado (grep).

#### Ficha 11: QA automático e oficina (stills, folhas lado a lado, QA quadro a quadro, sandboxes)
- **Família:** A (transversal: serve a qualquer família) · **Fonte:** `templates/scripts/*`, `templates/sandbox_index_example.tsx`
- **Como reconhecer:** não se aplica (é ferramenta).
- **Motor:** Python + ffmpeg (QA e folhas); Node + Remotion (stills) · **HyperFrames:**
  - `short_qa.py` e `sbs_sheet.py` rodam como estão, porque só leem MP4/JPG;
  - `bridge-stills.mjs` dá lugar à captura de quadros do HyperFrames;
  - `bridge_shots.py` deveria ler um JSON comum.
- **Pipeline (o que cada script faz):**
  1. **`short_qa.py <video.mp4> <pasta> [shots.json]`** (`templates/scripts/short_qa.py:1-78`):
     - **SPECS:** ffprobe (largura, altura, fps, quadros, duração, codec, taxa e canais do áudio) (`templates/scripts/short_qa.py:22-26`).
     - **LOUDNESS:** ffmpeg `ebur128=peak=true` → linhas I, LRA e Peak (`templates/scripts/short_qa.py:27-31`).
     - **SILENCES:** `silencedetect` em −45 dB por 0,3 s (`templates/scripts/short_qa.py:32-33`).
     - Decodifica TODOS os quadros em 180×320 (filtro `area`), RGB (`templates/scripts/short_qa.py:35-38`), e calcula por quadro (`templates/scripts/short_qa.py:39-49`):
       - **luma** (Rec.709);
       - **saturação** (máx−mín)/máx, onde máx > 0,06;
       - **média, desvio, p2, p98**;
       - **diff**: diferença absoluta média contra o quadro anterior, em escala 0–255;
       - **saltos ("pops")**: diff > 3 × mediana local (±8 q) + 1,0, fora do planejado;
       - **preto**: média < 0,04;
       - **branco**: média > 0,93, fora do planejado.
     - **Congelado:** trecho com diff < 0,02 por 12 q ou mais (`templates/scripts/short_qa.py:50-56`).
     - **MOTION:** diff médio e quantos quadros ficam "parados", com diff < 0,3 (`templates/scripts/short_qa.py:59`).
     - **Por plano:** medianas de média, desvio, p2, p98 e saturação (`templates/scripts/short_qa.py:61-65`). Salva `perframe.npz` (`templates/scripts/short_qa.py:66`).
     - **"Planejado"** (não acusa): fusões, cortes, sacudidas e flash, cada um com ±1 q de folga, mais o 1º quadro de cada plano e o anterior a ele (`templates/scripts/short_qa.py:13-17`).
     - **Folhas de contato:** uma a cada 60 q (2 s), grade 10 × 6 de miniaturas 108×192, com o número do quadro em amarelo (`templates/scripts/short_qa.py:68-76`). Relatório em `report.md` (`templates/scripts/short_qa.py:77`).
  2. **`sbs_sheet.py out.jpg --ours … --ref … [--h 640]`:**
     - linha 1 = nossos quadros, linha 2 = referência, todos na mesma altura (640 px por padrão, filtro LANCZOS);
     - 8 px entre imagens e 16 px entre linhas, fundo branco, JPEG 88 (`templates/scripts/sbs_sheet.py:1-32`).
  3. **`bridge-stills.mjs <prefixo> <q,q,…> [escala]`** (`templates/scripts/bridge-stills.mjs:1-21`):
     - faz o bundle uma vez e renderiza cada quadro com `renderStill`, em JPEG 88, escala 0,5 por padrão;
     - usa GL `angle`, com tempo-limite de 180 s por still;
     - registra erros e avisos do navegador e imprime os segundos de cada still;
     - `REMOTION_TMP` move a pasta temporária e `BRIDGE_ENTRY` escolhe o sandbox.
  4. **`bridge_shots.py [story.ts]`:** lê `story.ts` por regex (planos, `XFADE`, `FLASH_AT`, chaves `cut: true` e `KICKS` como janelas de 8 q) e grava `out/bridge/shots.json` (`templates/scripts/bridge_shots.py:1-19`).
  5. **`bridge_merge.py [cam,world,mat,char,post]` + `sandbox_index_example.tsx`:**
     - cada "dono" trabalha numa cópia do projeto com entrada Remotion própria (`templates/sandbox_index_example.tsx:1-7`);
     - o merge faz backup do principal em `backup/bridge_<data_hora>/` e copia só os arquivos daquele dono que mudaram (`templates/scripts/bridge_merge.py:8-30`).
- **"Planos renderizados em pedaços e juntados":** isso **não existe no código**.
  - O final é um render único do Remotion (`SKILL.md:76`). O `--concurrency=3` do README (`README.md:53`) divide os quadros entre abas do navegador dentro do próprio Remotion (mecanismo não verificado no material).
  - As fusões entre planos são feitas DENTRO da composição, com 2 canvases sobrepostos (`templates/bridge/Bridge.tsx:128`), e não emendando arquivos.
  - A única "junção" é de arquivos-fonte (`bridge_merge.py`) e do áudio no mux do ffmpeg (`SKILL.md:77`).
- **Ferramentas:** Python 3 + numpy + Pillow + ffmpeg/ffprobe; Node + `@remotion/bundler`/`@remotion/renderer` (só stills).
- **LOCAL_GPT:** os scripts são locais. O laço de verificação do SKILL usa "Opus max" na nuvem (`SKILL.md:74`) → substituir por revisão humana com as mesmas folhas.
- **Regras medidas:** os limiares acima (preto < 0,04; branco > 0,93; congelado ≥ 12 q; salto > 3 × mediana + 1; silêncio −45 dB/0,3 s).
- **Roteiro / Áudio:** só a medida de loudness (I/LRA/Peak) e os silêncios.
- **Melhor para:** qualquer MP4 do estúdio, de qualquer família.
- **Custo:** baixo.
  - **Avaliação** — risco de memória, cálculo meu: 2025 q × 180×320×3 = 350 MB em uint8, mais a cópia em float32 (`templates/scripts/short_qa.py:39`, ~1,4 GB), mais luma, máx, mín e saturação (~470 MB cada), mais as cópias em int16 do diff (~700 MB cada). O pico fica na ordem de 4–6 GB de RAM. Não medido.
- **Código reaproveitável:** `templates/scripts/short_qa.py` e `templates/scripts/sbs_sheet.py` (as dependências estão acima) · MIT.
- **Armadilhas e lições:**
  - **Bug de precedência:** em `templates/scripts/short_qa.py:25-26`, o `… if au else "NONE"` vale para a concatenação inteira. Num vídeo sem áudio, a linha SPECS some e vira só "NONE".
  - **Sem passa/falha:** o script só lista, até 20 ou 40 itens (`templates/scripts/short_qa.py:57-58`). Também não compara com os alvos de estilo (mediana de luma, LUFS).
  - **Caminhos fixos:**
    - `ROOT = os.path.expanduser("your Remotion project")` é um texto-modelo (`templates/scripts/bridge_merge.py:6`);
    - a saída sempre vai para `out/bridge/shots.json` (`templates/scripts/bridge_shots.py:18`);
    - a composição se chama sempre `"BridgeShort"` (`templates/scripts/bridge-stills.mjs:14`).
  - **Regex frágil:** `bridge_shots.py` depende do formato exato do texto de `story.ts`, por exemplo `{ id: 1, a: 0, b: 130,` (`templates/scripts/bridge_shots.py:4-6`).
  - **Contradição:** o cabeçalho do merge fala em "four look sandboxes" e no uso `[cam,world,char,post]`, mas a tabela tem 5 donos, incluindo `mat` (`templates/scripts/bridge_merge.py:1-3`, `templates/scripts/bridge_merge.py:8-14`).

## 3. Padrões de "empresa de edição"

O código foi feito por uma "equipe" de agentes, cada um dono de alguns arquivos. Isso ficou registrado nos comentários e no script de merge.

- **Etapas** (a ordem que o código impõe):
  1. Medir a referência. Os comentários citam os relatórios de medição como fonte das regras: "references/reports/outlines.md recipe" (`templates/bridge/ink.ts:1`), "reports/depth.md 6.1" (`templates/bridge/lensblur.ts:1`), "lighting.md 9.1" (`templates/bridge/lights.ts:4`). Esses relatórios ficam com o agente 01.
  2. Travar a imagem em `story.ts`.
  3. Fazer o som copiando os tempos da imagem (`templates/audio/timeline.py:1-3`).
  4. Stills e folhas lado a lado.
  5. Render final.
  6. QA do MP4 e do som.
- **Papéis e uso de agentes:** 5 donos, cada um com arquivos exclusivos (`templates/scripts/bridge_merge.py:8-14`).

  | Dono | Arquivos |
  |---|---|
  | cam | `story.ts` |
  | world | `world.ts`, `lights.ts`, `shade.ts`, `grade.ts` |
  | mat | `paint.ts`, `build.ts` |
  | char | `toon.ts`, `cast.ts`, `cardshade.ts` |
  | post | `ink.ts`, `Bridge.tsx`, `lensblur.ts` |

  - Na rodada 1 a divisão era outra: world também cuidava de paint/build, e post cuidava do grade (`templates/scripts/bridge_merge.py:8`).
  - Os comentários vêm "assinados" por dono:
    - "CHAR agent's file" (`templates/bridge/shade.ts:3`);
    - "the CHAR and POST agents read them" (`templates/bridge/lights.ts:4`);
    - "post agent" (`templates/bridge/grade.ts:1`);
    - "WORLD agent, 2026-10-31" (`templates/bridge/grade.ts:153`);
    - "the CAM agent's near framing objects" (`templates/bridge/world.ts:319`);
    - "MAT pass" (`templates/bridge/build.ts:21`; `templates/bridge/paint.ts:32`).
- **Contratos entre donos:** ficam em constantes exportadas:
  - `NOINK` (`templates/bridge/ink.ts:29`);
  - `LIGHTS`/`LOOK` (`templates/bridge/lights.ts:15`, `templates/bridge/lights.ts:45`);
  - `TONE`/`CHAR`/`LFB` (`templates/bridge/shade.ts:7-25`);
  - `CARD_K` (`templates/bridge/cardshade.ts:64`);
  - `dofAt`/`FOREGROUND` (`templates/bridge/story.ts:322`, `templates/bridge/story.ts:339`).
  Os nomes de campo de `LIGHTS` "follow lighting.md 9.1 exactly" porque outros agentes os leem (`templates/bridge/lights.ts:4`).
- **Divisão de arquivos e oficina:**
  - um arquivo por assunto: mundo, materiais, personagens, pós e câmera;
  - um sandbox por dono, com entrada Remotion própria (`templates/sandbox_index_example.tsx:1-7`);
  - stills de cada sandbox via `BRIDGE_ENTRY` (`templates/scripts/bridge-stills.mjs:2`, `templates/scripts/bridge-stills.mjs:13`).
- **Rodadas e revisão:** os comentários "round 2/3/4" e "reviewer" guardam o problema e o conserto de cada rodada (`templates/bridge/ink.ts:4`, `templates/bridge/ink.ts:50-53`; `templates/bridge/build.ts:476-478`, `templates/bridge/build.ts:515`, `templates/bridge/build.ts:576`, `templates/bridge/build.ts:678`; `templates/bridge/paint.ts:32`, `templates/bridge/paint.ts:124`, `templates/bridge/paint.ts:348`; `templates/bridge/cast.ts:203`, `templates/bridge/cast.ts:312`; `templates/bridge/cardshade.ts:12-14`).
- **Versionamento:**
  - backup com data e hora antes de cada merge (`templates/scripts/bridge_merge.py:16-18`);
  - cache dos stems de áudio (`templates/audio/mix.py:48-56`);
  - stems + cue sheet gerados a cada mix (`templates/audio/mix.py:258-262`, `templates/audio/mix.py:284-350`).
  - Não há numeração de versão no código.
- **QA:** visual (stills + folha lado a lado), técnico (`short_qa.py`) e de som (`cues.md` com a margem voz − cama). O laço com notas por área (cor, luz, nanquim, texturas, personagens, profundidade, composição) está no SKILL (`SKILL.md:140`); relatório 01.
- **Pontos de aprovação com o usuário:** não existem no código. No SKILL: "Just do it" depois de o roteiro ser aprovado (`SKILL.md:27`); relatório 01.
- **Lógica de escolha de estilo: NENHUMA.**
  - Procurei tabelas ou regras de decisão entre estilos nos 26 arquivos e não há: o material produz um estilo só.
  - As "decisões" automáticas que existem ficam dentro do estilo:
    - luz do plano (dia/dourado) e o grade correspondente (`templates/bridge/story.ts:46-62`; `templates/bridge/grade.ts:174-179`);
    - desfoque por batida (`templates/bridge/story.ts:299-321`);
    - dolly × zoom quando a lente encosta em parede (`templates/bridge/story.ts:126-128`) e corte × deslize pela regra de ½ largura/40 % (`templates/bridge/story.ts:90-91`). Esta última é regra escrita para quem monta as chaves, não código;
    - personagem de frente × de lado, conforme cos < 0,57 (`templates/bridge/cast.ts:161-166`);
    - resolução do desenho por distância (`templates/bridge/cast.ts:129-131`);
    - sol próprio por plano (`templates/bridge/world.ts:65-67`);
    - nível da música por seção (`templates/audio/mix.py:27-28`).

## 4. Comparação interna

**Critérios:**
- **Qualidade visual:** a nota final do verificador do próprio material, por área, de 0 a 10 (`SKILL.md:84-85`).
  - Notas finais: cor dia 7, dourado 5–6, luz 5–6, nanquim 6, texturas 5–6, personagens 7, profundidade 6–7, composição 6–7.
  - Notas na partida: 5, 3, 4, 5, 4, 7, 4 e 6, na mesma ordem.
- **Retenção:** **Avaliação**: quanto o módulo cria movimento, ritmo ou sincronia com a fala.
- **Custo por vídeo:** quanto do módulo precisa ser reescrito para uma história nova, julgado pelo que é específico da ponte no código.
- **Robustez:** guardas e fragilidades encontradas no código.
- **HyperFrames:** quanto depende de Remotion/React (2.0).

| Módulo | Qualidade (nota do material) | Retenção (Avaliação) | Custo por vídeo | Robustez | HyperFrames |
|---|---|---|---|---|---|
| Nanquim (`ink.ts`) | 6 (partiu de 5) | média: linhas fortes legíveis no celular | ~0 (só parâmetros) | **alta:** cobertura contínua, antisserrilhado, rede de segurança `noInkFallback`, modos de debug | roda |
| Luz em dois tons (`shade.ts`/`lights.ts`) + sol por plano | luz 5–6 (de 4); cor dia 7 (de 5); dourado 5–6 (de 3) | média | baixo (presets por luz) | média: patch de texto no shader do three, com erro explícito se quebrar (`templates/bridge/shade.ts:25`) | roda (fixar three) |
| Personagens (`toon`/`cast`/`cardshade`) | 7 (de 7) | **alta:** rostos, piscadas, reação 2 q antes da fala | **alto:** figurinos, papéis e tempos | média: cache por JSON quantizado; código morto | roda |
| Texturas (`paint.ts`) | 5–6 (de 4) | baixa | baixo | **alta:** determinístico, sem costura | roda |
| Lente + bloom | profundidade 6–7 (de 4) | média: separa figura e fundo | baixo (tabela DOF) | **alta:** sem ruído, sem halo, escala por resolução | roda |
| Grade | dentro de "cor" | baixa | baixo | **baixa-média:** presets mortos, comentários contraditórios | roda |
| Câmera (`story.ts`) | composição 6–7 (de 6) | **alta:** troca a cada ~1,9 s, empurrão contínuo, sacudidas | médio-alto (36 chaves à mão) | média: 30 fps fixo; QA lê o arquivo por regex | roda |
| Mundo (`build`/`world`) | dentro de texturas/composição | média | **alto:** ponte, cidade e parque | média: GLB ausente some sem aviso; o corte por linha de visão é forte | portar (1 linha) |
| Áudio (`audio/`) | sem nota no material | **alta:** música no passo, silêncio no clímax, foley em cada ação | **alto:** partitura e cues à mão | média: espelho manual da imagem; cache; medidor próprio + ffmpeg | independente |
| Scripts de QA | — | — | ~0 | média: bug de precedência, caminhos fixos, RAM | roda (menos o de stills) |

**O que é melhor** (critério: valor de reuso dividido pelo custo de portar):
1. O "look" inteiro sem React: `ink.ts` + `shade.ts` + `lensblur.ts` + `grade.ts` + `lights.ts`, 851 linhas (soma do `wc -l`). Vale para qualquer cena 3D.
2. O estúdio de som por código: `dsp.py` + `instruments.py` + `sfx_gen.py` + `mix.py`, 1.565 linhas, independente de motor e da família.
3. `short_qa.py` + `sbs_sheet.py`: QA para qualquer MP4 do estúdio.
4. As funções de câmera de `story.ts`: TypeScript puro.

**O que é pior:**
1. `world.ts`, a parte de papéis de `cast.ts`, `music.py`, `sfx.py` e `timeline.py`. São específicos da ponte: servem de exemplo, não de biblioteca.
2. `grade.ts`: o efeito é bom, mas os presets e os comentários precisam de limpeza.
3. `bridge_shots.py`, `bridge_merge.py` e `bridge-stills.mjs`: presos a caminhos fixos e ao Remotion.

## 5. Recomendações para a skill seletora

### 5.1 O que levar

**Código** (licença MIT, `LICENSE:1-3`: manter o aviso de copyright de Mr omi):

| Caminho | O que faz | Dependências |
|---|---|---|
| `templates/bridge/ink.ts` | Contorno de nanquim (passe) + `NOINK` + `noInkFallback` | three, postprocessing |
| `templates/bridge/shade.ts` + `templates/bridge/lights.ts` + `World.shotSun` (`templates/bridge/world.ts:328-344`) | Dois tons, `untone`, presets dia/dourado, sol relativo à câmera | three |
| `templates/bridge/lensblur.ts` + `makeBloom` (`templates/bridge/Bridge.tsx:32-38`) | DOF de lente fina, bloom só HDR, grão (desligado) | postprocessing, three |
| `templates/bridge/grade.ts` (só `GradeEffect`, `GRADE_DAY2`, `GRADE_GOLDEN2`, `gradeFor`) | Grade de 7 nós + saturação + tint + vinheta | postprocessing, three |
| `templates/bridge/story.ts` (as funções: `glide`, `pushK`, `dolly`, `zoom`, `rolled`, `run`, `kickAt`, `camAt`, `keyEnd`, `layersAt`, `dofAt`, `focusAt`) | Gramática de câmera, fusões, sacudidas, desfoque por batida | nenhuma |
| `templates/bridge/toon.ts` + `templates/bridge/cast.ts` (`Pool`, `tier`, `light2D`, `viewOf`, `lidAt`, `blob`) + `templates/bridge/cardshade.ts` | Personagens-cartão: desenho, iluminação, piscadas, sombras de contato | three, Canvas2D |
| `templates/bridge/paint.ts` (pintores HD) + `templates/bridge/build.ts` (`Batch`, `Strand`, `inTheWay`, `house`, `houseDetail`, `addVeg`, `bannerProp`) | Texturas pintadas e cenário procedural | three, BufferGeometryUtils |
| `templates/audio/dsp.py`, `instruments.py`, `sfx_gen.py`, `mix.py` | Som procedural + mix por loudness (ducking por palavras, automação por seção, limitador) | numpy, scipy (ffmpeg opcional) |
| `templates/scripts/short_qa.py`, `templates/scripts/sbs_sheet.py` | QA de MP4 e folhas lado a lado | numpy, Pillow, ffmpeg/ffprobe |

**Regras para o checklist do seletor** (todas com prova nas fichas):
- **Câmera:**
  - nenhum quadro parado: empurrão de 0,1–0,3 %/q; "punch" de 0,4–0,6 %/q por ~35 q nas palavras de efeito;
  - deslize smootherstep de 18–40 q;
  - corte seco se o reenquadre passa de ½ largura ou de 40 % de zoom;
  - sacudida de 7 q trocando de lado a cada quadro;
  - inclinação mantida ≤ 0,07 rad.
- **Ritmo:**
  - troca de enquadramento a cada ~2 s (1,9 s medido);
  - reação 2 q antes da palavra;
  - flash de 4 q no fim do gancho;
  - gancho como flash-forward do clímax.
- **Look:**
  - nanquim 5,1 → 3,3 px (6 → 90 m) a 1080×1920, sem nanquim nos cartões;
  - contorno ameixa grosso-fino nos personagens;
  - sombra azul-violeta e névoa da cor do horizonte;
  - desfoque só em closes e médios (cInf 10–16), planos abertos nítidos;
  - bloom só HDR (limiar 1,0); grão desligado;
  - todo pixel especificado a 1080×1920 × altura/1920.
- **Som:**
  - música no andamento do movimento; silêncio no clímax;
  - voz só com ganho; ducking de −3 dB pelas palavras;
  - música 9,5–12 LU abaixo da voz; SFX −6 dB;
  - master −15 LUFS e pico real ≤ −1 dBTP; 48 kHz/24 bits.
- **QA:**
  - preto < 0,04, branco > 0,93 fora do planejado;
  - congelado ≥ 12 q; salto > 3 × mediana + 1;
  - loudness e silêncios conferidos.

### 5.2 O que adaptar

1. **Trocar `Bridge.tsx` por um hospedeiro HyperFrames.** Proposta, **não testada**. Usa a API pública da biblioteca `postprocessing`; a ordem dos passes é a de `templates/bridge/Bridge.tsx:79-88`.
   ```js
   const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, stencil: false, preserveDrawingBuffer: true });
   renderer.shadowMap.enabled = true;          // equivale ao `shadows` do ThreeCanvas (templates/bridge/Bridge.tsx:113); tipo de sombra do R3F: não verificado
   renderer.toneMapping = THREE.NoToneMapping; // o tone map é só o ToneMappingEffect: untone() conta com um Neutral só (templates/bridge/shade.ts:59-62)
   const scene = new THREE.Scene();
   scene.add(world.root);                      // obrigatório: findSun ignora raízes sem pai (templates/bridge/cast.ts:147)
   camera.aspect = 9 / 16;                     // world.update ajusta só fov/near/far (templates/bridge/world.ts:354)
   const composer = new EffectComposer(renderer, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
   composer.addPass(new RenderPass(scene, camera));
   composer.addPass(new InkPass(scene, camera));          // templates/bridge/ink.ts: passe próprio, antes do desfoque
   composer.addPass(new EffectPass(camera, lens.pre));    // templates/bridge/lensblur.ts: convolução = passe próprio
   composer.addPass(new EffectPass(camera, lens.main));
   composer.addPass(new EffectPass(camera, makeBloom(), new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }), grade));
   composer.setSize(1440, 2560);               // tamanho FINAL: é aqui que o nanquim recalcula pxScale (templates/bridge/ink.ts:316-322)
   // a cada seek do HyperFrames (tempo t em segundos):
   const f = Math.round(t * 30);
   target.copy(world.update(id, f, camera, scene)); noInkFallback(world.root);
   // foco, cInf e grade como em templates/bridge/Bridge.tsx:93-99, depois:
   composer.render();
   ```
   - **Três detalhes que quebram o port sem dar erro** (todos tirados do código):
     - **`scene.add(world.root)`.** No original, quem põe o mundo na cena é o `<primitive object={world.root}>` (`templates/bridge/Bridge.tsx:103`). O `findSun` ignora raízes sem pai (`templates/bridge/cast.ts:147`) e, nesse caso, os desenhos usam um sol fixo de reserva (`templates/bridge/cast.ts:134`, `templates/bridge/cast.ts:153`): o crescente pintado e a cauda de sombra saem do lado errado.
     - **`camera.aspect = 9 / 16`.** O `world.update` ajusta só fov, near e far (`templates/bridge/world.ts:354`); no original, o aspecto vinha do R3F. As linhas de visão do cenário também supõem 9:16 (`templates/bridge/world.ts:81`).
     - **`composer.setSize(…)` no tamanho final.** A espessura do nanquim só é recalculada em `setSize` (`templates/bridge/ink.ts:316-322`) e começa em 1 (`templates/bridge/ink.ts:286`). Se o compositor ficar num tamanho diferente do final, a linha sai com a espessura errada (a 1440×2560, ~25 % mais fina).
   - Fusões: 2 canvases com opacity (como hoje) ou 2 alvos misturados.
   - Flash: uma div branca com opacidade 1; 0,75; 0,45; 0,2.
   - Esperar `loadKit()` antes do 1º quadro e trocar `staticFile` por URL relativa (`templates/bridge/world.ts:24`).
   - Conferir o espaço de cor de saída: não verificado.
   - Usar a skill `remotion-to-hyperframes` para comparar quadro a quadro com o original.
2. **Uma fonte da verdade para os tempos.** `story.ts` exporta um JSON (planos, chaves, sacudidas, marteladas, empurrões), e `timeline.py` e `bridge_shots.py` passam a ler esse JSON. Hoje são cópia manual e regex (`templates/audio/timeline.py:1-3`; `templates/scripts/bridge_shots.py:4-17`).
3. **`mix.py`:**
   - aceitar `start/end` (Whisper) além de `s/e`;
   - reamostrar a voz VoxCPM2 para 48 kHz antes do mix (`templates/audio/mix.py:62`, `templates/audio/mix.py:72`);
   - receber os caminhos por argumento.
4. **`short_qa.py`:**
   - consertar a precedência (`templates/scripts/short_qa.py:25-26`);
   - acrescentar PASSA/FALHA com os limiares e com os alvos de estilo (mediana de luma ~0,57 de dia; −15 LUFS ± 1; pico ≤ −1 dBTP);
   - processar os quadros em blocos para não estourar a RAM.
5. **`grade.ts`:** apagar `GRADE_DAY`/`GRADE_GOLDEN` e o comentário de força. Ou, se quiser reajustar presets, reescrever o ajustador, que não veio no repositório.
6. **Quadros por segundo:** manter 30 fps no HyperFrames. Se mudar, converter as constantes em quadros: sacudida (`templates/bridge/story.ts:270-271`), piscada (`templates/bridge/cast.ts:173`) e antecipação de 2 q (`templates/bridge/cast.ts:170`).
7. **Personagens:**
   - separar a biblioteca (`Pool`, `tier`, `lidAt`, `blob`, `viewOf`) dos papéis da ponte (`templates/bridge/cast.ts:224-453`);
   - criar figurinos por tipo de vídeo (uniforme esportivo, pescador, infantil) no formato `Outfit` (`templates/bridge/toon.ts:17-21`).
8. **Modelos Kenney:** baixar os kits CC0 e guardá-los na máquina de produção, ou trocá-los por geradores procedurais, como o autor já fez com árvores e estandartes (`templates/bridge/build.ts:257-260`, `templates/bridge/build.ts:368-372`).

### 5.3 O que descartar (e por quê)

1. `templates/sandbox_index_example.tsx` e `templates/scripts/bridge-stills.mjs`: só existem por causa do Remotion. O HyperFrames tem captura de quadro própria.
2. O conteúdo específico (ponte de 1831, soldados, partitura, cues): serve de exemplo de como fazer, não de material para os vídeos do estúdio.
3. Código morto: `paint.ts` antigo (`templates/bridge/paint.ts:40-205`, menos `beam`, `bed` e `brick`), `fxPuff`/`fxCloud`/`fxBlob`, `_whoas`, `late = {}`, `import sys` em `mix.py` e a linha do cartão emissivo (`templates/bridge/world.ts:434`).
4. Grão de filme: deixa o arquivo ~4× maior e a referência não tem grão (`SKILL.md:154`).
5. `bridge_merge.py` e as 5 sandboxes em paralelo: só fazem sentido com vários agentes trabalhando ao mesmo tempo. **Avaliação:** para o GE Studio, basta manter a regra de "um dono por arquivo" como organização.

### 5.4 Como o seletor deve usar este material

**Avaliação** — critério: o que este código sabe fazer.
- **Quando escolher A ("Ricks Clips"):** o tema tem personagens, um lugar físico e uma ação com causa e efeito visível (algo que cai, quebra, balança, corre), o vídeo tem 55–70 s e há prazo de dias.
- **Exemplo, "vídeo sobre café":**
  - A só se o tema virar uma história com personagens num lugar, como a lenda do pastor e das cabras agitadas;
  - se for processo ou dados (torra, extração, preço), use outra família (E ou D), porque este código não desenha texto nem gráfico.
- **Quando o estilo não é A:** as técnicas soltas continuam úteis para B (nanquim, dois tons, lente, grade, câmera), e o estúdio de som serve a todas as famílias.

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo (baixo/médio/alto) | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Short "Ricks Clips" completo (cartões 2D em mundo 3D com nanquim) | A | **Avaliação:** curiosidades históricas e científicas de causa e efeito; relatos com multidão (ex.: torcida num jogo); infantil com humor visual | câmera sempre em movimento; troca a cada ~1,9 s; rosto reage 2 q antes da palavra; flash após o gancho; silêncio no clímax | alto | **Avaliação:** dias por vídeo (4 rodadas até o visual final, `SKILL.md:82`). Render 2K a ~4 fps: 10–12 min por 67–69 s (`SKILL.md:153`; `README.md:53`) | three.js + Remotion (portar para HyperFrames) | **Não.** Faltam o projeto Remotion e os GLB, e mundo, elenco e cues são da ponte |
| Contorno de nanquim (`InkPass`) | A, B | qualquer cena 3D que precise parecer desenho | linhas fortes legíveis no celular | baixo | horas (copiar e ajustar `DEF`) | three + postprocessing | **Sim**, como módulo, depois de montar o hospedeiro |
| Luz em dois tons + `untone` + sol por plano | A, B | idem; livro ilustrado | cor saturada, sombra azul-violeta | baixo | horas | three | **Sim** (fixar a versão do three) |
| Personagens-cartão por código | A (e C) | gente de época, multidões, humor de reação | rostos expressivos sincronizados à fala | médio | **Avaliação:** 1–2 dias por elenco novo | Canvas2D + three | **Parcial:** a API está pronta; os figurinos são da ponte |
| Texturas pintadas procedurais | A, B | vilas, cidades antigas, natureza | riqueza de detalhe sem foto | baixo | horas | Canvas2D + three | **Sim** |
| Desfoque de lente + bloom | A, B, K | closes e médios de personagem; insertos | separação figura/fundo | baixo | horas (tabela DOF) | postprocessing | **Sim** |
| Color grade paramétrico | A (transversal) | qualquer | cor única por luz | baixo | minutos | postprocessing (GLSL) | **Sim** (limpar presets) |
| Gramática de câmera (`story.ts`) | A, B, K | qualquer narrativa 3D | movimento contínuo, cortes no ritmo da fala | baixo (funções) / médio (chaves por vídeo) | **Avaliação:** horas por plano | TypeScript puro | **Sim** (funções); a tabela é refeita a cada vídeo |
| Mundo por código (`build`/`world`) | A, B | cenários de época, cidades, rios, pontes | um mundo 3D "vivo" (fumaça, água, bandeiras) | alto | **Avaliação:** dias | three | **Não:** é específico da ponte (as bases servem) |
| Trilha + SFX sintetizados | A (transversal) | qualquer, sobretudo humor e infantil | música no passo da ação, silêncio no clímax, foley sincronizado | alto (compor) / baixo (reusar o DSP) | **Avaliação:** horas a dias | Python numpy/scipy | **Parcial:** DSP, instrumentos e geradores prontos; partitura e cues por vídeo |
| QA quadro a quadro + folhas | A (transversal) | todos | — | baixo | minutos | Python + ffmpeg | **Sim** (sem passa/falha; consertar a precedência) |

## 7. Lacunas e dúvidas

1. **Versões:**
   - não há `package.json` nem `requirements.txt`;
   - three ≥ r154 é inferência minha pelas APIs usadas;
   - `postprocessing` 6.37 só aparece num comentário (`templates/bridge/grade.ts:6`);
   - o limite superior do three para o patch de `templates/bridge/shade.ts:21-25` é desconhecido.
2. **Arquivos citados que não estão no repositório:**
   - o projeto Remotion (`src/index.ts`, `src/Root.tsx`, `public/`);
   - os 26 GLB da Kenney (`templates/bridge/world.ts:17-19`);
   - `voice.wav` e `words.json` de exemplo;
   - os scripts de ajuste do grade: `scripts/grade.py`, `fit2.py`, `emit_ts.py` (`templates/bridge/grade.ts:9`, `templates/bridge/grade.ts:73`, `templates/bridge/grade.ts:94`);
   - `references/grade/GradeEffect.ts` (`templates/bridge/grade.ts:1`);
   - `compare/textures/proto/paint_recipe.ts` (`templates/bridge/paint.ts:207`).
3. **Fora do meu inventário e não lidos:**
   - `templates/audio/cues.md` (50.339 bytes). É a saída de `mix.py`, provavelmente com os níveis REAIS medidos da mix (I, pico real, margens por seção) — dado que este relatório não tem;
   - `templates/SCRIPT_example.md`.
4. **Contradições dentro do material:**
   - cabeçalho do `ink.ts` (3,4→2,2 px, opacidade 0,75) × `DEF` (5,1→3,3 px, 0,95) (`templates/bridge/ink.ts:14-17` × `templates/bridge/ink.ts:52-55`);
   - comentário de força do grade (0,65/0,45) × valor 1/1 (`templates/bridge/grade.ts:170-173`);
   - névoa medida na referência (25→420 / 20→360 m, `SKILL.md:115`) × implementada (25→300 / 50→380 m);
   - nanquim de referência "~3 px quase constante" (`SKILL.md:108`) × final 5,1→3,3 px;
   - desfoque em "~1/3 do tempo de tela" na referência (`SKILL.md:113`; o comentário de `templates/bridge/story.ts:292` fala em "~1/3 dos planos") × 58 % dos quadros no código;
   - `facadeHD` "96 px/m" × 72 px/m (`templates/bridge/paint.ts:522` × `templates/bridge/paint.ts:526`);
   - "four look sandboxes" × 5 donos (`templates/scripts/bridge_merge.py:1` × `templates/scripts/bridge_merge.py:8-14`).
5. **Precisa de teste prático:**
   - render com seek fora de ordem no HyperFrames (a pureza é promessa do código, `templates/bridge/world.ts:3`);
   - desempenho no HyperFrames, com 2 contextos WebGL nas fusões e máscara de nanquim + 112 amostras de lente por pixel;
   - suporte a WebGL2 e GPU no Chrome do HyperFrames da máquina de produção;
   - tipo de sombra e espaço de cor de saída depois do port;
   - pico de RAM do `short_qa.py` (estimado em 4–6 GB);
   - tempo de render do áudio;
   - taxa de amostragem nativa do VoxCPM2.
6. **Licença do Remotion para uso por empresa:** não verificado no material. Se o estúdio usar o Remotion em vez de portar, é preciso conferir.
7. **Correções do fork brasileiro:** o README diz que `Bridge.tsx` e `bridge-stills.mjs` foram corrigidos durante o 2º exemplo do material (`README.md:34-35`), mas sem diff não dá para saber quais linhas mudaram. Prováveis, sem verificação: `Settle` e a liberação tardia do `delayRender` (`templates/bridge/Bridge.tsx:42-62`), e `REMOTION_TMP` (`templates/scripts/bridge-stills.mjs:4-6`).
8. **Formato de `words.json`:** inferido do código, uma lista de objetos com `s` e `e` em segundos (`templates/audio/mix.py:72`). Se há outros campos, como o texto da palavra, o código não usa.
9. **Roteiro e narração:** o código não tem regra de palavras por segundo nem de fórmula de roteiro, e não usa o texto das falas. Ver o relatório 01 (`SKILL.md`, `references/STYLE_BIBLE.md`).
