# 10 — OpenMontage: a parte de EXECUÇÃO (motores, ferramentas e skills de técnica)

> Agente 10 · estudo de 01/12/2026 · fonte: repositório `OpenMontageInc/OpenMontage`, cópia rasa no commit
> `ba0f204` ("fix(video_compose): isolate props for concurrent Remotion renders (#1000)", 02/12/2026 +0800).
> Caminhos abaixo são relativos à raiz do repositório clonado. A GOVERNANÇA (README, AGENT_GUIDE, pipeline_defs, styles,
> schemas, docs, skills de orquestração) é do agente 07 e não é repetida aqui.
> Somente leitura: nada foi instalado nem executado do repositório.

## 0. Resumo executivo

O OpenMontage executa vídeos por três motores (Remotion, HyperFrames e FFmpeg), escolhidos na proposta e travados até o
render, com mais de 200 ferramentas (a maioria clientes de API paga) e portões de QA antes e depois do render. A parte
mais valiosa para o estúdio é local e grátis:
1. **Ink Theater**: estilo nanquim já escrito para HyperFrames. Tem método de metáfora, molas fechadas, boil por semente
   e boneco com mocap CMU.
2. **Mundo Three.js** e **personagem SVG**: já usam o contrato do HyperFrames (`hf-seek` e timeline pausada).
3. **QA medido**: risco de "slideshow", promessa de movimento e revisão final com transcrição × roteiro.
4. **Áudio**: mixagem com números (sidechain, −14 LUFS, `amix` sem normalizar) e escolha do trecho da música por
   loudness.
5. **Remotion**: números completos dos componentes, como Ken Burns, legenda palavra a palavra e cartões de dados.

Alertas: o código é AGPL-3.0; o recomendado é reescrever, copiando só os dados com licença livre. As skills de
`.claude` são espelho desatualizado.

## 1. Inventário de leitura (por pasta)

(em construção — cada pasta é preenchida assim que termina a leitura)

### 1.1 `ink-theater/` — 30 arquivos, 2.130.471 bytes

- **Lido inteiro (10):** `README.md` (7.421 B), `THIRD_PARTY_NOTICES.md` (1.361), `ink-theater.js` (16.174),
  `ink-puppet.js` (5.195), `examples/README.md` (930), `examples/mocap-figure/index.html` (4.866),
  `mocap/NOTE.md` (1.092), `mocap/bvh2clip.mjs` (8.149), `mocap/add-motion.mjs` (2.852), `mocap/catalog.json` (1.610).
  Mais `skills/creative/ink-theater.md` (5.160), que é a skill de uso do motor.
- **Cópias conferidas por SHA-256 (iguais, contadas como lidas):** `examples/mocap-figure/ink-theater.js` = `ink-theater.js`
  (6e4e32c4…); `examples/mocap-figure/ink-puppet.js` = `ink-puppet.js` (a27ec2ae…); `examples/mocap-figure/clips.js` =
  `mocap/clips.js` (f6bc186f…); `examples/mocap-figure/assets/patrickhand.ttf` = `assets/patrickhand.ttf` (0f173b3e…);
  `examples/mocap-figure/assets/OFL.txt` = `assets/OFL.txt` (dbf0df43…).
- **Esquema + amostra (13), motivo: dados de mocap, sem lógica:** `mocap/clips/*.json` (12 arquivos, 12.004–57.598 B) e
  `mocap/clips.js` (540.430 B, 1 linha só: `window.INK_CLIPS={...}`, o pacote dos 12 JSON gerado por `add-motion.mjs:41`).
  Esquema conferido nos 12: `{name, fps:30, height:520, groundY:326–345, frameCount:38–180, frames:[{rootY, hips, chest, neck,
  head, shR, elR, haR, shL, elL, haL, hipR, knR, ftR, hipL, knL, ftL}]}` (pares [x,y] em px, relativos ao quadril).
- **Binário: só metadados (2):** `assets/patrickhand.ttf` (214.772 B, fonte Patrick Hand, OFL 1.1) e sua cópia.
- **Licença lida inteira:** `assets/OFL.txt` (4.375 B, SIL Open Font License 1.1) e cópia.
- **Fora:** nada.

### 1.2 `remotion-composer/` — 50 arquivos, 492.391 bytes

- **Lido inteiro (44):**
  - Raiz: `SCENE_TYPES.md` (5.086 B), `package.json` (967), `tsconfig.json` (304), `titled_video_props.json` (163).
  - `public/demo-props/` (5): `animated-reel-20s.json`, `code-to-screen.json`, `focusflow-pitch.json`,
    `stop-procrastinating-with-this-1-hack.json`, `world-in-numbers.json` (1.128–2.519 B cada).
  - `src/` composições (8): `index.tsx`, `Root.tsx` (10.428), `Explainer.tsx` (31.957), `CinematicRenderer.tsx` (15.611),
    `CollageBurst.tsx` (17.378), `LyricOverlay.tsx` (7.791), `TalkingHead.tsx` (10.445), `TitledVideo.tsx` (8.075).
  - `src/cinematic/` (2): `types.ts`, `fixtures.ts`.
  - `src/components/` (17): `AnimeScene`, `CalloutBox`, `CaptionOverlay`, `ComparisonCard`, `EndTag`, `HeroTitle`,
    `ParticleOverlay`, `ProductReveal`, `ProgressBar`, `ProviderChip`, `ScreenshotScene` (18.872), `SectionTitle`,
    `StatCard`, `StatReveal`, `TerminalScene`, `TextCard` (todos `.tsx`) e `index.ts`.
  - `src/components/charts/` (5): `BarChart`, `KPIGrid`, `LineChart`, `PieChart` (`.tsx`) e `index.ts`.
  - `src/lib/` (2): `localFonts.ts`, `resolveAsset.ts`; `src/fonts/fonts.d.ts`.
  - Licenças das fontes (2): `src/fonts/PlayfairDisplay-OFL.txt` e `SpaceGrotesk-OFL.txt` (cabeçalho + texto OFL 1.1).
- **Esquema + amostra (1), motivo: lockfile gerado, sem lógica:** `package-lock.json` (112.190 B; 244 pacotes em
  `node_modules/`; conferi `remotion`, `@remotion/media-utils` e `@remotion/transitions` = 4.0.484).
- **Binário: só metadados (3):** `src/fonts/PlayfairDisplay-latin.woff2` (38.404 B), `PlayfairDisplay-Italic-latin.woff2`
  (38.804 B), `SpaceGrotesk-latin.woff2` (22.288 B) — WOFF2 TrueType, subconjunto latino, OFL 1.1.
- **Fora:** nada.

### 1.3 `lib/` — 21 arquivos, 179.148 bytes

- **Lido inteiro (12):** `slideshow_risk.py` (9.340 B), `variation_checker.py` (6.963), `verify_scene_pacing.py` (4.830),
  `delivery_promise.py` (9.566), `media_profiles.py` (4.618), `hyperframes_style_bridge.py` (7.036),
  `shot_prompt_builder.py` (6.355), `paths.py` (611), `env_loader.py` (1.130), `config_model.py` (2.659),
  `__init__.py` (0), `providers/__init__.py` (0).
- **Amostra (9), motivo: infraestrutura de governança/cache/corpus, sem técnica de animação; li docstring + constantes por
  grep:** `scoring.py` (20.321; pesos conferidos nas linhas 37-46 e 94-105), `playbook_generator.py` (7.475),
  `source_media_review.py` (16.668), `corpus.py` (16.412), `clip_embedder.py` (5.179), `asset_cache.py` (21.670),
  `checkpoint.py` (25.304), `pipeline_loader.py` (8.725), `events.py` (4.286). Checkpoint e pipeline são do agente 07.
- **Fora:** nada.

### 1.4 `backlot/` — 11 arquivos, 161.897 bytes (o "storyboard vivo", painel local de acompanhamento)

- **Lido inteiro (5):** `README.md` (2.624 B), `__init__.py` (654), `__main__.py` (3.171), `ui/board.html` (384),
  `ui/index.html` (905).
- **Amostra (6), motivo: servidor e interface do painel (FastAPI + SSE + JS/CSS de UI), sem técnica de vídeo; li cabeçalho,
  rotas e constantes:** `server.py` (14.434; rotas nas linhas 179-293), `state.py` (29.768; estágios e janelas de tempo nas
  linhas 27-39), `ui/board.js` (48.876; 1.146 linhas), `ui/board.css` (49.439; 1.058 linhas), `ui/lib.js` (3.193),
  `ui/library.js` (8.449).
- **Fora:** nada.

### 1.5 `scripts/` — 10 arquivos, 101.621 bytes

- **Lido (docstring + trechos-chave) (10):** `scaffold_atelier_project.py` (estrutura criada, linhas 14-28),
  `atelier_snapshots.py` (quadro do meio de cada cena, linhas 96-101), `backlot_simulate_run.py`,
  `backlot_screenshot_stage.py`, `backlot_visual_eval.py`, `backlot_watch_captures.py`, `atlas_media_smoke.py` (teste
  PAGO), `kling_official_animated_explainer_e2e.py` (teste PAGO, 805 linhas), `refresh_kling_o3_fal_contracts.py` (baixa
  esquemas da fal), `wan_disk_cleanup.sh` (bash; Wan 2.2 ≈32 GB + venv ≈7 GB, linhas 5-8).
- **Motivo da amostra:** são utilitários de teste/demonstração do painel e de provedores pagos; nenhum tem técnica de
  animação. Nenhum foi lido linha a linha por inteiro.
- **Fora:** nada.

### 1.6 `assets/` — 8 arquivos, 21.486.576 bytes

- **Binário: olhei a imagem (3):**
  - `showcase.jpg` (275.512 B): mosaico 3×2 de quadros de um curta de ficção científica gerado por IA (cidade futurista
    azul, homem de jaqueta de couro em beco com neon, rua com explosões, corrida com desfoque, cidade flutuante sobre
    nuvens, raios azuis);
  - `social_preview.png` (177.191 B): cartão 1280×640 marrom-escuro com o mascote "Monty" (claquete com olhos) e o texto
    "12 pipelines · 100+ tools · 700+ agent skills";
  - `logo.png` (127.790 B): botão "play" de partículas ciano dentro de anéis de constelação sobre azul-marinho.
- **Lido inteiro (3):** `monty-dark.svg` e `monty-light.svg` (2.340 B cada; mascote com flutuação em SMIL de 4,5 s; hashes
  diferentes, 9dc12175… e 615da032…), `social_preview.source.html` (4.265 B; HTML do cartão, fonte Segoe UI).
- **Binário: só metadados (1):** `signal-from-tomorrow-demo.mp4` (20.897.137 B; H.264 1920×1080 a 30 q/s + AAC; 30,06 s,
  conferido com ffprobe — é o demo do `CinematicRenderer`).
- **Vazio (1):** `sponsors/.gitkeep` (1 B).

### 1.7 `tools/` — 236 arquivos, 2.882.374 bytes

- **Mapa completo (todos os 236):** feito por grep nos atributos `name`, `capability`, `provider`, `runtime` e `env:` de cada
  classe (contrato em `tools/base_tool.py:411-478`; `runtime` padrão = LOCAL, `base_tool.py:430`; tipos LOCAL/LOCAL_GPU/API/
  HYBRID em `base_tool.py:87-93`). Resumo por grupo:

| Grupo | Ferramentas locais (grátis) | Locais com GPU | Nuvem/pagas (chave) |
|---|---|---|---|
| Render/montagem (`video/`) | `video_compose`, `hyperframes_compose`, `remotion_caption_burn`, `video_stitch`, `video_trimmer`, `silence_cutter`, `auto_reframe`, `showcase_card`, `green_screen_processor`/`_composite`, `bmts_lite` (+runner), `clip_search`, `clip_cache`, `corpus_builder`*, `direct_clip_search`* | `comfyui_video`, `wan_video` (+`_wan_engine`), `ltx_video_local`, `hunyuan_video`, `cogvideo_video` | `atlas_video`, `gemini_omni_video`/`_fal`, `grok_video`, `heygen_video`, `higgsfield_video`, `hunyuan_cloud_video`, `jimeng_video`, `kling_video`/`_official`/`_o3_fal`, `ltx_api_video`, `ltx_video_modal`, `minimax_video`/`_fal`, `pika_video`, `runway_video`, `seedance_video`/`_ark`/`_replicate`, `sora_video`, `veo_video`, `vidu_video`, `wan_atlas`/`_fal`/`_replicate_video`, `flux3_video`, `h3_max_video`, `pexels_video`†, `pixabay_video`† |
| Acervo livre (`video/stock_sources/`, 17 adaptadores + base) | — | — | `archive_org`, `nasa`, `esa`, `jaxa`, `noaa`, `nara`, `loc`, `wikimedia`, `openverse`, `pond5_pd`, `coverr`, `dareful`, `mixkit`, `videvo`, `pexels`†, `pixabay_video`†, `unsplash`† (rede; † chave grátis) |
| Gráficos (`graphics/`) | `math_animate` (Manim), `diagram_gen` (Mermaid/Pillow), `code_snippet` (Pygments), `threejs_world` (+ templates), `threejs_asset_catalog`* | `blender_world` (+ template), `local_diffusion`, `qwen_image_21`, `comfyui_image` | `atlas_image`/`_3d`/`_refresh_image`, `bfl_image`, `bria_image`/`_fal`, `dashscope_image`, `fal_3d`, `flux_image`, `flux3_fal`/`_replicate_image`, `gemini_fal`/`_replicate_image`, `google_imagen`, `grok_image`, `hunyuan_image`, `ideogram_image`/`_fal`, `kling_official_image`, `kling_o3_fal_image`, `mai_image`, `minicut_image`, `minimax_image`, `openai_image`/`_fal`, `recraft_image`, `seedream_image`, `pexels_image`†, `pixabay_image`† |
| Áudio (`audio/`) | `audio_mixer`, `audio_enhance`, `music_library`, `piper_tts`, `tts_selector` (seletor) | `comfyui_music` (ACE-Step) | `azure_tts`, `cartesia_tts`, `dashscope_tts`, `doubao_tts`, `elevenlabs_tts`/`_soundtrack`, `fal_elevenlabs_tts`/`_music`, `fish_audio_tts`, `gemini_tts`, `google_tts`, `google_music` (Lyria), `grok_tts`, `heygen_tts`/`_catalog_tts`/`_voice_convert`, `inworld_tts`, `kling_tts`, `mai_tts`, `minicut_music`/`_music_fit`/`_sfx`/`_tts`, `mistral_tts`, `music_gen` (ElevenLabs), `openai_tts`, `suno_music`, `realtime_audio`, `freesound_music`†, `pixabay_music` (raspagem) |
| Análise/QA (`analysis/`) | `audio_energy`, `audio_probe`, `composition_validator`, `frame_sampler`, `scene_detect`, `transcriber` (faster-whisper), `visual_qa`, `video_analyzer`, `video_downloader` (yt-dlp), `transcript_fetcher`, `face_tracker` (MediaPipe) | `video_understand` (CLIP/BLIP-2/LLaVA) | `azure_stt`, `dashscope_asr`, `mistral_stt` |
| Avatar (`avatar/`) | — | `talking_head` (SadTalker/MuseTalk), `lip_sync` (Wav2Lip/MuseTalk) | `heygen_avatar`, `kling_avatar`, `kling_lip_sync` |
| Melhoria (`enhancement/`) | `color_grade`, `face_enhance`, `eye_enhance`, `bg_remove` (rembg, híbrido) | `upscale` (Real-ESRGAN), `face_restore` (CodeFormer/GFPGAN) | `minicut_upscale` |
| Captura (`capture/`) | `screen_recorder` (FFmpeg), `cap_recorder` (Cap), `screen_capture_selector` | — | — |
| Personagem (`character/`) | `character_animation.py` (6 ferramentas: spec, rig SVG, poses, timeline, renderizador, revisor) | — | — |
| Infra | `base_tool`, `tool_registry`, `cost_tracker`, `provider_routing`, `provider_pricing`, `provider_jobs`, `schema_media`, `minicut_tool`/`_cli`, `publishers/export_bundle` | `_comfyui/client` + `metadata` + 4 workflows | `fal_media`, `atlas_client`/`_models`, `google_credentials`, `_kling/*` (9), `provider_contracts/*.json` (7) |

  (* acessa rede para baixar acervo/catálogo; MiniCut é serviço pago com CLI e "preço antes do sim",
  `tools/minicut_tool.py:1-7,53-60`.)
