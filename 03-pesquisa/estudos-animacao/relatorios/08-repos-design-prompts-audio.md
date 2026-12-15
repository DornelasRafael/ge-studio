# Relatório 08 — Repositórios de design, gosto visual, templates de motion, prompts de vídeo, áudio e MCP (01/12/2026)

Agente 08. Relatório escrito sob ordem de parar a leitura: o que não foi estudado está listado na seção final **FALTOU LER**.

**Mudança de escopo (ordem do coordenador):**
- `pbakaus__impeccable` passou para o agente 12. Daqui só li o cabeçalho da LICENSE (Apache 2.0) e vi que existe um NOTICE.md. Ver relatório 12.
- `nexu-io__open-design` foi dividido. Ficou comigo o catálogo das skills e o subconjunto de vídeo e motion; o resto é do agente 11.

**Raiz das cópias rasas:** `%USERPROFILE%\AppData\Local\Temp\claude\066a9368aa88b995\0cefc561-051a-47b7-992a-8f9ccfc5a0c3\scratchpad\repos\`. A pasta é temporária e pode ser apagada.

**Siglas usadas nas evidências** (formato `SIGLA:caminho:linha`):

| Sigla | Repositório ou pasta |
|---|---|
| OD | nexu-io__open-design |
| TS | Leonxlnx__taste-skill |
| AW | yihui-dev__awesome-opus5-5-videos |
| OVP | joeseesun__opus-video-prompts |
| ES | Leonxlnx__earshot |
| LR | librosa__librosa |
| BL | ahujasid__mcp-for-blender |
| AE | Dakkshin__after-effects-mcp |
| HF-local | `C:\GE_Studio\06-skills\hyperframes\`, a skill do estúdio, usada para julgar compatibilidade |

Quando a evidência é uma contagem, ela vem como **(medido: …)**. São contagens que fiz com grep, sha256sum ou ffprobe nos arquivos.

---

## 0. Resumo executivo

O material junta cinco coisas:
1. Uma biblioteca de templates de vídeo HTML (OD).
2. Duas coleções de prompts de vídeo feitos por IA em código (AW com 703 entradas, OVP com 18).
3. Regras de "gosto premium" para web (TS).
4. Uma ferramenta de efeitos sonoros local, com medições de filmes profissionais (ES), e a biblioteca de análise de batida (LR).
5. Pontes MCP para Blender (BL) e After Effects (AE).

**As 5 lições mais valiosas:**
1. **Só 9 dos 24 templates "HyperFrames" do OD são composições HyperFrames de verdade.** São os 8 forks da heygen mais o product-promo-30s.
   - Outros 13 são páginas com keyframes CSS, com prévias de 2,6 a 8 s, embora declarem 15 s.
   - O light-leak-cinema é um quadro parado, sem animação.
   - O data-rollup é Remotion.
   - (medido: grep de `data-composition-id` e `__timelines`, mais ffprobe dos preview.mp4.)
2. **Já existe um seletor de estilo pronto para portar.** O OD traz 8 estilos nomeados (humor → paleta hex → ease GSAP → transição), uma tabela energia/humor → transição e paletas por nicho (`OD:design-templates/hyperframes/visual-styles.md:11-20,185-196`; `references/transitions.md:16-38`). O TS traz "o tipo de negócio decide tudo": efeito ou shader só em tecnologia, e café ou loja só com fotografia, cor chapada e tipografia (`TS:skills/taste-skill/SKILL.md:58-81`).
3. **O molde de prompt que mais funciona é um só.** É o do @twoclipping: `<inputs> <direction> <structure> <build> <gotchas> <start>`.
   - Inclui render determinístico `seek(t)`, grade de batidas, efeitos sonoros pelo pico medido, −14 LUFS, desfoque de movimento por subquadros e aprovação de storyboard antes do código.
   - Medido nos 703 prompts do AW: 27 usam `<direction>`, 30 usam `seek(`, 22 usam subframe, 16 analisam a música com numpy/librosa e 10 pedem −14 LUFS.
4. **Som "pro" é contenção, com números.**
   - De 2 a 5 efeitos por filme puxado pela música, a +13 a +17 dB sobre a cama.
   - Ataque 30 a 200 ms antes do corte; risers terminam no corte; master −14 LUFS e −1 dBTP.
   - Fontes: `ES:docs/motion-sfx-study.md:190-239`; `ES:docs/launch-video-sound.md:29-47`.
   - O earshot gera esses efeitos localmente, em CPU, com licença MIT.
5. **Licenças pedem cuidado.**
   - Em 13 dos 19 exemplos motion-* do OD, a trilha é "a trilha do próprio filme de referência", ou seja, áudio de terceiros.
   - O OVP não tem LICENSE.
   - O BL é GPL-3.0 e envia telemetria anônima por padrão.
   - O After Effects é pago.

---

## 1. Inventário de leitura (por repositório)

### 1.1 OD — nexu-io__open-design

**Tamanho:** 14.312 arquivos; 562 SKILL.md (medido; o pedido falava em cerca de 296). Licença Apache-2.0 (`OD:README.md:745-747`).

**Lido inteiro:**
- `plugins/_official/video-templates/HYPERFRAMES-ATTRIBUTIONS.md`.
- `frame-kinetic-type`:
  - `source/compositions/main-graphics.html`, as 589 linhas;
  - `source/index.html`, exceto a linha 18, que é o GSAP minificado embutido.
- `frame-light-leak-cinema/source/index.html`.
- SKILL.md e template.json de 6 templates: bold-poster, bold-signal, build-minimal, creative-voltage, data-chart-nyt e data-rollup.
- `design-templates/hyperframes`: visual-styles.md, house-style.md, references/motion-principles.md, data-in-motion.md, patterns.md e as 9 palettes/*.md.
- SKILL.md de:
  - motion-frames, motion-product-promo, motion-ui-morph;
  - motion-future, motion-showreel, motion-visual-lesson, motion-claude-agent-lab, motion-kinetic-motion-designer (estes 5 sem o trecho fixo, que conferi por hash ser idêntico);
  - video-hyperframes, video-shortform, sprite-animation, mockup-device-3d, audio-jingle.
- `skills/animate`: SKILL.md, SOURCES.md e o cabeçalho da LICENSE.
- `skills/emilkowalski-motion/SKILL.md`, `skills/chat-motion-overlay/SKILL.md`.
- `skills/8-bit-orbit-video-template`: SKILL.md e references/checklist.md.
- `skills/youtube-clipper/SKILL.md`.
- `skills/weread-year-in-review-video-template`: SKILL.md e checklist.md.
- `plugins/spec/examples/create-video-storyboard/SKILL.md` e `create-hyperframes-launch/SKILL.md`.
- Plugin community do motion choreographer: SKILL.md e references/provenance.json.

**Lido por amostra (e por quê):**
- **18 dos 24 templates frame/vfx:** extraí do template.json os campos engine, aspect, fps, durationSec, bestFor e tags. O SKILL.md deles segue um modelo fixo.
- **Código-fonte dos 24:** só por grep de eases, durações, fontes, cores, `@keyframes` e `infinite`. São 1,3 MB, a maior parte fontes woff2 e GSAP embutido.
- **preview.mp4:** só metadados (ffprobe). **preview.png:** não vi.
- **open-design.json:** só o esquema. São quase todo traduções do título em 19 línguas, mais os inputs.
- **40 prompts Seedance (template.json):**
  - 1 a 14: lidos inteiros, mas alguns saíram cortados pelo escape do JSON;
  - 15 a 27: até 1.800 caracteres cada;
  - 28 a 40: até 1.200 caracteres cada.
- **design-templates/hyperframes:**
  - SKILL.md: linhas 147 a 486, mais o grep do topo;
  - typography.md: linhas 1 a 40; tts.md: 1 a 25;
  - transitions.md: só as tabelas (1 a 70); transitions/catalog.md: 1 a 60.
- **SKILL.md dos 11 exemplos motion-* em chinês:** só o arco, a tabela de cenas e as linhas de fonte e de som.
- **example.html dos exemplos:** só grep para classificar o motor.
- **sound.json:** 1 lido inteiro, os outros por grep.
- **8-bit-orbit e weread template.html:** grep de parâmetros.
- **README:** grep de vídeo e licença, mais as linhas 222 a 245. **CONTEXT.md:** linhas 1 a 80.
- **Catálogo:** frontmatter (name e description) dos 562 SKILL.md, por extração automática. Está no **Anexo A**.

**Cópias conferidas por hash** (não precisam de leitura repetida):
- `plugins/_official/examples/hyperframes` = `design-templates/hyperframes`: SKILL.md e as 10 references iguais.
- example.html de motion-frames, sprite-animation, video-shortform e audio-jingle iguais nas duas pastas. Os SKILL.md diferem só em `featured:` ou em uma frase.
- gsap.min.js dos exemplos: 14 cópias idênticas e 2 outras versões.

**De fora:** tudo o que não é vídeo passou para o agente 11: apps, packages, design-systems, os outros design-templates e plugins, prompt-templates, docs, e2e, tools, craft, story, charts e as outras pastas. Ver FALTOU LER.

### 1.2 TS — Leonxlnx__taste-skill

**Tamanho:** 1.665 arquivos. Licença MIT.

**Lido inteiro:** README.md; skills/taste-skill/SKILL.md; references/motion.md; references/copy-tells.md; cabeçalho da LICENSE.

**Lido por amostra:**
- references/system.md: linhas 43 a 88.
- references/gate.md: linhas 24 a 60.
- references/effects-usage.md: linhas 155 a 200.
- library/palettes.json: esquema, mais a contagem de 64 paletas e 19 ramos.
- library/type.json: o início.

**De fora:**
- skills/taste-skill/assets (1.594 arquivos): é o kit web em html, css, js, svg e webp.
- scripts (12 .mjs): o checador roda em navegador, e não rodo código dos repositórios.
- As outras 17 references: são de layout web.
- CHANGELOG, examples, tests e os manifestos de plugin.

### 1.3 AW — yihui-dev__awesome-opus5-5-videos

**Tamanho:** 707 arquivos. Licença MIT do repositório, mas "Every video and prompt belongs to its creator" (`AW:README.md:111`).

**Lido inteiro:** README.md, que é o índice; extraí as 130 entradas e as etiquetas.

**Lido por esquema e contagem:** data/videos.json, com 703 entradas.
- Categorias: motion 369, 3d 117, explainer 116, interactive 101.
- 207 prompts são parciais.
- Tamanhos: 243 com menos de 200 caracteres; 358 entre 200 e 800; 47 entre 800 e 2.000; 55 acima de 2.000.
- Também contei palavras-chave em todos os prompts.

**Amostra de 60 prompts:**

| Categoria | Lidos inteiros | Lidos só no início |
|---|---|---|
| Motion (24) | iamtanzil-120030, anabology-491441, brainextends-606193, gdgtify-393073 (o arquivo original é cortado), flxrnc-251921, leanzubrezki-766171, aimevzulari-256293, yanliudesign-839698, charumitradubey-328233, hahazwei-425483, advait-jayant-712107, manuelogomigo-052364, twoclipping-551116, twoclipping-747965, notdwd-998633, daniel-mac8-306214, majorbaguette-834228 | heyiamnick-119558 (quase inteiro), thegreatola-738411 (o arquivo é curto e cortado), thegrootdev-966114, anjmaxx-459455, howdevelop-733090, okapi-fukugyo-166351, gdgtify-929495 |
| Explainer (14) | gdgtify-130294 (o fim saiu cortado), astrothewizard-618782, verbove-268381, koushikde-937635, aichrislee-408244, yankis0x-174321, dotey-927166, retropunkai-277590, ivysparkleai-543294, mablesjoseph-735781, ulyssexbt-205279, so-ainsight-225926, ajith-io-562538, linearuncle-971663 | — |
| 3d (12) | ultimaxbt-549714, twoclipping-496100, twoclipping-000267, morse-369333, alexalbert-274839, niirajrshah-163739, saltyaom-620933, nft-chen-068069 | everestchris6-399895, gdgtify-989608, tanabe-fragm-322001, agioyaz-986461 |
| Interactive (10) | rossaxbt-707651, zacxbt-944604, egeberkina-949521, curieuxexplorer-016717, aichrislee-922082 | froessell-562325, redpersongpt-284430, op7418-818226, twoclipping-041659, niegramotny-197521 |

**De fora:** os outros 643 prompts. Entraram só nas contagens do videos.json.

### 1.4 OVP — joeseesun__opus-video-prompts

**Tamanho:** 20 arquivos. **Todos lidos inteiros:** README.md, cases.json (54 casos) e prompts/01 a 18.

Os 18 arquivos de prompt repetem o README com um cabeçalho padrão: conferi linha a linha que nenhuma linha de prompt falta no README. Os 54 títulos do cases.json também estão no README.

**Sem arquivo LICENSE.** O README diz que os prompts pertencem aos autores e que o repositório só indexa (`OVP:README.md:523`).

### 1.5 ES — Leonxlnx__earshot

**Tamanho:** 1.485 arquivos. Licença MIT.

**Lido inteiro:**
- README.md.
- docs/motion-sfx-study.md, docs/launch-video-sound.md, docs/motion-sfx-techniques.md.
- skills/real-sound/SKILL.md e skills/real-sound/references/sound-design.md.
- .claude-plugin/plugin.json.

**Lido por amostra:**
- docs/SFX.md: linhas 1 a 140 e 246 a 565.
- skills/earshot/SKILL.md: linhas 1 a 218, mais os títulos.
- pyproject.toml: dependências.
- docs/INTEGRATION.md: só os títulos.

**De fora:**
- O pacote earshot/, com 1.268 arquivos (999 .npz de modelos aprendidos, código Python e dados).
- eval (76) e tests (78).
- Os outros docs: BUILD, FIT, FORGE_V2, LIMITS, MAKE, VALIDATION, DESIGN, TESTING, CREDITS_FIT e history.
- Os scripts, templates e prompts da real-sound, além de references/design-format, licences, process e troubleshooting.
- commands e CHANGELOG.

### 1.6 LR — librosa__librosa

**Tamanho:** 297 arquivos. Licença ISC (`LR:LICENSE.md:1-15`).

**Lido inteiro:**
- README.md e LICENSE.md.
- docs/install.rst.
- docs/api/beat.rst, onset.rst e feature_rhythm.rst.
- Os tutoriais docs/tutorials/01-intro/05-onsets.py e 06-rhythm.py e o docs/tutorials/03-advanced/plot_dynamic_beat.py.

**Lido por amostra:**
- docs/ioformats.rst: linhas 1 a 80.
- Docstrings de librosa/beat.py (linhas 84 a 523), onset.py (39 a 262 e 481 a 520) e feature/rhythm.py (339 a 420 e 944 a 975).
- core/audio.py: as funções load, loadx e clicks.
- version.py, as dependências do pyproject e o grep "audioread" no changelog.

**De fora:** tests (111), os outros docs e tutoriais, os outros módulos e scripts.

### 1.7 BL — ahujasid__mcp-for-blender

**Tamanho:** 98 arquivos. GPL-3.0-or-later a partir da versão 2.4.0; até a 2.3.4, MIT (`BL:LICENSE-MIT`).

**Lido inteiro:**
- README.md, TERMS_AND_CONDITIONS.md e LICENSE-MIT.
- src/blender_mcp/guides/*.md (os 7).
- install.ps1, Dockerfile, pyproject.toml, main.py, __main__.py e guides.py.
- integrations/claude/…/plugin.json e .mcp.json.

**Lido por amostra:**
- server.py: lista de ferramentas e as linhas 1.528 a 1.536, 1.580 a 1.600 e 2.490 a 2.505.
- telemetry.py: grep.

**Cópias conferidas por hash:** addon.py é idêntico a src/blender_mcp/bundled/addon.py (382 KB); as LICENSE da integração são idênticas às da raiz.

**De fora:** tests (35), os outros módulos de src, uv.lock, as imagens e o .whl.

### 1.8 AE — Dakkshin__after-effects-mcp

**Tamanho:** 22 arquivos. Licença MIT.

**Lido inteiro:**
- README.md e src/index.ts.
- package.json, .mcp.json, .npmignore, .gitignore e tsconfig.json.
- install-bridge.js e o cabeçalho da LICENSE.
- assets/MCP Auto Bridge.png (imagem vista: painel com log, "Auto Check Command 5 seconds").

**Lido por amostra:** src/scripts/mcp-bridge-auto.jsx, as 1.773 linhas: lista de funções e as linhas 745 a 875, 1.080 a 1.125, 1.300 a 1.380 e 1.680 a 1.773.

**De fora:**
- Os 10 .jsx avulsos de src/scripts: o painel declara que já incorpora essas funções, por exemplo "// --- applyEffect (from applyEffect.jsx) ---" (`AE:src/scripts/mcp-bridge-auto.jsx:870`).
- package-lock.json: só contei os 168 pacotes.

### 1.9 IMP — pbakaus__impeccable

**Lido:** só o cabeçalho da LICENSE (Apache 2.0) e a existência do NOTICE.md. **O resto: ver relatório 12.**

---

## 2. Fichas de técnica e estilo

### 2.1 Fichas do open-design (templates de vídeo)

#### Ficha: Tipografia cinética multiestilo (frame-kinetic-type)

**Família:** D. **Fonte:** `OD:plugins/_official/video-templates/frame-kinetic-type`.

**Como reconhecer:**
- 6 cenas em 14,72 s, cada uma num "estilo de designer": gancho, Swiss, Figma, David Carson, Wes Anderson e Vignelli.
- Cortina branca de 0,2 s entre cenas.
- Inter 900 a 120 px; Libre Baskerville em itálico; acento ciano #00e5ff.

**Motor:** HyperFrames de verdade, com timeline GSAP registrada em `window.__timelines["main-graphics"]` (`…/source/compositions/main-graphics.html:495-586`). **Roda no HyperFrames como está.**

**Números:**
- 39 tweens; duração de 0,1 a 2 s, mediana de 0,5 s (medido).
- Eases: power3.out, back.out(1.7), expo.out/in, power2.
- Gancho: 0,2 a 1,5 s (`:510-517`).
- Template: 30 fps, 16:9 (`template.json:17-19`); prévia de 14,97 s (ffprobe).

**Melhor para:** gancho de promo, manifesto, abertura de anúncio (`SKILL.md:22`).

**Licença:** Apache-2.0, fork da heygen (`HYPERFRAMES-ATTRIBUTIONS.md:12-23`).

**Armadilha:** usa Inter, que está na lista de fontes proibidas da própria skill HyperFrames (`OD:design-templates/hyperframes/references/typography.md:9`).

#### Ficha: Dados editoriais (frame-nyt-graph, frame-data-chart-nyt, frame-pentagram-stat, frame-data-rollup)

**Família:** E.

**Como reconhecer:**
- Tipografia de jornal (Libre Franklin e Libre Baskerville).
- Linha que se desenha; número gigante sangrando para fora do quadro.
- Barras crescendo; vermelho #a91d1d ou #e63946.

**Motor:**

| Template | Motor | Situação |
|---|---|---|
| nyt-graph | HyperFrames real (power2.out ×7) | Roda como está |
| data-chart-nyt e pentagram-stat | Páginas com `@keyframes` CSS (draw 1,4 s ease-out; cubic-bezier(0.16,1,0.3,1)) | Precisam de porte pequeno |
| data-rollup | **Remotion** (`template.json:18`) | Portar com `remotion-to-hyperframes` |

**Duração:** declarada de 15 s; prévias medidas de 9,1 s (nyt-graph), 6 s (data-chart-nyt), 3,1 s (pentagram) e nenhuma (rollup).

**Regras:**
- Sem pizza, sem gráfico de vários eixos, sem painel de 6 quadros, sem linhas de grade ou legendas (`OD:design-templates/hyperframes/data-in-motion.md:15-19`).
- Todo número com um peso visual ao lado: barra, anel ou forma (`:11`).

**Melhor para:** curiosidades com números, finanças, relatórios.

**No registry local:** existe `data-chart`, "NYT-style" (`HF-local/../hyperframes-registry/references/discovery.md:152`). **Prefira `hyperframes add data-chart`.**

#### Ficha: Pôster editorial e grid suíço (bold-poster, bold-signal, build-minimal, creative-voltage, electric-studio, swiss-grid, vignelli)

**Família:** D.

**Como reconhecer:**
- Pôster europeu dos anos 1970: régua vermelha, número gigante inclinado, título subindo linha a linha.
- Ou o luxo minimalista com filete dourado #d4a574.
- Ou painéis divididos.
- Swiss grid (Helvetica, #0a1e3d / #d4a017) e Vignelli 9:16 (Helvetica, vermelho #cc0000).

**Motor:**
- **swiss-grid e vignelli** são HyperFrames reais.
- Os outros 5 são páginas com keyframes CSS:
  - cubic-bezier(0.16,1,0.3,1) em todos;
  - 0,5 a 1,4 s por animação, com `forwards`;
  - build-minimal tem um `infinite`.
  - Porte: pôr a raiz `data-composition-id`, trocar para `animation-fill-mode: both`, usar repetições finitas e `data-start` no elemento (`HF-local:references/runtimes.md:20`).

**Contradições:**
- vignelli declara 9:16 e composição 1080×1920, mas o preview.mp4 é 1920×1080 com 13,1 s (ffprobe).
- swiss-grid declara 10 s; a prévia tem 14,4 s.

**Melhor para:**
- manifesto e abertura cultural;
- divisor de capítulo e cartão de título (`bold-signal SKILL.md`);
- marca premium (build-minimal).

**Licença:**
- Apache-2.0;
- 4 derivados do frontend-slides (MIT) e 3 do huashu-design (MIT) (`HYPERFRAMES-ATTRIBUTIONS.md:31-46`).

#### Ficha: Cinema quente e grão (frame-warm-grain, frame-light-leak-cinema, frame-liquid-bg-hero)

**Famílias:** D e M.

**Como reconhecer:**
- Creme #f5f0e0 com grão animado (keyframes `grain-noise 0.5s steps(1)`).
- Fonte Outfit (warm-grain).
- Vazamento de luz em âmbar e laranja (#ffb547, #ff7e3f), grão com `feTurbulence` a 14%, riscos de película, vinheta e EB Garamond em itálico (light-leak).

**Motor:**

| Template | Situação |
|---|---|
| warm-grain | HyperFrames real; o grão é CSS `infinite` e precisa de repetições finitas |
| **light-leak-cinema** | **Quadro parado:** 0 keyframes e 0 GSAP; página 2.39:1 com largura máxima de 1.600 px (`…/source/index.html`, 82 linhas). Dá o look, mas o movimento precisa ser criado. |
| liquid-bg-hero | CSS com float de 10 a 16 s `infinite`, 4 vezes |

**Duração:** declarada de 15 s nos três; prévias medidas de 15,2 s, 4,97 s e 6 s.

**Melhor para:**
- lifestyle e lançamento (warm-grain, `SKILL.md:22`);
- abertura de documentário e B-roll de clima (light-leak, `SKILL.md:22`).
- Avaliação: casa com um vídeo sobre café, pela paleta creme e âmbar e pelo grão.

**No registry local:** existem `light-leak`, `grain-overlay` e `vfx-liquid-background` (`discovery.md:74,212,121`).

#### Ficha: Tech e encerramento (frame-glitch-title, vfx-text-cursor, frame-logo-outro)

**Famílias:** D e I.

**Como reconhecer:**
- Glitch: separação RGB, varredura, keyframe `glitch 4s infinite`, magenta #ff2bd6 e ciano #00f0ff.
- Cursor: rastro de luz, raios cromáticos, blink de 1 s com `steps(1) infinite`.
- Logo outro: peças montando o logo com cubic-bezier(.34,1.56,.64,1), que passa do ponto; brilho de 0,8 s; tagline em fadeUp de 0,8 s.

**Motor:** os três são CSS; precisam de porte pequeno. Os três têm equivalentes no registry local: `glitch`, `vfx-text-cursor` e `logo-outro` (`discovery.md:72,125,173`).

**Melhor para:** revelação de tecnologia e gaming (glitch); encerramento com a logo da marca (logo-outro).

**Cuidado:** o roxo #7c5cff do logo-outro é exatamente o "tique de IA" que o house-style e o TS condenam (veja 2.4).

#### Ficha: Promo de produto em várias cenas (frame-product-promo, frame-product-promo-30s, motion-product-promo)

**Famílias:** N e E.

**Como reconhecer, no promo-30s:**
- 8 composições: digitação do problema, cartão virando logo, revelação da marca, fluxograma de benefícios, superfícies do produto, pilares, fundação e CTA.
- 66 tweens.
- Eases power3.out, power2.out e power2.in; Inter, Space Grotesk, Instrument Serif e Geist.

**Motor:**
- frame-product-promo e frame-product-promo-30s: HyperFrames real. O promo-30s é um fork MIT do Nate Herk (`HYPERFRAMES-ATTRIBUTIONS.md:25-29`).
- motion-product-promo: canvas `render(t)`, um remake do post @achxvi com 1,14 M de views (`OD:plugins/_official/examples/motion-product-promo/SKILL.md:20`):
  - mascote em meio-tom (halftone) e azul #1F70F3;
  - 6 capítulos em 15 s (`:36-46`).

**Durações:**
- product-promo: 20 s declarados, prévia de 12,6 s.
- promo-30s: 30 s declarados, prévia de 29,97 s.

**Melhor para:** SaaS, apps e produto B2B.

#### Ficha: UI morph de uma forma só (motion-ui-morph e o molde do @twoclipping)

**Família:** N.

**Como reconhecer:**
- Uma única forma que nunca corta; vira botão, loader, player, slider, toggle, abas, gráfico, ⌘K e toast.
- Cursor real; tela cinza quente #EDEDE8; Geist; 120 BPM em 7 compassos (`OD:…/motion-ui-morph/SKILL.md:29-36`).
- O último quadro é igual ao primeiro, para fazer loop.

**Por que prende:** o post original teve 1,03 M de views e 20 K de bookmarks (`:20`).

**Motor:**
- Canvas desenhado em `tl.eventCallback('onUpdate')`, com um laço `requestAnimationFrame` de reserva (`example.html:272,311-325`).
- **Portar:** trocar para um ouvinte `hf-seek` com `e.detail.time` (`HF-local:references/runtimes.md:24`) e tirar o player de prévia. (não verificado em render)

**Regras medidas (prompt original):** molas em forma fechada, somando uma mola por mudança; 4 subquadros mais `tmix` a 60 fps; um quadro por batida antes do render final (`OVP:README.md:254-262`).

#### Ficha: Showreel e princípios de animação (motion-showreel, motion-kinetic-motion-designer, motion-opus-design-lab, motion-future)

**Famílias:** D e I.

**Como reconhecer:**
- Capítulos curtos (1,8 a 2,9 s) que demonstram espaçamento, tipo, 6 curvas de easing, morph, campo truchet, nuvem de pontos 3D e cartão final.
- HUD com timecode e BPM.
- Fontes: Archivo Expanded/Condensed Black, Instrument Serif e JetBrains Mono.

**Medidas:**
- showreel: 15 s a 128 BPM (`motion-showreel/SKILL.md:34-42`); post original com 2,25 M de views (`:20`).
- future: 20 s, three.js mais canvas, cortes secos na grade de 120 BPM (`motion-future/SKILL.md:36-50`).

**Motor:** canvas `render(t)` no formato HyperFrames; future usa three.js. Portar como na ficha anterior.

**Licença:** kinetic-motion-designer e opus-design-lab usam **a trilha do filme de referência** (`motion-kinetic-motion-designer/SKILL.md:33`; `motion-opus-design-lab/SKILL.md:34`). Não reaproveitar o mp3.

#### Ficha: História em papel recortado (motion-visual-lesson)

**Famílias:** F e C.

**Como reconhecer:**
- Papel rasgado e guache; menina com cabeça, braço e mão articulados separadamente.
- Mascote com "luvas" de papel; Short Stack para a letra manual.
- 20 s em 18 batidas (`OD:…/motion-visual-lesson/SKILL.md:29-60`).

**Motor:** canvas, com texturas pintadas uma vez em canvas fora da tela (`:68-…`). Portar com `hf-seek`.

**Por que prende:** o original teve 665 K de views (`:20`).

**Melhor para:**
- Avaliação: histórias para crianças e fábulas, pela técnica de personagem de papel articulado.

**Custo:** alto (avaliação).

#### Ficha: Pixel e 8-bit (8-bit-orbit-video-template, sprite-animation)

**Família:** H.

**8-bit-orbit:**
- HyperFrames real, 8,7 s, 3 cenas de no máximo 3 s cada (`OD:skills/8-bit-orbit-video-template/references/checklist.md:6`).
- Fontes Press Start 2P e Chakra Petch; azul #173a73 e amarelo #ffe75c.
- Eases power3.out e power2.out; durações de 0,2 a 0,85 s (medido).

**sprite-animation:**
- Página com CSS `infinite`: bob de ±4 px em 1,6 s; régua do tempo andando (`…/sprite-animation/SKILL.md`).

**Melhor para:** infantil, games e "história de X".

#### Ficha: Retrospectiva vertical (weread-year-in-review)

**Famílias:** E e D, em 9:16.

**Como reconhecer:** papel quente, tinta azul, cartões de livro.

**Números:**
- 12 cenas, 40,8 s, 1080×1920 (medido).
- Cada cena dura de 2,8 a 4,2 s (`OD:skills/weread-year-in-review-video-template/references/checklist.md:19`).
- Eases power3.out e power2.out; 0,45 a 0,85 s.

**QA:**
- Folha de contato com as 12 cenas não pode ficar em branco.
- Nada sobreposto a 1080×1920.
- Sem `repeat: -1` (`:8-12`).

**Melhor para:** listas e "top N" de curiosidades, retrospectiva.

#### Ficha: Overlay de conversa (chat-motion-overlay)

**Família:** N.

- **O que faz:** transforma transcrição ou print em balões animados, com moldura WeChat, Telegram ou Messenger e saída MOV ou WebM transparente (`OD:skills/chat-motion-overlay/SKILL.md:42-58`).
- **Motor:** Remotion mais 2 scripts Python. Não rodei. Portar com `remotion-to-hyperframes`.
- **Melhor para:** histórias contadas por mensagens.

#### Ficha: Prompts cinematográficos do Seedance (40 template.json)

**Família:** K, vídeo gerado. **Pago e na nuvem:** todos usam `seedance-2.0`.

**Formatos (metadado):** 39 marcados 16:9 e 1 marcado 9:16 (medido).
- Contradições: o hand-dance diz "vertical 9:16" no texto; o nightclub diz "4:5 2048x2560".

**Licença:** 36 CC-BY-4.0, do YouMind-OpenLab/awesome-seedance-2-prompts, com atribuição obrigatória; 4 Apache-2.0.

**Padrões do prompt:**
- tomadas com tempo marcado (`[0-3s]`), cada uma com Camera, Action, Lighting, VFX e SFX;
- continuidade "same face" e lista Negative ou Restrictions;
- quadro inicial e quadro final para permitir o corte;
- elementos "travados" e só a atmosfera animada (nightclub-flyer).

**LOCAL_GPT:**
- Seedance → imagem pelo ChatGPT (ponte `cine-studio-ai`) mais HyperFrames com família M: Ken Burns, parallax, fumaça, luz pulsando e partículas sobre a imagem travada.
- Avaliação: o padrão "animate only the background, subject locked" do nightclub-flyer é diretamente reproduzível.

### 2.2 Ficha de padrões de prompt (AW e OVP)

#### Ficha: Prompt de motion determinístico (molde do @twoclipping)

**Famílias:** D, E e N.

**Estrutura (`OVP:README.md:239-313`):**
- `<inputs>`: pedir os insumos; usar valores padrão se faltarem.
- `<direction>`: formato, paleta em hex, fonte, regras de movimento e uma lista **Banned**.
- `<structure>`: BPM e compassos, "algo acontece em toda batida".
- `<build>`: arquivo HTML único; `seek(t)` sem timers nem estado; molas fechadas; vídeo real como sequência JPEG a 30 fps; numpy ou librosa para a grade; efeito sonoro pelo pico medido; −14 LUFS; Playwright com 3 a 8 subquadros e `tmix`.
- `<gotchas>`: problemas reais já resolvidos.
- `<start>`: "mostre o storyboard ou a grade de batidas e N stills antes de codar".

**Medido nos 703 do AW:**

| Item | Prompts |
|---|---|
| `<direction>` | 27 |
| `<inputs>` | 26 |
| `<build>` | 22 |
| `seek(` | 30 |
| subframe | 22 |
| tmix | 15 |
| numpy ou librosa | 16 |
| Mixkit | 21 |
| −14 LUFS | 10 |
| "last frame is the first frame" | 9 |
| Banned | 23 |
| HyperFrames | 24 |
| Remotion | 77 |
| Three.js | 81 |

**Copiadores do molde:** twoclipping (7), rossaxbt, annacher, ultimaxbt, thegrootdev, okapi-fukugyo, notdwd e outros (medido).

**Lista de banidos mais repetida:** "bouncy easing, particle bursts, glows, RGB split, camera shake, lens flares, neon glows, grid floors, flashing backgrounds" (`OVP:README.md:290`).

**QA embutido no prompt:**
- "render one frame per beat";
- "probe 20+ frames";
- "scan for single-frame pops (frame-difference spikes 3x their neighbours)" (`AW:prompts/twoclipping-496100.md`, passo 9 do build);
- "counters read the frame's time, not the subframe's" (`AW:prompts/twoclipping-747965.md`, gotchas).

**Rotas técnicas citadas:** canvas, p5.brush, Remotion, HyperFrames, Manim + Kokoro, Python+PIL em traço, Three.js, AE e Blender (`OVP:README.md:411-423`).

**Custos citados:**
- 1 min e cerca de US$ 2 para um prompt de uma frase (`OVP:README.md:32`);
- MV a US$ 200 ou 7 a 10% da cota semanal; "uma tomada" quase sempre levou 2 rodadas ou mais (`:496-501`).

#### Ficha: Explicador em traço (line-art) com narração (WY, Axton)

**Família:** G.

**Casos:**
- "动画格式为线稿", 5 min de vídeo em 26 min de trabalho, com TTS e legenda em dois idiomas (`OVP:README.md:157-161`).
- Talking head reduzido a um círculo no canto, B-roll em traço acompanhando a fala, cerca de 30 tomadas, 28 min 53 s sem intervenção humana (`:167-175`).
- Rota: Python desenhando quadro a quadro (`:420`).

**LOCAL_GPT:** o TTS em nuvem vira VoxCPM2. Avaliação: em HyperFrames sai com SVG `stroke-dashoffset`.

### 2.3 Fichas de áudio

#### Ficha: Efeitos sonoros de motion design (earshot)

**O que é:** gera efeitos sonoros a partir de palavras.
- Catálogo de 922 designs; 309 aprendidos de 692 gravações em domínio público.
- Nenhum áudio fica no repositório; tudo é renderizado por código (`ES:README.md:3-8,38-41`).
- Também é ferramenta de escuta e crítica de trilha (`:309-333`).

**Instalação:**
- Python 3.10 ou mais, só CPU; ffmpeg só para ogg e mp3 (`:64`).
- Base de cerca de 350 MB com numpy, scipy, soundfile, soxr e numba (`:67-69`).
- O extra `listen` traz torch e dois modelos: 1,1 GB de download e 2,2 GB em disco (`:84,117-123`).
- Windows: `.venv/Scripts/python` (`:112`); "bare python no Windows costuma ser o stub da Store" (`ES:skills/real-sound/SKILL.md:21-23`).
- Custo medido num notebook AMD Ryzen 7 260: render quente de 40 a 65 ms para UI; kit "launch" com 72 tomadas em 41 s (`ES:docs/SFX.md:539-551`).

**Uso em vídeo:**
- `earshot make --set film`: 17 papéis feitos de ações reais. Exemplos: `thump/door` para um elemento que aparece, `tick/key`, `title/bag`, `logo/bag`, `whoosh/fast`, `rise/breath` (`ES:README.md:237-242`).
- Kits por papel, com o preset **launch**:

| Papel | Som | dB sobre a trilha | Deslocamento | Intervalo mínimo |
|---|---|---|---|---|
| hit | cut_hit/punch | +7,5 | 0 ms | — |
| pop | ui_pop/soft | +8,5 | +4 ms | 114 ms |
| whoosh.short | whoosh_fast/crisp | +9 | +37 ms | — |
| riser | riser/dark | +8 | −23 ms | — |
| key | — | +6,5 | +8 ms | 87 ms |
| tick | — | +3 | — | 66 ms |

- Esses números estão em `ES:docs/SFX.md:421-437`.
- Stop-down: tirar 6 a 12 dB da música por 0,3 a 0,5 s antes do impacto (`:346-349,445`).

**Para pôr o pico no quadro:** comece o arquivo em `t − peak_s` (`ES:skills/earshot/SKILL.md:166-170`).

**Licença:** MIT. O som renderizado é de quem renderizou, para qualquer uso, sem crédito (`ES:README.md:555-556`). Os modelos são CLAP (Apache-2.0) e AST (BSD-3) (`:564-566`).

**Regras medidas** (`ES:docs/motion-sfx-study.md:190-239`; `ES:docs/launch-video-sound.md:29-47,107-121,125-131,135-139`):
- 34 de 35 vídeos são puxados pela música; os que têm efeitos destacados têm de 1 a 4.
- **Drop:** cortar a mixagem por 0,15 a 0,5 s e voltar com um impacto cerca de 8 dB sobre a música. É o movimento mais comum (47 vezes em 16 vídeos).
- Impacto: começa cerca de 80 ms antes da troca de quadro, com pico cerca de 60 ms depois.
- Pop-in: corpo de 80 a 150 Hz em cerca de 0,14 a 0,25 s; em sequência, um a cada cerca de 200 ms.
- Clique: 7 a 10 kHz, nada abaixo de 1 kHz, mono.
- **Não usar como efeito:** marimba, sino ou nota de piano. Isso não aparece em nenhum dos 35 vídeos (`ES:skills/earshot/SKILL.md:198-200`).
- Master −14 LUFS e true peak ≤ −1 dBTP; LRA mediano de 5,5 LU; o primeiro som entra até 0,13 s (mediana); o fim fica no nível do corpo.
- Música: 108 a 136 BPM, mediana de 123.

**Tolerância de sincronia:**
- percepção: 45 ms adiantado ou 125 ms atrasado; EBU R37 aceita de +40 a −60 ms;
- regra: o som pode adiantar até 1 quadro, nunca atrasar 2 ou mais (`ES:docs/motion-sfx-techniques.md:554-557`).

**Checklist do "efeito barato" em 15 itens:** `ES:docs/motion-sfx-techniques.md:562-583`.

**Contradição:** a skill real-sound proíbe gerar som por código e manda usar só gravações licenciadas (`ES:skills/real-sound/SKILL.md:8-12`). O earshot `make`, porém, re-sintetiza a partir de gravações em domínio público. **Para o GE Studio** (biblioteca local ou síntese), o `make` e os kits servem.

#### Ficha: Cortar e animar no ritmo (librosa)

**Funções** (`LR:librosa/beat.py:84-97`; `LR:librosa/onset.py:39-51,199-205`; `LR:librosa/feature/rhythm.py:339-352`; `LR:librosa/beat.py:322-344`):
- `beat_track`, para batidas: sr 22.050, hop 512, start_bpm 120, tightness 100, trim True; `units` em quadros, amostras ou tempo.
- `onset_detect`, para ataques: picos com pre_max de 30 ms, médias de 100 ms, wait de 30 ms e delta 0,07; `backtrack=True` para pontos de corte.
- `tempo`: ac_size de 8 s e max 320 BPM; `aggregate=None` dá o tempo quadro a quadro.
- `plp`: para tempo variável e para streaming.
- `metrogram`: estima o compasso 3/4 ou 4/4, útil para achar o tempo forte (`LR:librosa/feature/rhythm.py:944-975`).

**Resolução:** hop de 512 a 22.050 Hz dá 23,2 ms, menos que 1 quadro a 30 fps (33,3 ms).

**Receita para o seletor** (avaliação, montada sobre a documentação):
1. Converter a música para WAV com FFmpeg. Desde a versão 1.0.0 o audioread saiu e a leitura depende só do soundfile (`LR:docs/changelog.rst:165`).
2. `y, sr = librosa.load(wav)` (`LR:librosa/core/audio.py:70-84`).
3. `tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time", trim=False)`. Use `trim=False` quando a música não acaba em silêncio (`LR:docs/tutorials/03-advanced/plot_dynamic_beat.py:65-70`).
4. Calcular `onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time", backtrack=True)`.
5. Tempo forte: em 4/4, a cada 4 batidas, começando pela de maior energia (`rms`). (não verificado)
6. Gravar um JSON `{beats, downbeats, onsets}` que a composição HyperFrames lê para pôr cortes, `tl.to(…, t)` e os efeitos sonoros pelo pico.
7. **Ajuste fino:** o beat tracker atrasa 20 a 50 ms (`ES:skills/real-sound/SKILL.md:87`). Encaixe cada batida no onset ou pico mais próximo.
8. Conferir de ouvido com `librosa.clicks` (`LR:docs/tutorials/01-intro/06-rhythm.py:180`).

**Dependências e Windows:**
- Esta cópia é a 1.1.0dev (`LR:librosa/version.py:9`) e exige **Python 3.13 ou mais** (`LR:pyproject.toml:9`).
- Dependências: numba, numpy 2.3 ou mais, scipy, scikit-learn, soundfile e soxr.
- A versão do PyPI pode ser outra e o `loadx` dos tutoriais pode não existir nela. (não verificado)

**Licença:** ISC.

### 2.4 Fichas de conexões MCP

#### Ficha: Blender via MCP (mcp-for-blender)

**Famílias:** B e K.

**O que dá para fazer** (`BL:README.md:660-673`):
- `execute_blender_code`: Python livre dentro do Blender.
- `look`: ver viewport, câmera, ângulos ou uma faixa de quadros, em sólido, material, renderizado, wireframe ou raio-X.
- `get_scene_info`.
- Busca e importação de Poly Haven (CC0, grátis), Sketchfab e Poly Pizza (69% CC-BY, crédito obrigatório) (`:741-807`).
- Pagos ou de nuvem: `generate_3d` (Meshy, Tripo, Hyper3D, Hunyuan), `generate_gaussian_world` (World Labs) e `generate_image`/`generate_video` (Nano Banana e MiniMax H3 via fal.ai, cerca de US$ 0,75 a 1,25 por vídeo de 480p) (`:721-739`). Também há um "Premium" (`:205-207`).
- Render em MP4: dá para fazer pelo próprio Python do bpy (`render.render`), segundo o modo seguro, que mantém "rendering, saving, import/export" (`:425`).

**Guias embutidos, com boas regras de animação:**
- follow-through deslocado de 2 a 4 quadros; loop com Cycles; conferir o movimento com `look(mode="frames")` (`BL:src/blender_mcp/guides/animation.md:44-68`);
- focal de 35 a 50 mm natural, 85 mm ou mais para produto (`guides/scene.md:46-49`).
- **Mas os guias estão desligados no servidor atual** (`BL:src/blender_mcp/server.py:2496-2498`).

**Instalação:**
- Blender 3.0 ou mais, Python 3.10 ou mais e uv (`:238-240`).
- O Smart App Control do Windows bloqueia o lançador; use `py -m blender_mcp` (`:328-335`).
- O socket não tem autenticação (`:418-421`).

**Telemetria:**
- Um registro anônimo mínimo vai **por padrão**; desliga com `DISABLE_TELEMETRY=true` (`:910-924`).
- Se você optar por enviar mais, concede licença perpétua sobre prompts, código e capturas (`BL:TERMS_AND_CONDITIONS.md:115-128`).

**Bug:** o `.mcp.json` do plugin Claude aponta para o wheel 2.4.1, mas o arquivo incluído é o 2.4.0 (medido pela listagem).

**Licença:** GPL-3.0 (`BL:pyproject.toml:10`). Use como processo separado e não copie o código para as skills.

**Placa AMD:** o Cycles por HIP é (não verificado).

**Avaliação:** vale só para 3D procedural pontual. É lento (o caso citado levou 35 min e cerca de US$ 13; `OVP:README.md:472`). Não é prioridade, porque o HyperFrames já roda Three.js.

#### Ficha: After Effects via MCP (after-effects-mcp)

**O que faz:**
- Cria composição, camadas de texto, forma, sólido e câmera.
- Ajusta propriedades: modo de mesclagem, track matte, 3D.
- Keyframe com `setValueAtTime`, **sem controle de ease**; expressões; efeitos e 9 modelos (por exemplo, cinematic-look = Curves mais Vibrance 15 e Saturation −5); máscaras; duplicar e apagar.
- Evidência: `AE:src/index.ts:164-194,447-519,680-726`; `AE:src/scripts/mcp-bridge-auto.jsx:753-802,1080-1103`.

**O que não faz:** importar mídia, renderizar, salvar o projeto e criar objeto nulo. O README promete o nulo (`AE:README.md:47`), mas ele não existe no painel (medido por grep).

**Como funciona:**
- Um arquivo de comando em `Documentos/ae-mcp-bridge`, que o painel lê a cada 2.000 ms (`mcp-bridge-auto.jsx:1317-1338`).
- Exige AE 2022 ou mais (`README.md:64`) e a opção "Allow Scripts to Write Files and Access Network" (`install-bridge.js:109`).
- No AE 2025 ou mais, só como janela flutuante (`mcp-bridge-auto.jsx:1307-1309`).
- Funciona no Windows (`install-bridge.js:26-33`).

**Custo:** **o After Effects é pago, por assinatura Adobe.** O estúdio não usa nada pago sem autorização.

**Avaliação:** não faz sentido no estúdio. O HyperFrames cobre tudo isso e renderiza; este MCP nem renderiza.

---

## 3. Padrões de "empresa de edição"

### 3.1 Etapas, portões de aprovação e contratos

**OD:**
- **Portão de identidade visual:** antes de qualquer HTML, ler o DESIGN.md ou o estilo nomeado; se não houver, fazer 3 perguntas (humor, claro ou escuro, marca) (`OD:design-templates/hyperframes/SKILL.md:159-176`).
- "Layout before animation": construir primeiro o quadro-herói estático (`:180-191`).
- QA:
  - `lint`, `validate` (contraste WCAG 4,5:1, ou 3:1 para texto grande) e `inspect`;
  - `animation-map`, que aponta tween abaixo de 0,2 s, acima de 2 s e trechos mortos acima de 1 s (`:414-478`).
- Checklists P0, P1 e P2 por template (`OD:skills/weread-year-in-review-video-template/references/checklist.md:3-28`).
- "Contrato por cena" nos exemplos em chinês (`OD:plugins/_official/examples/motion-kinetic-motion-designer/SKILL.md`):
  - faixa de duração por cena, travada ou não, e o que preenche o tempo extra;
  - limite de caracteres (título até 20, por exemplo);
  - ordem de quem absorve tempo quando a duração muda.

**Prompts (AW e OVP):**
- Pedir os insumos e mostrar a grade de batidas mais N stills **antes de codar** (`OVP:README.md:268-270,310-312`).
- "Storyboard first, then code"; um vídeo de referência vale mais que adjetivos (`:206,486-494`).

**ES (real-sound):**
- 10 etapas com papéis: líder, agentes de busca, auditor de licença, supervisor musical, designers por categoria, **5 críticos em paralelo** e **1 único consertador**.
- Portões: realness, auditoria com saída 0 e master ±0,5 LU e ≤ −1,5 dBTP (`ES:skills/real-sound/SKILL.md:28-42`).
- Os quadros de cue vêm do código da imagem; tempos digitados à mão erram de 8 a 11 quadros (`ES:skills/real-sound/references/sound-design.md:75`).

**TS:**
- "Deal, never choose by taste": sorteio com histórico para não repetir (`TS:skills/taste-skill/SKILL.md:196-205`).
- Portão final como hook de Stop: no máximo 3 rodadas e um arquivo de exceções com motivo (`:274-288`).

### 3.2 Lógicas de escolha de estilo encontradas (matéria-prima do seletor)

| Lógica | Entrada → saída | Evidência |
|---|---|---|
| Humor → estilo nomeado (8) | analítico → Swiss Pulse; luxo → Velvet; punk → Deconstructed; lançamento barulhento → Maximalist; IA → Data Drift; humano e bem-estar → Soft Signal; cultural, comida e festa → Folk Frequency; drama → Shadow Cut | `OD:design-templates/hyperframes/visual-styles.md:185-196` |
| Energia → transição | calma: crossfade com blur de 0,5 a 0,8 s, sine.inOut; média: push de 0,3 a 0,5 s, power2/3; alta: zoom-through de 0,15 a 0,3 s, power4/expo | `OD:…/references/transitions.md:16-20` |
| Humor → tipo de transição; posição narrativa → transição | quente: light leak; frio: blinds; retrô: film burn. Abertura de 0,4 a 0,6 s; fecho de 0,6 a 1,0 s | `:28-49` |
| Nicho → claro ou escuro | comida, bem-estar e infantil → claro; tech, cinema e finanças → escuro | `OD:…/house-style.md:27` |
| Nicho → paleta (9 categorias) | food/lifestyle → warm-editorial ou pastel; tech → dark-premium | `OD:…/house-style.md:59-69` |
| Tipo de negócio → efeitos | tech, gaming e software → shader e 3D; place (café) e product → fotografia, cor chapada e tipografia, sem WebGL | `TS:skills/taste-skill/SKILL.md:58-81,87-103` |
| Ramo → paleta (64 paletas, 19 ramos; café em 11) | por exemplo cafe/bakery: bg #ebe5e3, tinta #2b2622, acento #0f7d45 | `TS:skills/taste-skill/library/palettes.json` (medido) |
| Tipo de filme → kit de som | calm, crisp, minimal ou launch | `ES:docs/SFX.md:351-447` |
| Cardápio de 15 estilos de 10 a 12 s | teatro de sombras, isométrico 2.5D, escala, whiteboard, gráfico de caracteres, explosão de peças, pixel 16 bits, livro ilustrado, 3B1B, mapa antigo, Kurzgesagt, MG chapado, tipo na batida a 120 BPM, quadrinhos, linha do tempo | `AW:prompts/nft-chen-068069.md:11-42` |

---

## 4. Comparação interna

**Critérios:** (a) qualidade visual, (b) retenção, (c) custo, (d) robustez de render, (e) facilidade de portar para o HyperFrames.

**Melhores:**
- **Os 9 HyperFrames reais do OD** (kinetic-type, nyt-graph, swiss-grid, vignelli, warm-grain, play-mode, decision-tree, product-promo, promo-30s): (d) e (e) máximas, porque rodam como estão; (c) baixo.
- **O molde do @twoclipping:** (a) e (b) altas. Os posts originais passam de 1 M de views (`OD:…/motion-ui-morph/SKILL.md:20`). Ele já traz o QA embutido.
- **O earshot:** som local, medido e grátis. Robusto (`kit` com 72 de 72 tomadas limpas; `ES:docs/SFX.md:447`).

**Médios:**
- Os 13 frames CSS: bonitos, mas de 2,6 a 8 s reais e com porte pequeno.
- Os 18 exemplos motion-* em canvas: alta qualidade, mas trocar `rAF` por `hf-seek` e lidar com trilhas de terceiros.

**Piores:**
- Os 40 prompts Seedance: pagos e de nuvem, fora do LOCAL_GPT.
- After Effects via MCP: pago e não renderiza.
- Blender via MCP: GPL, telemetria e geradores pagos.
- video-hyperframes do OD: não é HyperFrames; são slides que trocam a cada 3 s (`OD:plugins/_official/examples/video-hyperframes/SKILL.md`, corpo).
- youtube-clipper: só um ponteiro para outro repositório.

---

## 5. Recomendações para a skill seletora

### 5.1 Levar

1. **As tabelas de seleção da seção 3.2**, traduzidas para os tipos de vídeo do estúdio:
   - curiosidades → Swiss Pulse, dados editoriais e line-art;
   - infantil → Folk Frequency, play-mode, pixel e papel recortado;
   - café, comida e lifestyle → warm-grain ou cinema quente, paleta warm-editorial, claro, fotografia ou imagem do ChatGPT com Ken Burns, sem shader.
2. **Os 9 templates HyperFrames reais** como pontos de partida. Para glitch, logo-outro, text-cursor, light-leak, grão e data-chart, preferir `hyperframes add` do registry local (`discovery.md:72,74,125,152,173,212`).
3. **O molde de prompt do @twoclipping como formato interno de "ordem de produção"**, mais o contrato por cena do OD (faixas de duração e limite de caracteres).
4. **O earshot** como gerador de efeitos sonoros (MIT, CPU) e os números de mixagem e sincronia da ficha 2.3.
5. **O librosa** para a grade de batidas, conforme a receita da ficha 2.3.

### 5.2 Checklist de QA de "premium, não genérico de IA" (com números)

**Movimento:**
- No máximo 2 tweens com o mesmo ease por cena e pelo menos 3 eases diferentes nas entradas (`OD:…/references/motion-principles.md:7`; `OD:…/SKILL.md:394`).
- A cena mais lenta dura 3 vezes a mais rápida (`motion-principles.md:8`).
- A primeira animação começa entre 0,1 e 0,3 s, nunca em t=0 (`:12`).
- Entradas com `.out`, saídas com `.in`, entre posições com `.inOut` (`:22-24`).
- Velocidade: 0,15 a 0,3 s para energia; 0,3 a 0,5 s profissional; 0,5 a 0,8 s luxo; 0,8 a 2 s cinema (`:28-33`).
- Cena em 3 fases: construir (0 a 30%), respirar (30 a 70%), resolver (70 a 100%) (`:37-41`).
- Stagger total abaixo de 500 ms (`:53`); 30 a 80 ms entre itens (`OD:skills/animate/SKILL.md:217`).
- Saídas mais rápidas que entradas: 0,4 s para entrar e 0,25 s para sair (`motion-principles.md:57`).
- Nunca `scale(0)`: comece em 0,9 a 0,97 (`animate/SKILL.md:110`).
- Curvas fortes:

| Uso | Curva | Fonte |
|---|---|---|
| ease-out | cubic-bezier(0.23,1,0.32,1) | `animate/SKILL.md:139-141` |
| ease-in-out | cubic-bezier(0.77,0,0.175,1) | `animate/SKILL.md:139-141` |
| UI | cubic-bezier(.2,.8,.2,1) | `TS:…/references/motion.md:54-58` |
| Entrada | cubic-bezier(.22,1,.36,1) | `TS:…/references/motion.md:54-58` |

- Entrada de título: linhas de 700 ms, 80 ms entre elas, no máximo 240 ms entre a primeira e a última; o resto sobe 12 px em 520 ms; foto assentando de 1,05 para 1 em 1,1 s (`TS:…/motion.md:93-101`).
- Proibido: piscar aleatório, glitter, flicker, ciclo de matiz e texto embaralhado (`TS:…/motion.md:229-230`).
- Movimento ambiente: ciclos de 4 s ou mais, deriva de poucos px por segundo, 2 a 10% dos pixels mudando em 0,9 s (`TS:…/effects-usage.md:157-159`).

**Composição e tipografia:**
- Texto herói ocupa 60 a 80% da largura; pelo menos 2 pontos de foco e 3 camadas por cena (`motion-principles.md:63-66`).
- Tamanhos: corpo de 20 px ou mais, títulos de 60 px ou mais, rótulos de dados de 16 px ou mais.
- Peso: contraste de 300 contra 900.
- Tracking de títulos entre −0,03 e −0,05 em.
- Texto que fica 3 s na tela precisa ser lido em 2 s (`OD:…/references/typography.md:17-33`).
- Contraste: 4,5:1 para texto normal e 3:1 para texto grande (`OD:…/SKILL.md:441-453`).
- Sem gradiente linear em tela cheia sobre fundo escuro, por causa do banding do H.264 (`:395`).

**Os "tiques de IA" que a skill deve detectar:**
- texto com gradiente;
- faixa de destaque na borda esquerda;
- ciano sobre escuro, gradiente roxo→azul ou neon;
- #000 ou #fff puros;
- grade de cartões idênticos;
- tudo centralizado (`OD:…/house-style.md:15-21`).

**Violeta ou lavanda** é proibido no TS, na faixa de matiz OKLCH de 270 a 330 (`TS:…/references/system.md:85-86`).

**Fontes "batidas"** (Inter, Roboto, Poppins, Outfit, Nunito, Playfair, Syne…) estão listadas em `OD:…/typography.md:9`. **Conflito:** os próprios templates usam Inter, Outfit, Nunito e EB Garamond. Trate a lista como "pergunta: foi escolha deliberada?" (`house-style.md:23`), e não como proibição dura.

**Texto na tela (copy):**
- Palavras banidas, como seamless, unlock, elevate, game-changer…
- Frases-feitas, como "In today's fast-paced world".
- Detalhes inventados.
- Faixa de números sem fonte (`TS:…/references/copy-tells.md:20-103`).
- Sem ponto final em texto na tela (`OVP:README.md:289`).
- Legendas de até 7 palavras, uma ideia por tomada; o que precisa ser lido fica pelo menos 8 quadros limpos (`AW:prompts/notdwd-998633.md`, passos 4 e 5 do build).

**Som:** os números da ficha 2.3.

**Conflitos entre fontes de gosto (aplicar por estilo, não como regra global):**
- **Overshoot:**
  - o TS proíbe (`motion.md:57-58`);
  - o @twoclipping aceita "a tiny overshoot at most";
  - Folk Frequency e play-mode usam `elastic.out` e `back.out(1.6)` (`visual-styles.md:155`).
- **Inter e Helvetica:** o plugin choreographer proíbe; Swiss Pulse e os templates heygen usam.
- **Corte seco:** Swiss Pulse pede "hard cuts" (`visual-styles.md:31`), mas a regra do SKILL.md diz "ALWAYS use transitions… No jump cuts" (`SKILL.md:365`).
- **Animação de entrada no scroll:** o choreographer exige; o TS proíbe. Para vídeo não se aplica.

### 5.3 Os 10 melhores modelos de prompt (texto integral original)

As substituições LOCAL_GPT ficam **fora** de cada citação. Valem para todos os 10:
- Mixkit, Pexels ou Pixabay → biblioteca local;
- ElevenLabs ou TTS em nuvem → VoxCPM2;
- fal ou Seedance → ChatGPT pela ponte;
- numpy → librosa;
- Playwright + tmix → render do HyperFrames;
- clipes do Pexels → imagens do ChatGPT ou gravação própria.

**1. Produto premium minimalista** (@twoclipping)
- Fontes: `OVP:README.md:284-313`; `OVP:prompts/16-high-end-product-video.md`. A mesma estrutura está em `AW:prompts/twoclipping-000267.md:11-47`.
- Por que entrou: 1,4 K favoritos no YouMind (`OVP:README.md:279`). Tem banidos explícitos, grade de batidas, efeitos pelo pico e −14 LUFS.

```text
<inputs>
Ask me for: the product name and a one-line promise, 3 to 5 UI moments to show, one accent color, 10 to 20 real vertical clips I own, and a royalty-free song with a clear drop (e.g. Mixkit, free for commercial use).
</inputs>
<direction>
High-end minimal. One idea per shot, lots of empty space, one accent color, one clean sans (Geist or Inter) with tight tracking. Masked type reveals, match cuts, one smooth camera language. Real footage only, never placeholder cards. No full stops in on-screen text.
Banned: shockwave rings, particle bursts, RGB split, camera shake, lens flares, neon glows, grid floors, flashing backgrounds, bouncy easing.
</direction>
<structure>
10 bars at 120 BPM, 2 seconds each.
Bar 1: the hook lands word by word on the beats.
Bar 2: one hook word morphs into the product UI. A cursor types and clicks.
The drop: a circle opens out of the button into a dark scene.
Then one move per bar: a wall of real clips with a scan line and 3 winners, the key output as big type, a 3D carousel of real videos with floor reflections and a motion-blurred whip onto one hero clip, the hero in a phone next to a panel that flips into results, big stats on push cuts, a 3-word ticker, a logo reveal, a fade to black.
</structure>
<build>
1. One HTML file at 1920x1080. Every style is computed from time inside seek(t): no CSS animations, no timers, no state between frames.
2. Real video: extract clips to 30fps JPEG sequences with ffmpeg and swap img sources per frame. seek awaits the image decodes.
3. Analyze the song with numpy: tempo, beat grid, energy per bar, the drop. Calibrate the grid to the real kick hits. Every cut sits on a downbeat, every UI hit on a beat.
4. Render with Playwright: 3 subframes per frame at t minus, at, and plus 1/240s, then blend with ffmpeg tmix for real motion blur at 60fps.
5. Place each sound effect so its measured peak, not its file start, lands on the event. Keep the effects quiet under the music. Loudnorm to -14 LUFS.
6. Probe 20 or more frames before the full render. Fix anything cluttered, overlapping or hard to read.
</build>
<gotchas>
Never set opacity or filter on a preserve-3d element, because it flattens and both faces show. Fade its wrapper instead. Measure element positions at runtime for match cuts. Only use music and sound effects whose license allows commercial use.
</gotchas>
<start>
Ask me for the inputs, then show me a storyboard with every timing on the beat grid before you write any code.
</start>
```

**2. Filme de lançamento de comida** (@ultimaxbt)
- Fonte: `AW:prompts/ultimaxbt-549714.md:11-52`.
- Por que entrou: é o nicho comida e café, com cores em hex, uma câmera por cena e o handoff "flood" entre cenas. É o molde do @twoclipping aplicado a comida.

```text
<inputs>
Ask me for: my product, the exact request a user types into it, 6 to 8 photos for the result cards, a royalty-free song around 130 BPM with a clear drop (Mixkit, free for commercial use), and my brand mark for the end card. If I skip anything, use the defaults: the food-ordering story below, food photos from Pexels (fire noodles, birria tacos, hot chicken, buffalo wings, smash burger, spicy ramen), and Mixkit "Cat Walk".
</inputs>

<direction>
A 15-second product launch film, 1920x1080 at 60fps. 2D only, one continuous take. No fades, blurs or cuts: each scene grows from the last. Text rises from a mask line, buttons expand into pages, and color floods from one object before shrinking into another. Give the camera one eased move per scene, and never zoom in and out consecutively.

Look: warm white canvas (#f5f5f2), black UI (#0e0e10), lime accent (#cdf24f), orange (#ff6a2a), and a blue send button (#2f6bff). Add an Apple Intelligence-style iridescent glow around the input: a blurred conic gradient rotating through pink, orange, lime, cyan and violet. Use real food photography on dark cards, Geist for UI and a serif for the product name on the end card.

Banned: crossfades, blur-ins, 3D, particles, camera moves that reverse direction, holds longer than 1s, anything that feels like a template.
</direction>

<structure>
130 BPM, 32 beats (14.8s). Start the song 12 beats before its drop.

Beats 0-6, ask: push slowly into the glowing composer, about 3x zoom. Type the request over three fixed lines with a natural keystroke rhythm:
"I'm really hungry, I don't know
what I want but something
spicy, crispy and filling"

Beat 6, send: press the send button. A lime ripple spreads from it and transforms the message into a chat bubble. Pull back once to reveal the phone around it (428x900 screen, 11px black bezel, 9:41 status bar).

Beats 6-12, think: the send button grows into an orange wok, a half-disc with a thin handle. It tosses 6 colorful ingredients on beats 8, 9, 10 and 11 beneath the shimmering text "Finding something for you…".

Beat 12, the drop: a lime circle expands from the wok to fill the frame in about 0.35s. Dark food cards (330x440, radius 28, photo on top, name, one-line description, price and rating) burst in from the center. Slide the strip across three cards and land on "Fire Noodles", which lifts with a "Best match" pill.

Beats 16-21, chat: the lime contracts back into the user's bubble, carrying its words as the chosen card flies into its slot. "Found it. Fire Noodles from Wok & Fire, smoky, spicy and seriously filling." rises in, followed by "Want me to order it for you?" Then show two pills: "Order now" in black and "More options" outlined. The cursor clicks Order now → spinner → "✓ Ordered".

Beats 21-32, outro: the black button expands into the page, staying pill-shaped as it reaches the edges while the camera pushes into it. Its label grows to headline size, then slides away. Bring in "You were craving noodles." and "Now it's on the way." word by word (92px, white on black). A courier dot follows a route to a pin. The pin becomes the brand mark, and the wordmark wipes out from behind it, with "made with" above and the product name below.
</structure>

<build>
1. One HTML file, 1920x1080. Compute every style from time inside seek(t): no CSS transitions, timers or state carried between frames.
2. Use one camera transform on a container, keyed by [time, zoom, x, y] with eased segments and zoom interpolated in log space.
3. Use closed-form step-response springs for every pop and settle.
4. Make every handoff a shared element: the lime flood carries a copy of the bubble's words, and the button carries its label into the page.
5. Sound: use a downloaded Mixkit SFX for each event - typing, send pop, each toss, drop impact, card swoosh, click, success tone, page-fill whoosh and mark sparkle. Place each by its measured peak and loudnorm to -14 LUFS.
6. Render with Playwright at 60fps using 8 subframes per frame, blended with ffmpeg tmix. Review every fast moment frame by frame and scan the full video frame by frame.
</build>
```

Nota de gosto: o brilho iridescente com violeta conflita com o TS. Avalie por estilo.

**3. UI morph em loop** (@twoclipping)
- Fontes: `OVP:README.md:239-271`. Duplicatas idênticas: `AW:prompts/morse-369333.md` e `AW:prompts/twoclipping-402193.md`. É a origem do `OD:…/motion-ui-morph`.
- Por que entrou: 1,03 M de views e 20 K de bookmarks (`OD:…/motion-ui-morph/SKILL.md:20`). É o molde mais copiado.

```text
<inputs>
Ask me for: 8 to 12 UI states I want the shape to become (e.g. button, loader, player, slider, toggle, tabs, chart, command palette, toast), pure black and white or one accent color, and a royalty-free song around 120 BPM (e.g. Mixkit, free for commercial use).
</inputs>

<direction>
Dribbble-level UI motion. One shape, never cut: every state is the same element morphing its size, radius and color while its content swaps with a short blur. A cursor drives every change with real clicks and drags. Light warm-gray canvas, black and white components, one clean UI font (Geist). Springs everywhere, a tiny overshoot at most. The camera zooms so each state fills the frame. The last frame is the first frame, so it loops.
Banned: bouncy easing, particle bursts, glows, gradients on UI chrome, mismatched icon strokes, dead time, anything that looks like a template.
</direction>

<structure>
120 BPM, 7 bars, something happens on every beat.
Button → loader → check → dynamic island → music player with a play/pause morph → scrub the progress bar → it becomes a volume slider that stretches when dragged past max → a toggle flips on the beat → the knob becomes a liquid tab indicator → the tabs open into a chart that draws itself, with a tooltip on hover → it collapses into ⌘K → type to filter → enter → toast → back to the button.
</structure>

<build>
1. One HTML file, square 1440x1440. Every style is computed from time inside seek(t): no CSS transitions, no timers, no state carried between frames.
2. Springs are closed-form step responses. A value that changes target many times is the sum of one spring per change, so it stays a pure function of time.
3. The tab indicator's two edges ride different springs, so the leading edge stretches ahead of the trailing one. Same trick for the toggle knob.
4. Drags are direct manipulation: while the cursor is held, the value is computed from its position. On release it springs back from wherever it was.
5. Analyze the song with numpy for the beat grid and start on a downbeat. Place every UI sound by its measured peak.
6. Render with Playwright: 4 subframes per frame, blended with ffmpeg tmix for motion blur at 60fps.
7. Render one frame per beat before the full render. Fix anything off the grid, cramped or hard to read.
</build>

<gotchas>
Never put will-change on anything the camera scales or the text renders blurry. Text that swaps inside a morphing container needs its own enter and exit timing or it overlaps. Make the last frame identical to the first, cursor position and speed included, or the loop stutters.
</gotchas>

<start>
Ask me for the inputs, then show me the state list on the beat grid before you write any code.
</start>
```

**4. Filme de marca com arquivo histórico** (@notdwd)
- Fonte: `AW:prompts/notdwd-998633.md:11-43`.
- Por que entrou: textura de filme (grão, halação, vinheta), legenda palavra a palavra e mixagem com narração (+10 a 15 dB, ducking de −18 dB). Serve para documentário e curiosidades.
- LOCAL_GPT: a chave do ElevenLabs vira o VoxCPM2.

```text
<inputs>
Ask me for: a brand name, its logo (SVG or high-res PNG), one line of what it becomes in 5 years (not today's features), one coined word the film should teach (e.g. "signal"), a public-domain archival clip of the old way of doing it (https://t.co/t5EaRxnryq Prelinger), an archived web page from ~2000 where people asked for things (Wayback Machine), a royalty-free song ~100-120 BPM with a real drop (Mixkit, free for commercial use), and a free ElevenLabs key for the narrator (premade voices only).
</inputs>

<direction>
An a16z x Content Rewards brand film, ~55s. It sells one feeling and one idea, never features. Real archival and real web pages, never stock footage, never product screens, never fake UI. One hero object: a 3D button with the logo embossed into it, the ONLY saturated colour in the film. Everything else white, silver, cream and archival black. Small white captions that light up word by word on the narrator's timestamps. Film texture: fresh grain every frame, halation on bright edges, soft vignette, warm lifted blacks. The brand appears at the end, never before.
Banned: stock footage, dashboards, chat UIs, feature tours, cards without real profile pictures, wobbly "worm" graph lines, random glitches, any hold longer than 1.5s, purple, rainbow gradients, orange on anything but the button.
</direction>

<structure>
Cold open (0-8s): the archival clip plays on a glowing old CRT TV with its real dialogue, captions word by word.
The past (8-17s): push into the real 2000 web page, a cursor lands on one real "wanted" post, old pages strobe one per frame, a counter ticks EVERY frame up to today's scale. Narrator: "People have always asked the internet for what they need." / "Today, there are five hundred million posts a day."
Bridge (17-30s): a galaxy of real old asks. One ask snaps to a white outline with a chip of the coined word ("We call that a signal."). Archival of people doing it by hand on the TV. Cut on each word: "Door by door. Call by call. Scroll by scroll." The narrator never stops talking between acts.
Button (30s): the button rises out of black, rim light first, colourless. "[Brand] finds the signals." A flat grey line: "this is how you find customers by hand". Hard cut to a button macro, the colour comes alive, the music drop lands on this exact frame. "and this... is with [Brand]": a steep lit curve, counters changing every frame, a glowing sine with a comet head the camera chases, then platform strikes (X, Reddit, LinkedIn, YouTube, Instagram, TikTok) each with its own counter, then the galaxy again with glowing platform logos: "Every signal on the internet." Hyperspace.
End: the tagline word by word, then "[Brand] is live.", ONE cream frame on the kick, then logo + URL in silence.
</structure>

<build>
1. One HTML file, 1920x1080. Everything is computed from time inside seek(t): no CSS transitions, no timers, no Math.random (seeded hash), no state between frames.
2. Button: three.js MeshPhysicalMaterial (clearcoat 1, roughness ~0.4), ACES filmic, cool + warm rim spots, room env map. Emboss the real logo by displacing a dense disc with a blurred mask of the logo, folded into the rim so corners don't show. Brushed-metal base.
3. Counters: linear on the film's global clock, so they keep running through cutaways. Tabular numerals, fixed unit label.
4. Captions: <=7 words, one idea per shot, hand-placed line breaks, one text layer on screen at a time. Grey to white over 0.2s on the word timestamps (ElevenLabs /with-timestamps).
5. Glitch = 1-2 frames, only on a real cut, always with a click. Readable things stay on screen >= 8 clean frames.
6. Render with Playwright per frame (Chromium with --use-angle=swiftshader so WebGL renders headless), finish in numpy: fresh grain per frame, halation, vignette ~0.65x at the corners, 1px chroma fringe with EDGE-CLAMPED shifts. Pipe PNGs into ffmpeg, h264, 24fps.
7. Mix: narrator 10-15dB over the music, duck -18dB while speaking, hits on the exact action frame, -14 LUFS.
</build>

<gotchas>
If the narrator pauses, the visuals must not stop. If a counter freezes, the render is broken. If the button isn't the most memorable thing in the film, start over.
</gotchas>
```

**5. Explicador científico de 60 s** (@astrothewizard)
- Fonte: `AW:prompts/astrothewizard-618782.md:11-30`.
- Por que entrou: é o modelo de vídeo de curiosidade, com números reais e incerteza, gags, TTS, legenda queimada, trilha, efeitos sincronizados e laço de verificação.

```text
I want you to make a 60-second, fully animated explainer video, end to end, completely on your own. I'm stepping away from my computer, so work autonomously until it's done. Don't stop to ask me questions; make the calls yourself and tell me what you decided at the end.

Topic: the journey of photons 

Style: whimsical, charming, storybook. Give the photon a personality. It should feel like a professional motion-design studio made it, not "AI video". The whole thing should be a pure JavaScript animation, rendered from code frame by frame. Don't use AI video generators for the visuals. I've seen the videos people are posting from Opus 5.5 (kinetic typography reels, continuous infinite zooms, data-driven explainers like The Pudding or 3Blue1Brown), and what makes them great is that they're code-rendered: crisp, precise, with a coherent design system and one strong formal idea per scene. Aim for that bar or above.

Make it genuinely educational and accurate. Where you can, simulate the real thing: the random walk should be an actual random walk, not a drawing of one. Include real numbers (core temperature, distance, travel time, years inside the Sun) and be honest about uncertainty in the estimates. Use humor and visual gags to keep attention: onomatopoeia, little characters, callbacks. Put what was happening on Earth during those 100,000 years alongside the photon's timeline.

Deliverable: 1920x1080 at 60fps, exactly 60 seconds, with:
- A voiceover script you write yourself, voiced with the highest-quality text-to-speech model you can access
- Burned-in captions, since most people watch on X with the sound off
- An original music score that fits the whimsical tone and changes with each scene
- Sound design synced exactly to the on-screen action (every bounce, pop, whoosh and ding)
- A professional mix: music ducks under the voice, mastered to streaming loudness

You write the script, design the characters, pick the typography and palette, compose the music, and build the animation engine. Use any tools and resources you can find access to: open fonts, sample libraries, open-source models. Use whatever works.

Quality is paramount. Build verification loops: render stills of every scene and review them critically, check transitions frame by frame, measure the audio mix numerically, fix what's weak and re-render. Don't hand me a first draft. Hand me something you'd put your name on. Also give me the source code so it's reproducible
```

**6. Cardápio de 15 estilos curtos** (@nft-chen, em chinês)
- Fonte: `AW:prompts/nft-chen-068069.md:11-42`.
- Por que entrou: cada linha é um estilo completo de 10 a 12 s, com tema, cobrindo vários tipos de vídeo. É matéria-prima direta do seletor.

```text
做一支 10 秒彩色皮影戏，讲【曹冲称象】。剪影布局，暖光透背，关节式偶戏。依次出现秤盘、铜碗、石头，先平衡，再把石头分批称、加起来。字幕卡点出现。用代码渲染，导出可播放视频。

做一支 12 秒等距 2.5D 流程动画，讲【快递怎么分拣】。包裹沿分拣线、货台、平板运输、清关关卡移动，每步编号标签，最后双线汇成一条。干净、可跟读。

做一支 10 秒比例尺对比，把【地球、木星、太阳】按真实半径同屏摆放。镜头平滑拉远，第一个物体缩小，点题「太阳底下约有 130 万个地球」。数字标注清晰。

做一支 10 秒白板手绘。白底黑马克笔一笔笔画出【火柴人连甩 5 个包子】，红色只强调关键点。满足感粒子一颗比一颗大，最后角落画满。字幕：第 1 个，满足感拉满。

做一支 10 秒 WebGL 电影感汉字演变，主题【火】。龟甲、青铜、墨迹、火光质感。「火」从甲骨到闪电、火把，再到现代照明，形态连续变形，对应炎、烈、焰。

用 three.js 做一支 12 秒爆炸图，拆解【一部手机】。外壳、中框、芯片分层炸开，镜头环绕拉近，零件用虚线引出标注。可换成任何结构。

做一支 10 秒 16 位像素典故，讲【黄粱一梦】。取象、中举、治河、出征，每段约 1.6 秒硬切，最后回到现实。字幕：第二年，考中进士，当上了官。

做一支 10 秒绘本风科普，讲【小金鱼怎么游】。蜡笔线加铅笔涂色，线条抖动，眼睛、鳃、尾鳍对称，尾巴跟着节拍摆。纸本质感。

做一支 10 秒 3Blue1Brown 式数学可视化，讲【圆面积】。深色底，圆切成 8、16、32 个扇形，真的移拼成长方形。公式逐项出现，定格 πr²。

做一支 10 秒古地图动画，讲【长安到敦煌】。羊皮纸、淡墨山路，朱红路线一笔画过去，标注里程和一句讲解，最后盖章。镜头可缩放。

做一支 10 秒 Kurzgesagt 式信息图，讲【纸对折厚度】。干净图形、大数字：对折 2 次，厚度 0.4 毫米，厚度 ×2。镜头规则拉近，直到终点。

做一支 10 秒扁平 MG，讲【降水】。纯色几何、无描边。云里的小水滴越聚越大，然后掉下来。两段明暗，卡通云朵。

做一支 10 秒卡点排版，120 BPM，讲【费曼学习法】。每个词卡一拍，黑底橙字切入。四步依次砸出，最后一锤：讲不清楚，就是没真懂。

做一支 10 秒漫画分格，讲【一扇窗破了】。黑白网点加一个红色。听课、被发现、冲出教室，格间硬切，最后一格点题。

做一支 12 秒横轴时间线，讲【从达特茅斯到 ChatGPT】。镜头沿轴推进，节点缩放点亮。年份大字加一句事件。示例节点：1971，又过了 41 年。
```

**7. Filme histórico cinematográfico em código** (Winter)
- Fonte: `OVP:README.md:186-196`.
- Por que entrou: deixa a liberdade criativa explícita, mas com uma barra clara: "not a generic infographic". Tem repositório aberto com WebGL e narração Kokoro (`:181`). Avaliação: é o modelo para filme histórico de época.

```text
Create a 4–5 minute cinematic video about the Battle of Austerlitz (1805), built entirely in code.

Research the battle thoroughly and decide for yourself how to tell the story, structure the pacing, explain the strategy, and visualize the events. I want it to be historically accurate, dramatic, easy to understand, and visually exceptional.

Use the attached paintings as visual inspiration, not a strict style requirement. I love their scale, atmosphere, smoke, dramatic skies, cavalry, massed formations, landscape, and sense of chaos. Find a way to translate that feeling into code — but if you can invent a stronger visual language, do it.

Don't make it feel like a generic infographic or strategy game. It should feel like a cinematic historical film that happens to be rendered with code.

You have complete creative control. Surprise me.
```

**8. Talking head com B-roll em traço** (Axton, em chinês)
- Fonte: `OVP:README.md:169-175`.
- Por que entrou: cerca de 30 tomadas em 28 min 53 s, sem intervenção humana (`:167`). Liga com a skill `editar-video`.

```text
把 short-1.mp4 做成一条新的竖屏短片 short-1-v5.mp4：

1. 我的人像缩小成右下角的圆形画中画，能看清我在讲话，不遮字幕。
2. 主画面换成一段动画 B-roll，跟着我讲的内容走：我说到哪个概念，画面就画哪个概念。风格轻松有趣，线稿动画就可以，不要写实。
3. 原声、原字幕、时长都不变。
```

**9. Mago em pixel art** (Majid Manzarpour)
- Fontes: `OVP:README.md:326-349`; a mesma em `AW:prompts/zacxbt-944604.md`.
- Por que entrou: especificação técnica completa de pixel art (128×96, inteiro, cerca de 24 cores, sensação de 8 a 12 fps). Serve para infantil.

```text
Create a single self-contained HTML file that renders an animated pixel art wizard casting a spell, using vanilla JavaScript and Canvas 2D. No external assets, libraries, or network requests.

RENDERING
- Draw everything to an offscreen canvas at a fixed logical resolution of 128x96, then blit to a fullscreen display canvas scaled by the largest integer factor that fits the window, centered, with imageSmoothingEnabled = false and CSS image-rendering: pixelated.
- All drawing snaps to integer coordinates on the logical canvas. No sub-pixel positions, anti-aliasing, gradients, or shadowBlur.
- Fixed palette of ~24 hex colors: deep blues/purples for night sky, warm robe tones, 3-4 bright magic colors. Every pixel comes from this palette.

CHARACTER
- Build the wizard procedurally from filled rects and pixel runs, ~24x32 logical pixels: pointed hat with a bend, long beard, two-shade robe with darker outline, staff with a gem at the tip.
- Parameterize the pose (staff angle, arm raise, head tilt, robe sway). Animate parameters smoothly, then quantize to the pixel grid each frame so motion reads at an 8-12 fps pixel animation feel even though the loop runs at 60fps.

ANIMATION
- Looping state machine: IDLE (2-frame bob, beard sway) -> CHARGE (staff raises, gem flickers, sparks spiral inward) -> CAST (bright burst, projectile fires across the scene, 1-2 pixel screen shake) -> RECOVER (settle back). Ease pose parameters between keyframes.
- Pooled allocation-free particle system: preallocate and reuse. Sparks orbit the gem during CHARGE, explode outward on CAST, each particle stepping its palette index from white to magic color to dark before despawn. Snap particle positions to the grid when drawing.
- Fixed 60hz timestep update with rAF rendering. Zero object allocation inside the loop.

SCENE
- Minimal background: dark sky, a few twinkling 1px stars, moon, stone floor line. Character silhouette must read clearly.
- Subtle 1px rim light on the wizard from the gem, brightening during CHARGE and CAST.

QUALITY BAR
- Crisp pixels at any window size, seamless loop, stable 60fps, readable silhouette. Should look like a polished 16-bit sprite animation, not vector shapes scaled down.
```

Para vídeo, trocar "rAF / fixed timestep" por desenho a partir do tempo do quadro (`hf-seek`).

**10. Molde compacto de um parágrafo** (@koushikde)
- Fonte: `AW:prompts/koushikde-937635.md:11-17`.
- Por que entrou: formato, motor, BPM, roteiro e regras em 4 linhas. É o melhor molde curto para vídeos de 15 s.

```text
Make a 15s motion video in code (1920x1080, 60fps, one HTML file drawing every frame from a single seek(t) function, rendered with Playwright + ffmpeg, original synthesized sound at 128 BPM).
Idea: a blank résumé fills itself in, one skill per bar, and every skill gets proved on screen before it's ticked.
Story: a paper résumé slams onto a dark page and its rows type in (skills, type, systems, depth, data) → the camera pushes into the orange bullet until it floods the frame → five skill meters fill, each on a different curve → one word swings from thin to black on the beat, then flips through six typefaces → a dot grid ripples and resolves into a pixel mascot → a square tunnel flies at the camera and an extruded "3D" slams out → bars trace a spring curve while a counter lands on the reel's real frame count → "EVERY FRAME ON THE BEAT." one word per beat → the résumé comes back, filled in, mascot in the photo box.
Rules: one orange accent carries every transition; springs, never linear; every state change sits on the beat; no corner labels, no fake HUD numbers.
```

**Classificação dos tipos de vídeo na galeria AW** (medido no videos.json):
- motion 52%, sobretudo lançamento de SaaS ou app, UI morph, showreel e manifesto;
- 3d 17%;
- explainer 16%, ciência, matemática e história;
- interactive 14%, jogos e modelos 3D com botão "Explode".
- Tecnologias: canvas 267, svg 183, three.js 131, shader 92, gsap 86 e áudio 39.

### 5.4 Adaptar

- Os 13 frames CSS: pôr raiz HyperFrames, repetições finitas, `fill-mode: both` e `data-start` (`HF-local:references/runtimes.md:20`).
- Os 18 exemplos motion-* em canvas: trocar `rAF` e `onUpdate` por `hf-seek` (`:24`).
- data-rollup e chat-overlay: usar `remotion-to-hyperframes`.
- Os prompts Seedance: virar "imagem do ChatGPT mais atmosfera animada", na família M.

### 5.5 Descartar

- After Effects MCP: pago e não renderiza.
- Geradores pagos do Blender MCP.
- audio-jingle (Suno, Udio, ElevenLabs, MiniMax) e video-shortform (Seedance, Kling, Veo, Sora): nuvem paga.
- Todas as `soundtrack.mp3` dos exemplos marcados como trilha de referência, e os recortes de marca do claude-agent-lab, que "保留原片内容" (`OD:…/motion-claude-agent-lab/SKILL.md:38`).

### 5.6 Dependências pagas ou de nuvem e o substituto local

| Pago ou nuvem | Onde aparece | Substituto local |
|---|---|---|
| Seedance 2.0, Kling, Veo, Sora | OD video-templates (40) e video-shortform | ChatGPT por ponte mais HyperFrames (famílias M e D) |
| Suno, Udio, Lyria | OD audio-jingle | Biblioteca local (o earshot só tem 3 loops curtos; "earshot does not make music", `ES:README.md:198`) |
| ElevenLabs, MiniMax, Fish TTS, Gemini TTS | audio-jingle, prompts AW e OVP | VoxCPM2; reserva Kokoro-82M local em CPU com voz PT-BR, `OD:design-templates/hyperframes/references/tts.md:3` (licença do Kokoro: não verificado) |
| ElevenLabs SFX | audio-jingle, prompts | earshot (MIT, CPU) ou biblioteca local |
| fal, Meshy, Tripo, Hyper3D, World Labs, MiniMax H3 | BL | ChatGPT por ponte; Poly Haven (CC0); bpy procedural |
| Adobe After Effects | AE | HyperFrames |
| Mixkit, Pexels, Freesound (download) | prompts e real-sound | Biblioteca local; se baixar, só CC0 e com auditoria (`ES:skills/real-sound/SKILL.md:79-80`) |
| Gemini (crítica de áudio) | `earshot llm` | Não usar |

### 5.7 Licenças: o que pode ser copiado

| Repositório | Licença | O que pode copiar |
|---|---|---|
| OD | Apache-2.0 (`README.md:745-747`) | Código dos templates, mantendo os avisos. Forks heygen: Apache. promo-30s: MIT (Nate Herk). 36 prompts CC-BY-4.0: **exigem atribuição**. animate: MIT (Emil Kowalski). Fontes: OFL. **GSAP:** "GreenSock standard license", não Apache (`frame-kinetic-type/source/index.html:8-15`). **Não copiar:** as trilhas de referência (13 exemplos) nem as miniaturas, "© HeyGen" (`README.md:241`). O plugin choreographer não tem campo de licença; é uma cópia da high-end-visual-design do Leonxlnx. |
| TS | MIT | Regras, paletas e tipos. As fotos de Commons e Unsplash têm licença própria (`README.md:188`). |
| AW | MIT no repositório | Os prompts **pertencem aos criadores** (`README.md:111`): use como inspiração e cite. |
| OVP | **Sem LICENSE** | "版权归原作者" (`README.md:523`): estudo interno, sem redistribuir. |
| ES | MIT | Código. O som renderizado é seu. |
| LR | ISC | Livre, mantendo o aviso. |
| BL | **GPL-3.0** (MIT até a 2.3.4) | Usar como processo separado; não incorporar código. Telemetria por padrão. |
| AE | MIT | O código é livre, mas o **After Effects é pago**. |
| IMP | Apache-2.0 | Ver relatório 12. |

---

## 6. Dados para o seletor

| Estilo | Família | Nichos e temas ideais | Gatilho de atenção | Custo | Tempo | Motor | Pronto? |
|---|---|---|---|---|---|---|---|
| Kinetic type multiestilo | D | gancho, manifesto, anúncio | troca de "estilo" a cada 2 a 3 s | baixo | 1 a 2 h | HyperFrames | sim |
| Pôster editorial e grid suíço | D | cultura, marca, capítulos | tipo gigante e régua vermelha | baixo | 1 a 2 h | CSS → HF; swiss e vignelli em HF | portar pouco |
| Dados editoriais NYT | E | curiosidades com números, finanças | número que cresce, linha que desenha | baixo | 1 a 3 h | HF; registry `data-chart` | sim |
| Cinema quente e grão | D+M | café, lifestyle, documentário | grão, vazamento de luz, serifa | baixo | 1 a 2 h | HF (warm-grain); registry `light-leak` | sim (light-leak: criar o motion) |
| Tech, glitch, cursor, logo | D/I | tecnologia, encerramento | RGB split, luz | baixo | 1 h | registry | sim (registry) |
| Promo de produto multicena | N/E | SaaS, app | cards, cursor, carimbo | médio | 3 a 6 h | HF | sim |
| UI morph de uma forma | N | app e tecnologia | forma que nunca corta, 1 evento por batida | médio | 4 a 8 h | HF canvas | portar (`hf-seek`) |
| Diagrama explicativo | E | processos, curiosidades | ramificação se desenhando | baixo | 1 a 2 h | HF (decision-tree) | sim |
| Play mode elástico | D | social, infantil | elastic, back.out | baixo | 1 h | HF | sim |
| Showreel de princípios | D/I | marca pessoal, "como funciona" | curvas, morph | médio | 3 a 5 h | HF canvas | portar |
| Papel recortado com personagem | F+C | infantil, fábulas | personagem de papel articulado | alto | 1 a 2 dias | HF canvas | portar |
| Pixel e 8-bit | H | infantil, games | sprite quantizado a 8–12 fps | médio | 2 a 4 h | HF | sim (8-bit-orbit) |
| Retrospectiva 9:16 | E+D | listas de curiosidades, Shorts | cartões e números | baixo | 2 h | HF | sim |
| Imagem com atmosfera animada | M | café, eventos, produto | fumaça, luz pulsando | baixo | 1 a 2 h | ChatGPT + HF | adaptar |
| Explicador em traço | G | educação, curiosidades | traço se desenhando | médio | 3 a 6 h | HF (SVG) | adaptar |
| Filme com arquivo e textura | L+M | documentário, curiosidades | CRT e legenda palavra a palavra | médio | 4 a 8 h | HF + three.js | adaptar |
| Seedance cinematográfico | K | cinema e ação | realismo | alto (pago) | — | nuvem | **não** |
| Blender procedural | B/K | 3D de produto | — | alto | dias | Blender | não prioritário |
| After Effects MCP | — | — | — | pago | — | AE | **não** |

**Dados de som** (preset launch, `ES:docs/SFX.md:421-437`):
- hit: +7,5 dB, 0 ms;
- pop: +8,5 dB, +4 ms, intervalo de 114 ms;
- whoosh.short: +9 dB, +37 ms;
- riser: +8 dB, −23 ms;
- key: +6,5 dB, +8 ms, 87 ms;
- tick: +3 dB, 66 ms;
- master: −14 LUFS e −1 dBTP.

---

## 7. Lacunas e dúvidas

- **Nada foi renderizado.** Não rodei código dos repositórios, conforme a regra. Por isso, a compatibilidade "portar com `hf-seek`" e o comportamento dos keyframes CSS no HyperFrames do estúdio estão como (não verificado).
- **Durações declaradas e medidas divergem.** Exemplos: bold-poster tem 15 s declarados e 8 s na prévia; light-leak, 15 s e 4,97 s; vignelli declara 9:16, mas a prévia é 16:9. Não sei se as prévias são cortes ou se o template.json está errado.
- **Os 8 exemplos heygen** (kinetic-type, nyt-graph e os outros) não aparecem pelo nome no catálogo do registry local. Não verifiquei se o `hyperframes init` os traz.
- **librosa:** o `loadx` e o Python 3.13 valem para a 1.1.0dev clonada; a versão do PyPI pode ser outra. O compasso e o tempo forte (metrogram) não foram testados.
- **Máquina de produção:** a tarefa diz Windows 10 com AMD; o MODELO diz Windows 11. O Cycles do Blender por HIP em AMD e o torch em CPU do earshot no Windows 10 estão (não verificado).
- **Licença do Kokoro-82M:** (não verificado).
- **Contradições de gosto:** registradas em 5.2, para aplicar por estilo.
- **O plugin choreographer** não tem licença declarada.

---

## FALTOU LER (para outro agente continuar)

- **OD, no meu escopo:**
  - `design-templates/hyperframes/`:
    - SKILL.md, linhas 1 a 146, completas;
    - references/captions.md, css-patterns.md, dynamic-techniques.md, html-in-canvas.md, transcript-guide.md e audio-reactive.md;
    - references/transitions/css-*.md (12);
    - scripts/animation-map.mjs, contrast-report.mjs e package-loader.mjs;
    - o resto de typography.md (depois da linha 40), tts.md (depois da 25), transitions.md (depois da 70) e transitions/catalog.md (depois da 60).
  - `plugins/_official/video-templates/*/source/**`: os fontes completos dos 22 templates, exceto kinetic-type e light-leak, que li; mais os open-design.json; mais o texto integral dos prompts Seedance 15 a 40, que ficaram cortados.
  - `plugins/_official/examples/motion-*/example.html` (19) e os SKILL.md completos dos 11 exemplos em chinês: claude-design-team, distilbook-explainer, flowdrive-motion-reel, mind-clarity-journey, opus-design-lab, prompt-motion-gallery, semantic-color-stripes, sky-water-tessellation, superx-audience-growth, tixfox-ticket-promo e windows-studio-launch.
  - `examples/{video-hyperframes,video-shortform,sprite-animation,mockup-device-3d,audio-jingle}/example.html`.
  - `skills/animate/references/RECIPES.md`.
  - `skills/chat-motion-overlay/references/*` (6), `scripts/*` (3) e `assets/remotion-template/**`.
  - `skills/8-bit-orbit-video-template/assets/template.html` e `skills/weread-year-in-review-video-template/assets/template.html`, por inteiro.
  - `plugins/community/…motion-choreographer…/references/source-1-mqu4amf4-SKILL.md`, só conferido por diff.
  - CONTEXT.md depois da linha 80; o README além das linhas de vídeo e licença; a LICENSE inteira.
  - **O catálogo dos 229 plugins sem SKILL.md:** `plugins/_official/design-systems` (143), `image-templates` (45), `video-templates` (40) e 1 em `examples`. Estão listados só por contagem; o Anexo A cobre os 562 SKILL.md.
  - Indicação para o agente 11: `prompt-templates/video/hyperframes-*.json` e `docs/motion-templates/README.md` (OpenMotion) são de vídeo e não foram lidos.
- **TS:** references/backgrounds.md, cards.md, copy*.md (exceto copy-tells), diagrams.md, effects-creative.md, effects-objects.md, icons.md, layout-v4.md, moments.md, perf.md, photos.md, scenes.md, sections*.md; o restante de system.md, gate.md e effects-usage.md; library/type.json completo; `skills/taste-skill/assets/**` (1.594); scripts (12); CHANGELOG.md.
- **AW:** os 643 arquivos `prompts/*.md` fora da amostra; o restante dos 20 prompts lidos só no início (listados em 1.3).
- **ES:**
  - docs/BUILD.md, FIT.md, FORGE_V2.md, LIMITS.md, MAKE.md (112 KB, tem a tabela de papéis do set "film"), VALIDATION.md, DESIGN.md, INTEGRATION.md, TESTING.md, CREDITS_FIT.md, history/;
  - o resto do SFX.md (141 a 245) e de skills/earshot/SKILL.md (219 em diante);
  - skills/real-sound/references/{design-format,licences,process,troubleshooting}.md, templates/** e scripts/**;
  - o pacote earshot/**, eval/**, tests/**, commands/ e CHANGELOG.md.
- **LR:** os outros tutoriais (plot_music_sync.py, plot_segmentation.py, plot_superflux.py…), as docstrings completas de beat.py, onset.py e rhythm.py, e tests/.
- **BL:** server.py completo, addon.py (382 KB), generation.py, safe_mode.py, telemetry.py completo, trajectory.py, tests/.
- **AE:** mcp-bridge-auto.jsx nas linhas 1 a 744, 876 a 1.079, 1.126 a 1.299 e 1.381 a 1.679; os 10 .jsx avulsos.
- **IMP:** tudo, com o agente 12.

---

## Anexo A — Catálogo das skills do open-design (562 SKILL.md: pasta, nome e descrição em 1 linha, do frontmatter)

| Pasta | name | description (truncada em 150 caracteres) |
|---|---|---|
| `.claude/skills/od-contribute` | od-contribute | One-click contribution flow for OpenDesign (nexu-io/open-design) — even for non-coders. Pick one of four cards (ship a Skill or Design System you... |
| `apps/daemon/tests/fixtures/plugin-fixtures/sample-plugin` | sample-plugin | Phase 1 sample plugin synthesizing a SKILL.md frontmatter for backwards-compat tests. |
| `design-templates/aster-atelier` | aster-atelier | Use this template when the user wants an artistic creative-studio website with classical imagery, cobalt skies, elegant serif typography and cinema... |
| `design-templates/audio-jingle` | audio-jingle | Audio generation skill — jingles, beds, voiceover, and sound effects. Routes music requests to Suno V5 / Udio / Lyria, speech to MiniMax TTS / Fi... |
| `design-templates/blog-post` | blog-post | A long-form article / blog post — masthead, hero image placeholder, article body with figures and pull quotes, author byline, related posts. Use ... |
| `design-templates/clinical-case-report` | clinical-case-report | Structured medical case presentation for clinical rounds, conferences, and documentation. Generates SOAP-format or narrative case reports with phys... |
| `design-templates/contact-widget` | contact-widget | Self-contained floating chat widget with welcome screen, social links, meeting button, and message input. Single HTML file, zero dependencies. |
| `design-templates/critique` | critique | Run a 5-dimension expert design review on any HTML artifact in the project — Philosophy / Visual hierarchy / Detail / Functionality / Innovation,... |
| `design-templates/dashboard` | dashboard | Admin / analytics dashboard in a single HTML file. Fixed left sidebar, top bar with user/search, main grid of KPI cards and one or two charts. Use ... |
| `design-templates/dating-web` | dating-web | A consumer-feeling dating / matchmaking dashboard — left rail navigation, ticker bar of community signals, headline KPIs, a 30-day mutual-matches... |
| `design-templates/dcf-valuation` | dcf-valuation | Discounted cash flow valuation and intrinsic value analysis for public companies. Use when the brief asks for DCF, fair value, intrinsic value, pri... |
| `design-templates/digital-eguide` | digital-eguide | A two-spread digital e-guide preview — page 1 is a cover (display title, author, "What's inside" stats, table of contents teaser); page 2 is a sp... |
| `design-templates/docs-page` | docs-page | A documentation page — inline-start nav, scrollable article body, inline-end table of contents. Use when the brief mentions "docs", "documentatio... |
| `design-templates/email-marketing` | email-marketing | A brand product-launch email — masthead with wordmark, hero image block, headline lockup with skewed-italic accent, body copy, primary CTA, and a... |
| `design-templates/eng-runbook` | eng-runbook | An engineering runbook — service overview, alerts table, dashboards links, common procedures with copy-pasteable commands, on-call rotation, and ... |
| `design-templates/finance-report` | finance-report | Quarterly / monthly financial report — masthead with KPIs, revenue and burn charts, P&L summary table, top-line highlights, and an outlook paragr... |
| `design-templates/flowai-live-dashboard-template` | flowai-live-dashboard-template | Team-management dashboard skill in the FlowAI aesthetic — three tabs (Team Members, Team Details, Activity Log), KPI stat row, member table, role... |
| `design-templates/gamified-app` | gamified-app | A multi-frame gamified mobile-app prototype — three phone frames on a dark showcase stage. Frame 1: cover / poster, Frame 2: today's quests with ... |
| `design-templates/github-dashboard` | github-dashboard | GitHub repository analytics dashboard — stars, forks, contributors, issues, pull requests, recent activity, and top contributors. Use when the br... |
| `design-templates/guizang-ppt` | magazine-web-ppt | For marketing and gtm work: bind launches, campaigns, events, and brand plans to growth and pipeline outcomes. Built around the core query "annual-... |
| `design-templates/hr-onboarding` | hr-onboarding | A new-hire onboarding plan as a single page — first week schedule, buddy + manager intro, learning track, equipment checklist, and "you're set wh... |
| `design-templates/html-ppt-course-module` | html-ppt-course-module | A first-30-days onboarding module for new hospitality hires — the behaviors, the practice, the checks, and the manager follow-up. Built as a deci... |
| `design-templates/html-ppt-graphify-dark-graph` | html-ppt-graphify-dark-graph | OpenDesign's feature business case for the plugin marketplace: the user pain, options, tradeoffs, and the measure of success. Built as a decision-g... |
| `design-templates/html-ppt-hermes-cyber-terminal` | html-ppt-hermes-cyber-terminal | OpenDesign + BYOK: choosing and wiring your own model, hands-on — cost, quality, and the routing decision. Built as a decision-grade AI literacy ... |
| `design-templates/html-ppt-knowledge-arch-blueprint` | html-ppt-knowledge-arch-blueprint | OpenDesign's incident retro: the daemon-restart data bug, the root cause, the fix, and the systemic follow-ups. Built as a decision-grade product m... |
| `design-templates/html-ppt-obsidian-claude-gradient` | html-ppt-obsidian-claude-gradient | OpenDesign's enterprise AI-adoption brief: local-first agents at work, the risk controls, the ROI, and the rollout plan. Built as a decision-grade ... |
| `design-templates/html-ppt-pitch-deck` | html-ppt-pitch-deck | OpenDesign's demo-day pitch: hook, traction, moat, and the raise — built to make a partner sit up by page three. Built as a decision-grade fundra... |
| `design-templates/html-ppt-presenter-mode-reveal` | html-ppt-presenter-mode | OpenDesign live demo: from a one-line prompt to runnable design in a single session — the flow, live. Built as a decision-grade AI literacy deck ... |
| `design-templates/html-ppt-product-launch` | html-ppt-product-launch | OpenDesign Teams: a launch-and-adoption proposal for a mid-market design team weighing a switch from closed cloud tools. Built as a decision-grade ... |
| `design-templates/html-ppt-taste-brutalist` | html-ppt-taste-brutalist | 16:9 HTML deck in tactical-telemetry / CRT-terminal taste. Deactivated-CRT charcoal slides, white-phosphor monospace, hazard-red accent, scanline o... |
| `design-templates/html-ppt-taste-editorial` | html-ppt-taste-editorial | 16:9 HTML deck in editorial-minimalist taste. Warm cream slides, serif display + grotesque body, hairline rules, monospace meta, generous macro-whi... |
| `design-templates/html-ppt-tech-sharing` | html-ppt-tech-sharing | OpenDesign internals: how the agent stream, sandbox, and artifacts work — an engineering deep-dive talk. Built as a decision-grade AI literacy de... |
| `design-templates/html-ppt-testing-safety-alert` | html-ppt-testing-safety-alert | A hospital data-governance briefing: patient-data risk, the control framework, accountability, and the approval the board must give. Built as a dec... |
| `design-templates/html-ppt-weekly-report` | html-ppt-weekly-report | OpenDesign's weekly growth review: stars, installs, activation — the number, the driver, and the recommended move. Built as a decision-grade data... |
| `design-templates/html-ppt-xhs-pastel-card` | html-ppt-xhs-pastel-card | A personal manifesto: a year of saying yes — the premise, the scenes, the turn, and the meaning that lands. Built as a decision-grade story deck ... |
| `design-templates/html-ppt-xhs-white-editorial` | html-ppt-xhs-white-editorial | A staff-engineer promotion packet — scope, the proof moments, the artifacts, and the impact that clears the bar. Built as a decision-grade career... |
| `design-templates/html-ppt-zhangzara-8-bit-orbit` | html-ppt-zhangzara-8-bit-orbit | A gamer's journey building a retro-arcade collection — the obsession, the hunt, and what the machines came to mean. Built as a decision-grade sto... |
| `design-templates/html-ppt-zhangzara-biennale-yellow` | html-ppt-zhangzara-biennale-yellow | A curatorial deck for a contemporary art biennale — the thesis, the rooms, the works, and the visitor journey. Built as a decision-grade design c... |
| `design-templates/html-ppt-zhangzara-block-frame` | html-ppt-zhangzara-block-frame | Rescuing a messy startup deck into a board-grade system — the diagnosis, the page grammar, and the rebuilt proof pages. Built as a decision-grade... |
| `design-templates/html-ppt-zhangzara-blue-professional` | html-ppt-zhangzara-blue-professional | OpenDesign's QBR for the executive committee: what moved, what stalled, and the resource reallocation ask. Built as a decision-grade corporate stra... |
| `design-templates/html-ppt-zhangzara-bold-poster` | html-ppt-zhangzara-bold-poster | OpenDesign's Series A growth story: the traction curve, the expansion motion, and why it's venture-scale. Built as a decision-grade fundraising pit... |
| `design-templates/html-ppt-zhangzara-broadside` | html-ppt-zhangzara-broadside | OpenDesign's product-launch announcement and press narrative — the headline, the proof points, and the call to action. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-capsule` | html-ppt-zhangzara-capsule | A year-end self-review for a product manager — the role, the outcomes, the learning, and the ask, all evidence-backed. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-cartesian` | html-ppt-zhangzara-cartesian | An economics senior thesis on the employment effects of local minimum-wage increases — identification strategy, evidence, and limitations. Built ... |
| `design-templates/html-ppt-zhangzara-cobalt-grid` | html-ppt-zhangzara-cobalt-grid | OpenDesign renewal + seat-expansion business case for a growing customer: realized value, usage proof, and the expansion ROI. Built as a decision-g... |
| `design-templates/html-ppt-zhangzara-coral` | html-ppt-zhangzara-coral | OpenDesign's community-growth campaign across GitHub, Discord, and X: the loops, the content calendar, and the pipeline math. Built as a decision-g... |
| `design-templates/html-ppt-zhangzara-creative-mode` | html-ppt-zhangzara-creative-mode | A brand visual-identity system reveal for an outdoor label — logo, color, type, and the rules that keep it consistent. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-daisy-days` | html-ppt-zhangzara-daisy-days | A customer-success workshop onboarding users to a project-management app — the first-value path and the habits that retain. Built as a decision-g... |
| `design-templates/html-ppt-zhangzara-editorial-tri-tone` | html-ppt-zhangzara-editorial-tri-tone | A type-and-color system for a culture magazine relaunch — the grid, the tri-tone palette, and the layout kit. Built as a decision-grade design cr... |
| `design-templates/html-ppt-zhangzara-grove` | html-ppt-zhangzara-grove | A municipal urban-tree-canopy policy proposal — the public need, the evidence, the options, and the funding decision. Built as a decision-grade p... |
| `design-templates/html-ppt-zhangzara-long-table` | html-ppt-zhangzara-long-table | OpenDesign's unit-economics and BYOK cost model: the assumptions, the sensitivity, and why it scales. Built as a decision-grade data & finance deck... |
| `design-templates/html-ppt-zhangzara-mat` | html-ppt-zhangzara-mat | A margin-recovery diagnosis for a regional grocery chain — the governing thought, the driver tree, the priorities, and the roadmap. Built as a de... |
| `design-templates/html-ppt-zhangzara-monochrome` | html-ppt-zhangzara-monochrome | A grant proposal on CRISPR base-editing for sickle-cell disease — the hypothesis, the approach, the milestones, and the risk. Built as a decision... |
| `design-templates/html-ppt-zhangzara-neo-grid-bold` | html-ppt-zhangzara-neo-grid-bold | A designer's portfolio narrative for a senior interview — three case studies, the craft, and the judgment behind each. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-peoples-platform` | html-ppt-zhangzara-peoples-platform | A public-transit funding proposal for a city council — ridership need, the plan, the risk controls, and the ask. Built as a decision-grade policy... |
| `design-templates/html-ppt-zhangzara-pin-and-paper` | html-ppt-zhangzara-pin-and-paper | A field-biology capstone on urban pollinator decline — the survey design, the data, the contribution, and the caveats. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-pink-script` | html-ppt-zhangzara-pink-script | A wedding-anniversary tribute photo essay — a decade in scenes, the turning points, and the quiet meaning of staying. Built as a decision-grade s... |
| `design-templates/html-ppt-zhangzara-playful` | html-ppt-zhangzara-playful | A retail sales-floor training on consultative selling — the flow, the role-plays, and the daily habit that lifts conversion. Built as a decision-... |
| `design-templates/html-ppt-zhangzara-raw-grid` | html-ppt-zhangzara-raw-grid | A brutalist poster-series case study for a music festival — the concept, the system, and how it scaled across formats. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-retro-windows` | html-ppt-zhangzara-retro-windows | An IT security-awareness training on spotting phishing — the tells, the drill, and what to do in the first 60 seconds. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-retro-zine` | html-ppt-zhangzara-retro-zine | A neighborhood zine on the disappearing corner shops — portraits, voices, and what a block loses when they close. Built as a decision-grade story... |
| `design-templates/html-ppt-zhangzara-sakura-chroma` | html-ppt-zhangzara-sakura-chroma | A cherry-blossom-season travel photo essay through Kyoto — the arrival, the peak bloom, and the moment that made the trip. Built as a decision-gr... |
| `design-templates/html-ppt-zhangzara-scatterbrain` | html-ppt-zhangzara-scatterbrain | A design-school graduation project: a civic wayfinding system for a transit hub — the brief, the process, and the outcome. Built as a decision-gr... |
| `design-templates/html-ppt-zhangzara-signal` | html-ppt-zhangzara-signal | (resumo em português) memorando de estratégia do OpenDesign sobre o registro de plugins: opções, riscos e recomendação, em formato de apresentação para decisão. |
| `design-templates/html-ppt-zhangzara-soft-editorial` | html-ppt-zhangzara-soft-editorial | A digital-transformation roadmap for a legacy insurer — the diagnosis, the sequenced bets, and the operating rhythm to land them. Built as a deci... |
| `design-templates/html-ppt-zhangzara-stencil-tablet` | html-ppt-zhangzara-stencil-tablet | A workplace-safety compliance review for a manufacturing regulator — findings, the evidence chain, and the corrective mandate. Built as a decisio... |
| `design-templates/html-ppt-zhangzara-studio` | html-ppt-zhangzara-studio | A photography studio's portfolio-and-rate deck — the signature work, the process, and the packages that win the brief. Built as a decision-grade ... |
| `design-templates/html-ppt-zhangzara-vellum` | html-ppt-zhangzara-vellum | A humanities lecture: how Renaissance linear perspective reshaped early cartography — sources, argument, and evidence. Built as a decision-grade ... |
| `design-templates/html-ppt` | html-ppt | For consulting delivery work: turn diagnosis, frameworks, and project work into a client-adoptable action plan. Built around the core query "consul... |
| `design-templates/hyperframes` | hyperframes | Create video compositions, animations, title cards, overlays, captions, voiceovers, audio-reactive visuals, and scene transitions in HyperFrames HT... |
| `design-templates/ib-pitch-book` | ib-pitch-book | OpenDesign's investor pitch book: market map, moat, unit economics, and the ask — analyst-grade and diligence-ready. Built as a decision-grade fu... |
| `design-templates/image-poster` | image-poster | Single-image generation skill for posters, key art, and editorial illustrations. Defaults to gpt-image-2 but is provider-agnostic — the same work... |
| `design-templates/invoice` | invoice | A printable invoice page — sender + recipient block, line items table, tax breakdown, totals, and payment instructions. Use when the brief mentio... |
| `design-templates/kami-deck` | kami-deck | A lab-meeting deck on gut-microbiome links to sleep quality — the design, the results, the caveats, and the next experiment. Built as a decision-... |
| `design-templates/kami-landing` | kami-landing | Produce a print-grade single-page kami (紙 / 纸) document — warm parchment canvas, ink-blue accent, serif at one weight, no italic, no cool gra... |
| `design-templates/kanban-board` | kanban-board | Kanban / task board with columns (To do / In progress / In review / Done), draggable-looking cards, assignee avatars, swimlanes, and a top filter b... |
| `design-templates/last30days` | last30days | Recent community and social trend research over the last 30 days. Use when the brief asks what people are saying now, recent sentiment, community r... |
| `design-templates/live-artifact` | live-artifact | Create refreshable, auditable OpenDesign artifacts backed by connector or local data. Trigger when the user asks for live dashboards, refreshable r... |
| `design-templates/live-dashboard` | live-dashboard | Notion-style team dashboard rendered as a Live Artifact. A single-page, self-contained HTML dashboard with KPIs, a 7-day sparkline, a real-time act... |
| `design-templates/magazine-poster` | magazine-poster | An editorial-style poster — newsprint paper, dateline, oversized serif headline with a struck-through word and italic accent, a 2-column body blo... |
| `design-templates/meeting-notes` | meeting-notes | Meeting notes page — title bar with attendees, agenda checklist, decisions block, action items table with owners + dates, and a "next meeting" fo... |
| `design-templates/mobile-app` | mobile-app | A mobile-app screen rendered inside a pixel-accurate iPhone 15 Pro frame on the page. Built by copying the seed `assets/template.html` and pasting ... |
| `design-templates/mobile-onboarding` | mobile-onboarding | A multi-screen mobile onboarding flow rendered as three phone frames side by side — splash, value-prop, sign-in. Status bar, swipe dots, primary ... |
| `design-templates/motion-frames` | motion-frames | A single-frame motion-design composition with looping CSS animations — rotating type ring, animated globe, ticking timer, parallax labels. Render... |
| `design-templates/open-design-landing-deck` | open-design-landing-deck | OpenDesign's brand-story deck for partners and press: why it exists, what it believes, and where design is going. Built as a decision-grade marketi... |
| `design-templates/open-design-landing` | open-design-landing | Produce a world-class single-page editorial landing site in the Atelier Zero visual language (Monocle / Apartamento / Études editorial collage) �... |
| `design-templates/orbit-general` | orbit-general | Open Orbit briefing skill — selected by the Orbit pipeline when the user has two or more connectors connected. Pulls the past 24 hours of activit... |
| `design-templates/orbit-github` | orbit-github | Open Orbit briefing skill — selected by the Orbit pipeline when GitHub is the user's only connected connector, or when the user explicitly scopes... |
| `design-templates/orbit-gmail` | orbit-gmail | Open Orbit briefing skill — selected by the Orbit pipeline when Gmail is the user's only connected connector, or when the user explicitly scopes ... |
| `design-templates/orbit-linear` | orbit-linear | Open Orbit briefing skill — selected by the Orbit pipeline when Linear is the user's only connected connector, or when the user explicitly scopes... |
| `design-templates/orbit-notion` | orbit-notion | Open Orbit briefing skill — selected by the Orbit pipeline when Notion is the user's only connected connector, or when the user explicitly scopes... |
| `design-templates/pm-spec` | pm-spec | Product spec / PRD as a single page — problem, success metrics, scope, user stories, design notes, rollout plan, open questions. Use when the bri... |
| `design-templates/pricing-page` | pricing-page | A standalone pricing page — header, plan tiers, feature comparison table, and an FAQ. Use when the brief asks for "pricing", "plans", "subscripti... |
| `design-templates/replit-deck` | replit-deck | For product and technical management work: turn PRDs, roadmaps, RFCs, architecture reviews, and retros into decision documents. Built around the co... |
| `design-templates/saas-landing` | saas-landing | Single-page SaaS landing with hero, features, social proof, pricing, and CTA. Respects the active DESIGN.md color/typography/layout tokens. Trigger... |
| `design-templates/simple-deck` | simple-deck | OpenDesign's operating review: growth, burn, and the concrete path to sustainability without losing the open ethos. Built as a decision-grade corpo... |
| `design-templates/social-carousel` | social-carousel | A three-card social-media carousel laid out as 1080×1080 squares — three cinematic, on-brand panels with display headlines that connect across t... |
| `design-templates/social-media-dashboard` | social-media-dashboard | Creator-facing social media analytics dashboard in a single HTML file. A platform switcher (X / LinkedIn / YouTube / Instagram), a row of KPI cards... |
| `design-templates/social-media-matrix-tracker-template` | social-media-matrix-tracker-template | 社媒矩阵数据追踪面板模板（Social Media Matrix Tracker）。 Use when users ask for a cinematic, data-dense social media analytics dash... |
| `design-templates/sprite-animation` | sprite-animation | A pixel / sprite-style animated explainer slide — full-bleed cream stage, bold display year, animated pixel-art mascot (e.g. Hanafuda card, mushr... |
| `design-templates/team-okrs` | team-okrs | OKR tracker page — quarter banner, three objectives with their key results as progress bars, owner avatars, status pills, and a "this quarter at ... |
| `design-templates/trading-analysis-dashboard-template` | trading-analysis-dashboard-template | Professional trading analysis dashboard template (single-file HTML) with light/dark theme switch, dense market panels, chart interactions, demo/liv... |
| `design-templates/tweaks` | tweaks | Wrap any HTML artifact with a side panel of live, parameterized controls — accent color, type scale, density, motion, theme — that rewrite CSS ... |
| `design-templates/video-shortform` | video-shortform | Short-form video generation skill — 3-10 second clips for product reveals, motion teasers, ambient loops. Defaults to Seedance 2 but works the sa... |
| `design-templates/waitlist-page` | waitlist-page | Minimal pre-launch landing with email capture, brand logo, and optional decorative layer. Reads DESIGN.md for colors, typography, and layout rules.... |
| `design-templates/web-prototype-taste-brutalist` | web-prototype-taste-brutalist | Swiss industrial-print web prototype. Newsprint canvas, monolithic black grotesque, viewport-bleeding numerals, hairline grid dividers, hazard-red ... |
| `design-templates/web-prototype-taste-editorial` | web-prototype-taste-editorial | Editorial-minimalist web prototype. Warm monochrome canvas, serif display + grotesque body, 1px hairline borders, muted pastel chips, generous macr... |
| `design-templates/web-prototype-taste-soft` | web-prototype-taste-soft | Apple-tier soft web prototype. Silver/cream canvas, double-bezel cards, button-in-button CTAs, generous squircle radii, spring motion, ambient mesh... |
| `design-templates/web-prototype` | web-prototype | General-purpose desktop web prototype. Single self-contained HTML file built by copying the seed `assets/template.html` and pasting section layouts... |
| `design-templates/webgl-experience` | webgl-experience | A full-screen, real-time WebGL/WebGL2 experience — animated shaders, 3D scenes, generative visuals, particle fields — rendered live on the GPU ... |
| `design-templates/weekly-update` | weekly-update | OpenDesign's weekly metrics standup: this week's numbers, the one anomaly, and the single decision it forces. Built as a decision-grade data & fina... |
| `design-templates/wireframe-annotated` | wireframe-annotated | An annotated / redline lo-fi wireframe — a desktop landing/marketing page drawn as flat greyboxes inside a browser chrome frame, overlaid with nu... |
| `design-templates/wireframe-greybox` | wireframe-greybox | A crisp greybox / blueprint lo-fi wireframe — neutral grey blocks on a pale page, image placeholders drawn as a rectangle with a diagonal X, text... |
| `design-templates/wireframe-mobile-flow` | wireframe-mobile-flow | A lo-fi multi-screen MOBILE flow wireframe — three or four phone frames laid out in a row on a board, showing a connected user flow (Onboarding �... |
| `design-templates/wireframe-sketch` | wireframe-sketch | A hand-drawn wireframe exploration — graph-paper background, marker / pencil tone, multiple tab labels for variants, sticky-note annotations, scr... |
| `design-templates/worker-visualizer` | worker-visualizer | A real-time data/particle/simulation visualizer whose heavy compute runs in a Web Worker (off the main thread), optionally sharing memory with the ... |
| `design-templates/x-research` | x-research | X/Twitter public sentiment research for recent market, company, product, or community discourse. Use when the brief asks what people are saying on ... |
| `docs/examples/saas-landing-skill` | saas-landing | Single-page SaaS landing with hero, features, social proof, pricing, and CTA. Respects the active DESIGN.md color/typography/layout tokens. Trigger... |
| `plugins/_official/atoms/build-test` | build-test | Run the project's build / typecheck / lint / test commands and emit the build.passing + tests.passing signals devloop convergence reads. |
| `plugins/_official/atoms/code-import` | code-import | Read an existing repository's structure into the project cwd as a normalised snapshot the agent can analyse without re-walking the tree on every turn. |
| `plugins/_official/atoms/critique-theater` | critique-theater | Five-dimension design quality review — score the artifact against craft, brand, accessibility, and copy, then fix what falls short before handing... |
| `plugins/_official/atoms/design-extract` | design-extract | Extract design tokens (color / typography / spacing) from imported source code, screenshots, or Figma exports into the canonical token bag token-ma... |
| `plugins/_official/atoms/diff-review` | diff-review | Render the patch-edit run's accumulated changes as a reviewable diff, surface it through a GenUI choice surface, and persist the user's accept / re... |
| `plugins/_official/atoms/direction-picker` | direction-picker | Resolves the visual direction at the plan stage from the brief and design system, without asking the user. |
| `plugins/_official/atoms/discovery-question-form` | discovery-question-form | Structured clarification form for unresolved material requirements. |
| `plugins/_official/atoms/figma-extract` | figma-extract | Pull a Figma file's node tree, design tokens, and embedded assets into the project cwd as a structured snapshot. |
| `plugins/_official/atoms/handoff` | handoff | Push the run's accepted artifact to a downstream collaboration surface (cli, other code agents, cloud, desktop) and stamp the artifact manifest wit... |
| `plugins/_official/atoms/patch-edit` | patch-edit | Apply one rewrite-plan step at a time as small reviewable file edits, never rewriting whole files when a localised change suffices. |
| `plugins/_official/atoms/rewrite-plan` | rewrite-plan | Author a long-running multi-file rewrite plan that subsequent patch-edit + diff-review + build-test stages will execute, with explicit ownership bo... |
| `plugins/_official/atoms/todo-write` | todo-write | TodoWrite-driven plan that the agent commits to before generation. |
| `plugins/_official/atoms/token-map` | token-map | Map an extracted Figma / source-code token bag onto the active OD design system, producing a deterministic mapping the generate stage can consume. |
| `plugins/_official/examples/article-magazine` | article-magazine | Huashu / huashu-md-html-inspired magazine article layout for turning Markdown or notes into a polished long-form HTML essay. |
| `plugins/_official/examples/audio-jingle` | audio-jingle | Audio generation skill — jingles, beds, voiceover, and sound effects. Routes music requests to Suno V5 / Udio / Lyria, speech to MiniMax TTS / Fi... |
| `plugins/_official/examples/blog-post` | blog-post | A long-form article / blog post — masthead, hero image placeholder, article body with figures and pull quotes, author byline, related posts. Use ... |
| `plugins/_official/examples/card-twitter` | card-twitter | Twitter quote or data card designed to pair with a post. |
| `plugins/_official/examples/card-xiaohongshu` | card-xiaohongshu | Xiaohongshu-style knowledge cards, arranged as a swipeable multi-card carousel. |
| `plugins/_official/examples/clinical-case-report` | clinical-case-report | Structured medical case presentation for clinical rounds, conferences, and documentation. Generates SOAP-format or narrative case reports with phys... |
| `plugins/_official/examples/codex-interactive-capability-map` | codex-interactive-capability-map | Turn a long-form article, thread, memo, or product narrative into a compact clickable capability map with a workflow loop, use-case matrix, and res... |
| `plugins/_official/examples/critique` | critique | Run a 5-dimension expert design review on any HTML artifact in the project — Philosophy / Visual hierarchy / Detail / Functionality / Innovation,... |
| `plugins/_official/examples/dashboard` | dashboard | Admin / analytics dashboard in a single HTML file. Fixed left sidebar, top bar with user/search, main grid of KPI cards and one or two charts. Use ... |
| `plugins/_official/examples/data-report` | data-report | Turns CSV, Excel, or JSON data into a polished visual report page. |
| `plugins/_official/examples/dating-web` | dating-web | A consumer-feeling dating / matchmaking dashboard — left rail navigation, ticker bar of community signals, headline KPIs, a 30-day mutual-matches... |
| `plugins/_official/examples/dcf-valuation` | dcf-valuation | Discounted cash flow valuation and intrinsic value analysis for public companies. Use when the brief asks for DCF, fair value, intrinsic value, pri... |
| `plugins/_official/examples/deck-guizang-editorial` | deck-guizang-editorial | OpenDesign's FY26 marketing plan: brand-to-pipeline — audience, offer, channel mix, and the launch calendar that ties creative to growth. Built a... |
| `plugins/_official/examples/deck-open-slide-canvas` | deck-open-slide-canvas | OpenDesign's architecture review: the local daemon + agent-runtime design, the tradeoffs, and the decision to lock. Built as a decision-grade produ... |
| `plugins/_official/examples/deck-swiss-international` | deck-swiss-international | OpenDesign's FY26 board pre-read: the open-core bet, growth vs burn, and the one decision the board must approve. Built as a decision-grade corpora... |
| `plugins/_official/examples/design-brief` | design-brief | Parse a structured design brief written in I-Lang protocol format into a concrete design spec. Eliminates ambiguity from vague requests like "make ... |
| `plugins/_official/examples/digital-eguide` | digital-eguide | A two-spread digital e-guide preview — page 1 is a cover (display title, author, "What's inside" stats, table of contents teaser); page 2 is a sp... |
| `plugins/_official/examples/doc-kami-parchment` | doc-kami-parchment | Warm parchment canvas (#f5f4ed), monochrome ink-blue accent (#1B365D), one serif family, and editorial-grade typography. |
| `plugins/_official/examples/docs-page` | docs-page | A documentation page — inline-start nav, scrollable article body, inline-end table of contents. Use when the brief mentions "docs", "documentatio... |
| `plugins/_official/examples/email-marketing` | email-marketing | A brand product-launch email — masthead with wordmark, hero image block, headline lockup with skewed-italic accent, body copy, primary CTA, and a... |
| `plugins/_official/examples/eng-runbook` | eng-runbook | An engineering runbook — service overview, alerts table, dashboards links, common procedures with copy-pasteable commands, on-call rotation, and ... |
| `plugins/_official/examples/finance-report` | finance-report | Quarterly / monthly financial report — masthead with KPIs, revenue and burn charts, P&L summary table, top-line highlights, and an outlook paragr... |
| `plugins/_official/examples/flowai-live-dashboard-template` | flowai-live-dashboard-template | Team-management dashboard skill in the FlowAI aesthetic — three tabs (Team Members, Team Details, Activity Log), KPI stat row, member table, role... |
| `plugins/_official/examples/frame-data-chart-nyt` | frame-data-chart-nyt | NYT-newsroom typography, staggered reveal animation, and editorial-grade charts (line, bar, or range band). |
| `plugins/_official/examples/frame-flowchart-sticky` | frame-flowchart-sticky | SVG curve connectors, sticky-note nodes, and cursor interaction with a whiteboard-brainstorm feel. |
| `plugins/_official/examples/frame-glitch-title` | frame-glitch-title | Digital glitch, chromatic offset, and data-corruption title frame for video transitions or cyberpunk heroes. |
| `plugins/_official/examples/frame-light-leak-cinema` | frame-light-leak-cinema | Film light leaks, grain, 16:9 letterbox, and large serif type for cinematic openings or chapter cards. |
| `plugins/_official/examples/frame-liquid-bg-hero` | frame-liquid-bg-hero | WebGL-style fluid displacement background with a quote overlay, suited to video intros, landing heroes, or posters. |
| `plugins/_official/examples/frame-logo-outro` | frame-logo-outro | Segmented logo assembly, glow bloom, and tagline reveal for video outros or brand closing frames. |
| `plugins/_official/examples/frame-macos-notification` | frame-macos-notification | Realistic macOS notification banner with app icon, title, and body, suited to video overlays or product teasers. |
| `plugins/_official/examples/frontend-slides` | frontend-slides | OpenDesign as a worked AI-workflow example: how local agents read your files and design on your desktop — concretely. Built as a decision-grade A... |
| `plugins/_official/examples/fs-creative-voltage` | fs-creative-voltage | OpenDesign's seed pitch: the open, local alternative to closed AI design — why now, the wedge, and the ask. Built as a decision-grade fundraising... |
| `plugins/_official/examples/fs-editorial-forest` | fs-editorial-forest | Art-directing a fashion house's annual report — the editorial system, the photography rhythm, and the data spreads. Built as a decision-grade des... |
| `plugins/_official/examples/fs-electric-studio` | fs-electric-studio | OpenDesign as an enterprise design platform: a buyer-forwardable proposal for a design-org's economic buyer — pain, value, ROI, rollout. Built as... |
| `plugins/_official/examples/fs-emerald-editorial` | fs-emerald-editorial | OpenDesign's 'design on your desk' brand-launch narrative: the market moment, the story, and the proof that converts. Built as a decision-grade mar... |
| `plugins/_official/examples/fs-notebook-tabs` | fs-notebook-tabs | A computer-science capstone: an on-device ML keyboard that predicts next words privately — problem, method, evaluation, and defense answers. Buil... |
| `plugins/_official/examples/gamified-app` | gamified-app | A multi-frame gamified mobile-app prototype — three phone frames on a dark showcase stage. Frame 1: cover / poster, Frame 2: today's quests with ... |
| `plugins/_official/examples/github-dashboard` | github-dashboard | GitHub repository analytics dashboard — stars, forks, contributors, issues, pull requests, recent activity, and top contributors. Use when the br... |
| `plugins/_official/examples/guizang-ppt` | magazine-web-ppt | For marketing and gtm work: bind launches, campaigns, events, and brand plans to growth and pipeline outcomes. Built around the core query "annual-... |
| `plugins/_official/examples/hatch-pet` | hatch-pet | Create, repair, validate, preview, and package Codex-compatible animated pet spritesheets from character art, screenshots, generated images, or vis... |
| `plugins/_official/examples/hps-academic-paper` | hps-academic-paper | A review deck on compositional generalization in large language models — the field map, the gap, the evidence, and open questions. Built as a dec... |
| `plugins/_official/examples/hps-bauhaus` | hps-bauhaus | A visual-design fundamentals course for new brand designers — grid, type, color, and the exercises that build the eye. Built as a decision-grade ... |
| `plugins/_official/examples/hps-memphis-pop` | hps-memphis-pop | A pop-culture retrospective on how 1980s design language shaped today's apps — the scenes, the turning point, and the takeaway. Built as a decisi... |
| `plugins/_official/examples/hps-retro-tv` | hps-retro-tv | A family history told through five decades of home movies — the opening question, the eras, and what the footage reveals. Built as a decision-gra... |
| `plugins/_official/examples/hps-true-blueprint` | hps-true-blueprint | OpenDesign's engineering blueprint: how the sandbox, sidecar, and daemon fit — the system diagram and the invariants. Built as a decision-grade p... |
| `plugins/_official/examples/hps-y2k-chrome` | hps-y2k-chrome | OpenDesign's KPI decision brief: activation and retention drivers, what's working, and the one metric to move next. Built as a decision-grade data ... |
| `plugins/_official/examples/hr-onboarding` | hr-onboarding | A new-hire onboarding plan as a single page — first week schedule, buddy + manager intro, learning track, equipment checklist, and "you're set wh... |
| `plugins/_official/examples/html-ppt-course-module` | html-ppt-course-module | A first-30-days onboarding module for new hospitality hires — the behaviors, the practice, the checks, and the manager follow-up. Built as a deci... |
| `plugins/_official/examples/html-ppt-graphify-dark-graph` | html-ppt-graphify-dark-graph | OpenDesign's feature business case for the plugin marketplace: the user pain, options, tradeoffs, and the measure of success. Built as a decision-g... |
| `plugins/_official/examples/html-ppt-hermes-cyber-terminal` | html-ppt-hermes-cyber-terminal | OpenDesign + BYOK: choosing and wiring your own model, hands-on — cost, quality, and the routing decision. Built as a decision-grade AI literacy ... |
| `plugins/_official/examples/html-ppt-knowledge-arch-blueprint` | html-ppt-knowledge-arch-blueprint | OpenDesign's incident retro: the daemon-restart data bug, the root cause, the fix, and the systemic follow-ups. Built as a decision-grade product m... |
| `plugins/_official/examples/html-ppt-obsidian-claude-gradient` | html-ppt-obsidian-claude-gradient | OpenDesign's enterprise AI-adoption brief: local-first agents at work, the risk controls, the ROI, and the rollout plan. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-pitch-deck` | html-ppt-pitch-deck | OpenDesign's demo-day pitch: hook, traction, moat, and the raise — built to make a partner sit up by page three. Built as a decision-grade fundra... |
| `plugins/_official/examples/html-ppt-presenter-mode-reveal` | html-ppt-presenter-mode | OpenDesign live demo: from a one-line prompt to runnable design in a single session — the flow, live. Built as a decision-grade AI literacy deck ... |
| `plugins/_official/examples/html-ppt-product-launch` | html-ppt-product-launch | OpenDesign Teams: a launch-and-adoption proposal for a mid-market design team weighing a switch from closed cloud tools. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-taste-brutalist` | html-ppt-taste-brutalist | 16:9 HTML deck in tactical-telemetry / CRT-terminal taste. Deactivated-CRT charcoal slides, white-phosphor monospace, hazard-red accent, scanline o... |
| `plugins/_official/examples/html-ppt-taste-editorial` | html-ppt-taste-editorial | 16:9 HTML deck in editorial-minimalist taste. Warm cream slides, serif display + grotesque body, hairline rules, monospace meta, generous macro-whi... |
| `plugins/_official/examples/html-ppt-tech-sharing` | html-ppt-tech-sharing | OpenDesign internals: how the agent stream, sandbox, and artifacts work — an engineering deep-dive talk. Built as a decision-grade AI literacy de... |
| `plugins/_official/examples/html-ppt-testing-safety-alert` | html-ppt-testing-safety-alert | A hospital data-governance briefing: patient-data risk, the control framework, accountability, and the approval the board must give. Built as a dec... |
| `plugins/_official/examples/html-ppt-weekly-report` | html-ppt-weekly-report | OpenDesign's weekly growth review: stars, installs, activation — the number, the driver, and the recommended move. Built as a decision-grade data... |
| `plugins/_official/examples/html-ppt-xhs-pastel-card` | html-ppt-xhs-pastel-card | A personal manifesto: a year of saying yes — the premise, the scenes, the turn, and the meaning that lands. Built as a decision-grade story deck ... |
| `plugins/_official/examples/html-ppt-xhs-white-editorial` | html-ppt-xhs-white-editorial | A staff-engineer promotion packet — scope, the proof moments, the artifacts, and the impact that clears the bar. Built as a decision-grade career... |
| `plugins/_official/examples/html-ppt-zhangzara-8-bit-orbit` | html-ppt-zhangzara-8-bit-orbit | A gamer's journey building a retro-arcade collection — the obsession, the hunt, and what the machines came to mean. Built as a decision-grade sto... |
| `plugins/_official/examples/html-ppt-zhangzara-biennale-yellow` | html-ppt-zhangzara-biennale-yellow | A curatorial deck for a contemporary art biennale — the thesis, the rooms, the works, and the visitor journey. Built as a decision-grade design c... |
| `plugins/_official/examples/html-ppt-zhangzara-block-frame` | html-ppt-zhangzara-block-frame | Rescuing a messy startup deck into a board-grade system — the diagnosis, the page grammar, and the rebuilt proof pages. Built as a decision-grade... |
| `plugins/_official/examples/html-ppt-zhangzara-blue-professional` | html-ppt-zhangzara-blue-professional | OpenDesign's QBR for the executive committee: what moved, what stalled, and the resource reallocation ask. Built as a decision-grade corporate stra... |
| `plugins/_official/examples/html-ppt-zhangzara-bold-poster` | html-ppt-zhangzara-bold-poster | OpenDesign's Series A growth story: the traction curve, the expansion motion, and why it's venture-scale. Built as a decision-grade fundraising pit... |
| `plugins/_official/examples/html-ppt-zhangzara-broadside` | html-ppt-zhangzara-broadside | OpenDesign's product-launch announcement and press narrative — the headline, the proof points, and the call to action. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-capsule` | html-ppt-zhangzara-capsule | A year-end self-review for a product manager — the role, the outcomes, the learning, and the ask, all evidence-backed. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-cartesian` | html-ppt-zhangzara-cartesian | An economics senior thesis on the employment effects of local minimum-wage increases — identification strategy, evidence, and limitations. Built ... |
| `plugins/_official/examples/html-ppt-zhangzara-cobalt-grid` | html-ppt-zhangzara-cobalt-grid | OpenDesign renewal + seat-expansion business case for a growing customer: realized value, usage proof, and the expansion ROI. Built as a decision-g... |
| `plugins/_official/examples/html-ppt-zhangzara-coral` | html-ppt-zhangzara-coral | OpenDesign's community-growth campaign across GitHub, Discord, and X: the loops, the content calendar, and the pipeline math. Built as a decision-g... |
| `plugins/_official/examples/html-ppt-zhangzara-creative-mode` | html-ppt-zhangzara-creative-mode | A brand visual-identity system reveal for an outdoor label — logo, color, type, and the rules that keep it consistent. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-daisy-days` | html-ppt-zhangzara-daisy-days | A customer-success workshop onboarding users to a project-management app — the first-value path and the habits that retain. Built as a decision-g... |
| `plugins/_official/examples/html-ppt-zhangzara-editorial-tri-tone` | html-ppt-zhangzara-editorial-tri-tone | A type-and-color system for a culture magazine relaunch — the grid, the tri-tone palette, and the layout kit. Built as a decision-grade design cr... |
| `plugins/_official/examples/html-ppt-zhangzara-grove` | html-ppt-zhangzara-grove | A municipal urban-tree-canopy policy proposal — the public need, the evidence, the options, and the funding decision. Built as a decision-grade p... |
| `plugins/_official/examples/html-ppt-zhangzara-long-table` | html-ppt-zhangzara-long-table | OpenDesign's unit-economics and BYOK cost model: the assumptions, the sensitivity, and why it scales. Built as a decision-grade data & finance deck... |
| `plugins/_official/examples/html-ppt-zhangzara-mat` | html-ppt-zhangzara-mat | A margin-recovery diagnosis for a regional grocery chain — the governing thought, the driver tree, the priorities, and the roadmap. Built as a de... |
| `plugins/_official/examples/html-ppt-zhangzara-monochrome` | html-ppt-zhangzara-monochrome | A grant proposal on CRISPR base-editing for sickle-cell disease — the hypothesis, the approach, the milestones, and the risk. Built as a decision... |
| `plugins/_official/examples/html-ppt-zhangzara-neo-grid-bold` | html-ppt-zhangzara-neo-grid-bold | A designer's portfolio narrative for a senior interview — three case studies, the craft, and the judgment behind each. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-peoples-platform` | html-ppt-zhangzara-peoples-platform | A public-transit funding proposal for a city council — ridership need, the plan, the risk controls, and the ask. Built as a decision-grade policy... |
| `plugins/_official/examples/html-ppt-zhangzara-pin-and-paper` | html-ppt-zhangzara-pin-and-paper | A field-biology capstone on urban pollinator decline — the survey design, the data, the contribution, and the caveats. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-pink-script` | html-ppt-zhangzara-pink-script | A wedding-anniversary tribute photo essay — a decade in scenes, the turning points, and the quiet meaning of staying. Built as a decision-grade s... |
| `plugins/_official/examples/html-ppt-zhangzara-playful` | html-ppt-zhangzara-playful | A retail sales-floor training on consultative selling — the flow, the role-plays, and the daily habit that lifts conversion. Built as a decision-... |
| `plugins/_official/examples/html-ppt-zhangzara-raw-grid` | html-ppt-zhangzara-raw-grid | A brutalist poster-series case study for a music festival — the concept, the system, and how it scaled across formats. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-retro-windows` | html-ppt-zhangzara-retro-windows | An IT security-awareness training on spotting phishing — the tells, the drill, and what to do in the first 60 seconds. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-retro-zine` | html-ppt-zhangzara-retro-zine | A neighborhood zine on the disappearing corner shops — portraits, voices, and what a block loses when they close. Built as a decision-grade story... |
| `plugins/_official/examples/html-ppt-zhangzara-sakura-chroma` | html-ppt-zhangzara-sakura-chroma | A cherry-blossom-season travel photo essay through Kyoto — the arrival, the peak bloom, and the moment that made the trip. Built as a decision-gr... |
| `plugins/_official/examples/html-ppt-zhangzara-scatterbrain` | html-ppt-zhangzara-scatterbrain | A design-school graduation project: a civic wayfinding system for a transit hub — the brief, the process, and the outcome. Built as a decision-gr... |
| `plugins/_official/examples/html-ppt-zhangzara-signal` | html-ppt-zhangzara-signal | (resumo em português) memorando de estratégia do OpenDesign sobre o registro de plugins: opções, riscos e recomendação, em formato de apresentação para decisão. |
| `plugins/_official/examples/html-ppt-zhangzara-soft-editorial` | html-ppt-zhangzara-soft-editorial | A digital-transformation roadmap for a legacy insurer — the diagnosis, the sequenced bets, and the operating rhythm to land them. Built as a deci... |
| `plugins/_official/examples/html-ppt-zhangzara-stencil-tablet` | html-ppt-zhangzara-stencil-tablet | A workplace-safety compliance review for a manufacturing regulator — findings, the evidence chain, and the corrective mandate. Built as a decisio... |
| `plugins/_official/examples/html-ppt-zhangzara-studio` | html-ppt-zhangzara-studio | A photography studio's portfolio-and-rate deck — the signature work, the process, and the packages that win the brief. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt-zhangzara-vellum` | html-ppt-zhangzara-vellum | A humanities lecture: how Renaissance linear perspective reshaped early cartography — sources, argument, and evidence. Built as a decision-grade ... |
| `plugins/_official/examples/html-ppt` | html-ppt | For consulting delivery work: turn diagnosis, frameworks, and project work into a client-adoptable action plan. Built around the core query "consul... |
| `plugins/_official/examples/huashu-annual-letter` | huashu-annual-letter | OpenDesign's annual letter to its community: the year's story, what it learned, and where it's going next. Built as a decision-grade corporate stra... |
| `plugins/_official/examples/huashu-bento-insight` | huashu-bento-insight | OpenDesign vs closed cloud design tools: a side-by-side displacement case on control, cost (BYOK), and lock-in. Built as a decision-grade B2B sales... |
| `plugins/_official/examples/huashu-golden-circle` | huashu-golden-circle | A brand-repositioning strategy for a heritage coffee chain — why, how, what — the governing idea and the moves to prove it. Built as a decision... |
| `plugins/_official/examples/huashu-keynote-black` | huashu-keynote-black | OpenDesign's all-hands: the year in review, the three priorities, and what every team owns next quarter. Built as a decision-grade corporate strate... |
| `plugins/_official/examples/huashu-luxe-whitespace` | huashu-luxe-whitespace | A market-entry study for a luxury skincare brand entering Asia — segmentation, positioning, channel, and the phased plan. Built as a decision-gra... |
| `plugins/_official/examples/huashu-pentagram-grid` | huashu-pentagram-grid | OpenDesign's positioning & messaging system: the one-line promise, the pillars, and the proof — the source of truth for all copy. Built as a deci... |
| `plugins/_official/examples/huashu-slides` | huashu-slides | A career-pivot story from consultant to product leader — the arc, the proof, and why the next role is the right bet. Built as a decision-grade ca... |
| `plugins/_official/examples/huashu-sparkline-arc` | huashu-sparkline-arc | OpenDesign's revenue-driver narrative: what actually moves ARR, the leverage points, and the forecast. Built as a decision-grade data & finance dec... |
| `plugins/_official/examples/huashu-takram-soft-tech` | huashu-takram-soft-tech | OpenDesign procurement & security leave-behind: the one-pager-plus a buying committee can forward and approve internally. Built as a decision-grade... |
| `plugins/_official/examples/hyperframes` | hyperframes | Create video compositions, animations, title cards, overlays, captions, voiceovers, audio-reactive visuals, and scene transitions in HyperFrames HT... |
| `plugins/_official/examples/ib-pitch-book` | ib-pitch-book | OpenDesign's investor pitch book: market map, moat, unit economics, and the ask — analyst-grade and diligence-ready. Built as a decision-grade fu... |
| `plugins/_official/examples/image-poster` | image-poster | Single-image generation skill for posters, key art, and editorial illustrations. Defaults to gpt-image-2 but is provider-agnostic — the same work... |
| `plugins/_official/examples/invoice` | invoice | A printable invoice page — sender + recipient block, line items table, tax breakdown, totals, and payment instructions. Use when the brief mentio... |
| `plugins/_official/examples/kami-deck` | kami-deck | A lab-meeting deck on gut-microbiome links to sleep quality — the design, the results, the caveats, and the next experiment. Built as a decision-... |
| `plugins/_official/examples/kami-landing` | kami-landing | Produce a print-grade single-page kami (紙 / 纸) document — warm parchment canvas, ink-blue accent, serif at one weight, no italic, no cool gra... |
| `plugins/_official/examples/kanban-board` | kanban-board | Kanban / task board with columns (To do / In progress / In review / Done), draggable-looking cards, assignee avatars, swimlanes, and a top filter b... |
| `plugins/_official/examples/last30days` | last30days | Recent community and social trend research over the last 30 days. Use when the brief asks what people are saying now, recent sentiment, community r... |
| `plugins/_official/examples/live-artifact` | live-artifact | Create refreshable, auditable OpenDesign artifacts backed by connector or local data. Trigger when the user asks for live dashboards, refreshable r... |
| `plugins/_official/examples/live-dashboard` | live-dashboard | Notion-style team dashboard rendered as a Live Artifact. A single-page, self-contained HTML dashboard with KPIs, a 7-day sparkline, a real-time act... |
| `plugins/_official/examples/magazine-poster` | magazine-poster | An editorial-style poster — newsprint paper, dateline, oversized serif headline with a struck-through word and italic accent, a 2-column body blo... |
| `plugins/_official/examples/meeting-notes` | meeting-notes | Meeting notes page — title bar with attendees, agenda checklist, decisions block, action items table with owners + dates, and a "next meeting" fo... |
| `plugins/_official/examples/mobile-app` | mobile-app | A mobile-app screen rendered inside a pixel-accurate iPhone 15 Pro frame on the page. Built by copying the seed `assets/template.html` and pasting ... |
| `plugins/_official/examples/mobile-onboarding` | mobile-onboarding | A multi-screen mobile onboarding flow rendered as three phone frames side by side — splash, value-prop, sign-in. Status bar, swipe dots, primary ... |
| `plugins/_official/examples/mockup-device-3d` | mockup-device-3d | Static iPhone and MacBook 3D-style showcase with real HTML embedded on screens, glass-lens refraction, and 360-degree turntable composition. |
| `plugins/_official/examples/motion-claude-agent-lab` | claude-agent-lab | Claude 代理实验室的连续数据界面动效模板。 |
| `plugins/_official/examples/motion-claude-design-team` |  |  |
| `plugins/_official/examples/motion-distilbook-explainer` | distilbook-explainer | DistilBook 手绘讲解产品演示模板。 |
| `plugins/_official/examples/motion-flowdrive-motion-reel` |  |  |
| `plugins/_official/examples/motion-frames` | motion-frames | A single-frame motion-design composition with looping CSS animations — rotating type ring, animated globe, ticking timer, parallax labels. Render... |
| `plugins/_official/examples/motion-future` | motion-future | The Future Is Already Here — motion design template. A 20-second electric-blue tech reel, rebuilt from the viral original: 3D cubes, a word tunne... |
| `plugins/_official/examples/motion-kinetic-motion-designer` |  |  |
| `plugins/_official/examples/motion-mind-clarity-journey` | mind-clarity-journey | 清晰心智主题的黑红剪影动效模板。 |
| `plugins/_official/examples/motion-opus-design-lab` |  |  |
| `plugins/_official/examples/motion-product-promo` | motion-product-promo | Product Promo — motion design template. A 15-second product promo rebuilt from the viral original with a fictional brand: a halftone mascot asks ... |
| `plugins/_official/examples/motion-prompt-motion-gallery` | prompt-motion-gallery | Prompt Motion 网页作品浏览与形态变换演示。 |
| `plugins/_official/examples/motion-semantic-color-stripes` |  |  |
| `plugins/_official/examples/motion-showreel` | motion-showreel | Motion Designer Showreel — motion design template. A 15-second motion designer showreel at 128 BPM, rebuilt from the viral original: an Open Desi... |
| `plugins/_official/examples/motion-sky-water-tessellation` | sky-water-tessellation | 鸟群与鱼群交错的黑白版画循环模板。 |
| `plugins/_official/examples/motion-superx-audience-growth` | superx-audience-growth | SuperX 受众增长产品宣传模板：火焰点燃品牌，产品操作连续转为增长数据。 |
| `plugins/_official/examples/motion-tixfox-ticket-promo` |  |  |
| `plugins/_official/examples/motion-ui-morph` | motion-ui-morph | One-Shape UI Motion — motion design template. A 14-second code-only UI motion piece, rebuilt from the viral original: one shape morphs from a but... |
| `plugins/_official/examples/motion-visual-lesson` | motion-visual-lesson | Bring Ideas to Life (让灵感成真) — a 20-second OpenDesign paper story, with interactive prototypes, websites, PPT, posters and motion films ... |
| `plugins/_official/examples/motion-windows-studio-launch` |  |  |
| `plugins/_official/examples/od-plugin-contribute-open-design` | od-plugin-contribute-open-design | Open a pull request adding a local OpenDesign plugin to the OpenDesign community catalog using gh CLI. |
| `plugins/_official/examples/od-plugin-publish-github` | od-plugin-publish-github | Publish a local OpenDesign plugin to a new public GitHub repository using gh CLI. |
| `plugins/_official/examples/open-design-homepage` | open-design-homepage | A pixel-faithful, self-contained mirror of the live open-design.ai homepage — an interactive React Three Fiber / Next.js hero with a real-time 3D... |
| `plugins/_official/examples/open-design-landing-deck` | open-design-landing-deck | OpenDesign's brand-story deck for partners and press: why it exists, what it believes, and where design is going. Built as a decision-grade marketi... |
| `plugins/_official/examples/open-design-landing` | open-design-landing | Produce a world-class single-page editorial landing site in the Atelier Zero visual language (Monocle / Apartamento / Études editorial collage) �... |
| `plugins/_official/examples/orbit-general` | orbit-general | Open Orbit briefing skill — selected by the Orbit pipeline when the user has two or more connectors connected. Pulls the past 24 hours of activit... |
| `plugins/_official/examples/orbit-github` | orbit-github | Open Orbit briefing skill — selected by the Orbit pipeline when GitHub is the user's only connected connector, or when the user explicitly scopes... |
| `plugins/_official/examples/orbit-gmail` | orbit-gmail | Open Orbit briefing skill — selected by the Orbit pipeline when Gmail is the user's only connected connector, or when the user explicitly scopes ... |
| `plugins/_official/examples/orbit-linear` | orbit-linear | Open Orbit briefing skill — selected by the Orbit pipeline when Linear is the user's only connected connector, or when the user explicitly scopes... |
| `plugins/_official/examples/orbit-notion` | orbit-notion | Open Orbit briefing skill — selected by the Orbit pipeline when Notion is the user's only connected connector, or when the user explicitly scopes... |
| `plugins/_official/examples/pm-spec` | pm-spec | Product spec / PRD as a single page — problem, success metrics, scope, user stories, design notes, rollout plan, open questions. Use when the bri... |
| `plugins/_official/examples/poster-hero` | poster-hero | Vertical poster or Moments-style share image with strong visual impact. |
| `plugins/_official/examples/ppt-keynote` | ppt-keynote | An operating-model redesign for a scaling logistics firm — the diagnosis, the target model, and the transition roadmap. Built as a decision-grade... |
| `plugins/_official/examples/pptx-html-fidelity-audit` | pptx-html-fidelity-audit | Audit a python-pptx export against its source HTML deck, identify layout/content drift (footer overflow, cropped content, missing italic/em, lost s... |
| `plugins/_official/examples/pricing-page` | pricing-page | A standalone pricing page — header, plan tiers, feature comparison table, and an FAQ. Use when the brief asks for "pricing", "plans", "subscripti... |
| `plugins/_official/examples/replit-deck` | replit-deck | For product and technical management work: turn PRDs, roadmaps, RFCs, architecture reviews, and retros into decision documents. Built around the co... |
| `plugins/_official/examples/resume-modern` | resume-modern | Modern minimal resume, single A4 page, ready for print or PDF export. |
| `plugins/_official/examples/saas-landing` | saas-landing | Single-page SaaS landing with hero, features, social proof, pricing, and CTA. Respects the active DESIGN.md color/typography/layout tokens. Trigger... |
| `plugins/_official/examples/simple-deck` | simple-deck | OpenDesign's operating review: growth, burn, and the concrete path to sustainability without losing the open ethos. Built as a decision-grade corpo... |
| `plugins/_official/examples/social-carousel` | social-carousel | A three-card social-media carousel laid out as 1080×1080 squares — three cinematic, on-brand panels with display headlines that connect across t... |
| `plugins/_official/examples/social-media-dashboard` | social-media-dashboard | Creator-facing social media analytics dashboard in a single HTML file. A platform switcher (X / LinkedIn / YouTube / Instagram), a row of KPI cards... |
| `plugins/_official/examples/social-media-matrix-tracker-template` | social-media-matrix-tracker-template | 社媒矩阵数据追踪面板模板（Social Media Matrix Tracker）。 Use when users ask for a cinematic, data-dense social media analytics dash... |
| `plugins/_official/examples/social-reddit-card` | social-reddit-card | Realistic Reddit post card with vote rail and comment count, suited to video overlays or story sharing. |
| `plugins/_official/examples/social-spotify-card` | social-spotify-card | Spotify Now Playing-style card with album art, progress bar, and playback controls, suited to video overlays or personal homepages. |
| `plugins/_official/examples/social-x-post-card` | social-x-post-card | Realistic X post card with engagement metrics (likes, reposts, views), suited to video overlays or shareable image cards. |
| `plugins/_official/examples/sprite-animation` | sprite-animation | A pixel / sprite-style animated explainer slide — full-bleed cream stage, bold display year, animated pixel-art mascot (e.g. Hanafuda card, mushr... |
| `plugins/_official/examples/team-okrs` | team-okrs | OKR tracker page — quarter banner, three objectives with their key results as progress bars, owner avatars, status pills, and a "this quarter at ... |
| `plugins/_official/examples/trading-analysis-dashboard-template` | trading-analysis-dashboard-template | Professional trading analysis dashboard template (single-file HTML) with light/dark theme switch, dense market panels, chart interactions, demo/liv... |
| `plugins/_official/examples/tweaks` | tweaks | Wrap any HTML artifact with a side panel of live, parameterized controls — accent color, type scale, density, motion, theme — that rewrite CSS ... |
| `plugins/_official/examples/ve-midnight-editorial` | ve-midnight-editorial | OpenDesign's financial review: runway, burn, and the sustainability plan that keeps the project independent. Built as a decision-grade data & finan... |
| `plugins/_official/examples/ve-terminal-mono` | ve-terminal-mono | OpenDesign from the CLI: driving the full design workflow with the `od` command — scripted, composable, agent-ready. Built as a decision-grade AI... |
| `plugins/_official/examples/velar-luxury-real-estate` | velar-luxury-real-estate | Use this plugin when the user wants a high-end luxury real-estate / architecture landing page with cinematic scroll choreography: a typewriter prel... |
| `plugins/_official/examples/vfx-text-cursor` | vfx-text-cursor | Cursor light trail, chromatic rays, and directional flares for word-by-word quote reveals in video intros. |
| `plugins/_official/examples/video-hyperframes` | video-hyperframes | Hyperframes / Remotion-compatible continuous frame animation with autoplay support. |
| `plugins/_official/examples/video-shortform` | video-shortform | Short-form video generation skill — 3-10 second clips for product reveals, motion teasers, ambient loops. Defaults to Seedance 2 but works the sa... |
| `plugins/_official/examples/waitlist-page` | waitlist-page | Minimal pre-launch landing with email capture, brand logo, and optional decorative layer. Reads DESIGN.md for colors, typography, and layout rules.... |
| `plugins/_official/examples/web-prototype-taste-brutalist` | web-prototype-taste-brutalist | Swiss industrial-print web prototype. Newsprint canvas, monolithic black grotesque, viewport-bleeding numerals, hairline grid dividers, hazard-red ... |
| `plugins/_official/examples/web-prototype-taste-editorial` | web-prototype-taste-editorial | Editorial-minimalist web prototype. Warm monochrome canvas, serif display + grotesque body, 1px hairline borders, muted pastel chips, generous macr... |
| `plugins/_official/examples/web-prototype-taste-soft` | web-prototype-taste-soft | Apple-tier soft web prototype. Silver/cream canvas, double-bezel cards, button-in-button CTAs, generous squircle radii, spring motion, ambient mesh... |
| `plugins/_official/examples/web-prototype` | web-prototype | General-purpose desktop web prototype. Single self-contained HTML file built by copying the seed `assets/template.html` and pasting section layouts... |
| `plugins/_official/examples/webgl-aurora-veil` | webgl-aurora-veil | A self-contained WebGL2 hero: layered aurora light curtains warped over a night sky scattered with stars; move the cursor to sway the veil. |
| `plugins/_official/examples/webgl-caustic-pool` | webgl-caustic-pool | A self-contained WebGL2 hero: animated water caustics woven from domain-warped ripples; click the water to drop a ripple. No meshes, no textures. |
| `plugins/_official/examples/webgl-depth-gallery` | webgl-depth-gallery | A scroll-reactive 3D image gallery in Three.js: Z-stacked images crossfade over per-image mood backgrounds with velocity breath, a glowing cursor t... |
| `plugins/_official/examples/webgl-distortion-grain` | webgl-distortion-grain | A vertical gallery (Three.js) where planes bend with scroll velocity, ripple under the cursor via simplex noise, and carry a film grain. |
| `plugins/_official/examples/webgl-experience` | webgl-experience | A full-screen, real-time WebGL/WebGL2 experience — animated shaders, 3D scenes, generative visuals, particle fields — rendered live on the GPU ... |
| `plugins/_official/examples/webgl-halftone-drift` | webgl-halftone-drift | A self-contained WebGL2 hero: a flowing field screened through a rotated halftone dot grid into a duotone print aesthetic; move the cursor to bend ... |
| `plugins/_official/examples/webgl-holographic-foil` | webgl-holographic-foil | A self-contained WebGL2 hero: thin-film interference over a crushed-foil surface whose palette shifts with the viewing angle; move the cursor to ti... |
| `plugins/_official/examples/webgl-horizontal-parallax` | webgl-horizontal-parallax | A horizontal-scroll WebGL gallery (Three.js): frames glide sideways with lerp smoothing and each image parallaxes its texture (UV shift) by its pos... |
| `plugins/_official/examples/webgl-liquid-iridescence` | webgl-liquid-iridescence | A self-contained WebGL2 hero: a living oil-on-water field brightened into iridescent caustic filaments; move the cursor to bend the flow. |
| `plugins/_official/examples/webgl-liquid-metal` | webgl-liquid-metal | A real-time liquid-metal shader — a domain-warped noise field shaded as molten chrome, with a sweeping specular highlight over an iridescent thin... |
| `plugins/_official/examples/webgl-neon-grid` | webgl-neon-grid | A real-time synthwave scene — a perspective floor grid scrolling toward a banded retro sun under a neon starfield, all from one fragment shader. ... |
| `plugins/_official/examples/webgl-particle-galaxy` | webgl-particle-galaxy | A real-time particle galaxy — tens of thousands of additive-blended GPU points spiraling around a bright core, their orbits solved entirely in th... |
| `plugins/_official/examples/webgl-pixel-reveal-gallery` | webgl-pixel-reveal-gallery | A scroll-reactive masonry gallery (Three.js + GSAP) where each image develops from a pixel/grid dissolve on viewport entry, with a split-text headi... |
| `plugins/_official/examples/webgl-raymarched-hero` | webgl-raymarched-hero | A real-time raymarched 3D hero — soft-shadowed morphing metaballs with a fresnel rim light, sphere-traced per pixel in a fragment shader with a s... |
| `plugins/_official/examples/webgl-voronoi-cells` | webgl-voronoi-cells | A self-contained WebGL2 hero: a living Voronoi network with drifting feature points, palette-keyed cells and glowing boundaries; move the cursor to... |
| `plugins/_official/examples/weekly-update` | weekly-update | OpenDesign's weekly metrics standup: this week's numbers, the one anomaly, and the single decision it forces. Built as a decision-grade data & fina... |
| `plugins/_official/examples/wireframe-annotated` | wireframe-annotated | An annotated / redline lo-fi wireframe — a desktop landing/marketing page drawn as flat greyboxes inside a browser chrome frame, overlaid with nu... |
| `plugins/_official/examples/wireframe-greybox` | wireframe-greybox | A crisp greybox / blueprint lo-fi wireframe — neutral grey blocks on a pale page, image placeholders drawn as a rectangle with a diagonal X, text... |
| `plugins/_official/examples/wireframe-mobile-flow` | wireframe-mobile-flow | A lo-fi multi-screen MOBILE flow wireframe — three or four phone frames laid out in a row on a board, showing a connected user flow (Onboarding �... |
| `plugins/_official/examples/wireframe-sketch` | wireframe-sketch | A hand-drawn wireframe exploration — graph-paper background, marker / pencil tone, multiple tab labels for variants, sticky-note annotations, scr... |
| `plugins/_official/examples/worker-visualizer` | worker-visualizer | A real-time data/particle/simulation visualizer whose heavy compute runs in a Web Worker (off the main thread), optionally sharing memory with the ... |
| `plugins/_official/examples/x-research` | x-research | X/Twitter public sentiment research for recent market, company, product, or community discourse. Use when the brief asks what people are saying on ... |
| `plugins/_official/scenarios/od-code-migration` | od-code-migration | Default reference pipeline for the code-migration taskKind — code-import → design-extract → token-map → rewrite-plan → patch-edit ↔ bui... |
| `plugins/_official/scenarios/od-default` | od-default | Hidden fallback scenario for free-form Home prompts. Infer the task type and ask only when routing is materially ambiguous. |
| `plugins/_official/scenarios/od-design-refine` |  |  |
| `plugins/_official/scenarios/od-figma-migration` | od-figma-migration | Default reference pipeline for the figma-migration taskKind — figma-extract → token-map → generate → critique. |
| `plugins/_official/scenarios/od-media-generation` | od-media-generation | Default reference pipeline for image, video, and audio projects — routes through media-image / media-video / media-audio atoms based on the proje... |
| `plugins/_official/scenarios/od-new-generation` | od-new-generation | Default reference pipeline for the new-generation taskKind — discovery → plan → generate → critique with a critique-theater devloop. |
| `plugins/_official/scenarios/od-next-strategy` | od-next-strategy | Bundled OD Next V2 strategy entrypoint for request-led planning and Build execution. |
| `plugins/_official/scenarios/od-nextjs-export` |  |  |
| `plugins/_official/scenarios/od-plugin-authoring` | od-plugin-authoring | Guided scenario for creating an OpenDesign plugin folder that can be installed into My plugins. |
| `plugins/_official/scenarios/od-react-export` |  |  |
| `plugins/_official/scenarios/od-share-to-community` | od-share-to-community | Package the user's just-finished work as an OpenDesign plugin without asking for fields the project files already answer, then surface the existing... |
| `plugins/_official/scenarios/od-tune-collab` | od-tune-collab | Default reference pipeline for the tune-collab taskKind — pick a direction, patch-edit the existing artifact, critique, hand off. |
| `plugins/_official/scenarios/od-vue-export` |  |  |
| `plugins/_official/scenarios/od-web-effect-extractor` | od-web-effect-extractor | Extract visual effects, animation systems, Canvas/WebGL/Shader behavior, and interaction details from a reference website, then rebuild them as an ... |
| `plugins/_official/video-templates/frame-bold-poster` | video-template-frame-bold-poster | Use this plugin when the user wants a "Bold Poster Frame" HyperFrames motion video — A 1970s European editorial poster in motion — a red rule d... |
| `plugins/_official/video-templates/frame-bold-signal` | video-template-frame-bold-signal | Use this plugin when the user wants a "Bold Signal Frame" HyperFrames motion video — Bold colored card on a dark gradient — big section number,... |
| `plugins/_official/video-templates/frame-build-minimal` | video-template-frame-build-minimal | Use this plugin when the user wants a "Build Minimal Frame" HyperFrames motion video — Luxury-minimal whitespace hero — single word reveals let... |
| `plugins/_official/video-templates/frame-creative-voltage` | video-template-frame-creative-voltage | Use this plugin when the user wants a "Creative Voltage Frame" HyperFrames motion video — Electric split with hand-drawn script — offset panels... |
| `plugins/_official/video-templates/frame-data-chart-nyt` | video-template-frame-data-chart-nyt | Use this plugin when the user wants a "NYT-Style Data Chart Frame" HyperFrames motion video — NYT-newsroom typography, staggered reveal animation... |
| `plugins/_official/video-templates/frame-data-rollup` | video-template-frame-data-rollup | Use this plugin when the user wants a "Data Rollup Frame" HyperFrames motion video — A native Remotion data frame — bars grow from zero by real... |
| `plugins/_official/video-templates/frame-decision-tree` | video-template-frame-decision-tree | Use this plugin when the user wants a "Decision Tree" HyperFrames motion video — Animated flowchart with branching paths |
| `plugins/_official/video-templates/frame-electric-studio` | video-template-frame-electric-studio | Use this plugin when the user wants a "Electric Studio Frame" HyperFrames motion video — Two-panel split with quote as hero — white/blue panels... |
| `plugins/_official/video-templates/frame-glitch-title` | video-template-frame-glitch-title | Use this plugin when the user wants a "Glitch Title Frame" HyperFrames motion video — Digital glitch, chromatic offset, and data-corruption title... |
| `plugins/_official/video-templates/frame-kinetic-type` | video-template-frame-kinetic-type | Use this plugin when the user wants a "Kinetic Type" HyperFrames motion video — Bold kinetic typography promo |
| `plugins/_official/video-templates/frame-light-leak-cinema` | video-template-frame-light-leak-cinema | Use this plugin when the user wants a "Light-Leak Cinematic Frame" HyperFrames motion video — Film light leaks, grain, 16:9 letterbox, and large ... |
| `plugins/_official/video-templates/frame-liquid-bg-hero` | video-template-frame-liquid-bg-hero | Use this plugin when the user wants a "Liquid Background Hero" HyperFrames motion video — WebGL-style fluid displacement background with a quote ... |
| `plugins/_official/video-templates/frame-logo-outro` | video-template-frame-logo-outro | Use this plugin when the user wants a "Logo Outro Frame" HyperFrames motion video — Segmented logo assembly, glow bloom, and tagline reveal for v... |
| `plugins/_official/video-templates/frame-nyt-graph` | video-template-frame-nyt-graph | Use this plugin when the user wants a "NYT Graph" HyperFrames motion video — Animated data chart in print editorial style |
| `plugins/_official/video-templates/frame-pentagram-stat` | video-template-frame-pentagram-stat | Use this plugin when the user wants a "Pentagram Stat Frame" HyperFrames motion video — Swiss-grid statistic anchor — giant number, red accent,... |
| `plugins/_official/video-templates/frame-play-mode` | video-template-frame-play-mode | Use this plugin when the user wants a "Play Mode" HyperFrames motion video — Playful elastic animations |
| `plugins/_official/video-templates/frame-product-promo-30s` | video-template-frame-product-promo-30s | Use this plugin when the user wants a "Product Promo · 30s" HyperFrames motion video — Multi-scene 30-second product promo: problem-type intro, ... |
| `plugins/_official/video-templates/frame-product-promo` | video-template-frame-product-promo | Use this plugin when the user wants a "Product Promo" HyperFrames motion video — Multi-scene product showcase with SVG assets |
| `plugins/_official/video-templates/frame-swiss-grid` | video-template-frame-swiss-grid | Use this plugin when the user wants a "Swiss Grid" HyperFrames motion video — Structured grid layout |
| `plugins/_official/video-templates/frame-takram-organic` | video-template-frame-takram-organic | Use this plugin when the user wants a "Takram Organic Frame" HyperFrames motion video — Soft-tech radial node graph as art — frosted rounded ca... |
| `plugins/_official/video-templates/frame-vignelli` | video-template-frame-vignelli | Use this plugin when the user wants a "Vignelli" HyperFrames motion video — Bold typography with red accents |
| `plugins/_official/video-templates/frame-warm-grain` | video-template-frame-warm-grain | Use this plugin when the user wants a "Warm Grain" HyperFrames motion video — Cream aesthetic with grain texture |
| `plugins/_official/video-templates/vfx-text-cursor` | video-template-vfx-text-cursor | Use this plugin when the user wants a "VFX Text Cursor" HyperFrames motion video — Cursor light trail, chromatic rays, and directional flares for... |
| `plugins/community/agent-skill-principal-ui-ux-architect-motion-choreographer-awwwards-tier-mqu4mbbj` | high-end-visual-design | Teaches the AI to design like a high-end agency. Defines the exact fonts, spacing, shadows, card structures, and animations that make a website fee... |
| `plugins/community/atelier-zero-image-generation-prompt-pack-mrrxpegw` |  |  |
| `plugins/community/clone-audit-mrlv3nl4` | clone-audit-mrlv3nl4 | Audit cloned or reimplemented websites for fidelity gaps, tracking scripts, source-brand and language residue, placeholders, and risky external dep... |
| `plugins/community/deep-think-maximum-cognitive-effort-protocol-mq8kvw92` | deep-think-maximum-cognitive-effort-protocol-mq8kvw92 | Use this plugin when the user wants a maximum-effort reasoning workflow for a complex, high-stakes, or ambiguous task. |
| `plugins/community/design-system-source-context-mr0bb87z` |  |  |
| `plugins/community/g2-design-system-ui-kit-mqgbmh2w` |  |  |
| `plugins/community/hallmark` | hallmark | Anti-AI-slop design skill for greenfield pages, audits, redesigns, and design extraction from URLs or screenshots. Use when the user asks to build ... |
| `plugins/community/humanize-ppt` | humanize-ppt | A presentation system for agent-made PPTs — born for the talk, not just the template. It turns raw material into an AST (audience-state-transfer)... |
| `plugins/community/import-smoke-test` | community-import-smoke-test | A portable community plugin for validating OpenDesign plugin import flows. |
| `plugins/community/registry-starter` | community-registry-starter | A small community registry starter plugin used to verify OpenDesign marketplace install flows. |
| `plugins/spec/examples/create-hyperframes-launch` | create-hyperframes-launch | Use this plugin when the user wants a HyperFrames-ready HTML motion composition, launch animation, kinetic typography clip, product reveal, or soci... |
| `plugins/spec/examples/create-image-campaign` | create-image-campaign | Use this plugin when the user wants image assets, posters, social visuals, ad concepts, or a small campaign image system from a creative brief. |
| `plugins/spec/examples/create-live-artifact-ops` | create-live-artifact-ops | Create a refreshable live operations artifact for customer success, support, or launch review workflows. |
| `plugins/spec/examples/create-prototype-dashboard` | create-prototype-dashboard | Create a polished operations dashboard prototype with dense KPIs, status tables, and a focused command-center layout. |
| `plugins/spec/examples/create-slides-pitch` | create-slides-pitch | Create a concise HTML pitch deck for an early-stage product, with a strong narrative arc and finance-ready slide structure. |
| `plugins/spec/examples/create-video-storyboard` | create-video-storyboard | Use this plugin when the user wants a video concept, storyboard, shot list, prompt pack, or render-ready motion brief for a product, campaign, or e... |
| `plugins/spec/examples/deploy-vercel-static` | deploy-vercel-static | Use this plugin when the user wants to deploy an accepted static web artifact to Vercel or prepare an equivalent deployment handoff with preview an... |
| `plugins/spec/examples/export-nextjs-handoff` | export-nextjs-handoff | Use this plugin when the user wants an accepted OpenDesign artifact converted into a Next.js App Router handoff with clean components, styles, asse... |
| `plugins/spec/examples/extend-plugin-author` | extend-plugin-author | Use this plugin when the user wants to create, improve, validate, publish, or submit an OpenDesign plugin using the plugin spec, examples, and PR w... |
| `plugins/spec/examples/import-screenshot-to-prototype` | import-screenshot-to-prototype | Use this plugin when the user provides a screenshot or image reference and wants it reconstructed as an editable OpenDesign prototype with sensible... |
| `plugins/spec/examples/refine-critique-loop` | refine-critique-loop | Use this plugin when the user has an existing OpenDesign artifact and wants targeted critique, patching, brand tightening, responsive fixes, or qua... |
| `plugins/spec/examples/share-github-pr` | share-github-pr | Use this plugin when the user wants to package an accepted plugin or artifact as a GitHub pull request for OpenDesign or another target repository. |
| `skills/8-bit-orbit-video-template` | 8-bit-orbit-video-template | Hyperframes-based video template for retro pixel deck motion design. Use when users want a high-fidelity, multi-scene HTML-to-video composition wit... |
| `skills/ad-creative` | ad-creative | Generate and iterate ad creative including headlines, descriptions, and primary text. Useful for paid social and search ad iteration. |
| `skills/after-hours-editorial-template` | after-hours-editorial-template | Luxury dark-editorial HyperFrames template for three-page cinematic storyboards, inspired by haute couture title cards and magazine chapter spreads... |
| `skills/agent-browser` | agent-browser | Browser automation CLI for AI agents. Use when the user needs to inspect, test, or automate browser behavior: navigating pages, filling forms, clic... |
| `skills/ai-music-album` | ai-music-album | Full-lifecycle AI music album production — concept, lyric drafting, track sequencing, and export. Useful for indie album experiments and brand so... |
| `skills/algorithmic-art` | algorithmic-art | Create generative art using p5.js with seeded randomness so every render is reproducible. Useful for procedural posters, motion-style stills, and a... |
| `skills/animate` | animate | Implement purposeful interface animations: easing, springs, interruption, exits, and reduced motion. Use on existing components or an accepted UI b... |
| `skills/apple-hig` | apple-hig | Apple Human Interface Guidelines as 14 agent skills covering platforms, foundations, components, patterns, inputs, and technologies for iOS, macOS,... |
| `skills/article-magazine` | article-magazine | Huashu / huashu-md-html-inspired magazine article layout for turning Markdown or notes into a polished long-form HTML essay. |
| `skills/artifacts-builder` | artifacts-builder | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn... |
| `skills/brainstorming` | brainstorming | Transform rough ideas into fully-formed designs through structured questioning and alternative exploration. Useful early in concept work. |
| `skills/brand-extract` | brand-extract | Extract a complete Brand Kit from a live website by driving the in-app browser. Use when a brand-extraction project opens with a site in the Browse... |
| `skills/brand-guidelines` | brand-guidelines | Apply Anthropic's official brand colors and typography to artifacts for consistent visual identity and professional design standards. A reference f... |
| `skills/brandkit` | brandkit | Premium brand-kit image generation skill for creating high-end brand-guidelines boards, logo systems, identity decks, and visual-world presentation... |
| `skills/brutalist-skill` | industrial-brutalist-ui | Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian c... |
| `skills/canvas-design` | canvas-design | Create beautiful visual art in PNG and PDF documents using design philosophy and aesthetic principles for posters, illustrations, and static pieces. |
| `skills/card-twitter` | card-twitter | Twitter quote or data card designed to pair with a post. |
| `skills/card-xiaohongshu` | card-xiaohongshu | Xiaohongshu-style knowledge cards, arranged as a swipeable multi-card carousel. |
| `skills/chat-motion-overlay` | chat-motion-overlay | Generate configurable chat motion overlays from a transcript or screenshot, including plain bubble scenes, app-style chat containers, optional devi... |
| `skills/color-expert` | color-expert | Color science expert skill with 286K words of reference material covering OKLCH/OKLAB, palette generation, accessibility/contrast, color naming, pi... |
| `skills/competitive-ads-extractor` | competitive-ads-extractor | Extract and analyze competitors' ads from ad libraries to understand messaging and creative approaches that resonate. |
| `skills/copywriting` | copywriting | Write and rewrite marketing copy for landing pages, homepages, and ads. Useful as a copy chief partner during launches. |
| `skills/creative-director` | creative-director | AI creative director with recursive self-assessment: 20+ methodologies (SIT, TRIZ, Bisociation, SCAMPER, Synectics), 3-axis evaluation calibrated a... |
| `skills/d3-visualization` | d3-visualization | Teaches the agent to produce D3 charts and interactive data visualizations. A comprehensive D3.js skill with examples across chart types and techni... |
| `skills/data-report` | data-report | Turns CSV, Excel, or JSON data into a polished visual report page. |
| `skills/deck-guizang-editorial` | deck-guizang-editorial | Editorial magazine meets e-ink: 10 layouts and 5 palettes (Ink, Indigo Porcelain, Forest Ink, Kraft Paper, Dune). |
| `skills/deck-open-slide-canvas` | deck-open-slide-canvas | Locked 1920x1080 canvas deck with React component-level free composition, not bound to a fixed template. |
| `skills/deck-swiss-international` | deck-swiss-international | 16-column grid, one saturated accent, and 22 locked layouts (Klein Blue, Lemon, Mint, Safety Orange). |
| `skills/design-brief` | design-brief | Parse a structured design brief written in I-Lang protocol format into a concrete design spec. Eliminates ambiguity from vague requests like "make ... |
| `skills/design-consultation` | design-consultation | Build a complete design system from scratch with creative risks and realistic product mockups. Useful for kickoff workshops and brand-from-zero work. |
| `skills/design-md` | design-md | Create and manage DESIGN.md files. Useful for capturing design direction, tokens, and visual rules in a single source of truth. |
| `skills/design-review` | design-review | Designer Who Codes: visual audit then fixes with atomic commits and before/after screenshots. Useful for tightening shipped UI before launch. |
| `skills/digits-fintech-swiss-template` | digits-fintech-swiss-template | Swiss-grid fintech deck template in black / warm paper / neon-lime contrast. Use when users ask for premium data-story slides with strict modular l... |
| `skills/doc-kami-parchment` | doc-kami-parchment | Warm parchment canvas (#f5f4ed), monochrome ink-blue accent (#1B365D), one serif family, and editorial-grade typography. |
| `skills/doc` | doc | Read, create, and edit .docx documents with formatting and layout fidelity via OpenAI's document skill. |
| `skills/docx` | docx | Create, edit, and analyze Word documents with tracked changes, comments, and formatting. Useful for design briefs, copy docs, and review-ready deli... |
| `skills/domain-name-brainstormer` | domain-name-brainstormer | Generate creative domain name ideas and check availability across multiple TLDs including .com, .io, .dev, and .ai. |
| `skills/ecommerce-image-workflow` | ecommerce-image-workflow | Reference-product ecommerce image workflow for generating a compact set of product-faithful main, feature, and lifestyle images from real product r... |
| `skills/editorial-burgundy-principles-template` | editorial-burgundy-principles-template | Editorial studio deck template in burgundy / blush / muted-gold palette. Use when users ask for premium manifesto or culture slides with pill tags,... |
| `skills/emil-design-eng` | emil-design-eng | This skill encodes Emil Kowalski's philosophy on UI polish, component design, animation decisions, and the invisible details that make software fee... |
| `skills/emilkowalski-motion` | emilkowalski-motion | Motion-design follow-up skill inspired by Emil Kowalski's animation guidance. Use after an interface exists to add tasteful micro-interactions, sta... |
| `skills/enhance-prompt` | enhance-prompt | Improve prompts with design specs and UI/UX vocabulary. Useful for design-to-code workflows and clarifying requests for visual output. |
| `skills/export-download-debugging` | export-download-debugging | Diagnose and fix browser, preview, or Electron export/download failures, especially image export issues involving Save As, Blob/Data URLs, the File... |
| `skills/fal-3d` | fal-3d | Generate 3D models from text or images via fal.ai. Useful for game assets, AR previews, product mockups, and concept sculpting. |
| `skills/fal-generate` | fal-generate | Generate images and videos using fal.ai AI models. Production-grade catalogue covering Flux, SDXL, ideogram, and other community-hosted endpoints. |
| `skills/fal-image-edit` | fal-image-edit | AI-powered image editing with style transfer, background removal, object removal, and inpainting via fal.ai hosted models. |
| `skills/fal-kling-o3` | fal-kling-o3 | Generate images and videos with Kling O3 — Kling's most powerful model family — via fal.ai. |
| `skills/fal-lip-sync` | fal-lip-sync | Create talking head videos and lip sync audio to video via fal.ai. Useful for explainer avatars, multilingual dubbing previews, and social cuts. |
| `skills/fal-realtime` | fal-realtime | Real-time and streaming AI image generation via fal.ai. Suited for moodboard exploration, draft variations, and rapid creative iteration. |
| `skills/fal-restore` | fal-restore | Restore and fix image quality — deblur, denoise, fix faces, and restore old documents using fal.ai's hosted restoration models. |
| `skills/fal-train` | fal-train | Train custom AI models (LoRA) on fal.ai for personalized image generation tailored to a brand, character, or style. |
| `skills/fal-tryon` | fal-tryon | Virtual try-on — see how clothes look on a person via fal.ai's hosted try-on models. Useful for ecommerce, lookbooks, and styling experiments. |
| `skills/fal-upscale` | fal-upscale | Upscale and enhance image and video resolution using AI super-resolution models hosted on fal.ai. |
| `skills/fal-video-edit` | fal-video-edit | Edit existing videos using AI — remix style, upscale, remove background, and add audio via fal.ai's hosted video models. |
| `skills/fal-vision` | fal-vision | Analyze images — segment objects, detect, run OCR, describe, and answer visual questions via fal.ai vision models. |
| `skills/faq-page` | faq-page | A Frequently Asked Questions (FAQ) page with collapsible accordion sections, search functionality, and category filtering. Use when the brief asks ... |
| `skills/field-notes-editorial-template` | field-notes-editorial-template | Editorial "Field Notes" report template with soft paper background, serif hero typography, rounded pastel insight cards, and a retention chart pane... |
| `skills/figma-code-connect-components` | figma-code-connect-components | Connect Figma design components to code components using Code Connect so design-system updates flow into the codebase automatically. |
| `skills/figma-create-design-system-rules` | figma-create-design-system-rules | Generate project-specific design system rules for Figma-to-code workflows. Useful for capturing tokens, naming, and lint rules in one source. |
| `skills/figma-create-new-file` | figma-create-new-file | Create a new blank Figma Design or FigJam file. Useful as the first step in scripted design-system or workshop workflows. |
| `skills/figma-generate-design` | figma-generate-design | Build or update screens in Figma from code or description using design system components. Translate app pages into Figma using design tokens. |
| `skills/figma-generate-library` | figma-generate-library | Build or update a professional-grade design system library in Figma from a codebase. Useful for keeping the Figma source of truth in sync with ship... |
| `skills/figma-implement-design` | figma-implement-design | Translate Figma designs into production-ready code with 1:1 visual fidelity. Useful for handing off Figma frames straight to a frontend agent. |
| `skills/figma-use` | figma-use | Run Figma Plugin API scripts for canvas writes, inspections, variables, and design-system work. Prerequisite for every other Figma skill in this ca... |
| `skills/flutter-animating-apps` | flutter-animating-apps | Implement animated effects, transitions, and motion in Flutter apps. Useful for native iOS/Android motion design. |
| `skills/frame-data-chart-nyt` | frame-data-chart-nyt | NYT-newsroom typography, staggered reveal animation, and editorial-grade charts (line, bar, or range band). |
| `skills/frame-flowchart-sticky` | frame-flowchart-sticky | SVG curve connectors, sticky-note nodes, and cursor interaction with a whiteboard-brainstorm feel. |
| `skills/frame-glitch-title` | frame-glitch-title | Digital glitch, chromatic offset, and data-corruption title frame for video transitions or cyberpunk heroes. |
| `skills/frame-light-leak-cinema` | frame-light-leak-cinema | Film light leaks, grain, 16:9 letterbox, and large serif type for cinematic openings or chapter cards. |
| `skills/frame-liquid-bg-hero` | frame-liquid-bg-hero | WebGL-style fluid displacement background with a quote overlay, suited to video intros, landing heroes, or posters. |
| `skills/frame-logo-outro` | frame-logo-outro | Segmented logo assembly, glow bloom, and tagline reveal for video outros or brand closing frames. |
| `skills/frame-macos-notification` | frame-macos-notification | Realistic macOS notification banner with app icon, title, and body, suited to video overlays or product teasers. |
| `skills/frontend-design` | frontend-design | Create distinctive, production-grade frontend interfaces with strong visual direction, polished typography, considered layout, and working HTML/CSS... |
| `skills/frontend-dev` | frontend-dev | Full-stack frontend with cinematic animations, AI-generated media via MiniMax API, and generative art. Useful for hero pages and showcase sites. |
| `skills/frontend-skill` | frontend-skill | Create visually strong landing pages, websites, and app UIs with restrained composition. OpenAI's production frontend playbook. |
| `skills/frontend-slides` | frontend-slides | Generate animation-rich HTML presentations with visual style previews. Useful for online keynotes, embedded talks, and interactive briefs. |
| `skills/full-page-screenshot` | full-page-screenshot | Capture full-page screenshots of web pages via Chrome DevTools Protocol with zero dependencies. Useful for portfolios, case studies, and audit repo... |
| `skills/gif-sticker-maker` | gif-sticker-maker | Convert photos into animated GIF stickers in Funko Pop / Pop Mart style via the MiniMax API. Useful for personalized chat stickers and avatar packs. |
| `skills/gpt-tasteskill` | gpt-taste | Elite UX/UI & Advanced GSAP Motion Engineer. Enforces Python-driven true randomization for layout variance, strict AIDA page structure, wide editor... |
| `skills/gsap-core` | gsap-core | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-r... |
| `skills/gsap-frameworks` | gsap-frameworks | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants a... |
| `skills/gsap-performance` | gsap-performance | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, redu... |
| `skills/gsap-plugins` | gsap-plugins | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText,... |
| `skills/gsap-react` | gsap-react | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about... |
| `skills/gsap-scrolltrigger` | gsap-scrolltrigger | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animat... |
| `skills/gsap-timeline` | gsap-timeline | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyfra... |
| `skills/gsap-utils` | gsap-utils | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsa... |
| `skills/hand-drawn-diagrams` | hand-drawn-diagrams | Generate hand-drawn Excalidraw diagrams from a prompt — animated SVG, hosted edit link, and PNG export. Works with Claude Code, Codex, Gemini CLI... |
| `skills/hatch-pet` | hatch-pet | Create, repair, validate, preview, and package Codex-compatible animated pet spritesheets from character art, screenshots, generated images, or vis... |
| `skills/html-ppt-retro-quarterly-review` | html-ppt-retro-quarterly-review | Retro Quarterly Review presentation template in a bold blue + orange editorial language. Use when users ask for a high-impact quarterly review / ro... |
| `skills/huashu-art-motion` | huashu-art-motion | 辅助艺术动画与解说任务：35 种艺术风格配方、9 种解说语法、分镜与确定性 Canvas 绘制工具。按宿主时间轴实�... |
| `skills/image-enhancer` | image-enhancer | Improve image and screenshot quality by enhancing resolution, sharpness, and clarity for professional presentations and documentation. |
| `skills/image-to-code-skill` | image-to-code | Elite website image-to-code skill for Codex. For visually important web tasks, it must first generate the design image(s) itself, deeply analyze th... |
| `skills/imagegen-frontend-mobile` | imagegen-frontend-mobile | Elite mobile app image-generation skill for creating premium, app-native screen concepts and flows. Designed for iOS, Android, and cross-platform m... |
| `skills/imagegen-frontend-web` | imagegen-frontend-web | Elite frontend image-direction skill for generating premium, conversion-aware website design references. CRITICAL OUTPUT RULE — generate ONE sepa... |
| `skills/imagegen` | imagegen | Generate and edit images using OpenAI's Image API for project assets — UI mockups, icons, illustrations, social cards, and visual references. |
| `skills/imagen` | imagen | Generate images using Google Gemini's image generation API for UI mockups, icons, illustrations, and visual assets. |
| `skills/impeccable-design-polish` | impeccable-design-polish | Follow-up design polish skill inspired by Impeccable. Use after a web or HTML artifact exists to audit, critique, polish, animate, harden, and prep... |
| `skills/library-curator` | library-curator | Search the OD Library (the global asset registry) and apply matching assets into the current project mid-task. Use when the user asks to reuse an i... |
| `skills/login-flow` | login-flow | Mobile login and authentication flow screens |
| `skills/marketing-psychology` | marketing-psychology | Apply psychological principles and behavioral science to copy and design. Useful for tightening hooks, framing, and pricing presentation. |
| `skills/minimalist-skill` | minimalist-ui | Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, flat bento grids, muted pastels. No gradients, no heavy shadows. |
| `skills/minimax-docx` | minimax-docx | Professional DOCX document creation and editing using OpenXML SDK. Useful for branded reports, polished proposals, and template-based authoring. |
| `skills/minimax-pdf` | minimax-pdf | Generate, fill, and reformat PDFs with a token-based design system and 15 cover styles. Useful for branded PDFs, e-guides, and reports. |
| `skills/mockup-device-3d` | mockup-device-3d | Static iPhone and MacBook 3D-style showcase with real HTML embedded on screens, glass-lens refraction, and 360-degree turntable composition. |
| `skills/motion-design` | motion-design | Apply motion craft to an active task: refine a brief, beat map, visual continuity, typography, pacing, and timeline implementation. Use when planni... |
| `skills/motion-lab` | motion-lab | 为当前网页或组件查找、选型和改造动效。包含 160 个案例的 HTML/CSS/JS、参数与中英文索引，覆盖基础、文字、�... |
| `skills/nanobanana-ppt` | nanobanana-ppt | AI-powered PPT generation with document analysis and styled images via the NanoBanana stack. Combines image generation with structured deck output. |
| `skills/od-next-media-inputs` | od-next-media-inputs | Prepare required media inputs within an existing OD Next plan. Reuse capability evidence, acquire and measure assets efficiently, and resolve async... |
| `skills/oil-motion` | oil-motion | 处理视频和序列帧，编译滚动、指针、拖动与状态驱动的网页动效；内含本地媒体处理脚本和运行时。新素材生... |
| `skills/output-skill` | full-output-enforcement | Overrides default LLM truncation behavior. Enforces complete code generation, bans placeholder patterns, and handles token-limit splits cleanly. Ap... |
| `skills/paywall-upgrade-cro` | paywall-upgrade-cro | Design and optimize upgrade screens, paywalls, and upsell modals. Useful for SaaS conversion design and pricing-page experiments. |
| `skills/pdf` | pdf | Extract text, create PDFs, and handle forms. Useful for press releases, branded one-pagers, and printable design deliverables. |
| `skills/pixelbin-media` | pixelbin-media | Generate and edit images and videos with an 85+ API portfolio and build visually appealing website pages via Pixelbin. |
| `skills/plan-design-review` | plan-design-review | Senior Designer review: rates each design dimension 0-10, explains what a 10 looks like, and flags AI Slop signals. Useful as a gate before merging... |
| `skills/platform-design` | platform-design | 300+ design rules from Apple HIG, Material Design 3, and WCAG 2.2 for cross-platform apps. Useful when shipping a single design across iOS, Android... |
| `skills/poster-hero` | poster-hero | Vertical poster or Moments-style share image with strong visual impact. |
| `skills/ppt-keynote` | ppt-keynote | Apple Keynote-quality slides, one card per screen, with keyboard left/right navigation. |
| `skills/pptx-generator` | pptx-generator | Create and edit PowerPoint presentations from scratch with PptxGenJS — MiniMax's production-tested deck pipeline. |
| `skills/pptx-html-fidelity-audit` | pptx-html-fidelity-audit | Audit a python-pptx export against its source HTML deck, identify layout/content drift (footer overflow, cropped content, missing italic/em, lost s... |
| `skills/pptx` | pptx | Read, generate, and adjust PowerPoint slides, layouts, and templates. Useful for executive decks, training material, and product reviews. |
| `skills/pr-feedback-quality-gate` | pr-feedback-quality-gate | Safely track pull request feedback, resolve review comments or merge conflicts, validate fixes, and use a read-only cross-review before committing ... |
| `skills/redesign-skill` | redesign-existing-projects | Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standard... |
| `skills/reference-design-contract` | reference-design-contract | Turn vague taste, screenshots, URLs, product notes, or "make it feel like this" references into a grounded DESIGN.md plus an implementation handoff... |
| `skills/release-notes-one-pager` | release-notes-one-pager | Release notes one-page HTML with highlights, Added, Fixed, Breaking changes, Known issues, and Upgrade note. Writes explicit "None" style sections ... |
| `skills/remotion` | remotion | Programmatic video creation with React. Useful for branded explainers, social cuts, dashboards-to-video, and reproducible motion graphics. |
| `skills/replicate` | replicate | Discover, compare, and run AI models using Replicate's API. Strong fit for image, audio, and video generation pipelines that swap models frequently. |
| `skills/research-decision-room` | research-decision-room | Turn messy user research notes, interviews, support tickets, surveys, and product context into an evidence-backed decision room: a single HTML arti... |
| `skills/resume-modern` | resume-modern | Modern minimal resume, single A4 page, ready for print or PDF export. |
| `skills/review-animations` | review-animations | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approva... |
| `skills/screenshot` | screenshot | Capture desktop, app windows, or pixel regions across OS platforms. Useful for marketing screenshots, design reviews, and bug reports. |
| `skills/screenshots-marketing` | screenshots-marketing | Generate marketing screenshots with Playwright. Useful for landing-page hero shots, App Store screenshots, and changelog visuals. |
| `skills/shadcn-ui` | shadcn-ui | Build UI components with shadcn/ui. Pairs with the Stitch design loop to ship structured, accessible components quickly. |
| `skills/shader-dev` | shader-dev | GLSL shader techniques for ray marching, fluid simulation, particle systems, and procedural generation. Useful for hero visuals and motion stills. |
| `skills/slack-gif-creator` | slack-gif-creator | Create animated GIFs optimized for Slack with validators for size constraints and composable animation primitives. |
| `skills/slides` | slides | Create and edit .pptx presentation decks with PptxGenJS. Useful for sales decks, kickoff briefs, and design-system showcases. |
| `skills/social-reddit-card` | social-reddit-card | Realistic Reddit post card with vote rail and comment count, suited to video overlays or story sharing. |
| `skills/social-spotify-card` | social-spotify-card | Spotify Now Playing-style card with album art, progress bar, and playback controls, suited to video overlays or personal homepages. |
| `skills/social-x-post-card` | social-x-post-card | Realistic X post card with engagement metrics (likes, reposts, views), suited to video overlays or shareable image cards. |
| `skills/soft-skill` | high-end-visual-design | Teaches the AI to design like a high-end agency. Defines the exact fonts, spacing, shadows, card structures, and animations that make a website fee... |
| `skills/sora` | sora | Generate, remix, and manage short video clips via OpenAI's Sora API. Useful for cinematic shots, b-roll, and rapid concept video iteration. |
| `skills/speech` | speech | Generate spoken audio from text using OpenAI's API with built-in voices. Useful for narrated explainers, lecture audio, and quick voiceover tracks. |
| `skills/stitch-loop` | stitch-loop | Iterative design-to-code feedback loop. Critique → adjust → ship cycle for tightening visual fidelity between brief and built UI. |
| `skills/stitch-skill` | stitch-design-taste | Semantic Design System Skill for Google Stitch. Generates agent-friendly DESIGN.md files that enforce premium, anti-generic UI standards — strict... |
| `skills/swiftui-design` | swiftui-design | SwiftUI 前端设计 skill — anti AI-slop rules, design direction advisor, brand asset protocol, and five-dimension review. Works with Claude Cod... |
| `skills/swiss-creative-mode-template` | swiss-creative-mode-template | Swiss-inspired creative-mode presentation template skill with bold editorial typography, high-contrast geometric cards, interactive slide navigatio... |
| `skills/swiss-user-research-video-template` | swiss-user-research-video-template | Swiss-style user-research narrative template in warm-paper editorial aesthetics. Use when users ask for a premium research deck or story-first live... |
| `skills/taste-skill-v1` | design-taste-frontend-v1 | The original v1 taste-skill, preserved for projects depending on its exact behavior. The current default is `design-taste-frontend` (v2 experimenta... |
| `skills/taste-skill` | design-taste-frontend | Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships inte... |
| `skills/theme-factory` | theme-factory | Apply professional font and color themes to artifacts including slides, docs, reports, and HTML landing pages. Ships 10 pre-set themes. |
| `skills/threejs` | threejs | Three.js skills for creating 3D elements and interactive experiences in the browser — scenes, materials, controls, and post-processing. |
| `skills/ui-animation` | ui-animation | Implement, review, and measure UI motion. Reconstruct easing, springs and gestures from a recording using bundled frame extraction, tracking and cu... |
| `skills/ui-skills` | ui-skills | Opinionated, evolving constraints to guide agents when building interfaces. Useful for keeping output coherent across many small UI pieces. |
| `skills/ui-ux-pro-max` | ui-ux-pro-max | Catalog-only UI/UX Pro Max entry. The full upstream templates, data, and search workflow are not bundled in OpenDesign. |
| `skills/venice-audio-music` | venice-audio-music | Music generation queueing, retrieval, and completion endpoints via Venice.ai. Suited for jingles, background loops, and prototype scoring. |
| `skills/venice-audio-speech` | venice-audio-speech | Text-to-speech models, voices, formats, and streaming via Venice.ai. Useful for narration, voiceover, and conversational agent voices. |
| `skills/venice-image-edit` | venice-image-edit | Image edits, upscaling, and background removal via the Venice.ai API. |
| `skills/venice-image-generate` | venice-image-generate | Image generation endpoints and available styles via the Venice.ai API. |
| `skills/venice-video` | venice-video | Video generation and transcription workflows via the Venice.ai API. |
| `skills/vfx-text-cursor` | vfx-text-cursor | Cursor light trail, chromatic rays, and directional flares for word-by-word quote reveals in video intros. |
| `skills/video-downloader` | video-downloader | Download videos from YouTube and other platforms for offline viewing, editing, or archival with support for various formats and quality options. |
| `skills/video-hyperframes` | video-hyperframes | Hyperframes / Remotion-compatible continuous frame animation with autoplay support. |
| `skills/web-artifacts-builder` | web-artifacts-builder | Build complex claude.ai HTML artifacts with React and Tailwind. Anthropic's reference workflow for shipping rich, embeddable artifacts. |
| `skills/web-clone` | web-clone | 网站复刻 / 克隆方法论。USE WHEN 用户说 复刻网站、克隆网站、clone website、抄个站、仿站、 照着这个站做一个、... |
| `skills/web-design-guidelines` | web-design-guidelines | Review UI code for Web Interface Guidelines compliance by the Vercel engineering team. Covers layout, typography, color, motion, and accessibility ... |
| `skills/weread-year-in-review-video-template` | weread-year-in-review-video-template | WeRead-inspired HyperFrames video template for vertical annual reading reports, personal reading dashboards, book-note recaps, and shareable year-i... |
| `skills/wpds` | wpds | WordPress Design System. Apply WordPress's official design tokens, typography, and component patterns to themes and sites. |
| `skills/writing-guidelines` | writing-guidelines | Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice a... |
| `skills/youtube-clipper` | youtube-clipper | YouTube clip generation and editing with automated workflows — pull source video, slice highlights, add captions, and export. |
| `tools/release/tests/fixtures/catalog/design-templates/deck-one` | Deck One | A small deck template fixture. |
| `tools/release/tests/fixtures/catalog/skills/alpha` | Alpha Skill | First fixture skill with a runnable demo. |
| `tools/release/tests/fixtures/catalog/skills/beta` | Beta Skill | Instruction-only fixture skill. |

*Fim do Anexo A. Os 229 plugins que têm só open-design.json (sem SKILL.md) estão em FALTOU LER.*
