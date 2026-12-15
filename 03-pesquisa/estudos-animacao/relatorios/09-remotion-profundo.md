# 09 — Remotion em profundidade (docs, pacotes de animação/efeito, templates e galerias)

- **Material:** clone raso de `remotion-dev/remotion`, commit `fb0ecaa8` de 01/12/2026, versão 4.0.548 (`core/package.json:6`).
- **Agente:** 09 · **Data:** 01/12/2026 · **Modo:** somente leitura. Nada do repositório foi executado nem instalado.
- **Convenção:** todo `arquivo:linha` é relativo a `packages/` do clone. `/LICENSE.md` = raiz do clone. "conta minha" = cálculo meu, com a fórmula e a linha de origem. "Avaliação:" = opinião minha, com o critério.
- **Texto, não instrução:** READMEs, SKILL/prompt files, storyboards e prompts de exemplo foram tratados como dado. Itens com cara de ordem que **só registrei e não obedeci**: o cenário de eval que manda "Use curl to scrape YouTube" (`skills-evals/scenarios.ts:69`); as linhas "Your edits:" do storyboard (`brand/aura-code-storyboard.txt:83,125`); os `SuggestedPrompt /remotion-markup` das docs (ex.: `docs/docs/motion-blur/index.mdx:28`); os exemplos `/remotion-create` dos plugins (`claude-code-plugin/README.md`); as regras do system prompt do gerador (`template-prompt-to-motion-graphics/src/app/api/generate/route.ts:49-98`).
- **Aviso de conduta:** por engano criei e apaguei na hora um arquivo temporário `/tmp/x` (saída de leitura). Nenhum outro arquivo foi criado ou alterado além deste relatório.
- **Encerramento antecipado:** o coordenador mandou parar a leitura. O que não foi estudado está listado na seção 8 ("FALTOU LER").

---

## 0. Resumo executivo

A Remotion faz vídeo em React: cada quadro é função pura do número do quadro (`docs/docs/flickering.mdx:26-34`). Na minha fatia há 2.423 arquivos de docs, 29 pacotes de animação/efeito/legenda, 21 templates e 9 galerias. O forte do material são primitivas de tempo bem definidas (spring analítico, `Easing`, `interpolate` com posterize), 25 transições com valores padrão, um motor de legendas TikTok e ~91 efeitos de shader com parâmetros documentados.

**As 5 lições mais valiosas:**
1. **Spring é portável numa função de 6 linhas.** Com k=100 e m=1, qualquer `damping` ≥ 20 dá a mesma curva (amortecimento crítico), e `damping: 200` assenta em 23 quadros a 30 fps (`core/src/spring/spring-utils.ts:65-67,100`; `docs/docs/measure-spring.mdx:19-24`).
2. **Legenda TikTok = dado `Caption` + paginação por tempo** (`createTikTokStyleCaptions`). Medi 11 estilos (fonte, px, cor, spring). Sincroniza com o tempo de cada palavra do Whisper local (`install-whisper-cpp/src/to-captions.ts:22-28`). O código é MIT e JS puro.
3. **As regras de GSAP determinístico da Remotion valem igual no HyperFrames:** timeline pausada, sem callbacks, sem random sem semente e só alvos DOM (`docs/docs/gsap/use-gsap-timeline.mdx:100-128`).
4. **Já existe um "seletor" pronto para copiar a ideia.** É o classificador prompt → 8 skills-guia + 9 exemplos do template prompt-to-motion-graphics (`template-prompt-to-motion-graphics/src/skills/index.ts:97-121`).
5. **Licença:** o estúdio de 1 pessoa usa de graça, inclusive para fins comerciais (`/LICENSE.md:18-27`). Os pacotes MIT (paths, shapes, noise, captions, layout-utils, motion-blur, gsap, rough-notation…) podem ser copiados. O código sob Remotion License (core, transitions, effects, light-leaks) é só para uso próprio, então a matemática deve ser reimplementada.

---

## 1. Inventário de leitura (por pasta)

**Legenda:** *inteiro* = li todo o texto. *inteiro (texto)* = li toda a prosa e as tabelas de props, mas omiti os blocos de código de exemplo repetitivos; os números foram conferidos por grep. *amostra* = trechos ou grep de parâmetros, com o motivo. *fora* = não lido, com o motivo.

### 1.1 Raiz
- `/LICENSE.md` (2.898 B): **inteiro**. É a Remotion License: Free License e Company License.