- **Lido inteiro (20):** `base_tool.py`, `video/video_compose.py` (3.046 linhas), `video/hyperframes_compose.py` (1.469),
  `video/remotion_caption_burn.py` (693), `audio/audio_mixer.py`, `audio/audio_enhance.py`, `audio/music_library.py`,
  `audio/music_gen.py`, `audio/piper_tts.py`, `audio/comfyui_music.py`, `audio/tts_selector.py`,
  `analysis/audio_energy.py`, `analysis/visual_qa.py`, `analysis/composition_validator.py`, `subtitle/subtitle_gen.py`,
  `graphics/math_animate.py`, `graphics/threejs_world.py`, `graphics/templates/threejs_world/index.html`,
  `_comfyui/workflows/ace-step-1-t2a.json`, `minicut_tool.py` (cabeçalho e classe-base). De `character_animation.py` li
  inteiras as funções de preview, compilação de timeline e composição HyperFrames (linhas 71-108, 396-466, 580-700).
- **Lido por amostra (grep de parâmetros + cabeçalho), motivo: ferramentas locais longas cujo valor está nos padrões
  numéricos:** `video/silence_cutter.py`, `video/auto_reframe.py`, `video/video_stitch.py`, `video/showcase_card.py`,
  `video/green_screen_processor.py`, `video/green_screen_composite.py`, `video/video_trimmer.py`, `video/bmts_lite.py`,
  `enhancement/color_grade.py` (perfis lidos inteiros, linhas 25-80), `graphics/diagram_gen.py`, `graphics/code_snippet.py`,
  `graphics/blender_world.py` + `templates/blender-world-runtime.py`, `graphics/templates/threejs_world/world-runtime.js`
  (478 linhas; render e `hf-seek` lidos nas 440-478), `graphics/templates/threejs_world/world.css` (40 linhas de 3.747 B),
  `graphics/threejs_asset_catalog.py`, `graphics/local_diffusion.py`, `graphics/image_selector.py`,
  `analysis/frame_sampler.py`, `analysis/scene_detect.py`, `analysis/transcriber.py`, `minicut_cli.py`.
- **Só cabeçalho (docstring), motivo: cliente de API paga ou infraestrutura sem técnica visual:** todos os demais
  (≈180 arquivos), incluindo os 30+ provedores de vídeo de IA, 25+ de imagem, 20+ de TTS/música pagos, `_kling/*`,
  `provider_contracts/*.json` (dados de catálogo de modelos, 2,4 KB a 209 KB), `stock_sources/*`, `video_analyzer.py`,
  `video_understand.py`, `video_downloader.py`, `face_tracker.py`, `upscale.py`, `face_restore.py`, `eye_enhance.py`,
  `talking_head.py`, `lip_sync.py`, `tool_registry.py`, `cost_tracker.py`, `export_bundle.py`, `_comfyui/client.py`.
- **Fora:** nada (todos entraram no mapa).

### 1.8 `tests/` — 212 arquivos, 1.455.648 bytes (amostra, como pedido)

- **Contagem:** 1.861 funções `test_` — `tools/` 875, `contracts/` 844, `lib/` 72, `backlot/` 50, `styles/` 4, `qa/` 2
  (contado por grep).
- **Lido inteiro (3):** `qa/QA_PLAN.md` (4.058 B), `tools/test_audio_mixer_loudnorm_target.py` (1.529),
  `test_network_guard.py` (cabeçalho: bloqueia a rede para nenhum teste gastar dinheiro, linhas 1-25).
- **Amostra (nomes dos testes):** `tools/test_threejs_world.py`, `tools/test_hyperframes_compose.py`,
  `qa/test_09_hyperframes_compose.py`.
- **O que é testado (Avaliação pelos nomes dos 212 arquivos):** contratos das ferramentas e provedores (maioria),
  mixagem (amix sem normalizar, ducking, fades, LUFS), legenda (cache, RTL, escape, timestamps, tailandês), caminhos do
  Windows, segurança do Manim, cache de assets, mundo Three.js (determinismo, câmera, tier de produção), runtime
  HyperFrames (npm, doctor), staging de mídia do Remotion. Não há teste de "qualidade estética". O `QA_PLAN.md` lista
  `test_01`–`test_03` (pagos), que não existem na pasta (só `test_04`–`test_09`).
- **Fora:** os demais 206 arquivos de teste (motivo: amostra autorizada).

### 1.9 Skills (`skills/`, `.claude/skills/`, `.agents/skills/`)

**Cópias conferidas por SHA-256 (todos os arquivos de cada skill):** 43 skills da minha lista são idênticas entre
`.claude/skills` e `.agents/skills`; `video_toolkit` (`.claude`) = `video-toolkit` (`.agents`) (4b815f9b…). Cinco diferem só
no `SKILL.md`:
- `text-to-speech`: `.claude` (9.775 B) é a versão antiga "HeyGen Starfish /v1/audio"; `.agents` (1.324 B) é um resumo que
  manda usar as ferramentas registradas, "não os endpoints /v1/audio aposentados";
- `ai-video-gen` e `elevenlabs`: `.agents` acrescenta Kling oficial e os transportes "v4";
- `remotion-best-practices`: `.claude` aponta para `rules/sound-effects.md`, que não existe (o arquivo é `rules/sfx.md`);
- `d3-viz`: `.claude` cita `chart-template.js`, mas o arquivo é `.jsx` (diferença de 2 bytes, linhas 814-815).

Conclusão: `.agents/skills` é a camada canônica e mais nova ("Layer 3", `README.md:476-481`); `.claude/skills` é espelho
com referências quebradas.

**Lidas inteiras (técnica visual/áudio, `.agents` como referência):**
- `manim-composer/SKILL.md` + `references/narrative-patterns.md`; `manimce-best-practices/SKILL.md`;
- `lottie-bodymovin/SKILL.md`, `framer-motion/SKILL.md`, `beautiful-mermaid/SKILL.md`, `acestep/SKILL.md`,
  `video-edit/SKILL.md`;
- 5 skills curtas só de `.agents`, lidas inteiras por tratarem de personagem em HyperFrames: `canvas-procedural-animation`,
  `svg-character-animation`, `character-rigging`, `pose-library-design`, `character-animation-qa`;
- `skills/creative/ink-theater.md`, `sound-design.md`, `manim-usage.md`, `music-gen-usage.md` (até a linha 106 de 5.208 B);
  trechos-chave de `skills/core/hyperframes.md` (matriz de decisão 29-55, armadilhas 296-439) e `skills/core/remotion.md`
  (85-118).

**Amostra (índice + trechos com números), motivo — material de referência genérico e longo; o que importa para o seletor
é o nicho, a regra e o número:**
- `threejs-*` (10 skills, 481–660 linhas cada): li a descrição, os títulos e o laço de tempo de todas (rAF/Clock em
  `threejs-animation` e `-fundamentals`; `mixer.update(delta)` em `threejs-animation/SKILL.md:133`; bloom 1,5/0,4/0,85
  em `threejs-postprocessing/SKILL.md:24-28`);
- `manimgl-best-practices` (107 arquivos, 746.003 B): `SKILL.md` por títulos e linhas-chave; nomes dos 75 `examples/`;
  1 referência (`references/parallax_starfield.md`) e 1 exemplo por grep;
- `manimce-best-practices` (37 arquivos): `rules/timing.md` por grep; `examples/`, `templates/` e demais `rules/` só nomes;
- `manim-composer`: `references/visual-techniques.md` por títulos; `scene-examples.md` e `templates/scenes-template.md`
  não abertos;
- `d3-viz` (7): `SKILL.md` por títulos e transições (612-645); `references/*` e `assets/*` não abertos;
- `remotion` (2): títulos, transições próprias (58-107), prazos (128-138), licença (144-146);
- `remotion-best-practices` (41): `SKILL.md` inteiro; `rules/transitions.md` e `rules/light-leaks.md` por grep;
  as outras 37 `rules/*` não abertas;
- `ffmpeg` (2), `playwright-recording` (2), `video-understand` (3), `video_toolkit` (1), `ltx2` (1): títulos + linhas-chave;
- `beautiful-mermaid/scripts/render.ts`: cabeçalho; `skills/creative/animated-drawing.md` e `animation-pipeline.md`
  (títulos + 26-100).

**Serviço pago, só `SKILL.md`/frontmatter (pedido: resumir):** `heygen`, `avatar-video`, `ai-video-gen`, `ltx2`,
`flux-best-practices`, `bfl-api`, `faceswap`, `elevenlabs`, `music`, `sound-effects`, `speech-to-text`, `text-to-speech`,
`azure-text-to-speech`, `azure-speech-to-text`, `video-translate`. `video-download` (yt-dlp, local) pela descrição.

**Web, só descrição/títulos, motivo — boas práticas de app web, não de vídeo:** `tailwind-design-system` (22.283 B),
`vercel-composition-patterns` (13 arq.), `vercel-react-best-practices` (71 arq.), `web-design-guidelines` (1.231 B).

**Fora (não lidas), motivo — fora da minha lista; registradas como lacuna (seção 7):** skills que só existem em
`.agents/skills` — HyperFrames oficiais (`hyperframes`, `hyperframes-animation` 115 arq./40 MB, `hyperframes-cli`,
`hyperframes-core`, `hyperframes-creative`, `hyperframes-media`, `hyperframes-registry`, `motion-graphics`,
`music-to-video`, `remotion-to-hyperframes`, `website-to-video`, `media-use`), GSAP oficiais (`gsap`, `gsap-core`,
`-frameworks`, `-performance`, `-plugins`, `-react`, `-scrolltrigger`, `-timeline`, `-utils`; MIT no frontmatter),
`threejs-world-generation`, `synthetic-screen-recording`, `3d-asset-generation` e skills de provedores (`atlas-cloud`,
`comfyui`, `dashscope`, `doubao-tts`, `fish-audio-tts`, `gemini-omni`, `grok-media`, `kling-official`, `lyria`, `minimax-h3`,
`pika-h3-flex`, `provider-model-refresh`, `provider-refresh-oct23`, `seedance-2-0`, `seedance-2-5`). Também fora: as skills
de orquestração e decisão (`agents`, `create-video`, `visual-style`, `setup-api-key`, `skills/pipelines/*`,
`skills/meta/*`) e os demais `skills/creative/*` de prompt para provedor pago (`prompting/*`, `image-gen-usage`, etc.),
que são do agente 07 ou de serviço pago.

### 1.10 Arquivos da raiz usados como apoio (sem relatar governança)

Lidos inteiros: `.env.example` (7.077 B, mapa de chaves pagas), `requirements.txt`, `requirements-gpu.txt`,
`requirements-dev.txt`, `Makefile` (7.817), `.node-version` (22.23.4), `.python-version` (3.11), `LICENSE` (cabeçalho:
GNU AGPL v3). Do README só as linhas 278-300, 446-484, 596-616 e a seção de licença (766-768).
Conferi que **não há `.gitmodules`** (não existem submódulos).

## 2. Fichas de técnica/estilo

#### Ficha: Ink Theater — "moving art" em nanquim com mascote e engenhocas
- Família: **G** (doodle/desenho à mão) + **E** (explainer de conceito abstrato) + **C** (personagem 2D com mocap) ·
  Fonte: `ink-theater/` + `skills/creative/ink-theater.md`
- Como reconhecer:
  - nanquim preto sobre papel branco (`#fcfbf8` no exemplo, `ink-theater/examples/mocap-figure/index.html:13`), traço com
    "fervura" (boil) de baixa cadência, ~9–10 quadros/s (`ink-theater.js:118-125`, `index.html:92`);
  - um mascote "deadpan" (mancha preta com olhos de ponto branco, nunca fofo) opera uma engenhoca absurda de baixa tecnologia
    (manivela, medidor, funil, alavanca) para encenar uma ideia abstrata (`skills/creative/ink-theater.md:6,32`);
  - boneco de palito em lápis que se desenha sozinho e depois anda, dança, chuta e acena com captura de movimento real
    (`ink-theater/README.md:53-79`);
  - letra manuscrita (Patrick Hand) em legendas e balões de fala (`README.md:31-43`);
  - gramática de cor rígida: preto = estrutura e mascote; laranja = só fluxo/setas; vermelho = o problema; azul = o estado
    bom final; ≥35% de espaço vazio; tema ocupa 40–60% do quadro (`skills/creative/ink-theater.md:29-32`).
- Motor: SVG + GSAP (uma timeline pausada) dentro de HyperFrames · **HyperFrames: roda como está** — foi escrito para o
  contrato do HyperFrames: `window.__timelines["main"] = tl` e `data-composition-id` (`index.html:25,47-49,93`), tudo função
  pura do tempo: molas em forma fechada, boil por semente em degraus na timeline, PRNG semeado (mulberry32), nada de
  `Math.random` nem `repeat:-1` (`ink-theater/README.md:21-29`; `ink-theater.js:29-37`).