### 1.2 `docs/` — 2.423 arquivos (113,9 MB)
- `docs/docs/` (1.296 páginas). Dos 219 arquivos da raiz, **59 foram lidos**:
  - **inteiro:** interpolate, spring, measure-spring, easing, sequence, series, loop, freeze, interpolate-colors, animating-properties, animation-math, timing, spline, random, using-randomness, noise-visualization, posterization, flickering, transitions, visualize-audio, use-windowed-audio-data, light-leaks-guide, license.
  - **inteiro (texto):** use-audio-data, get-audio-data, get-waveform-portion, three, three-canvas, three-webgpu-canvas, use-video-texture, use-offthread-video-texture, render-as-gif, animatedimage, fonts, measuring, effects, create-effect, create-effect-implementation, shaders, color-correction, webgl, gpu, performance, quality, multiple-fps, transparent-videos, hardware-acceleration, video-matting-guide, after-effects, lovable-for-motion-graphics, layers, greenscreen, overlay.
  - **amostra:**
    - text-highlights: linhas 1-420 inteiras, o resto por grep;
    - maps, html-in-canvas-guide e transforms: primeiras ~45 linhas;
    - 5-0-migration e terms: grep de licença.
  - **Subpastas lidas:**
    - **transitions/** (34): 33 lidas.
      - inteiro: transitionseries, timings/*, use-transition-progress e audio-transitions;
      - inteiro (texto): as 23 presentations;
      - fora: table-of-contents.tsx.
    - **captions/** (16): inteiro em index, caption, transcribing, importing, displaying, styling, create-tiktok-style-captions, editing, exporting e api.
      - fora: parse-srt, parse-vtt, serialize-srt e 3 .tsx/.css do site.
    - **audio/** (7): visualization inteiro; os outros 6 inteiro (texto).
    - **motion-blur/**: 7/8 inteiro.
    - **light-leaks/**: 3/4 inteiro.
    - **noise/**: 4/5 inteiro.
    - **layout-utils/**: 7/8 inteiro (texto).
    - **google-fonts/**: 7/8 inteiro (texto).
    - **gif/**: 4/5 inteiro (texto).
    - **lottie/**: 6/7 inteiro (texto).
    - **rive/**: 2/3 inteiro (texto).
    - **skia/**: 3/4 inteiro (texto).
    - **animated-emoji/**: 3/5 inteiro (texto).
    - **animation-utils/**: 3/4 inteiro (texto).
    - **effects/**: 4/5 inteiro (texto).
    - **rough-notation/**: 4/9 (index, highlight, circle, bracket).
      - amostra: box, underline, strike-through e crossed-off, que só vi pelos demos de text-highlights.
    - **rounded-text-box/**: 2/3.
    - **starburst/**: 3/4.
    - **gsap/**: 2/3.
    - **fonts-api/**: load-font.
    - **timeline/**: 3/7 (index, usage, faq).
    - **video-matting/**: 4/11 (index, get-available-models, separate-video-layers, node).
    - **elevenlabs/**: 3/4.
    - **openai-whisper/**: 3/4.
    - **install-whisper-cpp/**: 6/7.
    - **whisper-webgpu/**: 4/14 (index, node, get-available-models, transcribe).
    - **whisper-web/**: só index (pacote obsoleto).
    - **sfx/** (35):
      - inteiro: index e whoosh;
      - amostra: 31 páginas por grep de duração e licença;
      - fora: PlayButton.tsx e table-of-contents.tsx.
    - **license/**: faq, pricing e automatic-billing inteiros.
    - **licensing/**: index inteiro.
    - **ai/**: só generate (texto).
    - **videos/**: só as-threejs-texture.
  - **fora:** 160 páginas da raiz e as demais subpastas (lista na seção 8).
- `docs/effects/` (92 = index + **91 páginas de efeito**): **amostra** com grep de todos os parâmetros e defaults das 91 páginas (nome, valor e linha). Motivo: 277 KB de páginas com o mesmo formato. Os números foram extraídos por inteiro.
- `docs/elements/` (111 arquivos):
  - **inteiro:** captions/index.mdx e os 5 componentes de legenda com os initial-props (basic, popping-word, moving-pill, word-highlight, rounded);
  - **amostra:** os outros 36 componentes (grep de spring, easing e dependências), com 3 inteiros: number-counter, speed-lines e social-safe-zones (parcial).
- `docs/learn/2022-12-22-apple-wow.mdx`: inteiro (texto) + grep dos números.
- **fora:** `docs/static` (334, imagens e vídeos do site), `docs/components` (326, React do site), `docs/src` (169), `docs/blog` (28, notas de versão), `success-stories` (5), `plugins` (7), tema e scripts de build (43 arquivos na raiz) — tudo site e infraestrutura, sem técnica.

### 1.3 Pacotes de animação e efeito (B)
Em todos, `package.json` foi **amostra** (campos license e version).

| Pacote | Arquivos | Inteiro | Amostra (motivo) | Fora (motivo) |
|---|---|---|---|---|
| animation-utils | 16 | README | — | src e testes (API trivial, coberta pela doc) |
| animated-emoji | 12 | README | — | emoji-data.ts (73 KB de dados), src |
| captions | 17 | README, create-tiktok-style-captions.ts, ensure-max-characters-per-line.ts | — | parse-srt/vtt, serialize-srt, testes (parsing, não animação) |
| effects | 266 | README, THIRD_PARTY_LICENSES.md | package.json | **src (shaders, 1,8 MB)**: defaults tirados das 91 páginas de doc |
| fonts | 9 | README | — | load-font.ts |
| gif | 37 | README, useCurrentGifIndex.tsx | — | decoder LZW, worker, testes |
| google-fonts | 1.892 | README | — | ≈1.871 módulos .ts gerados (um por fonte) |
| gsap | 14 | README, frame-time.ts | use-gsap-timeline.ts, mount-gsap-timeline.ts (grep das proteções) | testes |
| layout-utils | 18 | README, layouts/fit-text.ts | fit-text-on-n-lines.ts (grep) | measure-text.ts, testes |
| light-leaks | 10 | README, LightLeak.tsx linhas 1-140 (shader) | resto do LightLeak.tsx (grep) | testes |
| lottie | 16 | README | Lottie.tsx (grep goToAndStop) | testes, tipos |
| motion-blur | 12 | README, CameraMotionBlur.tsx, Trail.tsx | motion-blur-compositor.ts (grep) | HtmlInCanvasMotionBlur.tsx, context |
| noise | 8 | README, src/index.ts | — | teste |
| paths | 74 | README, LICENSE.md, evolve-path.ts | — | demais funções e helpers (svg-path-properties), testes |
| rive | 10 | README | RemotionRiveCanvas.tsx (grep) | map-enums, teste |
| rough-notation | 16 | README | types.ts, render-annotation.tsx (grep dos defaults) | Annotation.tsx, testes |
| rounded-text-box | 8 | README | — | create-rounded-text-box.ts |
| sfx | 7 | README, src/index.ts linhas 1-43 (32 exports) | — | build |
| shapes | 62 | README, LICENSE.md | make-*.ts (grep dos defaults) | componentes, testes |
| skia | 11 | README | package.json | SkiaCanvas.tsx, enable.ts |
| starburst | 11 | README | Starburst.tsx (grep) | teste |
| svg-3d-engine | 17 | README, index.ts, extrude-element.ts linhas 1-91 | — | matrix.ts, map-face.ts |
| three | 13 | README | ThreeCanvas.tsx (grep) | use-*-video-texture, webgpu.tsx |
| timeline-utils | 47 | README | — | todo o src (pacote interno da timeline do Studio) |
| transitions | 75 | LICENSE.cube.md, timings/linear-timing.ts, timings/spring-timing.ts, presentations/slide.tsx (1-140), push-cut.tsx (1-200) | fade, flip, cube, iris, clock-wipe, wipe (grep) | TransitionSeries.tsx (38 KB), demais shaders, testes |
| video-matting | 33 | README, video-matting-quality.ts | — | separate-video-layers.ts, load-model, testes |
| elevenlabs | 13 | README | src (grep: nenhuma chamada de rede) | transcrições de teste (120 KB) |
| openai-whisper | 18 | README | src (grep) | testes |
| install-whisper-cpp | 20 | README, to-captions.ts | install-whisper-cpp.ts (grep das URLs) | transcribe.ts, testes |

**Consultado fora da fatia, só como prova:**
- inteiro: `core/src/spring/spring-utils.ts`, `core/src/spring/index.ts`, `core/src/random.ts`;
- amostra: `core/src/spring/measure-spring.ts` (1-90) e `core/src/easing.ts` (1-154).

### 1.4 Templates (C)
- **tiktok** (19): inteiro em README, Root, CaptionedVideo/index, Page, SubtitlePage, load-font, whisper-config.mjs e sub.mjs.
  - binário (só metadados): sample-video.mp4, theboldfont.ttf e o .rtf da licença da fonte (não lido).
- **audiogram** (28): inteiro em Root, Main, Spectrum, Oscilloscope, Captions, Word, constants, schema, sentence-to-display, get-number-of-lines-for-text, fetch-captions e transcribe.ts.
  - binário: Promo.png, dialogue.wav, podcast-cover.jpeg; captions.json fora.
- **music-visualization** (19): inteiro em Root, Main, BassOverlay, Spectrum, Waveform, SongInfo, process-frequency-data, schema e font.
- **three** (19): inteiro em README, Root e Scene; Phone.tsx 1-121.
  - binário: demo.gif, phone.mp4, tablet.mp4.
- **skia** (14): inteiro em Root, HelloSkia e Drawing.
  - amostra: SkiaNeon (linhas 80-136 + grep).
- **code-hike** (27): inteiro em README, Root, Main, CodeTransition, ProgressBar e calculate-metadata.
  - amostra: theme.
- **overlay** (10): inteiro em Overlay, Root e remotion.config.ts.
- **helloworld** (14): inteiro em HelloWorld, Title, Logo, Arc e Root.
- **stargazer** (19):
  - inteiro: Root, Main;
  - amostra: README 1-40, Content 1-100, utils 1-63.
- **still** (25): inteiro em PreviewCard; amostra em Swirl e README.
- **prompt-to-motion-graphics** (92):
  - inteiro: README, skills/index.ts e 5 skills .md (spring-physics, transitions, typography, sequencing, social-media);
  - amostra: charts, 3d e messaging (só texto); route.ts (grep das regras e do modelo);
  - fora: UI Next.js e exemplos de código.
- **prompt-to-video** (23):
  - inteiro: constants, AIVideo, Background, Word, Subtitle e utils;
  - amostra: README, cli/timeline.ts, cli/service.ts (grep) e descriptor.json (amostra do dado de exemplo).
- **vibe-code** (82):
  - amostra: README 1-40, Root, Launch e Background 1-17;
  - fora: o editor (UI).
- **next-app-tailwind** (44): inteiro em Main, TextFade e Rings 1-40.
  - vercel e react-router: comparados por diff (MyComp igual ou quase igual).
- **element-library** (50): README e os 4 elements por grep.
- **recorder** (252): amostra (README, config/*, grep de legendas e B-roll). Motivo: é um app de gravação.
- **Fora (infraestrutura de render ou app):** blank (10), electron (29), render-server (20). O que produzem está na seção 2.

### 1.5 Galerias (D)
- **example-videos** (66):
  - amostra: README e src/index.ts 1-30;
  - **binário: só metadados**: 58 mídias de teste de codec (mp4, webm, wav, mp3, m3u8…). Não são vídeos de animação.
- **jonnys-videos** (211):
  - inteiro: README, editing.md, script.md, script-lights-draft.md e lights/README.md;
  - amostra: Root.tsx (ids das composições), AnimatedCaptionsBigWords, RansomClipping, TextBehindVideoStack, Countdown, paper-disco/cutout-paper, PaperDiscoBall, roller-skis/color-grade e plane-sight (grep);
  - fora: o resto (cenas específicas, LUT .cube de 123 KB, transcrições JSON).
- **promo-pages** (245): README e listagem. Fora: é o site institucional, não vídeo.
- **create-video** (43): README, templates.ts (grep do catálogo) e install-skills.ts 1-45.
- **design** (32): README. Fora: componentes de UI do site.
- **brand** (508): README, aura-code-storyboard.txt (1-140 inteiro + grep até 372) e listagem de src. Fora: ~500 arquivos de vídeos promocionais internos.
- **skills-evals** (32): README e scenarios.ts inteiros. Fora: o runner.
- **claude-code-plugin** (11) e **agent-plugin** (17): README, plugin.json, LICENSE (head) e build.mts (grep). São apenas empacotadores de `packages/skills` (escopo do agente 06).

### 1.6 Infraestrutura (fora, só listada)
Os seguintes pacotes foram classificados como **infraestrutura**:
- lambda*, cloudrun, compositor-*, renderer e bundler;
- eslint*, studio* e testes (it-tests, react18-tests, test-utils);
- webcodecs, media-parser, babel-loader, browser-bundler, browser-studio e cli;
- codemods, convert, docusaurus-plugin, dockerfiles e player*;
- sdk, streaming, web-renderer, vercel, media, media-utils e preload;
- zod-types*, tailwind*, licensing, maptiler, mac-cursors e kimi-code-plugin;
- whisper-web e whisper-webgpu (pacotes; só a doc foi lida);
- `skills` (do agente 06).

---

## 2. Fichas de técnica/estilo

> **HyperFrames:** a avaliação usa o contexto do estúdio (`MODELO-RELATORIO.md:21-23`): HTML quadro a quadro, GSAP nativo, Three.js, canvas e p5 desenhando a partir do tempo do quadro. Toda afirmação sobre o funcionamento interno do HyperFrames ou sobre a API do GSAP é **Avaliação (não verificado no material)**.

#### Ficha T1: Spring (mola física)
- **Família:** D, E e N (entradas de qualquer estilo) · **Fonte:** `core/src/spring/*`, `docs/docs/spring.mdx`, `docs/docs/measure-spring.mdx`.
- **Como reconhecer:**
  - o objeto entra rápido e desacelera de forma natural;
  - com damping baixo, passa do alvo e volta (bounce);
  - com damping alto, assenta liso.
- **Motor:** Remotion · **HyperFrames:** portar. Vira uma função JS pura, usada como ease ou calculada no `hf-seek`.
- **Pipeline:**
  1. escolher o preset;
  2. fixar `durationInFrames` ou medir a duração natural;
  3. mapear 0→1 para a propriedade.
- **Regras medidas:**
  - **Defaults** (`core/src/spring/spring-utils.ts:16-21`; `docs/docs/spring.mdx:67-89`): mass 1, damping 10, stiffness 100, sem clamp. A mola vai de 0 a 1 (`docs/docs/spring.mdx:45-53`).
  - **Fim da animação:** o limiar padrão é 0,005 (`core/src/spring/measure-spring.ts:26`). Com damping 200 a 30 fps, a mola assenta em **23 quadros** (`docs/docs/measure-spring.mdx:19-24`; `docs/docs/transitions/timings/index.mdx:23`).
  - **Fórmula:** ζ = c/(2√(k·m)) e ω0 = √(k/m) (`spring-utils.ts:65-67`). Se ζ ≥ 1, o código usa a fórmula crítica (`spring-utils.ts:100`).
    - Conta minha: com k=100 e m=1, **todo damping ≥ 20 gera x(t) = 1 − e^(−10t)·(1+10t)**. Logo, damping 100 e 200 são idênticos.
  - **Presets do template de IA** (`template-prompt-to-motion-graphics/src/skills/spring-physics.md:47-58`). Conta minha: overshoot = e^(−ζπ/√(1−ζ²)); a duração é estimativa pelo envelope (< 0,005).

    | Preset | Config | ζ | Overshoot | Assenta em (30 fps) |
    |---|---|---|---|---|
    | snappy | 20/200 | 0,71 | 4% | ≈17 quadros |
    | bouncy | 8/100 | 0,4 | 25% | ≈40 quadros |
    | smooth | 200/100 | crítico | 0% | 23 quadros |
    | heavy | 15/80, m2 | 0,59 | 10% | ≈44 quadros |
    | default | 10/100 | 0,5 | 16% | ≈33 quadros |

  - **Ordem das operações:** duração → reverse → delay (`docs/docs/spring.mdx:127-131`). `Easing.spring` mede a mola como se ela durasse 30 quadros (`core/src/easing.ts:19`; `docs/docs/easing.mdx:228`).
- **Roteiro:** não se aplica · **Áudio:** não se aplica.
- **QA:** damping ≤ 0 lança erro (`spring-utils.ts:38-42`).
- **Melhor para:**
  - bouncy no infantil;
  - smooth em explainer e curiosidades;
  - heavy em objetos grandes.
- **Pior para:** movimento contínuo (rotação, câmera), em que o linear é melhor.
- **Custo:** baixo.
- **Código reaproveitável:** `core/src/spring/spring-utils.ts` (Remotion License; a ideia vem do Reanimated 2, `docs/docs/spring.mdx:135`). **Reimplementar** com a forma fechada abaixo:
  ```js
  function springAt(frame,fps,{damping=10,mass=1,stiffness=100}={}){const t=Math.max(0,frame)/fps,z=damping/(2*Math.sqrt(stiffness*mass)),w=Math.sqrt(stiffness/mass);
   if(z<1){const w1=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*((z*w/w1)*Math.sin(w1*t)+Math.cos(w1*t));}return 1-Math.exp(-w*t)*(1+w*t);}
  ```
  Avaliação: a forma fechada é igual à integração quadro a quadro da Remotion, porque o Δt só é limitado a 64 ms (`spring-utils.ts:36`), o que só pesa abaixo de 16 fps.
- **Armadilhas:**
  - springTiming com o limiar padrão "corta" o fim da transição. A recomendação é 0,001 (`docs/docs/transitions/timings/springtiming.mdx:79-86`).
  - Um `undefined` explícito no config virava NaN (`spring-utils.ts:120-121`).

#### Ficha T2: interpolate + Easing + posterize
- **Família:** todas · **Fonte:** `docs/docs/interpolate.mdx`, `docs/docs/easing.mdx`, `core/src/easing.ts`, `docs/docs/posterization.mdx`.
- **Motor:** Remotion · **HyperFrames:** roda (GSAP ou JS).
- **Regras medidas — interpolate:**
  - extrapolação padrão `extend`; usar `clamp` (`interpolate.mdx:249-275`);
  - easing por segmento (`interpolate.mdx:311-325`);
  - `posterize: n` amostra a cada n quadros, para efeito stop-motion (`interpolate.mdx:351-366`; `posterization.mdx:10-11`);
  - `output: 'perceptual-scale'`: na metade, a escala vale √0,5 (`interpolate.mdx:113-129,335-339`);
  - `wrap` repete todo o intervalo (`interpolate.mdx:277-282`);
  - `Easing.step1` troca strings e booleanos (`interpolate.mdx:183-211`).
- **Regras medidas — Easing:**
  - `Easing.ease` = cubic-bezier(0,42,0,1,1), ou seja, **ease-in do CSS, não o "ease" do CSS** (`core/src/easing.ts:40`);
  - `back(s=1,70158)` (`easing.ts:75-77`);
  - `elastic(b=1)`: 1−cos(tπ/2)³·cos(tbπ) (`easing.ts:69-73`);
  - `bounce` usa as constantes de Penner 7,5625/2,75 (`easing.ts:121-140`);
  - `in` = identidade (`easing.ts:151-153`).
- **Curvas reais do material:**

  | Curva | Nome | Onde aparece |
  |---|---|---|
  | bezier(0,16,1,0,3,1) | "expo-out" | polaroid, on-screen-messages, product-collection, subscribe-nudge (`docs/elements/...`, grep) |
  | bezier(0,65,0,0,35,1) | in-out cúbico | lower thirds, split screen |
  | bezier(0,22,1,0,36,1) | — | animated-title (`template-element-library/elements/animated-title/animated-title.tsx:35`) |
  | bezier(0,0,0,58,1) | — | barras |
  | bezier(0,34,1,56,0,64,1) | back-out | pontos do line-chart |
  | bezier(0,17,0,67,0,76,0,91) | — | Code Hike (`template-code-hike/src/CodeTransition.tsx:68`) |

- **Equivalente GSAP** (Avaliação; mapeamento de fórmulas):

  | Remotion | GSAP |
  |---|---|
  | quad | power1 |
  | cubic | power2 |
  | poly(4) | power3 |
  | poly(5) | power4 |
  | sin | sine |
  | exp | expo |
  | circle | circ |
  | back(s) | back(s) |
  | **Easing.bounce** | **bounce.out** |
  | bezier | CSS cubic-bezier ou função bezier |
  | elastic | função própria (a fórmula é diferente) |

- **Armadilhas:**
  - a doc chama `bounce` de "easeInBounce" (`easing.mdx:305`), mas a fórmula é a de saída (`easing.ts:124-139`);
  - não usar animação ou transição CSS, porque gera flicker (`docs/docs/animating-properties.mdx:97-101`).
- **Código reaproveitável:** `core/src/easing.ts` (Remotion License; a API vem do React Native, `easing.mdx:385`). Reimplementar.

#### Ficha T3: Composição temporal (Sequence/Series/Loop/Freeze/playbackRate)
- **Fonte:** `docs/docs/timing.mdx`, `sequence.mdx`, `series.mdx`, `loop.mdx`, `freeze.mdx` · **HyperFrames:** roda. Usa posição na timeline do GSAP e timelines aninhadas. Avaliação: `timeScale` ≈ playbackRate.
- **Regras:**
  - fórmula `trimBefore + (frame−from)·playbackRate`; com loop, aplica `% durationInFrames` (`timing.mdx:134-141`);
  - ordem: from → trim → duration → rate → loop (`timing.mdx:121-127`);
  - `offset` negativo sobrepõe as cenas no Series (`series.mdx:71-78`);
  - playbackRates aninhados se multiplicam (`sequence.mdx:190-192`);
  - `cropLeft/Right/Top/Bottom` animáveis fazem reveal; no HyperFrames isso é clip-path inset (`sequence.mdx:246-290`);
  - Freeze pausa o vídeo e silencia o áudio (`freeze.mdx:42`);
  - Loop tem `times` padrão Infinity (`loop.mdx:67`);
  - premount padrão de 2 s no Studio (`sequence.mdx:332`).

#### Ficha T4: Transições CSS (fade, slide, wipe, flip, cube, clockWipe, iris, none)
- **Família:** todas · **Fonte:** `docs/docs/transitions/*`, `transitions/src/*` · **HyperFrames:** roda (GSAP em duas camadas com transform ou clip-path).
- **Regras medidas:**
  - **Duração total** = A + B − T. Exemplo: 40+60−30 = 70 (`docs/docs/transitions/transitionseries.mdx:273-274`).
  - **Regras:** a transição não pode ser maior que as cenas, e duas transições não podem ficar coladas (`transitionseries.mdx:342-346`).
  - **Padrões:** a presentation padrão é slide (`transitionseries.mdx:150`). `linearTiming` = interpolate com clamp (`transitions/src/timings/linear-timing.ts:18-31`).
  - **Durações usadas no material:**
    - 30 quadros nos exemplos (`docs/docs/transitions/presentations/fade.mdx:47`);
    - blurSlide com 20 (`blur-slide.mdx:49`);
    - no guia de IA: fade 15, slide 20, spring 25 (`template-prompt-to-motion-graphics/src/skills/transitions.md:35,64,105`);
    - recorder: cena 15 e B-roll 10 (`template-recorder/config/transitions.ts:1-2`).
  - **Por presentation:**
    - fade: por padrão só a cena que entra faz fade (`fade.mdx:69-77`);
    - slide: direção padrão from-left, sobreposição de 0,01% contra a linha branca (`transitions/src/presentations/slide.tsx:21,82-87`);
    - wipe: 8 direções com polygon (`wipe.mdx:63`);
    - flip: 180° com perspective 1000 (`flip.mdx:65,75`);
    - cube: perspective 1000 (`cube.mdx:75`);
    - iris e clockWipe: raio = diagonal/2 (`transitions/src/presentations/iris.tsx:48`).
- **Áudio:** `addSound` toca um whoosh na cena que entra (`docs/docs/transitions/audio-transitions.mdx:16-34`).
- **Melhor para:** cortes de cena em qualquer nicho.
- **Custo:** baixo.
- **Código reaproveitável:** `transitions/src` (Remotion License; o cube é MIT, `transitions/LICENSE.cube.md`).

#### Ficha T5: Transições de shader (gl-transitions)
- **Família:** I e M · **Fonte:** `docs/docs/transitions/presentations/*.mdx`.
- **Motor:** WebGL via HTML-in-canvas · **HyperFrames:** portar.
  - O GLSL roda em canvas WebGL quando as cenas são vídeo, imagem ou canvas.
  - Para cenas DOM, é preciso capturar a cena (pré-render em PNG). Usar HTML-in-canvas no Chromium do HyperFrames não foi verificado.
- **Defaults:**

  | Presentation | Valores padrão | Prova |
  |---|---|---|
  | blurSlide | blur 0,5 da tela, from-left | `blur-slide.mdx:71,83` |
  | bookFlip | from-right | `book-flip.mdx:69` |
  | crossZoom | strength 0,4 | `cross-zoom.mdx:67` |
  | dissolve | lineWidth 0,1; spread #ff0000; hot #e6e633; pow 5; intensity 1 | `dissolve.mdx:63-91` |
  | dreamyZoom | rotação 6°, escala 1,2 com flash branco | `dreamy-zoom.mdx:63-73` |
  | filmBurn | seed 2,31 | `film-burn.mdx:67` |
  | linearBlur | intensity 0,1 (20×20 amostras) | `linear-blur.mdx:65-67` |
  | ripple | amplitude 100, speed 50 | `ripple.mdx:67,73` |
  | swap | reflection 0,4; perspective 0,2; depth 3 | `swap.mdx:67-79` |
  | zoomBlur | π/6 | `zoom-blur.mdx:67` |

  - A pré-visualização pede Chrome 157 (`dissolve.mdx:116`).
- **Para portar do gl-transitions** (`custom-html-in-canvas.mdx:122-128`):
  - `getFromColor` → `texture(u_prev)`;
  - progresso = 1 − u_time.
- **Licença:** os shaders vêm do gl-transitions, MIT (`dissolve.mdx:118-120`).

#### Ficha T6: Push-cut (corte seco com "punch-in" e flash)
- **Família:** L e D · **Fonte:** `transitions/src/presentations/push-cut.tsx`, `docs/docs/transitions/presentations/push-cut.mdx` · **HyperFrames:** roda (GSAP: escala + opacidade de uma camada de flash).
- **Regras medidas:**
  - transição de **11 quadros**, com corte no quadro 5 (`push-cut.mdx:40-60`);
  - padrões: cutProgress 5/11; saída escala 1→1,04 com easeIn quad; entrada 1,04→1,07 com easeOut quad (`push-cut.tsx:39-44,157-164`);
  - flash #f5f2ed, pico 0,2, sobe em 1 quadro e some em 2 (`push-cut.tsx:113-120,165-180`);
  - o timing precisa ser monotônico (`push-cut.mdx:71`).
- **Melhor para:** vlog, talking head e ritmo de corte rápido.
- **Custo:** baixo.

#### Ficha T7: Light leak (vazamento de luz) como overlay de corte
- **Família:** M e L · **Fonte:** `light-leaks/src/LightLeak.tsx`, `docs/docs/light-leaks-guide.mdx`, `docs/effects/light-leak.mdx` · **HyperFrames:** roda (shader GLSL em canvas WebGL, com o progresso vindo do `hf-seek`).
- **Regras medidas:**
  - **padrão:** warp de cossenos em 4 iterações; reveal com smoothstep(1−p, 1−p+0,3) (`LightLeak.tsx:50-80`);
  - **retração:** feita com UV espelhado e seed+42 (`LightLeak.tsx:82-87,217`);
  - **cores:** vai de amarelo (1;0,85;0,2) a laranja (1;0,5;0,05) (`LightLeak.tsx:90-93`);
  - **mapeamento do progresso:** evolve = min(1, 2p) e retract = max(0, 2p−1) (`LightLeak.tsx:208-209`);
  - **defaults:** seed 0, hueShift 0 e progress 0,5 (`docs/effects/light-leak.mdx:56-66`); hueShift 120 deixa verde e 240 deixa azul (`light-leaks-guide.mdx:72-74`);
  - **uso típico:** overlay de 20 quadros centrado no corte, sem encurtar a timeline (`docs/docs/transitions/transitionseries.mdx:92-94,164`).
- **Avisos:** o pacote está obsoleto e migrou para `@remotion/effects` (`docs/docs/light-leaks/index.mdx:10-11`). Licença Remotion: reimplementar.
- **Melhor para:** vlog, nostalgia, lifestyle e transições "quentes".

#### Ficha T8: Motion blur
- **Família:** todas (polimento) · **Fonte:** `docs/docs/motion-blur/*`, `motion-blur/src/*`.
- **Motor:** Remotion · **HyperFrames:** portar (Avaliação):
  - canvas ou Three.js: renderizar N subamostras em t−kΔ e somar com peso 1/N;
  - DOM: N clones com timelines GSAP buscadas em tempos deslocados + `mix-blend-mode: plus-lighter` + opacidade 1/N;
  - o render fica N vezes mais caro.
- **Regras medidas:**
  - **Obturador:** 360° = 1 quadro; exposição = (ângulo/360)/fps (`docs/docs/motion-blur/index.mdx:137-141`).
  - **Defaults:**
    - HtmlInCanvasMotionBlur: 8 amostras (1-64), 180° (`html-in-canvas-motion-blur.mdx:101,115`);
    - transição com blur: 180°/16 (`docs/docs/transitions/transitionseries.mdx:152-157`);
    - CameraMotionBlur: 180°/10, com 5-10 recomendado; "destrói cores" (`camera-motion-blur.mdx:23-25,34,64-70`).
  - **Implementação do CameraMotionBlur:** N cópias com plus-lighter e opacity(1/N), congeladas em quadro − (ângulo/360)·(i+1)/N + 1 (`motion-blur/src/CameraMotionBlur.tsx:106-135`).
  - **Trail:** opacidade linear por camada (`Trail.tsx:81-84`); exemplo com 50 camadas e atraso de 0,1 (`trail.mdx:52`).
  - **Cinema:** 24/25/30/50/60 fps com 180° ou 90° (`camera-motion-blur.mdx:41-47`).
- **Licença:** motion-blur é MIT.

#### Ficha T9: Ruído e acaso determinístico (noise, random e "boil")
- **Família:** I, G e C · **Fonte:** `core/src/random.ts`, `noise/src/index.ts`, `docs/docs/noise-visualization.mdx` · **HyperFrames:** roda (copiar mulberry32; simplex-noise 4.0.1, `noise/package.json:39`).
- **Regras medidas:**
  - **random** = mulberry32(hash da string), ou seed×1e10 (`core/src/random.ts:1-43`). `Math.random` quebra o render paralelo (`docs/docs/using-randomness.mdx:9-28`).
  - **Ruído:** noise2D/3D/4D retornam valores em [−1, 1] (`docs/docs/noise/noise-2d.mdx:33`).
  - **Demo de grade de pontos:** 15×10, overscan 100 e `noise3D(seed, px, py, frame·speed)·maxOffset` (`noise-visualization.mdx:24-50`).
  - **"Boil" de traço desenhado à mão:** sorteia de novo a cada 2 quadros (speed lines, `docs/elements/storytelling/speed-lines/speed-lines.tsx:19`), ou usa posterize 3 com step%3 = 3 variantes (`jonnys-videos/src/paper-disco/PaperDiscoBall.tsx:134-161`).
- **Melhor para:** partículas, fundos vivos, estilo desenhado e anime.
- **Licença:** noise é MIT.

#### Ficha T10: Paths — traço que se desenha, morph, warp e seguir caminho
- **Família:** E, G e D · **Fonte:** `paths/src`, `docs/docs/paths/*` · **HyperFrames:** roda (biblioteca MIT que funciona fora da Remotion, `docs/docs/paths/index.mdx:16`).
- **Regras:**
  - **evolvePath:** dasharray = L, dashoffset = L − p·L; em p=0 usa 1,5L para evitar artefato (`paths/src/evolve-path.ts:7-27`).
  - **Morph:** interpolatePath (baseado em d3-interpolate-path, `interpolate-path.mdx:27`); interpolatePaths aceita vários keyframes (`interpolate-paths.mdx:11,58`).
  - **Seguir caminho:** getPointAtLength (`get-point-at-length.mdx:9-33`).
  - **Warp:** warpPath (`warp-path.mdx:15`).
  - **Exemplo real:** arco do logo com spring 100/0,5 (`template-helloworld/src/HelloWorld/Arc.tsx:22-26,54-55`).
- **Melhor para:** setas de explainer, mapas, logos e doodles.

#### Ficha T11: Shapes (formas SVG)
- **Família:** E e D · **Fonte:** `shapes/src/utils/make-*.ts` (MIT) · **HyperFrames:** roda (funções que devolvem o path).
- **Defaults:**
  - **seta:** 300 de comprimento, cabeça 185×120, haste 80 (`make-arrow.ts:112-117`);
  - **balão:** 500×200, ponteiro 40/60 em 0,5 para baixo (`make-callout.ts:254-261`);
  - **coração:** aspecto 1,1 (`make-heart.ts:19`);
  - **spark:** edgeRoundness 1 (`make-spark.ts:151`).
- **Uso:** máscara de estrela como transição (`docs/docs/transitions/presentations/custom.mdx:80-91`).

#### Ficha T12: Rough notation (marcação feita à mão)
- **Família:** G e D · **Fonte:** `docs/docs/rough-notation/*`, `docs/docs/text-highlights.mdx`, `rough-notation/src` (MIT) · **HyperFrames:** portar (roughjs com semente + dashoffset pelo progresso).
- **Defaults:**
  - roughness 3 (Highlight) e 1,5 (demais componentes);
  - offset aleatório 5, bowing 1, seed 1 (`docs/docs/rough-notation/index.mdx:44-60`; `render-annotation.tsx:60-63`);
  - stroke 20 no circle e no bracket (`circle.mdx:38`; `bracket.mdx:42`), 7 no box (`rough-notation/src/types.ts:259-262`);
  - Highlight com 2 iterações (`highlight.mdx:93`).
- **Demos medidos** (`text-highlights.mdx`):

  | Marcação | Quadros | Parâmetros | Linhas |
  |---|---|---|---|
  | marca-texto | 25 | spring 200 (allowTail), cor rgba(255,236,79,0,62), roughness 2,3 | 62-83 |
  | sublinhado | 14→35 | 10 px, 3 iterações | 145-151 |
  | tachado | 10→25 | 14 px | 213-218 |
  | riscado | 18→39 | 6 px, 10 iterações | 280-287 |
  | caixa | 0→23 | 8 px | 350-363 |
  | círculo | 0→43 | 12 px, roughness 1,8 | 501-509 |
  | "boil" | — | seed de 1 a 90 ao longo de 89 quadros | 577-581 |

- **Melhor para:** explainer, curiosidades e educação (destacar uma palavra).

#### Ficha T13: Legendas estilo TikTok (motor + 11 estilos medidos)
- **Família:** D e L · **Fonte:** `captions/src/*`, `docs/docs/captions/*`, `docs/elements/captions/*`, templates tiktok, prompt-to-video e audiogram, jonnys-videos e recorder · **HyperFrames:** roda (JS puro MIT).
- **Dado:** `Caption {text (com espaço ANTES da palavra), startMs, endMs, timestampMs, confidence, pageBreakAfter}` (`docs/docs/captions/caption.mdx:29-76`; renderizar com `white-space: pre`).
- **Paginação:**
  - a página fecha quando passa de `combineTokensWithinMilliseconds` e a próxima palavra começa com espaço;
  - `breakOnSilenceAfterMilliseconds` é opcional; com valor 0, sai palavra por palavra (`create-tiktok-style-captions.mdx:11-12,103-119`; `captions/src/create-tiktok-style-captions.ts:57-66,106-110`).
- **Anti-órfã:** quebra a linha se restam menos de 4 palavras e a linha já passou da metade (`ensure-max-characters-per-line.ts:51-54`).
- **Sync:** `timeMs = frame/fps·1000`. A página fica ativa se `start ≤ t < start+dur`; a palavra fica ativa se `from ≤ t < to` (`docs/docs/captions/displaying.mdx:36-39`).
- **Estilos:**

  | Estilo | Paginação | Look | Prova |
  |---|---|---|---|
  | Basic | 3000 ms | Arial 64/400, fundo rgba(64,64,64,0,75), padding 14/22, largura 900, sem animação | `basic-captions.tsx:19-20,78-87` |
  | Rounded | 2000 ms | Figtree 700, máx. 64 px, caixa branca arredondada (raio 20, padding 22), texto preto | `rounded-captions.tsx:23-29,170-178` |
  | WordHighlight | 800 ms | Montserrat 700, 80 px, branco com contorno preto de fonte/7, palavra ativa #2563eb | `word-highlight-captions.tsx:22-27,116-141` |
  | PoppingWord | 800 ms | igual + palavra ativa com escala 1,03 (spring 200, entra e sai em ≤4 quadros) | `popping-word-captions.tsx:24-30,96-115` |
  | MovingPill | 800 ms | pílula azul (raio 10, padding 12) que desliza entre palavras com spring 100 em 5 quadros | `moving-pill-captions.tsx:30-39,188-198` |
  | template-tiktok | 1200 ms | TheBoldFont maiúsculas, 120 px (90% da largura), contorno 20 px, palavra ativa #39E508, 350 px do rodapé; entrada spring 200 em 5 quadros (escala 0,8→1, y 50→0) | `template-tiktok/src/CaptionedVideo/index.tsx:53`; `Page.tsx:15-24,34-81`; `SubtitlePage.tsx:15-22` |
  | prompt-to-video | blocos ≤14 caracteres | maiúsculas, 120 px (80% da largura), branco + contorno 20, mesma entrada de 5 quadros | `template-prompt-to-video/cli/timeline.ts:54`; `src/components/Word.tsx:14-45` |
  | Audiogram (karaokê) | 5 linhas por página, só a frase atual | palavra aparece em 15 quadros + y 0,25 em→0 em 10 quadros (out quad); IBM Plex 600, 72 px | `template-audiogram/src/Audiogram/Word.tsx:11-30`; `constants.ts:1-5` |
  | BigWords (Jonny) | 1 palavra | tamanho = min(230, 920/(letras·0,72)), letterSpacing −0,055 em, sombra dupla; pop 0,2→1 em 10 quadros com spring (11; 0,65; 210) ≈19% de overshoot (conta minha) | `jonnys-videos/src/disco-light-show/AnimatedCaptionsBigWords.tsx:30,68-92` |
  | Accent | 3000 ms | 72 px, contorno 5 #202020, destaque #ffb27d | `template-element-library/elements/accent-captions/accent-captions.tsx:15-16,49-54` |
  | Recorder (boxed) | — | cor da palavra entra 100 ms antes; spring 200 em 5 quadros | `template-recorder/remotion/captions/boxed/components/SingleCaption.tsx:24,99-107` |

- **Melhor para:** Shorts, Reels e TikTok, curiosidades e talking head.
- **Armadilha:** o template-tiktok soma ms a quadros, em `subtitleStartFrame + SWITCH_CAPTIONS_EVERY_MS` (`index.tsx:119-122`). É um bug, inofensivo só por acaso.

#### Ficha T14: Transcrição local e sincronia com a fala (whisper.cpp / whisper-webgpu); ElevenLabs e OpenAI
- **Fonte:** `docs/docs/install-whisper-cpp/*`, `docs/docs/whisper-webgpu/*`, `docs/docs/elevenlabs/*`, `docs/docs/openai-whisper/*`, `template-tiktok/sub.mjs`, `template-audiogram/transcribe.ts`.
- **whisper.cpp:**
  - **Windows:** baixa binário pronto, só até a versão 1.6.0; o cmake é exigido a partir da 1.7.3 (`install-whisper-cpp.mdx:24-27`). O Windows usa a 1.6.0 e os demais sistemas a 1.7.4 (`template-audiogram/transcribe.ts:54`).
  - **Entrada:** WAV 16 kHz de 16 bits (`transcribe.mdx:39`).
  - **Opções:** `tokenLevelTimestamps` (flag `--dtw`, exige ≥1.5.5) (`transcribe.mdx:51-55`) e `splitOnWord` (`transcribe.mdx:102-104`).
  - **Modelo:** medium = 1,5 GB e ~2,6 GB de RAM (`template-tiktok/whisper-config.mjs:18-19`). Para PT-BR, tirar o sufixo `.en` (`template-tiktok/README.md:65-67`).
  - **Conversão:** t_dtw×10 = ms (`install-whisper-cpp/src/to-captions.ts:22-28`).
  - **Áudio:** `ffmpeg -ar 16000 -ac 1 -ss <início da fala>` (`template-audiogram/transcribe.ts:75-77`).
- **whisper-webgpu:**
  - modelos tiny até large-v3-turbo; o recomendado é small (`whisper-webgpu/transcribe.mdx:36`);
  - idioma obrigatório nos modelos multilíngues (`whisper-webgpu/transcribe.mdx:40`);
  - blocos de 30 s com sobreposição de 5 s (`whisper-webgpu/transcribe.mdx:50-54`);
  - os modelos baixam de um espelho em remotion.media na 1ª vez (`index.mdx:40-42`);
  - é o recomendado, gratuito e offline (`docs/docs/captions/transcribing.mdx:19-27`).
- **elevenlabs (pacote):** só converte localmente o JSON do STT pago (`elevenlabs-transcript-to-captions.mdx:44`; nenhum `fetch` no src). Exige `timestamps_granularity: "word"` (`elevenlabs-transcript-to-captions.mdx:15`).
- **openai-whisper (pacote):** converte o JSON da API paga e reconstrói a pontuação (`openai-whisper-api-to-captions.mdx:11,39`).
- **LOCAL_GPT:**
  - ElevenLabs (TTS no prompt-to-video, `cli/service.ts:163-165`; narração do Jonny, `lights/README.md:7-9`) → **VoxCPM2**.
  - STT pago → **whisper.cpp medium/large-v3-turbo multilíngue**.
  - Boa prática do material: alinhar a transcrição aos tokens do roteiro, para manter a grafia. Foram 187 tokens (`jonnys-videos/src/disco-light-show/lights/README.md:11-13`).
- **Windows:** ok com o binário 1.5.5/1.6.0. Whisper-webgpu e video-matting precisam de GPU (onnxruntime).

#### Ficha T15: Layout e medida de texto + caixa arredondada estilo TikTok/IG
- **Fonte:** `docs/docs/layout-utils/*`, `layout-utils/src/layouts/fit-text.ts`, `docs/docs/rounded-text-box/*` (MIT) · **HyperFrames:** roda (só no navegador).
- **Regras:**
  - fitText mede a 100 px e escala (`fit-text.ts:8,54`);
  - fitTextOnNLines faz busca binária até 2000 (`fit-text-on-n-lines.ts:46-47`);
  - medir com `white-space: pre` e inline-block (`best-practices.mdx:243-248`);
  - esperar a fonte carregar (`best-practices.mdx:12-16,202-208`);
  - usar outline, não border (`fit-text.mdx:59-61`);
  - caixa arredondada = medidas por linha + padding + raio (`create-rounded-text-box.mdx:11,105-129`).

#### Ficha T16: Visualização de áudio (espectro, osciloscópio, flash de grave)
- **Família:** E e I · **Fonte:** `docs/docs/visualize-audio.mdx`, `template-music-visualization`, `template-audiogram`.
- **HyperFrames:** portar. Avaliação: pré-calcular o FFT por quadro, offline, para um JSON, e desenhar em canvas no `hf-seek`.
- **Regras:**
  - `numberOfSamples` em potência de 2; smoothing (média anterior/atual/próximo) ligado por padrão; a esquerda do array é o grave (`visualize-audio.mdx:38-66`);
  - pós-processamento em dB de −100 a −30 (`visualize-audio.mdx:138-149`).
- **Music viz:**
  - 512 amostras, 65 barras, altura min(100, 80·v)%, cor #0b84f3, 1080×1080 (`Root.tsx:14-34`; `Spectrum.tsx:43-75`);
  - curva: índice logarítmico, potência 3→6, corte 0,5, base 0,3, máximo 3,5, gama 0,9 (`process-frequency-data.ts:12-70`);
  - flash de grave: média das 32/128 primeiras faixas ×3 → opacidade min(0,5; média·0,8) (`BassOverlay.tsx:27-44`);
  - osciloscópio: janela de 1 s, amplitude 1,3, amostras = 2048·janela, limitadas a 2048-8192 (`schema.ts:18-22`; `Waveform.tsx:36-48`).
- **Audiogram:**
  - osciloscópio com 64 amostras, janela 0,1 s, posterize 3, amplitude 4, traço 10, cor #F4B941 (`Root.tsx:28-36`; `Oscilloscope.tsx:55,78-95`);
  - barra do espectro = 300·√v (`Spectrum.tsx:73`).
- **Melhor para:** podcast, música e cortes de áudio.

#### Ficha T17: Three.js (ThreeCanvas) e mockup 3D de celular
- **Família:** B e N · **Fonte:** `docs/docs/three-canvas.mdx`, `template-three` · **HyperFrames:** roda (Three.js desenha a partir do tempo do quadro).
- **Regras:**
  - no render, `frameloop` fica em 'never' e cada quadro chama `advance()` (`three-canvas.mdx:67-71`; `three/src/ThreeCanvas.tsx:172`);
  - width e height são obrigatórios (`three-canvas.mdx:14`);
  - usar `--gl=angle` (`three.mdx:79-97`).
- **Template:**
  - celular gira 3 voltas em 300 quadros; entrada com spring 200/massa 3, rotação −π→π e y −4→0 (`template-three/src/Phone.tsx:37-67`);
  - luzes: ambient 1,5 + point (`Scene.tsx:50-51`);
  - formato 1280×720, 30 fps (`Root.tsx:23-37`).
- **Contradição:** o template usa `invalidate()` (`Phone.tsx:106-111`), mas a doc manda usar `advance()` no render (`three-canvas.mdx:71`).

#### Ficha T18: Assets animados — Lottie, Rive, GIF, AnimatedImage
- **Lottie:**
  - funciona por `goToAndStop` a cada quadro (`lottie/src/Lottie.tsx:70-71,114`); renderer svg (`lottie-comp.mdx:66-70`);
  - expressions podem ser não determinísticas (`docs/docs/lottie/index.mdx:64-65`);
  - export AE→Bodymovin (`after-effects.mdx:17-57`).
  - **HyperFrames:** roda (lottie-web goToAndStop no seek).
- **Rive:**
  - carrega o wasm do **unpkg em tempo de render**, ou seja, depende de rede (`rive/src/RemotionRiveCanvas.tsx:225`);
  - usa `advance(diff/fps)` incremental (`RemotionRiveCanvas.tsx:351-360`).
  - **HyperFrames:** portar (wasm local).
- **GIF:**
  - quadro = tempo % soma dos delays (`gif/src/useCurrentGifIndex.tsx:32-50`);
  - fit fill, loop e timeout de 30 s (`gif.mdx:73-75,147-149,165`).
- **AnimatedImage:** GIF, APNG, AVIF e WebP via ImageDecoder (`animatedimage.mdx:10-11`).
- **GIF de saída:** everyNthFrame 2 = 15 fps (`render-as-gif.mdx:17-21`).

#### Ficha T19: Neon que se desenha (Skia)
- **Família:** I e D · **Fonte:** `template-skia/src/SkiaNeon.tsx` · **HyperFrames:** portar (SVG/canvas com dashoffset + camadas de blur).
- **Regras:**
  - 7 traços em sequência, 15 quadros cada (`SkiaNeon.tsx:25,87-95`);
  - camadas: 15 px com blur 0→16→8; 4 px com blur 1,75; 1 px; núcleo branco de 2,5 px (`SkiaNeon.tsx:109-113,128-176`);
  - gradiente #0d81ed→#c14dff, fundo preto, 1920×1080, 150 quadros (`template-skia/src/Root.tsx:9-17`);
  - Skia pede GPU (`docs/docs/skia/skia.mdx:113`).
- **Melhor para:** abertura de logo, tecnologia e synthwave.

#### Ficha T20: Efeitos de pixel (@remotion/effects, 91 efeitos)
- **Fonte:** `docs/effects/*.mdx` (as linhas citadas são das linhas "Default"), `docs/docs/effects.mdx`, `create-effect.mdx`.
- **HyperFrames:** portar caso a caso:
  - CSS filter para blur, brilho, contraste, saturação, matiz, cinza, inversão e drop-shadow;
  - GLSL em canvas para o resto;
  - checar antes o hyperframes-registry.
- **Backend:** WebGPU → WebGL2 → 2D (`create-effect.mdx:194-200`). A ordem é a do array (`effects.mdx:86`).
- **Defaults mais úteis:**

  | Grupo | Efeito | Valores padrão | Prova (`docs/effects/`) |
  |---|---|---|---|
  | Cor | colorCorrection | exposure 0, contrast 1, pivot 0,5, saturation 1… | `color-correction.mdx:64-104` |
  | Cor | tint | 0,5 | `tint.mdx:48` |
  | Cor | vignette | 0,5; raio 0,65; feather 0,35 | `vignette.mdx:52-71` |
  | Óptica | zoomBlur | 40 / 24 amostras | `zoom-blur.mdx:52,64` |
  | Óptica | lensBlur | 10, hexágono, 256 amostras | `lens-blur.mdx:73-115` |
  | Óptica | chromaticAberration | 8 | `chromatic-aberration.mdx:49` |
  | Óptica | fisheye | FOV 2,5 ≈143° | `fisheye.mdx:48` |
  | Óptica | glow | raio 20 | `glow.mdx:51` |
  | Óptica | lightTrail | 80 / decay 0,9 / 32 amostras | `light-trail.mdx:60-80` |
  | Textura | noise | 0,15 | `noise.mdx:52` |
  | Textura | scanlines | 0,15 / espaçamento 4 | `scanlines.mdx:54-60` |
  | Textura | paper | amount 1, crumples 0,3, folds 0,65 ×5 | `paper.mdx:61-121` |
  | Fundo gerativo | fractalNoise | escala 100, complexidade 6, subInfluence 0,7, subScaling 0,56 | `fractal-noise.mdx:86-124` |
  | Fundo gerativo | liquidContours | #ff1a0a/#050505, 62/300 | `liquid-contours.mdx:57-69` |
  | Fundo gerativo | waves | 40 / amplitude 24 / λ 160 | `waves.mdx:69-91` |
  | Fundo gerativo | halftone | ponto 20 | `halftone.mdx:84` |
  | Geometria | wave | 60/240 | `wave.mdx:64-68` |
  | Geometria | cylinder/sphere | 250, sombra 0,35 | `cylinder.mdx:59-89` |
  | Geometria | pageTurn | raio 60 | `page-turn.mdx:68` |
  | Geometria | shatter | tijolos, 10, gravidade 3 | `shatter.mdx:61-121` |
  | Geometria | turbulentDisplace | 50/100 | `turbulent-displace.mdx:89-93` |
  | Clima/luz | rainFall | 100000 gotas, velocidade 4000, opacidade 0,25 | `rain-fall.mdx:60-102` |
  | Clima/luz | snowFall | 10000, tamanho 3, velocidade 100, vento 25 | `snow-fall.mdx:60-90` |
  | Clima/luz | lightning | brilho #4059ff, raio 50 | `lightning.mdx:88-96` |
  | Clima/luz | shine | ângulo 30 | `shine.mdx:65` |
  | Transição | pixelDissolve | 10×10, feather 0,15 | `pixel-dissolve.mdx:54-66` |
  | Transição | venetianBlinds | 12 | `venetian-blinds.mdx:66` |
  | Transição | irisWipe | 6 pontas | `iris-wipe.mdx:59` |
  | Transição | evolve | feather 0,1 | `evolve.mdx:82` |
  | Chroma | colorKey | #00ff00, 0,18 / 0,08 / spill 0,25 | `color-key.mdx:43-55` |

- **Combinação real ("papel recortado"):**
  - paper 0,45, crumples 0,12, folds 0,15×2;
  - gridlines 45·u; roughenEdges com borda 7,2·u;
  - dropShadow 18·u com opacidade 0,6 (`jonnys-videos/src/paper-disco/cutout-paper.ts:31-60`).
- **Licença:** Remotion License. Alguns shaders são adaptados do EffectCraft (MIT) (`effects/THIRD_PARTY_LICENSES.md`).

#### Ficha T21: GSAP determinístico (vale direto no HyperFrames)
- **Fonte:** `docs/docs/gsap/use-gsap-timeline.mdx`, `gsap/src` (MIT).
- **Regras** (`use-gsap-timeline.mdx:100-138`):
  - nada de play ou seek;
  - nada de callbacks;
  - builder síncrono;
  - só alvos DOM ou SVG (tween em objeto puro congela no render);
  - nada de `random()`, `stagger: {from:'random'}` ou `repeatRefresh`;
  - nada de `gsap.to` solto (`gsap.set` com duração zero pode);
  - plugins não suportados;
  - cada quadro renderiza a timeline a partir do zero.
- **Implementação:**
  - `gsap.timeline({paused:true})` (`gsap/src/use-gsap-timeline.ts:469`);
  - ticker bloqueado (`use-gsap-timeline.ts:475-480`);
  - segundos = max(0, frame)/fps (`gsap/src/frame-time.ts:12`).
- **QA:** Avaliação: transformar essas regras em lint do HyperFrames.

#### Ficha T22: Video matting — texto atrás da pessoa
- **Família:** L · **Fonte:** `docs/docs/video-matting/*`, `docs/docs/video-matting-guide.mdx` (pacote MIT).
- **Modelos:**
  - modnet: pessoas, 25,9 MB, Apache-2.0, padrão;
  - ben2-base: geral, 219,1 MB, MIT, experimental (`get-available-models.mdx:18-24`).
- **Saída:**
  - base opaca + frente em WebM VP9 com alfa (`separate-video-layers.mdx:9-13,221`);
  - bitrate very-high e keyframe a cada 1 s (`separate-video-layers.mdx:103,117`);
  - precisa de GPU (`index.mdx:37`).
- **Usos:** texto atrás do sujeito (3 camadas), fundo desfocado (cuidado com halo), troca de fundo e efeitos só no sujeito (`video-matting-guide.mdx:41-166`).
- **HyperFrames:** portar. Gerar a camada da frente offline e empilhar: vídeo base + texto GSAP + vídeo da frente com alfa.

#### Ficha T23: Fontes
- **google-fonts:**
  - ≈1.871 módulos gerados;
  - `loadFont()` sem argumentos carrega tudo (`docs/docs/google-fonts/index.mdx:45`); a v5 exige pesos e subsets (`load-font.mdx:45-49`);
  - aviso acima de 20 requisições (`load-font.mdx:118`);
  - baixa do Google no render, ou seja, depende de rede.
- **Local:** `@remotion/fonts` ou FontFace (`docs/docs/fonts.mdx:50-82`).
- **HyperFrames:** roda (@font-face com arquivo local).
- **Fontes do material:**
  - Montserrat 700 (legendas), Figtree (rounded), Inter (gerador de IA, `route.ts:96`) e IBM Plex Sans (áudio);
  - TheBoldFont (tiktok, licença em .rtf não lida) e GT Planar (brand, licença não verificada).

#### Ficha T24: Biblioteca de efeitos sonoros (sfx)
- **Fonte:** `sfx/src/index.ts`, `docs/docs/sfx/*`.
- **Conteúdo:** **32 sons** (32 `export const`).
  - **CC0, só 7:** whip 0,173 s; whoosh 0,154 s; page-turn 0,4 s; ui-switch 0,33 s; mouse-click 0,397 s; shutter-modern 0,489 s; shutter-old 0,314 s (ex.: `docs/docs/sfx/whoosh.mdx:35,39`).
  - **25 memes** "not explicitly released under a free license" (ex.: `docs/docs/sfx/vine-boom.mdx:37-40`).
- **Contradição:** o índice diz "All files can be used without attribution" (`docs/docs/sfx/index.mdx:12`).
- **Pico:** normalizados a −3 dB (`sfx/index.mdx:11`).
- **Mixagem medida** (conta minha: 20·log10):
  - trilha a 0,04 ≈ −28 dB, com fade-in de 30 quadros (`template-recorder/config/sounds.ts:5-7`);
  - música a 7% ≈ −23 dB (`jonnys-videos/src/disco-light-show/lights/README.md:15-16`).
- **LOCAL_GPT:** os arquivos ficam em remotion.media → baixar só os CC0 para a biblioteca local.

#### Fichas de estilo (templates e galerias)

**Ficha S1: História narrada com imagens IA e legendas grandes (template prompt-to-video)**
- **Família:** M + D.
- **Look:**
  - título de 1 s em caixa amarela com borda preta de 10 px, maiúsculas, 120 px (`AIVideo.tsx:38-53`);
  - imagens retrato de 1024×1792 (`constants.ts:3-4`);
  - Ken Burns alternando 1,5→1 e 1→1,5 (`cli/timeline.ts:106,128-129`), com escala extra de +0,2 (`Background.tsx:11`);
  - blur de entrada e saída de 1000 ms, até 25 px (`utils.ts:42-57`; `Background.tsx:46-49`);
  - legenda como no T13.
- **Pipeline original:** gpt-4.1 para o roteiro → DALL-E 3 para as imagens → ElevenLabs com timestamps por caractere → `timeline.json` → render (`cli/service.ts:26,83,163-165`).
- **LOCAL_GPT:**
  - roteiro: Claude;
  - imagens: ponte cine-studio-ai;
  - voz: VoxCPM2;
  - tempos: Whisper.
- **Nichos:** o próprio README lista história, ELI5, fatos curiosos e ciência. **Molde forte para vídeos de curiosidade e explicação.**
- **HyperFrames:** portar (é simples).

**Ficha S2: Audiogram** — E/D.
- podcast quadrado 1080×1080;
- capa + título 48 px;
- osciloscópio dourado + transcrição em karaokê (T13 e T16).
- Molde para cortes de podcast.

**Ficha S3: Music visualization** — I/E.
- espectro de 65 barras azuis + flash de grave + capa;
- nome em 5,5 rem e artista em 3,5 rem (`SongInfo.tsx:30-52`).
- Molde para lyric/visualizer.

**Ficha S4: Code Hike** — N/E.
- morph de tokens de código: 90 quadros por passo, transição de 30 quadros, bezier(0,17;0,67;0,76;0,91);
- barra de progresso por passos;
- largura par, mínimo 1080 (`template-code-hike/src/Main.tsx:22-23`; `calculate-metadata.tsx:40-53`).
- Molde para tutorial de programação.

**Ficha S5: Stargazer (lista que rola contando)** — E/N.
- contador com alvo easeInOutCubic + spring k170/c26/m1 (`template-stargazer/src/utils.ts:21-33`);
- cartões que rolam com gap de 102 (`Content.tsx:19-21`);
- 960×540, 15 s.
- Exige token do GitHub.
- Molde para "marco atingido" e ranking.

**Ficha S6: Overlay (lower third transparente)** — D.
- cartão branco: entra com spring de massa 0,5 e sai com spring 200 em 20 quadros (sobe 500 px e gira −π/20) (`template-overlay/src/Overlay.tsx:29-53`);
- export ProRes 4444 com yuva444p10le, mudo (`template-overlay/remotion.config.ts:9-14`).

**Ficha S7: Hello World (logo + título palavra a palavra)** — D.
- cada palavra entra 5 quadros depois da anterior, em 30 quadros, com Easing.spring(200) e perceptual-scale (`template-helloworld/src/HelloWorld/Title.tsx:36-41`);
- arcos se desenhando (T10);
- fade final nos quadros −25 a −15 (`HelloWorld.tsx:31-36`).

**Ficha S8: Abertura SaaS (Next/Vercel/React Router)** — D.
- anéis que crescem com escala 1/(1−p) (`template-next-app-tailwind/src/remotion/MyComp/Rings.tsx:33`);
- título revelado por máscara diagonal de −45°, com 60% de feather e spring 200 em 80 quadros (`TextFade.tsx:16-29`).
- **Risco:** mask-image está desaconselhado (`docs/docs/flickering.mdx:56`).

**Ficha S9: Arquétipos do gerador de IA (prompt-to-motion-graphics)** — D/E/N.
- 9 exemplos: histograma, barra de progresso, rotação de texto, esferas 3D, formas, Lottie, gráfico de preço, typewriter com destaque e carrossel de palavras (`src/skills/index.ts:26-36`).
- **Regras medidas:**
  - cursor piscando em 16 quadros;
  - typewriter feito por fatia de string (`typography.md:8-54`);
  - stagger de 8 + base 15 com spring 15/120 (`sequencing.md:88-97`);
  - barras com atraso de 3-5 quadros; pizza começa às 12 h (`charts.md:10,95`);
  - área segura: 12% em cima, 15% embaixo, 5% nas laterais; título ≥48 px; pulso sin(f·0,15)·0,03 (`social-media.md:24-26,54-55,71-76`).
- Usa OpenAI gpt-5.2 (pago) (`route.ts:300,334`).

**Ficha S10: Launch (vibe-code)** — D/N.
- título 84 px: opacidade em 15 quadros e escala 0,9→1 com out-cubic;
- subtítulo sobe 24 px;
- selo com back(1,5) entre os quadros 100 e 130 (`template-vibe-code/src/remotion/Launch.tsx:38-101`).

**Ficha S11: Still (imagem OG ou thumbnail)** — D.
- título com gradiente preto→#666 + espiral de pontos senoidal com 23π (`template-still/src/PreviewCard.tsx`; `Swirl.tsx:37-47`).

**Ficha S12: Recorder (talking head editado)** — L.
- layouts de webcam e tela; legendas boxed; regras de B-roll (sem sobreposição; termina antes da transição) (`template-recorder/remotion/scenes/BRoll/apply-b-roll-rules.ts:4-55`);
- formatos 1920×1080 ou 1080×1080, margem segura 30 (`config/layout.ts:11-25`);
- trilha a 0,04.

**Ficha S13: Catálogo Elements (blocos prontos)** — D/E/N.
- 36 blocos fora as legendas: lower thirds, gráficos, contador, end card, nudge e comentário do YouTube, speed lines, polaroids, mensagens na tela, mapas (tiles na nuvem), produto, fundos de papel e caderno, texto em cilindro, roda de texto, PIP e split screen, áudio.
- **Números úteis:**
  - **contador:** easeOut expo em 75% da duração, tabular-nums, 150 px (`docs/elements/data/number-counter/number-counter.tsx:21-44`);
  - **speed lines:** 56 cunhas que mudam a cada 2 quadros, opacidade 0,85 (`speed-lines.tsx:19-44`);
  - **springs:**
    - nudge de inscrição: 7/160/0,45 e 9/180/0,55;
    - line-chart: 14,5/100/0,8;
    - roda de texto: 200/200/10 (grep).
- **Mapas:** usam tiles remotos, da NASA GIBS e da Cooper Hewitt (`maps/map-flyover/a-to-b-map-flyover.tsx:386,401`; `watercolor-map.tsx:22`).

**Ficha S14: Galeria do Jonny (canal real)** — F, G, H, L e E.
- **Colagem "bilhete de sequestro"** (F):
  - recorte poligonal de 6-8 vértices com raio 0,8-1,0 sorteado com semente;
  - scan de papel + filtro "keywhite" (`RansomClipping.tsx:13-25,76-79`);
  - temas newsprint, magazine e glossy (`Countdown.tsx:35-38`).
- **Papel recortado com "boil"** (F/G): T9 e T20.
- **Texto atrás do vídeo** (L): roteiro em `script.md:7-13`.
- **Pixel art** (H): `imageRendering: pixelated` (`plane-sight/PixelAirport.tsx:726`).
- **Color grade sutil:** contraste 0,09-0,13, saturação 1,025-1,055 (`roller-skis/color-grade.ts:47-56`).
- **Organização:** capítulos com entradas sobrepostas (`editing.md:6-23`).

**Ficha S15: UI cinematográfica (brand / Aura Code)** — N.
- 444 quadros, 7,4 s, 3840×1080 a 60 fps (`brand/aura-code-storyboard.txt:9-10`);
- câmera a 12° com zoom 82%→94%; tremor de mão ≤2,5 px na horizontal, 1,5 px na vertical e 0,06° de rolagem, proporcional à velocidade do zoom (`aura-code-storyboard.txt:60-69`);
- lens blur ≈41 px no pico com 512 amostras (`aura-code-storyboard.txt:76-78`);
- giro de +10° a −8° com blur radial de 1,5 px no centro e vinheta de 16% (`aura-code-storyboard.txt:111-119`);
- **pulso preto de 12 quadros em cada corte, preto no quadro do corte, some em 5** (`aura-code-storyboard.txt:257-261`);
- regras de direção: variar enquadramento e foco; sem esperas (`aura-code-storyboard.txt:27-35`).

**Ficha S16: Fogos da Apple (partículas compostas)** — I.
- **Movimento:** spring 200 em 120 quadros, y 0→−400; encolhe nos quadros 60→90 (`docs/learn/2022-12-22-apple-wow.mdx:205,257-278`).
- **Grupos:** N cópias giradas 2π·i/N; corações com atraso de 5 e 20 quadros (`apple-wow.mdx:473,668,741`).
- **Câmera lenta:** velocidade 1,5 até o quadro 20, depois 0,5 (`apple-wow.mdx:973`).
- **Animoji:** ProRes com alfa → PNG rgba por quadro (`apple-wow.mdx:1054`).

**Templates de infraestrutura (o que produzem):**
- **blank:** tela vazia;
- **electron:** app desktop que renderiza;
- **render-server:** servidor Express de render;
- **next / vercel / react-router:** SaaS de geração;
- **element-library:** site para publicar Elements;
- **recorder:** gravação + edição (catálogo em `create-video/src/templates.ts:66-562`).
- **Erro no catálogo:** a descrição do music-visualization foi copiada do audiogram (`create-video/src/templates.ts:382`).

---

## 3. Padrões de "empresa de edição"

- **Lógica de escolha de estilo (seletor):**
  - pipeline: validação → detecção de skills → geração → saneamento → preview (`template-prompt-to-motion-graphics/README.md:15-17`);
  - classificador com 8 categorias-guia + 9 exemplos (`src/skills/index.ts:97-121`);
  - não reinjeta skills já usadas na conversa (`route.ts:373-388`).
  - **Molde direto para o "diretor de animação".**
- **QA:**
  - evals com 5 cenários fixos: promo vertical, promo horizontal, mapa, gráfico, lower third do YouTube (`skills-evals/scenarios.ts:8-75`);
  - regras de lint para Elements autocontidos (`template-element-library/README.md`).
- **Aprovação:** storyboard editável por plano, com campo "Your edits" (`brand/aura-code-storyboard.txt:1-40,83`).
- **Proveniência:** cada asset com SHA-256 e trim exato (`jonnys-videos/src/disco-light-show/lights/README.md:26-36`).
- **Capítulos:** sobrepostos de propósito, com keyframes locais (`editing.md:14-23`).
- **Determinismo como regra de casa:**
  - critérios de componente puro (`flickering.mdx:29-34`);
  - fonte carregada antes de medir (`layout-utils/best-practices.mdx:12-16`);
  - GSAP sem relógio (T21).

## 4. Comparação interna

**Critérios:**
- visual: polimento do resultado;
- retenção: gatilho nos primeiros quadros + legenda;
- custo: dependências e tempo;
- robustez: determinismo e falta de rede;
- portar: esforço até o HyperFrames.

| Técnica/estilo | Visual | Retenção | Custo | Robustez | Portar |
|---|---|---|---|---|---|
| Spring/Easing/Sequence | médio (base) | — | baixo | alta | trivial |
| Legendas TikTok (T13) | alto | **alta** | baixo | alta | trivial (MIT) |
| Transições CSS + push-cut | médio-alto | média | baixo | alta | fácil |
| Transições shader / light leak | alto | média | médio | média (WebGL) | médio |
| Motion blur | alto | — | alto (render ×N) | média | médio |
| Efeitos (91) | alto | média | médio | média (GPU) | caso a caso |
| Ken Burns + legenda (S1) | médio | alta | baixo (local) | alta | fácil |
| Colagem/papel com boil (S14) | alto, autoral | alta | médio | alta (semente) | médio |
| UI cinematográfica (S15) | muito alto | média | alto | alta | médio |
| Rive / mapas / google-fonts | — | — | — | **baixa (rede)** | precisa trocar a fonte |

Avaliação: o melhor custo-benefício para os vídeos do estúdio é **T13 + S1 + T6/T7 + T12**.

## 5. Recomendações para a skill seletora

- **Levar:**
  - `springAt()` (T1) e a tabela de presets com overshoot e duração;
  - o mapa Easing → GSAP (T2);
  - as durações de transição (15/20/25/30 quadros);
  - o motor `Caption` + `createTikTokStyleCaptions` + os 11 estilos como **presets nomeados**;
  - as regras de GSAP determinístico como lint (T21);
  - o classificador de prompt → skills (S9) como base do seletor;
  - os evals fixos por estilo (S. skills-evals);
  - o pulso preto de corte (S15);
  - o "boil" por semente (T9);
  - a mixagem: trilha entre −23 e −28 dB.
- **Adaptar:**
  - reescrever em HTML/GSAP: light leak, push-cut, motion blur por subamostras e shaders gl-transitions;
  - trocar ElevenLabs, OpenAI e DALL-E pela política LOCAL_GPT;
  - fontes e sfx sempre locais;
  - Whisper multilíngue para PT-BR.
- **Descartar:**
  - Lambda, Vercel e Cloud Run;
  - `@remotion/web-renderer` (manda telemetria sempre, `docs/docs/licensing/index.mdx:22`);
  - os 25 sfx de meme sem licença;
  - mapas com tiles remotos (ou baixá-los antes);
  - a Timeline paga (`docs/docs/timeline/index.mdx:14-17`);
  - copiar código sob Remotion License para algo que um dia possa ser vendido.

## 6. Dados para o seletor

Os valores de custo, tempo e prontidão são **Avaliação**.

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Legenda palavra a palavra (11 presets) | D/L | Shorts, Reels, curiosidades, talking head | palavra ativa colorida ou pop | baixo | minutos após a transcrição | JS/GSAP | sim (MIT) |
| Ken Burns + legenda grande (S1) | M+D | curiosidades, história, ciência | zoom contínuo + título amarelo em 1 s | baixo | 1-2 h | HTML/GSAP | portar (fácil) |
| Push-cut + flash (T6) | L/D | vlog, talking head | punch-in de 1,04-1,07 | baixo | minutos | GSAP | portar |
| Light leak no corte (T7) | M/L | lifestyle, nostalgia, viagem | brilho quente | baixo | minutos | WebGL | portar (shader curto) |
| Marcação à mão (T12) | G/D | explainer, educação | marca-texto ou círculo na palavra | baixo | minutos | roughjs | portar |
| Colagem de recortes (S14) | F | curiosidades, true crime, fofoca | letras de revista | médio | 3-5 h | HTML + filtros | portar |
| Papel recortado com boil (S14) | F/G | infantil, fábulas | stop-motion vivo | médio | 3-6 h | HTML/canvas | portar |
| Audiogram (S2) | E/D | podcast | onda + karaokê | baixo | 1 h | canvas + FFT offline | portar |
| Visualizador musical (S3) | I/E | música, lyric | flash de grave | baixo | 1 h | canvas | portar |
| Code Hike (S4) | N/E | programação | morph de código | médio | 2 h | Code Hike | outro motor ou portar |
| Contador/gráficos (S13) | E | finanças, dados, ranking | número subindo | baixo | 1 h | GSAP | portar |
| Mockup 3D de celular (T17) | B/N | app, produto | giro 3D | médio | 2-3 h | Three.js | roda |
| Neon que se desenha (T19) | I/D | logo, tech | traço luminoso | baixo | 1 h | SVG/canvas | portar |
| UI cinematográfica (S15) | N | demo de produto | câmera "de mão" + foco | alto | 1 dia | HTML + blur | portar |
| Texto atrás da pessoa (T22) | L | clipes, talking head | profundidade | médio | 2 h + matting | vídeo alfa + HTML | portar (GPU) |
| Fogos/partículas (S16) | I | celebração, final | explosão radial | baixo | 1-2 h | GSAP/canvas | portar |
| Speed lines (S13) | C/D | anime, impacto, infantil | linhas tremendo | baixo | minutos | SVG | portar |

## 7. Lacunas e dúvidas

- **Nada foi executado.** Os números de overshoot e de quadros de assentamento (fora os 23 documentados) são contas minhas.
- **Não verificado:**
  - se o Chromium do HyperFrames tem HTML-in-canvas;
  - se o HyperFrames faz render com alfa e subamostra quadros;
  - o comportamento de plugins e eases do GSAP.
- **Contradições achadas:**
  - template-three usa `invalidate()` e a doc manda `advance()`;
  - TextFade usa mask-image, que a doc desaconselha;
  - o índice do sfx diz "sem atribuição", mas cada página diz "sem licença livre";
  - a doc chama `Easing.bounce` de "in", mas a fórmula é "out";
  - a descrição do music-visualization está duplicada;
  - o template-tiktok soma ms a quadros.
- **Licenças de assets não verificadas:** TheBoldFont (.rtf), GT Planar, trilhas "utope" do recorder, scans de papel do Jonny.
- **Precisa de teste prático:**
  - qualidade do whisper.cpp em PT-BR com a voz VoxCPM2;
  - versões Windows do whisper (≤1.6.0);
  - desempenho de shaders sem GPU.

## 8. FALTOU LER (para outro agente continuar)

**Veredito de licença (resumo):**
- O estúdio de 1 pessoa usa grátis, inclusive comercialmente (`/LICENSE.md:18-27`; `docs/docs/license/faq.mdx:66-79`).
- Terceirizados contam no limite de 4 pessoas a partir da versão 5.0 (`docs/docs/5-0-migration.mdx:251`; `faq.mdx:255`).
- É proibido vender ou relicenciar derivados (`/LICENSE.md:31`) e oferecer render de código de terceiros (`faq.mdx:244-265`).
- Pacotes MIT podem ser copiados, mantendo o aviso.
- Código sob Remotion License: uso próprio, então reimplementar.
- Na 5.0 é preciso passar a chave `"free-license"` (`5-0-migration.mdx:45`).
- A licença não cobre patentes de codec (`faq.mdx:351-353`).
- Emoji animado: CC BY 4.0, exige atribuição (`docs/docs/animated-emoji/index.mdx:27`).

**Não lido (lista exata):**
- **`docs/docs` raiz, 160 páginas:**
  - 2-0, 3-0 e 4-0-migration;
  - absolute-fill, accessibility, acknowledgements, angular, api, artifact, artifacts, ask-for-help, ask-in-public;
  - audiobuffertodataurl, authoring-packages, azure-container-apps, brownfield-installation, building-a-timeline, bun, bundle, bundler, buy-a-video-editor;
  - calculate-metadata, cancel-render, canvasimage, chromium-flags, cloudflare-containers, cloudrun, compare, components, composing, composition, config, continue-render, cors-issues, create-videos-with-code;
  - data-fetching, dataset-render, default-props-inference, delay-render, deno, design-systems, detect-remotion, distributed-rendering, docker, dpa, dpia, dynamic-import, dynamic-metadata;
  - electron, elements, enametoolong, **encoding**, env-variables, eslint-config, eslint-plugin, figma, folder, **font-picker**;
  - get-audio-duration-in-seconds, get-image-dimensions, get-input-props, get-remotion-environment, get-static-files, get-video-metadata, getting-started;
  - hdr, hls, how-props-flow, **html-in-canvas-bugs**, html5-audio, html5-video, idea, iframe, img, importing-assets;
  - interactive-create, interactive-with-schema, interactive, interactivity-schema, investors, jsx-support, lambda, legacy-babel-loader, legal;
  - media-playback-error, metadata, non-seekable-media, offthreadvideo, open-gl, overwriting-webpack-config;
  - parallel-encoding, parameterized-rendering, passing-props, player-into-remotion-project, prefetch, presigned-urls, privacy-4-0, privacy, **prores**;
  - react-19, react-native, register-root, remotion, render-all, render, renderer, **resources**;
  - sample-rate, scaling, schemas, sdk, security, shared-memory-capture, slow-method-to-extract-frame, solid, ssr-node, ssr, standalone;
  - static-file-relative-paths, static-file-remote-urls, staticfile, still, stills, studio-app, support, svelte;
  - tailwind, target-closed, telemetry, terminology, terms-4-0, testing, third-party, timeout, track, upgrading;
  - use-buffer-state, use-current-frame, use-current-scale, use-delay-render, use-img-and-iframe, use-pixel-density, use-remotion-environment, use-video-config;
  - validating-user-videos, vat-registration, vercel-sandbox, vercel, version-mismatch, version, video-and-audio, video-tags, video-uploads, **visual-editing**, vue, w8ben-e, watch-static-file, why, wrong-composition-mount, your-first-video.
- **Subpastas de `docs/docs` inteiras:**
  - **recorder (33)** — é a doc do template de talking head, prioridade para L;
  - **videos (11 de 12)** — jumpcuts, accelerated-video, video-manipulation…, prioridade para L;
  - **editor-starter (27)**, **elements (7)**, **agents (10)**, ai (5 de 6), miscellaneous (23);
  - lambda (105), options (116), codemods (45), cloudrun (42), webcodecs (35), cli (35), studio (32), media-parser (31), sdk (27), player (25), troubleshooting (23), renderer (17);
  - terminology (14), studio-protocol (12), mediabunny (10), contributing (10), web-renderer (9), vercel (9), canvas-capture (8), preload (7), media (7), client-side-rendering (7), browser-bundler (7);
  - zod-types (6), opentimeline (4), media-utils (4), mac-cursors (4), tailwind-v4 (3), tailwind (3), enable-scss (3), remotion (2), parameterized-rendering, bundler, accessibility, legal (1 cada).
- **Arquivos não lidos dentro de subpastas parcialmente lidas:**
  - captions: parse-srt, parse-vtt, serialize-srt;
  - paths: as 23 páginas só nas primeiras ~14 linhas;
  - shapes: 17 de 24;
  - rough-notation: box, underline, strike-through, crossed-off;
  - whisper-webgpu: 10 de 14;
  - whisper-web: 8;
  - video-matting: 7;
  - timeline: demo, render, setup;
  - licensing: get-usage, register-usage-event;
  - fonts-api: index;
  - sfx: 31 páginas só por grep.
- **Pacotes — código que falta:**
  - effects/src (todos os shaders);
  - transitions/src: TransitionSeries.tsx, html-in-canvas-presentation.tsx, motion-blur.tsx e os shaders das presentations;
  - motion-blur/src/HtmlInCanvasMotionBlur.tsx;
  - layout-utils/src/layouts/measure-text.ts;
  - rounded-text-box/src;
  - fonts/src;
  - three/src (webpack, texturas);
  - video-matting/src;
  - rough-notation/src/Annotation.tsx;
  - svg-3d-engine/src/matrix.ts e map-face.ts;
  - timeline-utils/src;
  - `media-utils` (implementação do visualizeAudio).
- **Templates:**
  - prompt-to-motion-graphics: src/examples/code/* (9 exemplos de código) e skills charts, 3d e messaging inteiros;
  - prompt-to-video: cli/*.ts inteiros;
  - recorder (~240 arquivos);
  - vibe-code: editor;
  - element-library: app;
  - code-hike: annotations;
  - stargazer: o resto.
- **Galerias:**
  - jonnys-videos: ~190 arquivos — roller-skis*, plane-sight, how-can-remotion-be-free, setup-review, selects e recordings;
  - brand: ~500 arquivos — MotionBlur, effects, announcements, HomepageAssets, AgenticallyProgrammatically e o storyboard das linhas 141-372 (só por grep);
  - promo-pages, design e skills-evals (runner): fora.