- Pipeline do pedido ao MP4:
  1. Método de metáfora em 3 passos, feito pelo agente, não por código (`skills/creative/ink-theater.md:10-16`):
     conceito abstrato → **uma ação física** (travar, vazar, compor juros, separar, fermentar, empurrar, afundar, desfiar) →
     sistema → **um objeto de baixa tecnologia** (prensa, funil, poço, pote, esteira, escada, ponte, arquivo, pedra, portão,
     balança) → **o mascote executa a ação no objeto**. Teste: "se dá para apagar o mascote e a metáfora sobrevive, é
     decoração — refaça" (`skills/creative/ink-theater.md:14`).
  2. Escolher um arquétipo (`skills/creative/ink-theater.md:18-27`): Engenhoca (alimenta → gira manivela → máquina trabalha
     com vapor/medidor → saída "pula"); Antes/depois (caos à esquerda → varrida laranja → estrutura monta à direita);
     Jornada/armadilhas (caminho se desenha → anda → buraco engole / nó estoura → volta azul); Um→muitos (fonte se divide →
     setas desenham N ramos); Empurrar/inércia (sobe devagar com `power1` → crista → rola rápido com `power2.in`);
     Poço/extração (balde desce no ruído → pesca a joia).
  3. Encenar como "beats" numa página branca contínua com câmera (pan/push) (`skills/creative/ink-theater.md:16`).
  4. No projeto HyperFrames: copiar `ink-theater.js` para a raiz e carregar depois do GSAP; montar a cena num `<g>`; aplicar
     `filter="url(#boil)"` aos grupos de tinta e chamar `InkTheater.boil(...)` uma vez; legendas em `<div>` HTML por cima;
     registrar uma `gsap.timeline({paused:true})` em `window.__timelines` (`ink-theater/README.md:45-51`).
  5. Personagem: `InkPuppet.create(mount,{cx,ground,boil})` → `p.drawIn(tl,{start})` → `InkPuppet.choreograph(tl,p,[{clip:'walk'},…],{start})`
     (`ink-theater/README.md:58-69`).
  6. QA: `npx hyperframes lint <pasta>` e `snapshot` lendo a folha de contato antes do render
     (`skills/creative/ink-theater.md:55`; `ink-theater/examples/README.md:12-18`).
- Ferramentas e dependências: GSAP 3.14.2 (no exemplo vem de CDN `cdn.jsdelivr.net`, `index.html:6`); fonte Patrick Hand
  TTF local (`index.html:12`); Node só para gerar clipes novos (`mocap/add-motion.mjs`, que baixa BVH do GitHub
  `una-dinosauria/cmu-mocap`, `add-motion.mjs:28-32`). Windows: código é JS puro de navegador; os `.mjs` usam só `node:fs`,
  `node:path` e `fetch` (Node ≥18) — deve rodar no Windows (não verificado na prática).
- LOCAL_GPT: **nenhuma dependência paga.** Único acesso à rede: baixar BVH do GitHub ao criar clipe novo (grátis).
- Regras medidas:
  - Molas (fórmula fechada do oscilador amortecido, `ink-theater.js:130-155`): padrão rigidez 170 / amortecimento 14 /
    massa 1; tempo de acomodação = 8/(ζ·ω). Presets (`ink-theater.js:156-161`): `settle` 180/18 (quase sem passar do
    ponto), `overshoot` 200/11 (passa e volta), `bouncy` 260/8 (mola), `soft` 120/20 (suave, sem passar). Uso:
    `overshoot` para "pops", `settle` para chegadas, `bouncy` para aterrissagens (`skills/creative/ink-theater.md:37`).
  - Traço: `inkPath` reamostra a cada 26 px com tremor de 1,6 px e semente 7 (`ink-theater.js:89-93`); `inkRibbon` largura
    12, afinamento 0,55, passo 22, tremor 1,2, largura com perfil sen(π·t)^0,55 × (0,85–1,15) (`ink-theater.js:98-113`).
  - Boil: `feTurbulence` fractalNoise, baseFrequency 0,013, 1 oitava, `feDisplacementMap` escala 2,8
    (`index.html:30-33`); troca a semente em degraus, 9 q/s por padrão (`ink-theater.js:121`), 10 q/s no exemplo
    (`index.html:92`).
  - IK FABRIK 2D: 12 iterações, tolerância 0,4 px (`ink-theater.js:165-186`); braço do mascote com 2 segmentos de 32·s e
    30·s (`ink-theater.js:247`).
  - Desenho do boneco: cada membro em 0,55 s, defasagem de 0,6×0,55 s, via `strokeDashoffset` com `power1.inOut`
    (`ink-puppet.js:57-67`); traço `#333`, espessura 6, cabeça raio 46 (`ink-puppet.js:22,36`).
  - Balão de fala: escala 0→1 em 0,4 s com `overshoot`, texto aparece em 0,25 s (+0,18 s), some em 0,3 s; largura =
    máx(200, 26 px × nº de letras), altura 116, fonte 50 px (`ink-theater.js:268-290`).
  - Mocap: 30 q/s, altura do boneco normalizada em 520 px pela altura de repouso do esqueleto (`bvh2clip.mjs:135-145`),
    clipes cortados em 180 quadros = 6 s (`add-motion.mjs:36`); 12 clipes (`mocap/catalog.json`): walk 86 q, run 38, climb
    180, march 180, shuffle 180, jump 104, kick 180, sit 180, wave 75, twist 143, dance_spin 180, dance_glide 180.
  - Exemplo canônico: 1920×1080, 21 s; sequência walk 2,6 s · run 2,6 · dance_spin 3,4 · kick 2,6 · sit 3,4 · wave 2,6,
    começando em 3,7 s depois do "desenho" do boneco; rótulo de cada ação em 94 px (`index.html:25,64-86`).
- Roteiro: fórmula = conceito → ação física → objeto → mascote executa; um beat por ideia. Gancho do exemplo: "watch a line
  become a character" (uma linha que vira personagem) (`index.html:38`). Regra: variar os movimentos, **nunca repetir um
  clipe em loop** ("loop é o que deixa o vídeo repetitivo", `skills/creative/ink-theater.md:47`).
- Áudio: o motor não trata áudio (não verificado no motor; a trilha viria do pipeline).
- QA automático: `hyperframes lint` + `snapshot` (folha de contato). Nome de clipe desconhecido gera aviso no console e o
  boneco fica parado no tempo do trecho (`ink-puppet.js:82-85`).
- Melhor para: ideias abstratas que viram metáfora física — produtividade, finanças pessoais, psicologia, "como funciona
  X", hábitos (Avaliação: os arquétipos de `skills/creative/ink-theater.md:18-27` são todos de processo/causa-efeito).
  Prende pela surpresa da engenhoca absurda e pelo traço "vivo". Personagem palito com mocap serve a narrativa simples e
  infantil e a curiosidades (Avaliação). Pior para: produto real, rosto, dado numérico preciso, tema "premium".
- Custo de produção: baixo em dinheiro (zero), médio em autoria (cada engenhoca é montada à mão com `parts.*`);
  tempo de render: (não verificado).
- Código reaproveitável:
  - `ink-theater/ink-theater.js` · traço manuscrito, boil, molas, FABRIK, peças, mascote, balão · só GSAP · **AGPL-3.0**
    (o diretório não tem licença própria; vale a da raiz `LICENSE`).
  - `ink-theater/ink-puppet.js` · boneco palito + coreografia de mocap · GSAP · AGPL-3.0.
  - `ink-theater/mocap/bvh2clip.mjs` e `add-motion.mjs` · BVH 3D → clipe 2D · Node · AGPL-3.0.
  - `mocap/clips/*.json` · 12 movimentos · dados derivados do CMU Mocap, "livre para qualquer uso"
    (`ink-theater/THIRD_PARTY_NOTICES.md:16-25`).
  - `assets/patrickhand.ttf` · fonte manuscrita · OFL 1.1 (pode embutir e redistribuir com o aviso,
    `THIRD_PARTY_NOTICES.md:6-14`).
- Armadilhas e lições:
  - **Fonte "subset"**: pegar um woff2 da API `css2` do Google traz um pedaço (cirílico, vietnamita) **sem ASCII**; toda
    palavra em inglês cai em serifa enquanto o render diz "Fonts: 1 loaded". Conserto: embutir o arquivo inteiro (TTF) com
    `@font-face` local e `font-display: block` (`ink-theater/README.md:31-41`).
  - O próprio `parts.box` usa `font-family: "Caveat, cursive"` em texto SVG (`ink-theater.js:228`), fonte que não vem no
    pacote: cai no mesmo problema. Usar texto em `<div>` HTML com "InkHand".
  - `choreograph` troca de clipe sem mistura (corte seco de pose) e mostra o quadro de mocap mais próximo sem interpolar
    (`ink-puppet.js:89-96`). Avaliação: a 30 q/s fica 1:1; a 60 q/s cada pose dura 2 quadros.
  - Inspiração declarada: skill "小黑/Xiaohei" de Ian (MIT); o motor diz ser original, não cópia (`ink-theater/README.md:5`).

#### Ficha: Remotion "Explainer" — montagem do vídeo a partir do plano (`edit_decisions` → props → MP4)
- Família: **E** (com cortes **M**, **D** e **N** conforme o tipo) · Fonte: `remotion-composer/src/Explainer.tsx`,
  `src/Root.tsx`, `SCENE_TYPES.md`, `tools/video/video_compose.py`
- Como reconhecer:
  - fundo em gradiente que gira devagar (ângulo 135° ± 30° num ciclo de 8 s) + 5 "orbs" desfocados (300/250/200/350/180 px,
    blur = 40% do tamanho, opacidade 0,06 em fundo claro / 0,08 em escuro) + grade de 60 px quase invisível
    (`Explainer.tsx:85-181`);
  - cards de texto, número e gráfico entrando com mola; imagens com Ken Burns e vinheta radial (transparente até 50%, preto
    60% na borda, `Explainer.tsx:339-347`);
  - legenda palavra a palavra numa caixa arredondada embaixo (ver ficha própria).
- Motor: Remotion 4.0.484 + React 18 (`package.json:13-27`; lock em 4.0.484) · **HyperFrames: portar** — cada componente
  vira HTML + GSAP (ou função do tempo do quadro); `spring()`/`interpolate()` viram tweens com ease ou fórmula de mola
  fechada (como a do Ink Theater). Há a skill `remotion-to-hyperframes` no estúdio. O próprio OpenMontage diz que a geração
  automática de HyperFrames NÃO tem paridade com estes componentes (`tools/video/hyperframes_compose.py:11-13,100-104`).
- Pipeline do pedido ao MP4 (tudo em `tools/video/video_compose.py`):
  1. A proposta trava `render_runtime` (`remotion` | `hyperframes` | `ffmpeg`) e `renderer_family`; sem eles o render é
     bloqueado (`video_compose.py:1601-1624,1549-1555`). Trocar de motor em silêncio é proibido (`video_compose.py:26-28`).
  2. `operation="render"` resolve os IDs do `asset_manifest` em caminhos (`video_compose.py:1672-1686`).
  3. Portão pré-render (`video_compose.py:1472-1572`): promessa "motion-led" com >70% de cortes parados BLOQUEIA; risco de
     "slideshow" com média ≥4,0/5 BLOQUEIA (entre os limiares é "revise", só aviso); falta de `renderer_family` BLOQUEIA.
  4. `renderer_family` → composição (`video_compose.py:769-778`): `explainer-data`, `explainer-teacher`, `product-reveal`,
     `screen-demo`, `animation-first` → `Explainer`; `cinematic-trailer`, `documentary-montage` → `CinematicRenderer`;
     `presenter` → `TalkingHead`.
  5. Tema: lê o playbook YAML e monta `themeConfig` (primária, destaque, fundo, texto, fontes, até 6 `chartColors`);
     `pace: fast` → mola 12/80 e transição 0,3 s; `slow` → 25/150 e 0,6 s (`video_compose.py:1317-1430`).
  6. Copia a mídia local para uma pasta pública única por render (prefixo = 12 caracteres de SHA-256) e grava um props JSON
     temporário (`video_compose.py:921-962,2079-2136`).
  7. `npx remotion render src/index.tsx <Composição> <saída> --props=<arquivo> [--public-dir] [--width/--height do perfil]
     [--concurrency] [--timeout]`, rodando de dentro de `remotion-composer/`; tempo-limite do processo = máx(600 s,
     15 s × nº de cenas) (`video_compose.py:2125-2180`).
  8. Se há mixagem externa: troca o áudio sem re-codificar o vídeo (`-c:v copy -c:a aac -b:a 192k -af apad -shortest`)
     (`video_compose.py:426-467,1753-1757`).
  9. Revisão final obrigatória (ver ficha de QA).
- Esquema de entrada (props do `Explainer`, `Explainer.tsx:187-316`):
  - `cuts[]`: `id`, `source`, `in_seconds`, `out_seconds`, `type`, campos por tipo (texto, número, dados de gráfico, etc.),
    `animation`, `transition_in/out`, `transition_duration`, `backgroundImage`/`backgroundVideo` (vídeo tem prioridade) com
    `backgroundOverlay` padrão 0,55;
  - `overlays[]`: `section_title`, `stat_reveal`, `hero_title`, `provider_chip`;
  - `captions[]` = `{word, startMs, endMs, pageBreakAfter?}`; `captionStyle` {wordsPerPage, fontSize, bottomOffset};
    `captionProps`;
  - `audio` = `{narration{src,volume}, music{src,volume,fadeInSeconds,fadeOutSeconds,offsetSeconds,loop}}`;
  - `theme`/`playbook`/`themeConfig`; `tailPaddingSeconds` (padrão 1 s, `Root.tsx:130-133`).
- Cenas (`SCENE_TYPES.md:11-27`, despacho em `Explainer.tsx:599-784`): `text_card`, `hero_title`, `stat_card`,
  `callout`, `comparison`, `bar_chart`, `line_chart`, `pie_chart`, `kpi_grid`, `progress_bar`, `anime_scene`,
  `terminal_scene`, `screenshot_scene`; sem tipo: imagem (Ken Burns) ou vídeo; sem nada: card com o `id`.
- Transições (o que existe de fato): vídeo só tem fade de opacidade, 8 quadros por padrão, `cut`/`none` = corte seco
  (`Explainer.tsx:446-464`); imagem entra por mola (amortecimento 18, rigidez 80) e cai para 30% de opacidade nos últimos
  8 quadros (`Explainer.tsx:361-368`). O README promete "fade/slide/wipe/flip" (`README.md:607`), mas não há wipe, flip
  nem slide em `src/`, e `@remotion/transitions` está no `package.json` sem nenhum import (conferido por grep).
- Regras medidas:
  - Saída 1920×1080 a 30 q/s; duração = maior `out_seconds` + 1 s (`Root.tsx:123-153`).
  - Ken Burns da imagem (`Explainer.tsx:381-400`): `zoom-in` 1→1,18; `zoom-out` 1,18→1; `pan-left/right` ±40 px em escala
    1,15; `ken-burns` +22% de escala com deriva (−25, −15) px; `parallax` 15→−15 px em escala 1,1. Fundo atrás de componente:
    +8% de zoom e véu `rgba(15,23,42,0,55)` (`Explainer.tsx:493-526`).
  - Temas (`Root.tsx:41-109`): `clean-professional` (mola 20/120, 0,4 s), `flat-motion-graphics` (padrão; 12/80, 0,3 s),
    `minimalist-diagram` (25/150, 0,5 s), `anime-ghibli` (18/60, 1,0 s). Os campos `springConfig` e `transitionDuration`
    do tema não são lidos por nenhum componente (grep em `src/`).
  - Áudio no Remotion: narração volume 1; música 0,1 com fade-in 2 s e fade-out 3 s, `offsetSeconds` para pular introdução
    silenciosa e `loop` (`Explainer.tsx:899-931`).
- Roteiro: os 5 exemplos (`public/demo-props/*.json`) seguem gancho em `hero_title` (3,5–4 s) → número (`stat_card`
  ~4 s) → gráfico (5–5,5 s) → fecho em `text_card` (4 s), com `section_title` e `stat_reveal` por cima
  (ex.: `world-in-numbers.json:4-91`).
- Áudio: mix fora (ver `audio_mixer`) e muxado depois; ou as duas faixas dentro do Remotion.
- QA automático: portões pré e pós-render (ficha de QA).
- Melhor para: explainer de dados, negócios, tecnologia, finanças, "o mundo em números" — o tema em que o número é a
  notícia. Pior para: narrativa com personagem, emoção, cinema.
- Custo de produção: baixo (nenhuma API); render (não verificado); exige Node ≥22.23.4 (`package.json:5-7`) e
  `npm install` (244 pacotes no lock).
- Código reaproveitável: `remotion-composer/src/**` · cenas e gráficos React · `remotion`, `react` · **AGPL-3.0** (raiz).
  Fontes `src/fonts/*.woff2` · OFL 1.1.
- Armadilhas e lições:
  - **Fonte que não existe**: os temas pedem "Inter", "IBM Plex Sans", "Noto Serif JP", "JetBrains Mono"
    (`Root.tsx:49-98`), mas só Space Grotesk e Playfair são embutidas (`src/lib/localFonts.ts:24-55`, numeração do arquivo
    a partir da linha 1) — o resto cai na fonte do sistema. A lição boa está em `localFonts.ts`: fonte local, nunca Google
    na hora do render, e "nunca cair em fonte do sistema em silêncio: falhar o render" (`cancelRender`).
  - **Contradição interna**: `AnimeScene` diz que `useVideoConfig().durationInFrames` devolve a duração da composição
    inteira e não a da `Sequence` ("CRITICAL FIX", `components/AnimeScene.tsx:149-155`), mas `ImageScene`,
    `SectionTitle`, `StatReveal`, gráficos e `ProgressBar` usam esse mesmo valor para o fade de saída
    (`Explainer.tsx:358-368`). (não verificado qual comportamento vale no Remotion 4.0.484.)
  - `ProgressBar` usa `transition: width 0.15s` de CSS no modo "step" (`components/ProgressBar.tsx:221-224`, numeração
    do arquivo), coisa que o próprio `CaptionOverlay` diz ser proibida no Remotion (`CaptionOverlay.tsx:161`).
  - `HeroTitle` pinta de destaque os 8 primeiros caracteres, não a primeira palavra (`components/HeroTitle.tsx:80`).
  - `CollageBurst` tem o texto de abertura fixo no código ("When you realize your daughters / deserve these lines",
    `CollageBurst.tsx:558-565`) — sobra de um projeto.

#### Ficha: Legenda palavra a palavra estilo TikTok (`CaptionOverlay` + `remotion_caption_burn`)
- Família: **D** + **L** · Fonte: `remotion-composer/src/components/CaptionOverlay.tsx`,
  `tools/video/remotion_caption_burn.py`
- Como reconhecer: 4–6 palavras por vez numa caixa escura arredondada; a palavra que está sendo dita muda de cor e ganha
  brilho; as já ditas ficam brancas; as que vêm depois ficam a 60% de opacidade.
- Motor: Remotion (composição `TalkingHead` 1080×1920, `Root.tsx:179-194`), com plano B em FFmpeg · **HyperFrames:
  portar** — a lógica é pura (paginar palavras, decidir ativa/passada/futura pelo tempo); o OpenMontage deixou essa
  paridade como "trabalho adiado" (`remotion_caption_burn.py:16-28`). Avaliação: é das peças mais fáceis de portar (uma
  função de tempo → classe CSS); o estúdio já tem legenda no `editar-video`.
- Pipeline do pedido ao MP4:
  1. Transcrição com tempo por palavra (ferramenta `transcriber`) ou SRT.
  2. Converte para `{word, startMs, endMs}`; dicionário de correções (ex.: `{"cloud": "Claude"}`) preservando a
     pontuação final; SRT sem tempo por palavra reparte o bloco igualmente entre as palavras
     (`remotion_caption_burn.py:298-345,384-436`).
  3. Tailandês: junta os fragmentos do Whisper, segmenta com `pythainlp` (newmm) e usa espaço não quebrável
     (`remotion_caption_burn.py:55-153`).
  4. Copia o vídeo para `public/talking-head/`, grava props em `public/demo-props/` e roda `npx remotion render TalkingHead
     --width/--height do vídeo --fps=30 --codec=h264 --crf=18` (`remotion_caption_burn.py:483-520`).
  5. Sem Remotion: SRT de 4 palavras por bloco queimado pelo FFmpeg com `Segoe UI 24, Bold, Outline 3, Shadow 2,
     MarginV 100` (`remotion_caption_burn.py:543-605`).
- Regras medidas:
  - Página: 6 palavras no Explainer, 4 no TalkingHead e no burn (6 em tailandês), 5 no Cinematic, 3 no
    `CaptionOverlayOnly` (`Explainer.tsx:889`; `TalkingHead.tsx:318`; `remotion_caption_burn.py:672-675`;
    `CinematicRenderer.tsx:520`; `Root.tsx:266`).
  - Fonte 42 px (Explainer), 52 (TalkingHead), 48 (Cinematic), 58 (só legenda), peso 700, entrelinha 1,4
    (`CaptionOverlay.tsx:136-143`).
  - Caixa: raio 12, padding 14×28 px, largura máx. 80%, distância do rodapé 80 px (`CaptionOverlay.tsx:122-134,192`).
    Para vertical, o código recomenda subir a legenda para ~35% da altura (`CaptionOverlay.tsx:39-41`).
  - Entrada da página por mola 18/120 subindo 20 px; a página fica até 700 ms depois da última palavra ou até a próxima
    (`CaptionOverlay.tsx:107-128,204`). "Pop" opcional da palavra ativa: mola 12/220 até a escala pedida
    (`CaptionOverlay.tsx:149-150,167`).
  - Cores padrão: texto `#F8FAFC`, destaque `#22D3EE` (ciano), fundo `rgba(15,23,42,0,75)`; o brilho da ativa é
    `0 0 20px <destaque>66` (`CaptionOverlay.tsx:160-164,186-188`).
  - Direção automática RTL quando a maioria das palavras é árabe/hebraico (`CaptionOverlay.tsx:49-62`).
- QA automático: o próprio burn não confere legenda; a revisão final só verifica se havia arquivo de legenda
  (`video_compose.py:2684-2728`).
- Melhor para: talking head, podcast cortado, curiosidades narradas. Prende porque o olho segue a palavra
  acesa. Pior para: vídeo contemplativo (letra serifada do `LyricOverlay` combina mais).
- Custo: baixo; local.
- Código reaproveitável: `CaptionOverlay.tsx` (paginação + estados) e `remotion_caption_burn.py` (correções, SRT →
  palavras, tailandês) · AGPL-3.0 — Avaliação: reescrever a ideia em HyperFrames é trivial e evita a licença.
- Armadilhas: espaço comum dentro de `inline-block` some no Chromium sem cabeça; use espaço não quebrável
  (`remotion_caption_burn.py:69-71`). O burn grava props dentro de `remotion-composer/public/demo-props/`
  (`remotion_caption_burn.py:503-506`), misturando com os exemplos.

#### Ficha: Cards de dados animados (número, comparação, chamada, barra, linha, pizza, KPI, progresso)
- Família: **E** · Fonte: `remotion-composer/src/components/{StatCard,StatReveal,ComparisonCard,CalloutBox,ProgressBar}.tsx`,
  `components/charts/*.tsx`
- Como reconhecer: fundo liso, um número enorme entrando com mola; barras crescendo uma depois da outra; linha que se
  desenha com marcadores aparecendo; pizza/rosca que gira ou expande; grade de KPIs com contador subindo.
- Motor: Remotion (SVG desenhado em 1920×1080 fixo) · **HyperFrames: portar** (SVG + GSAP; o `hyperframes-registry` do
  estúdio já tem blocos de gráfico — Avaliação: preferir o bloco pronto).
- Regras medidas (numeração de cada arquivo):
  - `StatCard`: número 128 px, peso 800, mola 12/120 de 0,8→1; subtítulo 36 px entra 8 quadros depois
    (`StatCard.tsx:16-37`).
  - `StatReveal` (selo de canto): 96 px, mola 10/100/massa 0,8 de 0→1, brilho até 30 px, sai nos últimos 12 quadros
    (`StatReveal.tsx:29-48`).
  - `ComparisonCard`: 4 fases — título (0), lado esquerdo (+6 q), divisória (+16 q), lado direito (+24 q), indicador
    (+32 q); valores 72 px; seta ↑ verde `#10B981`, ↓ vermelha `#EF4444` (`ComparisonCard.tsx:51-133`).
  - `CalloutBox`: desliza de −80 px com mola 13/90, ícone +5 q, texto +8 q, barra lateral de 6 px que cresce; 4 tipos
    info/warning/tip/quote com cor e ícone próprios (`CalloutBox.tsx:25-106`).
  - `BarChart`: área 140–1780 × 80/160–920 px, barra máx. 120 px, defasagem 4 q por barra; `grow-up` mola 14/80;
    `slide-in` 20 q lineares; `pop` mola 8/150/massa 0,6; rótulo do valor aparece quando a barra passa de 70%; números
    formatados em K/M (`BarChart.tsx:48-71,163-211,247-252,279-290`).
  - `LineChart`: folga de 10% no topo, até 6 divisões no X, traço 3 px, desenho por `strokeDashoffset` com mola 20/40,
    defasagem 8 q por série, marcador raio 5 (`LineChart.tsx:58-91,263-335`).
  - `PieChart`: raio 300, rosca com furo de 55%, começa no topo; `spin`, `expand` (mola 18/50) ou `sequential`
    (6 q por fatia); legenda com % (`PieChart.tsx:50-54,63-81,124-153`).
  - `KPIGrid`: até 4 colunas, cards ≤320 px de altura, valor 56 px contando de 0 com mola 22/40; variação ▲/▼ com 1 casa
    (`KPIGrid.tsx:53-68,264-276`).
  - Todos os gráficos somem nos últimos 15 quadros (`BarChart.tsx:216-222`).
- Melhor para: finanças, negócios, ciência com número, "comparação antes/depois" (o demo `focusflow-pitch.json:25-40` usa
  barras 42 → 18). Pior para: dado com muitas séries (layout fixo, sem eixo de datas).
- Custo: baixo · Código: os `.tsx` acima · AGPL-3.0.
- Armadilha: posições em px fixos para 1920×1080 (ex.: `ProgressBar.tsx:125-127` "70% de 1920"): em 9:16 a cena não
  se adapta sozinha.

#### Ficha: Imagem parada animada — Ken Burns, "anime scene", partículas e luz
- Família: **M** (+ **I** pelas partículas) · Fonte: `Explainer.tsx` (`ImageScene`),
  `components/AnimeScene.tsx`, `components/ParticleOverlay.tsx`
- Como reconhecer: 1 a 4 ilustrações por cena que se fundem uma na outra (crossfade de 1,2 s) enquanto a câmera faz
  zoom/pan lento; vaga-lumes, pétalas, brilhos, névoa ou raios de luz por cima; véu de cor que muda de `lightingFrom`
  para `lightingTo`; vinheta forte.
- Motor: Remotion · **HyperFrames: roda depois de portar** (CSS transform + GSAP; partículas em canvas desenhado pelo
  tempo do quadro). O README diz que sem gerador de vídeo "o agente gera imagens paradas e o Remotion as anima"
  (`README.md:607`) — é este caminho.
- Regras medidas:
  - Câmera (`AnimeScene.tsx:75-127`): `zoom-in` +15%; `zoom-out` 1,15→1; `pan` ±35 px em 1,12; `ken-burns` +18% com
    (−22, −14) px; `drift-up/down` ±22 px em 1,1; `parallax` (6→−6, 14→−14) px em 1,12; `static` 1,02 (evita borda).
  - Crossfade entre imagens: 1,2 s com janelas sobrepostas para nunca haver quadro vazio (`AnimeScene.tsx:164-228`).
  - Luz: opacidade do véu 0 → 0,25 (30%) → 0,25 (70%) → 0,1 (`AnimeScene.tsx:230-241`).
  - Partículas (padrão 20, cor `#FFE082`, intensidade 0,6; PRNG determinístico por seno, `ParticleOverlay.tsx:12-16,
    329-334`): vaga-lumes 3–10 px em trajetória senoidal com pulsação; pétalas elípticas caindo em diagonal; brilhos em
    cruz com ciclo de 1,2–3,2 s; névoa ≤5 camadas; raios de luz ≤5 inclinados −35° a −10°.
- Melhor para: narrativa ilustrada (conto infantil, história, fábula), "anime/Ghibli" com imagens do
  ChatGPT pela ponte. Pior para: ação, explicação técnica.
- LOCAL_GPT: as imagens no OpenMontage vêm de geradores pagos (fal/flux etc.) → substituto: **ChatGPT pela ponte
  `cine-studio-ai`**.
- Custo: baixo em render; o custo é a imagem.
- Código: os dois `.tsx` · AGPL-3.0.

#### Ficha: Tela sintética — terminal digitando e "gravação" falsa sobre captura de tela
- Família: **N** · Fonte: `components/TerminalScene.tsx`, `components/ScreenshotScene.tsx`, `SCENE_TYPES.md:26-27,55-65`
- Como reconhecer: janela de terminal com os 3 botões de macOS, comando digitado letra a letra, saída aparecendo,
  "pílulas" coloridas no canto; ou um print de app parado com cursor andando, clique pulsando, texto sendo digitado,
  balões de chat entrando e caixas de destaque piscando.
- Motor: Remotion · **HyperFrames: portar** (é DOM puro com tempos lineares — Avaliação: fácil).
- Regras medidas:
  - Terminal: 0,035 s por letra, pausa de 0,3 s depois do comando, saída revela em 0,08 s e segura 0,15 s, pílula dura 2,2 s
    sem bloquear a linha do tempo, rolagem a partir de 18 linhas, cursor pisca a cada 0,55 s, fonte 26 px, entrelinha 1,55
    (`TerminalScene.tsx:59-104,161-170`).
  - Tela: coordenadas normalizadas 0–1 sobre o retângulo "contain" da imagem; cursor 0,9 s com ease-out cúbico; clique
    0,45 s (anel 10→80 px); digitação 0,04 s/letra + 0,25 s; balão 0,9 s (mola 16/140, opcional palavra a palavra); "digitando"
    1,2 s; destaque 1,5 s com 2 pulsos; balão de chamada 2,2 s; destaque e chamada não bloqueiam
    (`ScreenshotScene.tsx:122-186,337-654`). Diz ser "indistinguível de gravação real para demos de 15–30 s"
    (`ScreenshotScene.tsx:11-17`) — afirmação do material, não medida.
- Melhor para: tutorial de software, demo de produto, IA/programação. Pior para: tudo que não é tela.
- Custo: baixo; só precisa de 1 print. Código: AGPL-3.0.
- Armadilha: a skill `synthetic-ui-recording` citada não existe ("planned", `SCENE_TYPES.md:27`; `ScreenshotScene.tsx:23`).

#### Ficha: Trailer cinematográfico (`CinematicRenderer`), cartão final (`EndTag`) e título editorial (`TitledVideo`)
- Família: **L** + **D** · Fonte: `src/CinematicRenderer.tsx`, `src/cinematic/*`, `components/EndTag.tsx`,
  `src/TitledVideo.tsx`
- Como reconhecer: clipes escurecidos e dessaturados com leve zoom de saída, cortes intercalados com cartões pretos de
  texto em caixa-alta muito espaçada que aparece palavra por palavra saindo do desfoque, com linhas finas brilhando nas
  bordas e duas réguas de luz acima e abaixo do título; no fim, frase de efeito com sublinhado que se desenha e recebe um
  único brilho.
- Motor: Remotion · **HyperFrames: portar** (filtros CSS + GSAP; os clipes de vídeo precisam de fonte — no exemplo são
  Veo 3.1, `cinematic/fixtures.ts:22-73` na numeração do arquivo).
- Regras medidas:
  - Clipe: filtro `contrast(1.06) saturate(0.88) brightness(0.92)`, zoom 1,015→1, fade 10 q de entrada e saída, véu por
    tom (`cold`, `steel`, `void`, `neutral`) em `multiply` e vinheta 52% (`CinematicRenderer.tsx:23-112`).
  - Cartão de título: fonte Space Grotesk 500, 78 px, largura 1320, espaçamento 0,16 em, caixa-alta; cada palavra entra
    3 q depois da anterior em 14 q (desfoque 6→0 px, sobe 14 px); réguas de 1.100 px a ±118 px crescendo em 22 q; 18
    linhas-sinal pulsando nas bordas; sai nos últimos 14 q (`CinematicRenderer.tsx:161-385`).
  - Trilha: narração fade 0,3/0,5 s; música volume 0,15 com fade 2/3 s (`CinematicRenderer.tsx:469-490`); no exemplo a
    trilha fica em 0,42 com fade 1,5/2,5 s (`cinematic/fixtures.ts:8-15`, numeração do arquivo).
  - Exemplo "Signal from Tomorrow": 30 s = vídeo 4 + 4 + título 3 + vídeo 7 + título 3 + vídeo 6 + título 3
    (`cinematic/fixtures.ts:16-82`).
  - `EndTag`: 84 px, peso 900, espaçamento 0,12 em; fade 0,6 s, segura 4,3 s, sai 0,6 s; sublinhado de 820 px começa
    0,2 s depois e leva 0,9 s; brilho 0,3 s depois por 1,2 s (`components/EndTag.tsx:52-118`); versão "overlay" com fundo
    transparente para codec com alfa (`EndTag.tsx:14-21`).
  - `TitledVideo`: Playfair 900, 148 px, a 150 px do topo, letra a letra (1,6 q de defasagem, mola 14/140, sobe 38 px),
    sublinhado com mola 18/70 depois de 12 q, brilho pulsando em ciclo de ~3,3 s (`TitledVideo.tsx:41-169`).
- Melhor para: documentário, mistério, história, "true crime", abertura de vídeo de marca; prende pelo ritmo de corte + frase
  de impacto. Pior para: conteúdo infantil ou didático.
- LOCAL_GPT: os clipes do exemplo são vídeo de IA pago (Veo) → **sem vídeo de IA**; usar acervo livre (NASA, Archive),
  imagem do ChatGPT com Ken Burns ou cena 3D/HyperFrames.
- Custo: baixo no render. Código: AGPL-3.0.
- Armadilha: `CinematicRenderer` recusa `overlays` (`video_compose.py:2021-2028`).

#### Ficha: Colagem explosiva (`CollageBurst`)
- Família: **F** · Fonte: `remotion-composer/src/CollageBurst.tsx`
- Como reconhecer: tela preta com uma costura dourada brilhando no meio, cortina que abre para os lados, fundo de vídeo
  borrado e dessaturado, e cartões-foto com borda branca entrando um a um (pop, deslize com zoom, giro, persiana, glitch,
  mergulho em arco), com flash branco e tremida da tela a cada entrada; os cartões "respiram" enquanto ficam.
- Motor: Remotion (1080×1920, `Root.tsx:272-286`) · **HyperFrames: portar** (Avaliação: casa com o estilo de colagem;
  GSAP faz as 6 entradas).
- Regras medidas (`CollageBurst.tsx`): entrada por mola 10/130/massa 0,85 em 20 q; saída mola 14/200 em 12 q
  (`:229-242`); deslize de 60% da largura com desfoque 8 px; giro de ±540°; persiana por `inset` de 50%→0; glitch com
  tremor de ±20 px nos primeiros 8 q; arco de ±55% da largura e −30% da altura com ±35° (`:255-309`); respiração ±1,2%
  (`:318-321`); borda 8 px (10 no "herói") e sombra dourada no herói (`:333-391`); cortina com ease cúbico in-out
  (`:431-436`); fundo `saturate(0.35) brightness(0.55) blur(6px)` a 55% com zoom 1,05→1,18 em 900 q (`:445-486`);
  tremida 5 px (12 no herói) por 6 q (`:450-462`); flash 22% (55% no herói) por 6 q (`:189-207,575-581`).
- Melhor para: homenagem, retrospectiva, "lifestyle", família, viagem, motivacional; prende pela sucessão rápida de
  impactos. Pior para: explicação.
- Custo: baixo · Código: AGPL-3.0 · Armadilha: texto de abertura fixo no código (`:558-565`).

#### Ficha: Letra de música / frase poética sobre vídeo (`LyricOverlay`)
- Família: **D** · Fonte: `remotion-composer/src/LyricOverlay.tsx`
- Como reconhecer: vídeo de fundo inteiro; embaixo, uma linha por vez em Playfair itálico creme (`#F5E7C5`) com
  sublinhado dourado que se desenha do centro para fora e um ponto no meio; degradê escuro até o rodapé.
- Motor: Remotion (1080×1920, 28 s padrão) · **HyperFrames: roda depois de portar** (CSS + GSAP).
- Regras medidas: aceita 24/25/30/50/60 q/s e converte os tempos (constantes pensadas em 30 q/s); fade de entrada 6 q,
  saída 8 q, nunca sobrepõe a linha seguinte; texto 54 px escalado pelo lado menor do quadro (projeto em 1080); faixa em
  88% da altura (`LyricOverlay.tsx:17-28,52-96,138`).
- Melhor para: clipe musical, frase motivacional, slogan de marca. Pior para: texto longo.
- Custo: baixo · Código: AGPL-3.0.

#### Ficha: Revelação de produto (`ProductReveal`)
- Família: **D** (+ **N** quando é app) · Fonte: `remotion-composer/src/components/ProductReveal.tsx`
- Como reconhecer: fundo radial azul-escuro→preto, imagem do produto num quadrado arredondado flutuando com halo e
  reflexo, nome entrando letra a letra, preço com um brilho que atravessa, frase e fecho em caixa-alta; 8 s.
- Motor: Remotion (1280×720 e 720×1280, `Root.tsx:225-256`) · **HyperFrames: portar**.
- Regras medidas: 6 fases fixas — imagem 0–1,5 s (mola 14/80/0,8), nome a partir de 1,2 s (1 q por letra), preço 3,2 s,
  frase 4,2 s, brilho no preço 4,5 s por 1 s, fecho 5,5 s, fade final nos últimos 0,8 s de 8 s
  (`ProductReveal.tsx:32-103`).
- Melhor para: anúncio curto de produto. Pior para: qualquer coisa com mais de 8 s (tempo fixo no código).
- Armadilha: pinta de destaque as 3 primeiras letras ("Air", `ProductReveal.tsx:217-218`) — piada do exemplo
  "AirNothing" que vale para qualquer produto.

#### Ficha: Talking head com cartões sobrepostos (`TalkingHead`)
- Família: **L** · Fonte: `remotion-composer/src/TalkingHead.tsx`
- Como reconhecer: gravação vertical da pessoa; cartões (gráfico, número, chamada) aparecem no terço inferior/superior ou
  em painéis laterais com sombra; legenda palavra a palavra por cima de tudo.
- Motor: Remotion 1080×1920 · **HyperFrames: portar**; o estúdio já cobre isso com `editar-video`.
- Regras medidas: posições para 9:16 — terço inferior a 320 px do rodapé com 480 px de altura, terço superior a 80 px do
  topo, painéis de 480 px de largura entre 200 px e 400 px das bordas; fade de 8 q (~0,27 s); véu 70% no modo tela
  cheia (`TalkingHead.tsx:71-107,251-292`).
- Melhor para: especialista falando, podcast cortado, tutorial com rosto.

#### Ficha: HyperFrames pelo OpenMontage (workspace gerado, modo "atelier" e armadilhas medidas)
- Família: motor (serve **D**, **N**, **E**, **I**, **B**) · Fonte: `tools/video/hyperframes_compose.py`,
  `lib/hyperframes_style_bridge.py`, `skills/core/hyperframes.md`
- Como reconhecer o que o gerador automático produz: cartão de texto com `h1` de 96 px e subtítulo de 36 px na cor de
  destaque, entrando de y+40 com opacidade 0 em 0,6 s `power3.out`; imagem entrando de escala 1,05 em 0,5 s `power2.out`;
  vídeo sem animação (`hyperframes_compose.py:1276-1278,1324-1353`). É "esqueleto de Fase 1": cenas ricas são escritas
  à mão pelo agente (`hyperframes_compose.py:1210-1222`).
- Motor: HyperFrames via `npx --yes hyperframes` (pacote npm `hyperframes`; `@hyperframes/cli` dá 404,
  `hyperframes_compose.py:62-71,243`) · **HyperFrames: é o próprio.**
- Pipeline do pedido ao MP4:
  1. Checagem do ambiente: Node ≥22, FFmpeg, npx, pacote resolvível (cache `npx --offline` primeiro, depois
     `npm view` com 5 s) e `hyperframes doctor --json` em 20 s (`hyperframes_compose.py:242-450`).
  2. `render`: monta o workspace (copia mídia para `assets/`, grava `hyperframes.json` com o registro do GitHub,
     `DESIGN.md` e `index.html` com `:root` de variáveis CSS do playbook) → `lint` (só bloqueia em modo estrito) →
     `validate` no navegador com contraste WCAG (bloqueia) → `render --fps --quality` (`hyperframes_compose.py:565-654,
     799-909`).
  3. `render_existing` (atelier): não regenera nada; roda `check` (com `--no-contrast`, `--strict`, `--snapshots`
     opcionais), `render --strict` e confere que o `index.html` não mudou (SHA-256 antes/depois)
     (`hyperframes_compose.py:911-1008`).
- Regras medidas:
  - Tempo estimado = 30 s + 0,5 × duração (`hyperframes_compose.py:478-486`); limites: render 1.800 s, validate 300 s,
    lint 120 s (`:873,688,663`); fps aceitos 24/30/60; qualidade `draft`/`standard`/`high` (`:182-192`).
  - Trilhas: cenas na 1, narração na 2, música na 3 com volume padrão 0,15 (`:1242,1252,1322,1124`).
  - Ponte de estilo: cores, fontes e easing do playbook viram `--color-*`, `--font-*`, `--ease-primary`;
    ritmo `fast` → 0,4 s `cubic-bezier(0.33,1,0.68,1)`, `slow` → 0,9 s `(0.65,0,0.35,1)`, padrão 0,6 s
    (`lib/hyperframes_style_bridge.py:22-38,60-67`).
  - Matriz de decisão do próprio repositório (`skills/core/hyperframes.md:42-55`): tipografia cinética, promo de produto,
    site→vídeo e blocos do registro → HyperFrames; legenda palavra a palavra, avatar e as cenas React prontas → Remotion;
    corte simples → FFmpeg.
- Armadilhas medidas (`skills/core/hyperframes.md`):
  - vídeo de fundo "pequeno no meio" quase sempre é fonte 640×360 com `pad`; usar `scale=1920:1080:
    force_original_aspect_ratio=increase,crop=1920:1080,unsharp=3:3:0.6` (`:301-333`);
  - legibilidade sobre vídeo: `brightness(0.55) saturate(0.85)` + véu local `rgba(7,7,12,0.5)` + `text-shadow 0 2px 24px
    rgba(0,0,0,0.8)` (`:381-394`);
  - reencodar acervo com GOP denso `-r 30 -g 30 -keyint_min 30 -sc_threshold 0 -movflags +faststart` (`:396-403`);
  - `--workers 1` quando há mais de 5 vídeos de fundo (`:405-409`);
  - fontes: o compilador só embute as que conhece; Space Grotesk vira Arial; seguras: Outfit, Montserrat, Inter,
    JetBrains Mono, Poppins, Playfair Display (`:411-417`);
  - nunca `repeat: -1`, nunca montar timeline em `async`/`setTimeout` (`:419-438`).
- LOCAL_GPT: nada pago. Rede: GSAP por CDN no HTML gerado (`hyperframes_compose.py:1280`) e registro de blocos no GitHub.
- QA automático: lint/validate/check do CLI + revisão final do `video_compose` (ficha de QA).
- Código reaproveitável: as ideias de "digest do index.html" e de "checagem em camadas" (AGPL — reescrever).
- Armadilha: o OpenMontage diz que legenda palavra a palavra e avatar "ficam no Remotion na Fase 1"
  (`hyperframes_compose.py:100-104`) — no estúdio isso já existe em HyperFrames (Avaliação: não herdar essa limitação).

#### Ficha: Manim — animação matemática e científica estilo 3Blue1Brown
- Família: **E** (com **I** em campos vetoriais) · Fonte: `tools/graphics/math_animate.py`, `skills/creative/manim-usage.md`,
  `.agents/skills/manim-composer`, `manimce-best-practices`, `manimgl-best-practices`
- Como reconhecer: fundo escuro (`#1a1a2e` ou preto), equações em LaTeX sendo "escritas" à mão, formas que se desenham,
  uma transformação contínua de um objeto no outro, cores com significado (amarelo = incógnita, azul = conhecido,
  vermelho = operador, verde-azulado = resultado) (`manim-usage.md:8-17,76-86`).
- Motor: ManimCE (Python + Cairo; LaTeX opcional) ou ManimGL (OpenGL, interativo) · **HyperFrames: outro motor** — o
  Manim gera MP4 (ou WebM/PNG com fundo transparente, `math_animate.py:154-158,330-332`) que entra como clipe ou camada.
- Pipeline do pedido ao MP4:
  1. Planejar com `manim-composer`: entender o conceito e o "aha", perguntar público/duração/profundidade, gerar
     `scenes.md` (visão geral, arco, cena a cena com duração, elementos, narração e notas técnicas)
     (`manim-composer/SKILL.md:12-104`). A skill manda "usar busca na web" na fase 1 (registro; não seguido aqui).
  2. Escolher um dos 6 arcos narrativos: mistério→investigação→resolução; construir→recompensa; duas perspectivas→unidade;
     errado→menos errado→certo; específico→geral; história como narrativa (`references/narrative-patterns.md:5-88`).
  3. Escrever a cena (`from manim import *`); `math_animate` bloqueia por AST imports de `os`, `subprocess`, rede e
     acessos `__dunder__` antes de executar (`math_animate.py:32-71,225-265`).
  4. `manim -qm|-qh --disable_caching cena.py NomeDaCena` com tempo-limite de 300 s (`math_animate.py:312-362`).
- Ferramentas: `pip install manim`; Windows: `choco install miktex ffmpeg` (`math_animate.py:96-104`); se `manim` não
  estiver no PATH, `python -m manim` (`manimce-best-practices/SKILL.md:125-131`). Avaliação: roda no Windows.
- LOCAL_GPT: nada pago.
- Regras medidas:
  - Qualidade (`math_animate.py:75-81`): low 854×480@15, medium 1280×720@30, high 1920×1080@60, 4k 3840×2160@60.
    `manim-usage.md:21-27` diz que `-ql` é 480×360 — contradição pequena.
  - Tempo de render estimado para ~10 s de cena: low 5 s, medium 15 s, high 45 s, 4k 120 s (`math_animate.py:196-206`).
  - Ritmo: um conceito por cena; no máximo 3–4 elementos novos ao mesmo tempo; `Write` de equação 1,5–2,0 s; `Create`
    0,8–1,2 s; destaque 0,5 s; zoom de câmera 1,5–2,0 s; `lag_ratio` 0,1–0,2; esperar 1,0–2,0 s depois de cada revelação
    (`manim-usage.md:38-58`). 3D só quando a relação espacial É o conceito; 3D é 5–10× mais lento (`manim-usage.md:60-72`).
  - Entregar a 30 q/s: renderizar a 60 e converter (`skills/creative/animation-pipeline.md:48`).
- Melhor para (nichos, pelos 75 exemplos de `manimgl-best-practices/examples/`): matemática (autovetores, Laplace,
  plano-s, integrais, Fibonacci), física (dupla fenda, polarização, massa-mola, colisões, Lorenz, ondas), IA/LLM
  (atenção, tokens, embeddings, MLP, softmax, gradiente), computação quântica (esfera de Bloch, qubits, portas),
  probabilidade e astronomia (paralaxe, trânsito). Prende pela revelação progressiva e pelo "aha" visual. Pior para:
  emoção, personagem, produto.
- Custo: baixo em dinheiro; alto em autoria (código por cena).
- Código reaproveitável: `math_animate.py` (varredura de segurança por AST — boa ideia) · AGPL. Exemplos e regras das
  skills Manim · **MIT** (`manimce-best-practices/LICENSE.txt`, `manimgl-best-practices/LICENSE.txt`, © 2026 Adithya S
  Kolavi) — podem ser copiados com o aviso.
- Armadilha: ManimGL usa modo interativo (`-se`, `checkpoint_paste()`, `manimgl-best-practices/SKILL.md:115-129`) — ótimo
  para desenvolver, inútil para pipeline automático.

#### Ficha: Diagramas e visualização de dados — Mermaid e D3
- Família: **E** · Fonte: `tools/graphics/diagram_gen.py`, `.agents/skills/beautiful-mermaid`, `.agents/skills/d3-viz`
- Como reconhecer: fluxograma/sequência/estado/ER limpos em tema escuro; gráficos SVG sob medida (rede de forças,
  cordas, mapa de calor) entrando com transição escalonada.
- Motor: `diagram_gen` gera **PNG parado** via `mmdc` (tema `dark`, 1200×800) ou caixas em Pillow
  (`diagram_gen.py:64-70,113-119,249-...`); `beautiful-mermaid` gera SVG com a biblioteca Beautiful Mermaid (bun, `npx tsx`
  ou deno) e PNG em viewport 3840×2160 via skill `agent-browser`, que não existe no repositório
  (`beautiful-mermaid/SKILL.md:12,60-111,130-134`); D3 escreve SVG com transições `.duration(750)` e atraso
  `i × 50 ms` (`d3-viz/SKILL.md:612-645`). · **HyperFrames: portar** — o SVG do Mermaid entra como imagem ou é animado com
  GSAP (traço desenhando); no D3, escalas e formas rodam, mas `d3-transition` usa relógio real: trocar por estado calculado
  do tempo do quadro (Avaliação).
- Regras: rótulo de seta com pipe `A -->|rótulo| B` (o formato com espaço quebra o render); rótulo com parênteses entre
  aspas (`beautiful-mermaid/SKILL.md:30-52`); 13 temas (`:24`).
- Melhor para: processos, arquitetura de software, organogramas, "como funciona", jornalismo de dados. Pior para:
  narrativa emocional.
- LOCAL_GPT: nada pago. Dependências: `npm i -g @mermaid-js/mermaid-cli`; Windows ok (não verificado).
- Código: `diagram_gen.py` (AGPL); `render.ts` da skill (sem licença declarada no arquivo; não verificado).
- Armadilha: o espelho `.claude/skills/d3-viz` cita modelos `.js` que não existem (são `.jsx`).

#### Ficha: Mundo 3D procedural determinístico em Three.js (`threejs_world`)
- Família: **B** (3D procedural/low-poly) · Fonte: `tools/graphics/threejs_world.py`,
  `tools/graphics/templates/threejs_world/*`, `tools/graphics/threejs_asset_catalog.py`
- Como reconhecer: voo de câmera contínuo sobre um terreno com regiões coloridas (picos, dunas, cânions, terraços),
  marcos geométricos (monólito, arco, torre, ruína, cristal, povoado, anel), céu escuro com neblina e sol quente,
  vinheta e grão, cartão de título "OPENMONTAGE · EXPLICIT WORLD 01" e um HUD com região, tempo e altitude
  (`templates/threejs_world/index.html:29-50`).
- Motor: Three.js 0.181.2 por CDN ESM (`world-runtime.js:1-2`) · **HyperFrames: roda como está** — escuta `hf-seek` e
  desenha `renderAt(event.detail.time)`; lê `window.__hfThreeTime` (`world-runtime.js:444-470`); timeline GSAP pausada em
  `window.__timelines["world"]` (`index.html:54-61`). É o mesmo contrato do estúdio.
- Pipeline: 1) agente escreve `world_spec` (regiões, marcos, caminho de câmera); 2) `operation:"validate"`;
  3) `operation:"build"` grava `index.html`, `world-runtime.js`, `world-spec.js`, relatórios e `hyperframes.json`
  (`threejs_world.py:628-731`); 4) `hyperframes_compose` `render_existing`.
- Regras medidas (`threejs_world.py`): mundo 120 u, malha 144×144 (24–256), elevação 16, água −2 (`:302-313`); céu
  `#07111f`, neblina `#13263a` densidade 0,008, sol `#ffd7a3` intensidade 3 (`:314-328`); até 12 regiões, 80 marcos, 40
  chaves de câmera; FOV 45° (18–90) (`:334,387,413-422`); câmera interpolada por *smoothstep* (`:610-626`); validação:
  primeira chave em 0, última no fim, tempos crescentes (`:480-491`); folga mínima câmera–terreno <2,0 gera aviso, medida em
  121 amostras (`:515-527`). Render: ACES Filmic com exposição 1,05, sombras PCF suaves 1024², `FogExp2`
  (`world-runtime.js:94-137`).
- Tier "production" exige catálogo CC0 instalado, ≥8 modelos na paleta, ≥3 materiais de terreno PBR e ≥4 categorias
  (`threejs_world.py:241-287`); catálogos prontos: Kenney Nature/Fantasy Town/Survival (CC0, `threejs_asset_catalog.py:30-51`).
- LOCAL_GPT: nada pago; rede para CDN do Three.js/GSAP e download dos kits Kenney (grátis).
- Melhor para: geografia imaginária, mundos de fantasia, "mapa" de história/jogo, abertura épica, curiosidades.
  Prende pelo movimento contínuo de câmera. Pior para: personagens, física, interação (`threejs_world.py:111-115`).
- Custo: baixo; render (não verificado).
- Código: `world-runtime.js` (478 linhas) e `threejs_world.py` · AGPL — Avaliação: reescrever a ideia (regiões com pesos
  gaussianos + ruído senoidal + formas de relevo) é viável.
- Armadilha: o tier "blockout" usa primitivas e não pode ser vendido como produção (`threejs_world.py:244-248`).

#### Ficha: Mundo 3D renderizado no Blender (`blender_world`)
- Família: **K**/**B** · Fonte: `tools/graphics/blender_world.py`, `templates/blender-world-runtime.py`
- Motor: Blender 4.5.10 LTS, EEVEE Next, saída PNG (`blender-world-runtime.py:379-386`) · **HyperFrames: outro motor**
  (quadros/MP4 entram como clipe).
- Regras medidas: 1920×1080, 32 amostras, 30 q/s, 60 s por padrão (`blender_world.py:101-105`); VRAM 6.000 MB, RAM 8 GB
  (`:114`); tempo estimado = duração × fps × 2 s — 1 h para 60 s (`:128`); caminho portátil para Windows
  `.runtime/blender/blender-4.5.10-windows-x64/blender.exe` (`:26-30`).
- Melhor para: plano 3D realista curto quando o Three.js não basta. Custo: alto em tempo de render.

#### Ficha: Personagem 2D em SVG com rig, biblioteca de poses e timeline (pipeline `character-animation`)
- Família: **C** · Fonte: `tools/character/character_animation.py`; skills `.agents/skills/character-rigging`,
  `pose-library-design`, `svg-character-animation`, `character-animation-qa`, `canvas-procedural-animation`
- Como reconhecer: cartoon chapado em SVG com contorno `#202632` de 7 px, céu `#9bd7ff` e chão `#75c878` (65% da altura),
  corpos em cores saturadas, personagens quicando, inclinando a cabeça, olhando e piscando (`character_animation.py:45-53,
  640-656`).
- Motor: SVG + GSAP em composição HyperFrames · **HyperFrames: roda como está** — timeline pausada registrada em
  `window.__timelines['character-scene']` e repetições finitas (`character_animation.py:646-690`).
- Pipeline (6 ferramentas no mesmo arquivo): `character_spec_generator` (ações mínimas idle, blink, look, gesture,
  `:111-160`) → `svg_rig_builder` (partes, boca; poses obrigatórias idle, blink, look_left, look_right, surprised,
  `:187-270`) → `pose_library_builder` (poses + bocas closed/small_o/wide, `:285-365`) → `action_timeline_compiler`
  (por cena: antecipação no início por ≤0,5 s, ação a 25% por 35% da cena, acomodação a 70% por 25%, `:396-455`) →
  `character_rig_renderer` (preview + composição) → `character_animation_reviewer` (`:790-888`).
- Regras medidas na composição: entrada de y+26/escala 0,94 em 0,45 s `back.out(1.8)` com defasagem 0,12 s por personagem;
  quique de −16 px a cada 0,45 s; cabeça ±8°; pupilas ±8 px; braço −22°/+28° com `back.inOut(1.4)`; piscada `scaleY 0.08`
  em 0,08 s a cada 1,4 s (`character_animation.py:668-673`). Poses: antecipação → ação → segura → acomoda; segurar 18
  quadros; "não animar todas as partes o tempo todo" (`pose-library-design/SKILL.md`). Rig: cada parte móvel com pivô e
  limite de rotação (ex.: cabeça −20°/+20°, braço −70°/+95°) (`character-rigging/SKILL.md`).
- QA: 6 camadas — esquema, arquivos, preview no navegador, diferença entre quadros, MP4 com ffprobe, revisão visual de
  membros soltos e camadas erradas (`character-animation-qa/SKILL.md`).
- Melhor para: animação infantil, fábulas, mascote de marca. Prende por personagem e
  expressão. Pior para: ação complexa (é "acting" de poses, não animação corporal completa).
- Custo: baixo; 100% local.
- Armadilhas:
  - o MP4 de preview é captura em tempo real (Playwright tira print a cada `1000/fps` ms) de um HTML com `repeat: -1`
    (`character_animation.py:71-107,591`) — não determinístico; o caminho certo é a composição HyperFrames;
  - `canvas-procedural-animation` usa `millis()` (relógio real) — em HyperFrames trocar pelo tempo do quadro
    (a própria skill avisa, `canvas-procedural-animation/SKILL.md`).

#### Ficha: Desenho existente que ganha movimento (Meta Animated Drawings)
- Família: **C** · Fonte: `skills/creative/animated-drawing.md`
- Como reconhecer: o desenho do usuário (humanoide) deformado por malha "o mais rígido possível" seguindo mocap; saída
  GIF transparente ou MP4; sem revelação "se desenhando" (`animated-drawing.md:1-8`).
- Motor: AnimatedDrawings (código MIT, repositório arquivado em 2025, `:4`) · **HyperFrames: outro motor** (GIF/MP4 vira clipe).
- Medidas: personagem de exemplo roda no Windows sem Docker, ~10–12 s por clipe em CPU (`:23-32`); desenho novo exige o
  contêiner TorchServe (modelos de 311 MB + 357 MB), "na prática só Linux" (`:36-38`); a configuração de retarget precisa
  bater com o esqueleto do BVH, senão quebra (`:46-47`).
- Melhor para: animar o desenho de uma criança ou de um cliente. Custo: médio (instalação).

#### Ficha: Os 12 princípios da Disney em Lottie e em Framer Motion
- Família: **C**/**D**/**N** · Fonte: `.agents/skills/lottie-bodymovin/SKILL.md`, `.agents/skills/framer-motion/SKILL.md`
- Conteúdo: receitas para cada princípio. Lottie: antecipação em quadros 0–10, ação 10–40, acomodação 40–50 (`:21-31`);
  camadas-filhas atrasadas 2–4 quadros (`:56-61`); exagero com escala 120–150% e expressão de "overshoot" (`:109-115`).
  Framer: tempos rápido 0,15 s / normal 0,3 s / lento 0,6 s / mola rigidez 300 amortecimento 20 (`:109-117`); exagero com
  mola 200/10 (`:120-130`); `staggerChildren` 0,1 (`:155-169`).
- **HyperFrames:** Lottie **dá para portar** (lottie-web com `goToAndStop(quadro)` dirigido pela timeline — Avaliação); a
  skill usa `setTimeout` e `autoplay` (`lottie:28-31,148-153`), que não servem para render quadro a quadro. Framer Motion é
  UI React em tempo real: **levar só os princípios** (GSAP faz o mesmo).
- Melhor para: ícones, mascotes e microanimações de interface.

#### Ficha: Mixagem de áudio (narração + música + efeitos)
- Família: transversal (todas) · Fonte: `tools/audio/audio_mixer.py`, `tools/audio/audio_enhance.py`,
  `skills/creative/sound-design.md`
- Pipeline (`full_mix`, `audio_mixer.py:517-711`): cada faixa recebe volume, fade e atraso; narrações somadas sem
  normalizar; música comprimida por *sidechain* com a voz como chave; efeitos somados; comprimento exato opcional
  (`apad` + `atrim`); `loudnorm` no fim.
- Regras medidas:
  - Ducking: `sidechaincompress threshold=0.02 ratio=9 attack=200 release=500 level_sc=1 mix=0.9`, música durante a fala
    0,15 (compensada ×3) (`audio_mixer.py:126-131,632-644`); no modo simples, `duck_level` −12 dB = 0,25 linear
    (`:108-116,412-421`).
  - `amix` sempre com `normalize=0` — o padrão divide cada entrada por N e deixava 6 narrações 15,6 dB mais baixas
    (`:599-603`); sem `loudnorm`, limitador `alimiter limit=1` contra clip (`:235-248`).
  - Loudness: `loudnorm=I=<alvo>:LRA=11:TP=-1.5` e `aresample=48000`; alvo padrão −16 LUFS (podcast), −14 para
    YouTube/TikTok/IG (`:135-148,214-233`; teste em `tests/tools/test_audio_mixer_loudnorm_target.py:22-38`).
  - Música só em trechos (`segmented_music`): volume 0,20, fade 0,5 s (limitado à metade do trecho) (`:713-790`).
  - Tabela de níveis (`sound-design.md:8-18,20-35`): diálogo pico −12 dB e −16 a −14 LUFS; música −30 a −20 dB (18–20 dB
    abaixo da voz); efeitos −18 a −12 dB; true peak ≤ −1,5 dBTP; ducking 6–12 dB (até 22 dB em tema complexo); cortar
    2–4 kHz na música.
  - Efeitos (`sound-design.md:59-76`): whoosh 400–500 ms começando 10–20 ms antes do corte; pop <200 ms; clique <100 ms;
    riser 1–3 s; impacto <300 ms entre −12 e −6 dB.
  - Voz de TTS (`sound-design.md:104-121`): passa-alta 80–100 Hz, −500 Hz, +2–3 dB em 2–5 kHz, corte suave 6–8 kHz,
    compressão 3:1 com ataque 1–5 ms e soltura 10–20 ms, limitador −1,5 dBTP. Presets prontos em
    `audio_enhance.py:25-77` (`clean_speech`, `noise_reduce` com `afftdn=nf=-25`, `podcast` LRA 7, `broadcast` −24 LUFS,
    `voice_clarity` com EQ 200/3000/5000 Hz).
- LOCAL_GPT: tudo local (FFmpeg). Substitui exatamente o que o estúdio precisa.
- Código reaproveitável: as cadeias de filtro (AGPL — reescrever é trivial: são parâmetros FFmpeg públicos).

#### Ficha: Música — biblioteca local, ACE-Step local e "achar a parte boa" da faixa
- Família: transversal · Fonte: `tools/audio/music_library.py`, `tools/audio/comfyui_music.py`,
  `tools/_comfyui/workflows/ace-step-1-t2a.json`, `tools/analysis/audio_energy.py`, `.agents/skills/acestep`,
  `skills/creative/music-gen-usage.md`
- Biblioteca local: lê `music_library/` (ou `MUSIC_LIBRARY_DIR`) com 9 extensões e duração por ffprobe; serve para
  mostrar as opções já na proposta (`music_library.py:1-13,40-50,134-140`).
- **ACE-Step é local de verdade no OpenMontage**: `comfyui_music` usa ACE-Step v1 3.5B em um servidor ComfyUI
  (`comfyui_music.py:1-8,43-44`), runtime `LOCAL_GPU`, pede 8 GB de VRAM e 8 GB de RAM (`:56,156-158`); padrões 120 s,
  50 passos, CFG 5, força da letra 0,99; tempo estimado = passos × 2 s (`:111-114,179-180`); workflow com `shift 5.0`,
  amostrador `euler`/`simple` e MP3 V0 (`ace-step-1-t2a.json:30-35,50-63,72-78`).
  Já a **skill `acestep` descreve outra coisa**: ACE-Step 1.5 rodando em **RunPod serverless** (nuvem paga, chaves
  `RUNPOD_*`) através de um `tools/music_gen.py` com `--preset`, `--bpm`, `--key` (`acestep/SKILL.md:8-35`) — esse
  script não existe no repositório (o `tools/audio/music_gen.py` real é ElevenLabs). Presets úteis da skill: corporate 110
  BPM Dó maior, tension 85 Lá menor, hopeful 120, cta 135, lofi 85, ambient 72 (`:103-114`); música a 10–20% do volume
  sob narração (`:234-240`).
- Achar o trecho bom: `audio_energy` mede loudness momentâneo a cada 100 ms (ebur128), marca "ativo" acima de −40 LUFS,
  acha o melhor bloco do tamanho do vídeo e diz se precisa de loop (`audio_energy.py:84-90,148-160,235-284`); o resultado
  vira `offsetSeconds`/`loop` no áudio do Remotion (`Explainer.tsx:295-299`).
- Regras de escolha (`music-gen-usage.md:17-39`): explainer 80–100 BPM; corporativo 100–120; épico 60–80; montagem rápida
  120–140; calma 50–70; comédia 100–130; triste 60–80; ação 140–170. Tom: alegre Dó/Sol maior; sério Ré/Lá menor;
  mistério Mi/Si menor; triunfo Ré/Si♭ maior; melancolia Fá/Dó menor. Sempre instrumental sob voz; evitar "hi-hats
  brilhantes" (competem na faixa 2–4 kHz) (`:69-75`).
- LOCAL_GPT: `music_gen` (ElevenLabs, ~US$0,05 por 30 s, `music_gen.py:101-111`), `suno_music`, `google_music` (Lyria),
  `elevenlabs_soundtrack`, `fal_elevenlabs_music`, `minicut_music*` são pagos → **biblioteca local**; ACE-Step local é
  opção grátis que exige GPU ≥8 GB e ComfyUI (pedir autorização por ser IA generativa, Avaliação).

#### Ficha: Narração, transcrição e legenda em arquivo
- Família: transversal · Fonte: `tools/audio/piper_tts.py`, `tools/audio/tts_selector.py`, `lib/scoring.py`,
  `tools/analysis/transcriber.py`, `tools/subtitle/subtitle_gen.py`
- Voz local do OpenMontage: Piper (`piper-tts`), voz padrão `en_US-lessac-medium`, `length_scale` 1,0, silêncio entre
  frases 0,3 s, sem clonagem de voz (`piper_tts.py:37-56,66-89`); força UTF-8 porque o cp1252 do Windows gerava WAV vazio
  (`:154-157`).
- Seletor de voz: pontua cada provedor por adequação 30%, qualidade 20%, controle 15%, confiabilidade 15%, custo 10%,
  latência 5%, continuidade 5% (`lib/scoring.py:37-46`; uso em `tts_selector.py:211-255`).
- Transcrição: faster-whisper, modelo padrão `base`, CPU `int8` ou CUDA `float16`, tempo por palavra e filtro de voz
  (VAD) (`transcriber.py` linhas 59-62, 140-166 do arquivo, por grep).
- Legenda em arquivo: SRT/VTT/JSON, até 42 caracteres por linha e 8 palavras por bloco; modos "palavra a palavra" (um bloco
  por palavra) e "karaoke" (palavra ativa em `<b>`) (`subtitle_gen.py:57-63,230-273`).
- QA de voz: a revisão final compara transcrição × roteiro e acusa palavras de pontuação lidas em voz alta ("dot",
  "comma", "hyphen"…) e acerto <90% (`video_compose.py:2233-2240,2355-2371`).
- LOCAL_GPT: os 20+ TTS pagos (ElevenLabs, Azure, Google, OpenAI, HeyGen, Kling…) → **VoxCPM2 no VoiceStudio**; Piper não
  é a voz do estúdio. STT pagos (Azure, DashScope, Mistral, ElevenLabs Scribe) → faster-whisper local.

#### Ficha: Edição de gravação real — cortes de silêncio, reenquadramento, junção, cor, chroma e cartão 9:16
- Família: **L** · Fonte: `tools/video/{silence_cutter,auto_reframe,video_stitch,video_trimmer,green_screen_processor,
  showcase_card}.py`, `tools/enhancement/color_grade.py`
- Regras medidas:
  - Corte de silêncio: `silencedetect` −35 dB, silêncio mínimo 0,5 s, margem 0,08 s; modos remover (jump cut), acelerar 6×
    ou só marcar (`silence_cutter.py:61-89,230`).
  - Reenquadrar 16:9→9:16 seguindo o rosto: MediaPipe a 5 q/s, suavização de 15 quadros, folga de 40% do rosto; sem
    MediaPipe, corte central (`auto_reframe.py:1-11,94-110,166-179`).
  - Junção: `cut`, `crossfade` (xfade `fade`) ou `fade` (xfade `fadeblack`), 0,5 s; também lado a lado, pilha vertical e
    picture-in-picture (`video_stitch.py:75-86,110-133,615-663`).
  - Cor: 7 perfis FFmpeg — `cinematic_warm`, `cinematic_cool` (teal & orange), `moody_dark`, `bright_clean`,
    `vintage_film`, `high_contrast`, `neutral` — ou LUT `.cube`, com intensidade 0–1 (`color_grade.py:25-80,115-124`).
  - Chroma: `auto` testa `chromakey color=0x00FF00 similarity=0.3 blend=0.08` e usa se a qualidade passar de 80, senão
    `rembg` (U2Net) (`green_screen_processor.py:76-78,291-296,485`).
  - Cartão vitrine 9:16: 1080×1920, fundo `0x0A0F1A`, título 52 px e subtítulo 28 px em `segoeuib.ttf`
    (`showcase_card.py:1-6,135-175`).
- **HyperFrames:** não se aplica (pré-processamento FFmpeg antes do HyperFrames); o estúdio já faz isso no
  `editar-video`. LOCAL_GPT: tudo local.

#### Ficha: Montagem documental com acervo livre e montagem no ritmo da música
- Família: **L** + **M** · Fonte: `tools/video/{corpus_builder,clip_search,direct_clip_search}.py`, `lib/corpus.py`,
  `lib/clip_embedder.py`, `tools/video/stock_sources/*`, `tools/video/bmts_lite.py`
- Como funciona: baixa candidatos de 17 acervos (NASA, ESA, JAXA, NOAA, Arquivo Nacional dos EUA, Library of Congress,
  Archive.org, Wikimedia, Openverse, Pexels…), guarda 5 miniaturas por vídeo e indexa com CLIP ViT-B/32 (350 MB,
  150–300 ms por imagem em CPU) para busca texto→imagem offline (`lib/corpus.py:1-14`; `lib/clip_embedder.py:1-15`).
  BMTS-Lite (repositório externo `sharbvane/BMTS-Lite`, librosa) corta os clipes na batida de uma música
  (`bmts_lite.py:26-38,64-73,88-89`).
- **HyperFrames:** os clipes entram como vídeo (atenção às armadilhas de resolução e GOP da ficha HyperFrames).
- LOCAL_GPT: não pago, mas depende de rede e de licenças por acervo (não verificadas uma a uma).
- Melhor para: documentário, história, ciência espacial, "tone poem". Pior para: tema sem acervo.

#### Ficha: QA automático da execução (antes e depois do render)
- Família: transversal · Fonte: `tools/video/video_compose.py`, `tools/analysis/{composition_validator,visual_qa}.py`,
  `lib/{slideshow_risk,variation_checker,verify_scene_pacing,delivery_promise}.py`
- Antes do render:
  - `composition_validator`: arquivos existem, `out > in`, narração mais longa que o vídeo em >1 s = erro, música mais curta
    = aviso (`composition_validator.py:159-243`).
  - Risco de "slideshow" em 6 dimensões 0–5 (repetição, visual decorativo, movimento sem propósito, intenção de plano,
    excesso de tipografia, "cinema" sem estrutura); <2 forte, <3 aceitável, <4 revisar, ≥4 reprova
    (`slideshow_risk.py:6-18,61-80`). Ex.: um tipo de cena em >70% soma 2,0; >60% de cartões de texto/número vale 4,0
    (`:112-120,205-207`).
  - Variação do plano: mesmo tamanho de plano em >50% das cenas, 3 iguais seguidos, >60% de câmera parada, uma só luz,
    sem "momento herói", >30% de descrições genéricas ("stunning", "cutting-edge"…), <50% com intenção — cada violação
    soma 0,6 (`variation_checker.py:17-23,43-160`).
  - Promessa de entrega: "motion-led" exige ≥70% de cortes com movimento real e cartões animados NÃO contam como
    movimento (`delivery_promise.py:31-35,124-133`).
  - Ritmo de tela sintética: cada fala precisa de um evento visual a ±1,0 s; estouro >0,5 s e sobra >5 s reprovam
    (`verify_scene_pacing.py:87-130`).
- Depois do render (`video_compose.py:2375-2786`): ffprobe (duração <1 s, desvio >25% do alvo, resolução <320×240, sem
  áudio); 4 quadros a 10/35/65/90% com "quadro preto" = PNG <2.000 bytes; volume médio < −60 dB = mudo, pico > −0,5 dB =
  clipping; troca silenciosa de motor; legenda esperada; transcrição × roteiro. Problemas críticos → "revise"; contêiner
  inválido → "fail" (`:2741-2763`). `visual_qa` extrai quadros em 1 s, 25/50/75% e fim−1 s e mede volume em janelas de 3 s
  (`visual_qa.py:150-159,289-307`).
- Avaliação: a revisão é técnica (não julga beleza); o teste de "quadro preto" por tamanho de arquivo é frágil.

## 3. Padrões de "empresa de edição" (lado da execução)

- **Contrato único de ferramenta:** toda ferramenta declara nível, custo, determinismo, runtime (LOCAL/LOCAL_GPU/API/
  HYBRID), dependências (`cmd:`, `env:`, `python:`), skills de apoio, "melhor para/pior para" e checagem visível ao usuário
  (`tools/base_tool.py:411-478`). Toda execução vira evento no painel Backlot e pode ser servida de cache por conteúdo
  (`base_tool.py:155-245,345-408`).
- **Seletores com nota explicável:** voz, imagem e vídeo são escolhidos por pontuação ponderada, nunca "o primeiro que
  estiver disponível" (`lib/scoring.py:1-6,37-46`; `tools/audio/tts_selector.py:211-255`).
- **Motor travado na proposta:** `render_runtime` e `renderer_family` são decididos antes e não podem trocar em silêncio;
  falha vira bloqueio para o usuário decidir (`video_compose.py:26-28,1596-1624,1736-1752,1813-1841`).
- **Portões:** pré-render (promessa, slideshow, família) e revisão final obrigatória (ficha de QA).
- **Modo "atelier" (feito à mão):** composição exclusiva por vídeo, proibido importar componentes prontos (regex que
  reprova o render) e aviso se não houver `art_direction` declarada (`video_compose.py:981-1314`); o andaime só cria
  esqueleto vazio + `art-direction.md` (`scripts/scaffold_atelier_project.py:1-28`); um still por cena no meio da cena
  para o painel (`scripts/atelier_snapshots.py:96-101`).
- **Orçamento:** padrão de US$10 por projeto, aprovação acima de US$0,50 por ação e para todo provedor pago novo
  (`lib/config_model.py:35-40`, numeração do arquivo).
- **Painel Backlot:** só observa o disco (`projects/<id>/`), nunca é atualizado pelo agente; marca etapa "parada" após
  10 min sem atividade (`backlot/README.md:3-34`; `backlot/state.py:31-39`).
- **Lógica de escolha de estilo na execução:** `RENDERER_FAMILY_MAP` (8 famílias → 3 composições,
  `video_compose.py:769-778`), matriz Remotion × HyperFrames × FFmpeg (`skills/core/hyperframes.md:42-55`) e promessa de
  entrega por pipeline (`lib/delivery_promise.py:210-222`). A escolha criativa fica com o agente 07.

## 4. Comparação interna

Critérios: qualidade visual (Q), retenção (R), custo (C, menor é melhor), robustez (Rb), facilidade de portar para
HyperFrames (P). Notas 1–5 são **Avaliação** minha com base no código lido.

| Motor/estilo | Q | R | C | Rb | P | Justificativa curta |
|---|---|---|---|---|---|---|
| Ink Theater (SVG+GSAP) | 4 | 4 | 1 | 4 | 5 | Já é HyperFrames; determinístico; look único |
| Three.js world | 4 | 3 | 1 | 4 | 5 | Usa `hf-seek`; validações fortes; CDN no render |
| Personagem SVG (rig/poses) | 3 | 4 | 1 | 3 | 5 | Composição HF pronta; preview MP4 não determinístico |
| Remotion Explainer (cards/gráficos) | 3 | 3 | 1 | 3 | 3 | Bom para dados; transições pobres; fontes faltando |
| Remotion Cinematic/EndTag/Collage | 4 | 4 | 1 | 3 | 4 | Tipografia e ritmo fortes; dependem de clipes |
| Manim | 5 | 4 | 2 | 4 | 2 | Melhor para ciência; outro motor, vira clipe |
| Mermaid/D3 | 3 | 2 | 1 | 4 | 3 | Claro, mas estático/real-time; precisa animar |
| Blender world | 5 | 3 | 4 | 3 | 1 | ~2 s/quadro; GPU 6 GB |
| Animated Drawings | 3 | 3 | 3 | 2 | 1 | Docker/Linux para desenho novo |
| Vídeo de IA (Veo, Kling…) | 5 | 4 | 5 | 3 | — | Pago; vetado pela política |

**4.2 Portabilidade para HyperFrames:** roda como está — Ink Theater, Three.js world, composição de personagem SVG,
workspace gerado pelo `hyperframes_compose`; dá para portar (trocar `spring/interpolate`/`d3-transition`/`setTimeout` por
GSAP ou função do tempo) — todos os componentes do `remotion-composer`, legenda palavra a palavra, Lottie, D3,
`canvas-procedural-animation`; outro motor (entra como clipe) — Manim, Blender, Animated Drawings, FFmpeg de gravação.

## 5. Recomendações para a skill seletora

**Levar (como regra/ideia, reescrita):**
1. Ink Theater inteiro como estilo "nanquim + engenhoca" (método conceito→ação→objeto→mascote, gramática de cor, molas
   fechadas, boil por semente, boneco com mocap CMU, balão). Copiar os **dados** (12 clipes CMU, fonte OFL) é permitido;
   o **código** é AGPL (ver 5.4).
2. Portões de QA: `slideshow_risk` (6 dimensões e limiares), `variation_checker`, promessa "motion-led ≥70% com cartões
   não contando como movimento", revisão final (ffprobe + 4 quadros + volume + transcrição × roteiro com palavras de
   pontuação).
3. Tabela de áudio do `sound-design.md` + cadeia do `audio_mixer` (sidechain 0,02/9/200/500 ms, `amix normalize=0`,
   −14 LUFS para YouTube/TikTok, TP −1,5) e o `audio_energy` (offset e loop da música).
4. Armadilhas HyperFrames medidas (scale-to-cover, GOP denso, `--workers 1`, fontes seguras, sem `repeat:-1`).
5. Ritmo Manim (1 conceito/cena, 3–4 elementos, Write 1,5–2 s) e os 6 arcos narrativos para nicho científico.
6. Contrato do mundo Three.js (regiões, marcos, câmera smoothstep, folga ≥2) para nicho de lugares/fantasia.
7. Números dos componentes Remotion (Ken Burns, cartões, legenda) como referência para blocos HyperFrames.

**Adaptar:** legenda palavra a palavra e talking head para HyperFrames (o estúdio já tem); D3/Lottie com tempo do quadro;
preview de personagem só pela composição determinística; Manim/Blender entrando como clipe.

**Descartar:** todos os provedores pagos e de vídeo de IA (política); Piper como voz (o estúdio usa VoxCPM2); o espelho
`.claude/skills` (referências quebradas); a skill `acestep` (descreve RunPod e um script que não existe); `vercel-*` e
`tailwind` (web, não vídeo).

**5.4 Licença.** Raiz **AGPL-3.0** (`LICENSE:1-2`; `README.md:766-768`); sem submódulos. Usar em privado não obriga nada,
mas copiar código AGPL para as skills prende essas skills à AGPL se um dia forem distribuídas ou servidas em rede —
recomendo **levar as ideias e reescrever**. Exceções com licença própria: skills Manim **MIT** (`LICENSE.txt`); skills
ElevenLabs/Azure/Vercel/GSAP/personagem declaram **MIT** no frontmatter; fontes Patrick Hand, Playfair e Space Grotesk
**OFL 1.1**; mocap **CMU** "livre para qualquer uso"; kits Kenney **CC0**; AnimatedDrawings **MIT** (arquivado). Remotion
tem licença própria e "empresas podem precisar de licença comercial" (`.agents/skills/remotion/SKILL.md:144-146`; termos
não verificados).

**5.5 LOCAL_GPT (pago/nuvem → substituto):** narração (ElevenLabs, Azure, Google, OpenAI, HeyGen, Kling, Fish, Cartesia,
Inworld, DashScope, Doubao, MiniCut…) → VoxCPM2 no VoiceStudio; imagens (fal/FLUX, BFL, Imagen, GPT Image, Ideogram,
Recraft, Seedream, Grok, MiniMax, Atlas…) e também as locais SD/Qwen/ComfyUI → ChatGPT pela ponte `cine-studio-ai`;
música (ElevenLabs Music, Suno, Lyria, MiniCut) e SFX (ElevenLabs SFX, MiniCut) → biblioteca local ou síntese (ACE-Step
local só com autorização); vídeo de IA (Veo, Kling, Sora, Runway, Seedance, Pika, Hailuo, LTX API/Modal, Wan, HeyGen,
Higgsfield…) e avatar/lip-sync → nenhum; STT pago → faster-whisper local; 3D pago (Atlas/fal 3D) → Three.js + Kenney CC0.

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Ink Theater | G/E/C | ideias abstratas, produtividade, finanças, psicologia, infantil simples | engenhoca absurda + traço vivo | baixo | médio (autoria) | HyperFrames | sim (copiar ideia) |
| Explainer de dados | E | números, negócios, tecnologia | número grande, gráfico crescendo | baixo | baixo | Remotion→portar | portar |
| Legenda palavra a palavra | D/L | talking head, curiosidades | palavra acesa | baixo | baixo | HF (já no estúdio) | sim |
| Imagem animada + partículas | M/I | conto, história, foto de produto | Ken Burns + luz | baixo (+imagens) | baixo | portar | portar |
| Tela sintética | N | software, IA, tutorial | digitação/cursor | baixo | baixo | portar | portar |
| Trailer cinematográfico | L/D | mistério, documentário | título palavra a palavra | baixo (sem IA) | médio | portar | portar |
| Colagem explosiva | F | homenagem, lifestyle | flash + tremida | baixo | baixo | portar | portar |
| Letra/frase | D | clipe, frase motivacional | frase serifada | baixo | baixo | portar | portar |
| Manim | E | matemática, física, IA, quântica | revelação progressiva | baixo | alto | outro motor | exige Manim |
| Mermaid/D3 | E | processos, dados | diagrama se montando | baixo | médio | portar | parcial |
| Mundo Three.js | B | lugares, fantasia, abertura | voo de câmera | baixo | médio | HyperFrames | sim (reescrever) |
| Blender world | K/B | plano 3D realista | profundidade/luz | alto | alto | outro motor | exige Blender |
| Personagem SVG | C | infantil, fábula, mascote | expressão/acting | baixo | médio | HyperFrames | sim |
| Edição de gravação | L | talking head, podcast | ritmo de jump cut | baixo | baixo | FFmpeg | já no estúdio |
| Documental com acervo | L/M | espaço, história, natureza | imagem real | baixo | médio | FFmpeg/HF | parcial |

## 7. Lacunas e dúvidas

- Nada foi executado: tempos de render reais do Remotion, HyperFrames, Manim e Three.js estão "(não verificado)".
- Contradição interna sobre `useVideoConfig().durationInFrames` dentro de `Sequence` (`AnimeScene.tsx:149-155` × fades de
  saída de vários componentes).
- `springConfig`/`transitionDuration` dos temas não são usados; README promete wipe/flip/slide que o composer não tem.
- Ritmo do playbook lido de lugares diferentes: `identity.pace` no Remotion (`video_compose.py:1401`) × `motion.pace` no
  HyperFrames (`lib/hyperframes_style_bridge.py:62,97`).
- Licenças não verificadas: Remotion (termos comerciais), SadTalker/Wav2Lip/MuseTalk/CodeFormer, acervos de vídeo um a um,
  `render.ts` do beautiful-mermaid.
- Skill `beautiful-mermaid` depende de `agent-browser`, ausente no repositório; `acestep`/`video_toolkit`/`ltx2`/
  `remotion` (transições glitch/rgbSplit…) citam ferramentas de outro kit que não existem aqui.

## 8. FALTOU LER (para outro agente continuar)

Leitura interrompida por ordem do coordenador. Não estudado ou só por amostra:
- `tools/`: leitura inteira de `video/video_stitch.py`, `silence_cutter.py`, `auto_reframe.py`, `green_screen_*.py`,
  `showcase_card.py`, `video_trimmer.py`, `bmts_lite.py`; `graphics/diagram_gen.py`, `code_snippet.py`, `blender_world.py`
  + `templates/blender-world-runtime.py`, `templates/threejs_world/world-runtime.js` (linhas 1-440), `world.css`;
  `character/character_animation.py` (fora das linhas 71-108, 396-466, 580-700); `analysis/frame_sampler.py`,
  `scene_detect.py`, `transcriber.py`, `video_understand.py`, `video_analyzer.py`, `face_tracker.py`;
  `enhancement/*` (exceto perfis do `color_grade`); `tool_registry.py`, `cost_tracker.py`, `_comfyui/client.py`;
  workflows `flux2-txt2img.json`, `wan22-*.json`.
- `lib/`: inteiros `scoring.py`, `playbook_generator.py`, `source_media_review.py`, `corpus.py`, `clip_embedder.py`,
  `asset_cache.py`, `checkpoint.py`, `pipeline_loader.py`, `events.py`.
- `backlot/`: `server.py`, `state.py`, `ui/*.js`, `ui/board.css` (só amostra). `scripts/`: corpo dos 10 scripts.
- `tests/`: 206 arquivos (só amostra de 6).
- Skills técnicas: corpo das 10 `threejs-*`; `manimgl-best-practices` (rules, references, templates e 75 examples);
  `manimce-best-practices` (rules, examples, templates); `manim-composer/references/visual-techniques.md`,
  `scene-examples.md`, `templates/`; `d3-viz` (references e assets); `remotion-best-practices` (37 rules);
  `remotion/reference.md`; `ffmpeg`, `playwright-recording`, `video-understand` (+ `scripts/understand_video.py`),
  `video_toolkit`, `video-download`, `video-translate`; `tailwind-design-system`, `vercel-*`, `web-design-guidelines`;
  `skills/core/{ffmpeg,color-grading,subtitle-sync,whisperx}.md`, restante de `skills/core/{hyperframes,remotion}.md`;
  `skills/creative/{typography,data-visualization,3d-world-generation,cinematic,short-form,long-form,video-stitching,
  screen-recording,diagram-gen-usage,bg-remove-usage,upscale-usage,…}.md`.
- Skills só de `.agents` (HyperFrames oficiais, `music-to-video`, `website-to-video`, `motion-graphics`, `media-use`,
  GSAP, `threejs-world-generation`, `synthetic-screen-recording`, `3d-asset-generation`) — comparar por hash com as skills
  do estúdio de mesmo nome.
