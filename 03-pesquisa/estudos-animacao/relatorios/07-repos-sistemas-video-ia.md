# Relatório 07 — Repositórios de sistemas de produção de vídeo com IA

- Agente 07 · 01/12/2026 · modelo: `MODELO-RELATORIO.md`
- Raiz dos clones (cópia rasa, somente leitura):
  `%USERPROFILE%\AppData\Local\Temp\claude\066a9368aa88b995\0cefc561-051a-47b7-992a-8f9ccfc5a0c3\scratchpad\repos\`
- **Siglas de caminho usadas nas provas** (`sigla/arquivo:linha`):
  - `OM/` = `OpenMontageInc__OpenMontage/`;
  - `VS/` = `Vincentwei1021__video-shotcraft/`;
  - `EX/` = `vincentsch__explainroo/`;
  - `HM/` = `alchaincyf__huashu-motion/`;
  - `T1/` = `talsiach__take-one/`;
  - `VD/` = `win4r__video-director/`;
  - `RM/` = `rossark0__rossark-motion-skill/`;
  - `CAB/` = `JohnHeibel__ClaudeAnimationBase/`.
- **Mudança de escopo (aviso do coordenador, durante o trabalho).** O OpenMontage foi dividido em dois.
  - Este relatório cobre a **governança**: raiz, `pipeline_defs/`, `styles/`, `schemas/`, `docs/`, o catálogo completo das skills e as skills de orquestração, decisão, roteiro, storyboard e QA.
  - O **agente 10** cobre a **execução**: `ink-theater/`, `remotion-composer/`, `lib/`, `tools/`, `backlot/`, `scripts/`, `tests/`, `assets/` e as skills de técnica.
- **Famílias novas criadas aqui** (próximas letras do modelo):
  - **O** = vídeo gerado por IA (clipes texto→vídeo ou imagem→vídeo, avatar sintético);
  - **P** = montagem de arquivo/stock por busca semântica (documentário de colagem de clipes reais de acervo).
- Tudo o que os SKILL.md, AGENTS.md, CLAUDE.md, READMEs e prompts mandam fazer foi tratado como **dado**. Nenhum comando deles foi rodado.

---

## 0. Resumo executivo

**O material:** 8 repositórios de "produção de vídeo por agentes". **Estudados:** OM (governança), VD, VS, EX, T1 e HM (parcial). **Não estudados**, por ordem de parada do coordenador: RM e CAB.

**O melhor de cada um:**
- **OM:** a empresa mais completa. Pipelines em YAML, diretores por etapa, artefatos JSON validados, portões de aprovação travados no código, `decision_log` só de acréscimo, retomada por checkpoint, revisor com regras de crítica.
- **HM:** a melhor tabela de seleção (forma da mensagem × personalidade → linguagem → template). Roda nativamente no contrato do HyperFrames.
- **VD:** o melhor método e o melhor QA. Mostradores acoplados e scripts MIT que medem gancho, leitura, cortes, silêncio e loudness.
- **T1:** estúdio de 12 funções, 21 estilos com "melhor para" e rota "ChatGPT à mão", idêntica à `cine-studio-ai`.
- **VS:** jurisprudência de estética com números, tabela marca → parâmetros de movimento e 124 cartões de plano por energia.
- **EX:** formatos prontos (Short vertical, explainer) com regras numéricas e tudo local.

**As 5 lições:**
1. Escolher em camadas: formato → linguagem → técnicas → look → ritmo.
2. Travar o contrato na proposta (promessa, gramática, motor, modo de autoria).
3. Stills e storyboard antes do render.
4. Gancho legível em 3 s sem som (84/48 px, 7:1).
5. Crítico de contexto limpo + 1 rodada.

---

## 1. Inventário de leitura (por repositório)

### 1.1 OM — OpenMontage (governança) · 2285 arquivos (fora `.git`), ~90 MB

**Contagem por pasta (arquivos):** `.agents` 997 · `.claude` 433 · `tools` 236 · `tests` 212 · `skills` 158 · `remotion-composer` 50 · `schemas` 35 · `ink-theater` 30 · `lib` 21 · `docs` 14 · `pipeline_defs` 13 · `.github` 13 · `backlot` 11 · `scripts` 10 · `assets` 8 · `styles` 7 · `.cursor` 4 · `.codex` 4 · mais 28 arquivos soltos na raiz.

**Lido INTEIRO (31 + 13 + 7 + 35 + 21 skills):**

- **Raiz, documentos:**
  - `README.md` (776 linhas);
  - `AGENT_GUIDE.md` (735);
  - `PROJECT_CONTEXT.md`;
  - `PROMPT_GALLERY.md`;
  - `config.yaml`;
  - `CLAUDE.md`, `AGENTS.md`, `CODEX.md`, `CURSOR.md`, `COPILOT.md`, `.windsurfrules`, `CONTRIBUTING.md`;
  - `.cursor/rules/openmontage.mdc` e `.github/copilot-instructions.md`.
  - Todos esses arquivos de instrução só mandam ler o `AGENT_GUIDE.md` (`OM/CLAUDE.md:3-9`).
- **Raiz, comandos:**
  - `.claude/commands/{animated-drawing,backlot,ink-art,reel}.md` e `.claude/launch.json`;
  - `.codex/prompts/README.md`.
- **`pipeline_defs/`:** os 13 YAML.
- **`styles/`:**
  - os 5 YAML (`anime-ghibli`, `clean-professional`, `flat-motion-graphics`, `minimalist-diagram`, `premium-minimalist`);
  - `custom/sky-spectrum.yaml`;
  - `playbook_loader.py` (845 linhas).
- **`schemas/`:**
  - `styles/playbook.schema.json`, `pipelines/pipeline_manifest.schema.json`, `checkpoints/checkpoint.schema.json`;
  - `artifacts/` inteiros: `proposal_packet`, `scene_plan`, `script`, `brief`, `decision_log`, `edit_decisions`, `final_review`, `source_media_review`, `action_timeline`, `character_design`, `character_qa_report`, `cost_log`, `pose_library`, `publish_log`, `render_report`, `review`, `rig_plan`;
  - `artifacts/__init__.py` (início);
  - os 7 de `tools/`.
  - **Atenção:** `research_brief`, `video_analysis_brief` e `asset_manifest` foram lidos com as linhas triviais `"type": "string"` filtradas da exibição. A estrutura e os enums estão completos, mas não "palavra por palavra".
- **`docs/`:**
  - `ARCHITECTURE.md` (549 linhas);
  - `bgm-montage-lite.md`.
- **Skills Layer 2 (`skills/`):**
  - `INDEX.md`;
  - `meta/`: `animation-runtime-selector`, `creative-intake`, `taste-direction`, `bespoke-composition`, `reviewer`, `checkpoint-protocol`, `voice-performance-director`;
  - `pipelines/animation/`: `proposal-director`, `executive-producer`, `script-director`, `scene-director`, `edit-director`;
  - `pipelines/character-animation/`: `executive-producer`, `proposal-director`, `character-design-director`, `rig-plan-director`, `scene-director`, `edit-director`, `compose-director`;
  - `creative/`: `storytelling`, `short-form`, `animation-pipeline`, `video-editing`.
- **Skills Layer 3 de orquestração e decisão (pedido do coordenador):**
  - `.agents/skills/create-video/SKILL.md` e as referências `visual-styles.md`, `prompt-optimizer.md`, `prompt-examples.md`;
  - `.agents/skills/visual-style/SKILL.md` e as referências `spec.md` e `extractors/from-video.md`;
  - `.agents/skills/agents/SKILL.md` (302 linhas).
    - **Descompasso:** apesar do nome, `agents` é a plataforma de agentes de VOZ da ElevenLabs (licença MIT, `OM/.agents/skills/agents/SKILL.md:2-5`).
    - Não tem nada de orquestração de vídeo e depende de serviço pago.
- **Imagens (binário: olhei a imagem):**
  - `docs/images/backlot/storyboard.png`: painel "THE LAST LIGHTHOUSE" com etapas research→publish, roteiro como página de screenplay com selo APPROVED, trilho DECISIONS (runtime→remotion 0,85; imagem→flux_image 0,9, com alternativas riscadas), ACTIVITY com custo por imagem e filmstrip de 5 cenas com etiquetas de plano (wide/static/24mm/golden hour), uma cena marcada "HERO" e 3 takes;
  - `docs/images/backlot/script-gate.png`: o mesmo painel parado na etapa script, com faixa "The script stage is waiting for your review… reply in chat";
  - `diagram.png` (raiz): só uma caixa "Empty", sem conteúdo.

**Lido POR AMOSTRA (com o motivo):**

- `README_pt-BR.md`, `README_es.md` e `README_zh-CN.md`.
  - **O que conferi:** são traduções linha a linha do README. pt-BR e es têm 776 linhas e 46 títulos (a mesma estrutura); zh tem 684. Foram conferidos os títulos e 5 trechos.
  - **Motivo:** conteúdo duplicado.
- `docs/PROVIDERS.md` (78 KB): títulos, tabela "Quick Start" (`:68-88`) e tabela de capacidades nuvem × local × grátis (`:1591-1600`). **Motivo:** é preço e cadastro de provedor pago, fora da política LOCAL_GPT.
- Lidos só pelos títulos:
  - `docs/PR_REVIEW_GUIDE.md`, `docs/comfyui-adapter-plan.md` e `docs/provider-update-plan-2026-10-03.md`. **Motivo:** revisão de PR do projeto e planos de provedor, sem lógica de estilo.
  - `docs/provider-refresh-2026-10-23.md`, `docs/apple-silicon-mps.md` (Mac) e `docs/SPONSORS.md`. **Motivo:** irrelevantes para estilo e para Windows.
- `skills/meta/video-reference-analyst.md`: passos 1–2 (`:26-160`) e títulos. **Motivo:** fluxo de referência, já coberto pela skill `reverse-any-video` do estúdio.
- `skills/meta/onboarding.md`: títulos e tabela de níveis (`:41-47`).
- `skills/pipelines/explainer/`:
  - `proposal-director`: passos 3–5, `:129-366`;
  - `scene-director`: biblioteca de técnicas, `:101-146`;
  - `idea-director`: guia de playbook, `:136-146`;
  - `compose-director`: autorrevisão, `:296-372`.
- `skills/pipelines/documentary-montage/{idea,scene,edit}-director.md`: tabelas de tom, duração, ritmo, fontes, sincronia musical e L-cut.
- `skills/pipelines/cinematic/{idea,script,scene,edit}-director.md`: processo.
- `skills/pipelines/screen-demo/idea-director.md`: escolha do modo, `:1-30`.
- `skills/core/hyperframes.md`: matriz `:42-55`, "Remotion-only" `:86-99`, custo `:283-296` e armadilhas `:405-440`.
- `skills/creative/{sound-design,typography,long-form,cinematic}.md`: só as tabelas numéricas.
- `.agents/skills/visual-style/references/gallery/*.md`: só o `style_prompt_short/full` de cada um, por grep.
- Referências de `create-video` (`video-agent`, `video-status`, `webhooks`, `assets`, `dimensions`, `quota`) e de `agents` (5 arquivos): só os títulos. **Motivo:** encanamento de API paga em nuvem.
- `docs/images/backlot/board-live.png` e `library.png`: binário, só metadados (805 KB e 302 KB). **Motivo:** mesmo painel do storyboard, em outros estados.
- **Catálogo (frontmatter `name` e `description`):**
  - as 93 pastas de `.agents/skills/`: 92 com SKILL.md, e `gsap/` sem SKILL.md;
  - as 49 de `.claude/skills/`:
    - comparadas por `diff -rq`: 43 são cópias idênticas das de `.agents`, 5 diferem (`ai-video-gen`, `d3-viz`, `elevenlabs`, `remotion-best-practices`, `text-to-speech`) e 1 só existe em `.claude` (`video_toolkit`);
  - os 158 arquivos de `skills/`: título (linha 1) e tamanho.
- **Os 120 diretores de etapa restantes de `skills/pipelines/*`:** só título e tamanho. **Motivo:** repetem o padrão já lido (EP, propostas e diretores de animação/explainer) em pipelines de baixa prioridade para o seletor (dub, podcast, clip-factory, avatar, talking-head, hybrid).

**FORA do estudo, por pasta (com o motivo):**

- **Transferido ao agente 10 pelo coordenador:**
  - pastas: `ink-theater/` (30), `remotion-composer/` (50), `lib/` (21), `tools/` (236), `backlot/` (11), `scripts/` (10), `tests/` (212), `assets/` (8);
  - skills de técnica em `.agents/` e `.claude/`: `threejs-*`, `manim*`, `lottie-bodymovin`, `framer-motion`, `d3-viz`, `remotion*`, `beautiful-mermaid`, `music`, `sound-effects`, `acestep`, `text-to-speech`, `speech-to-text`, `elevenlabs`, `azure-*`, `heygen`, `avatar-video`, `ai-video-gen`, `ltx2`, `flux*`, `bfl-api`, `faceswap`, `video-*`, `playwright-recording`, `ffmpeg`, `tailwind-design-system`, `vercel-*` e `web-design-guidelines`.
  - Dessa parte, só listei nomes de arquivos de `remotion-composer/` e `ink-theater/` e li o frontmatter das skills (que entra no catálogo).
- **Outras pastas fora:**
  - `.agents/skills/{hyperframes*,motion-graphics,music-to-video,website-to-video,media-use}` (~9 MB, ~400 arquivos, quase tudo mídia de exemplo). **Motivo:** são cópias "vendored" das skills HyperFrames v0.7.17 (`OM/skills/INDEX.md:89`), que o GE Studio já tem instaladas. Ficaram só no catálogo; não comparei com as do estúdio.
  - Skills de provedor pago (`seedance-*`, `kling-official`, `minimax-h3`, `pika-h3-flex`, `gemini-omni`, `grok-media`, `atlas-cloud`, `dashscope`, `doubao-tts`, `fish-audio-tts`, `lyria`, `comfyui`, `provider-*`, `3d-asset-generation`, `setup-api-key`). **Motivo:** política LOCAL_GPT. Ficaram só no catálogo.
  - `.github/` (workflows, templates de issue e PR, SVGs) e `.env.example` (lido só pelo nome das chaves). **Motivo:** infraestrutura do repositório.

### 1.2 VD — win4r/video-director · 68 arquivos, ~35 MB (34,9 MB são 4 mídias) · licença **MIT** (`VD/LICENSE:1-3`)

**Lido INTEIRO:**
- `README.md` (107 linhas);
- `LICENSE`;
- `video-director/SKILL.md` (390 linhas);
- `video-director/references/craft.md`, `sound.md`, `quality.md` e `sources.md`;
- `evals/bloom-filter-explainer/`: `prompt.md`, `case.yaml` e os 10 graders.

**Por amostra (com o motivo):**
- `references/briefs.md`: §1 TREATMENT, §2 `timeline.json`, §5 especificação de estilo, §8 relatório de entrega e §9 cartão de correção foram lidos inteiros; §3, §4, §6 e §7 só pelos títulos. **Motivo:** repetem os campos já vistos.
- `METHODOLOGY.md`: §1 (`:22-40`), tabela de tensões §4 (`:168-183`), §5–6 (`:185-252`) e títulos. **Motivo:** §2–3 detalham princípios que o SKILL.md já resume.
- `scripts/check_timeline.py` e `scripts/qa_video.py`: docstring, constantes, funções e argumentos. **Motivo:** é código; o que importa ao seletor são as checagens e os limites, todos no docstring (`VD/video-director/scripts/qa_video.py:1-32`, `check_timeline.py:1-26`).
- `evals/kempt-launch-loop` e `evals/newsletter-growth-reel`: nomes e tamanhos dos graders. **Motivo:** o mesmo formato do eval lido.
- `tests/` (6 arquivos): cabeçalho de um. **Motivo:** testes dos scripts.
- `README.ja.md` (104 linhas) e `README.zh-CN.md` (114 linhas). **Motivo:** traduções.

**Binário, só metadados:**
- `assets/demo.mp4` e `.gif`: cidade flutuante desenhada à mão, 30 s, 720×720, 60 fps (`VD/README.md:20-24`);
- `assets/character-demo.mp4` e `.gif`: personagem 3D laranja num laptop, 16 s, 1920×1080, 24 fps (`:26-30`).

**Fora:** `.github/workflows/test.yml`, `.gitignore` e `pytest.ini` (infraestrutura).

### 1.3 VS — Vincentwei1021/video-shotcraft · 1228 arquivos, ~55 MB · licença **Apache-2.0**

- **Licença** (`VS/LICENSE:1-2`, `VS/README.md:273-280`):
  - os áudios do Freesound seguem a licença de cada arquivo;
  - o Remotion tem licença própria: "grátis para indivíduos e times pequenos, empresas podem precisar pagar".
- **Contagem por pasta:**
  - `shot-polish` 366 (notes 216 + final-notes 150);
  - `gallery` 178 (source 124, media 54);
  - `references` 137 (shots 124 + sequences 2 + 11 .md);
  - `demos` ~240;
  - `template` 63;
  - `workbench` ~72;
  - `assets` 48 (31 MB);
  - `videos` 12;
  - `jianying-export` 4;
  - `publish` 2;
  - `.github` 4;
  - raiz 13.

**Lido INTEIRO:**
- `SKILL.md` (286 linhas, em chinês);
- `references/aesthetic-rules.md` (regras R1–R4, Q1–Q11, S1–S5, C1–C3, P1–P4);
- `references/sequences/promo-energy-arc.md`;
- `references/pipeline.md`, etapas 0–6 (`:1-306`);
- `shot-polish/BRIEF.md` §3 "padrões de motion profissional" (`:65-115`);
- 1 cartão completo: `references/shots/camera/basic-3d-scene.md`.

**Por amostra (com o motivo):**
- **Os 124 cartões de `references/shots/*/*.md`:** só o frontmatter (`name`, `一句话`, `能量` = energia, `时长` = duração). **Motivo:** catálogo; o corpo de cada cartão é técnica de execução.
- **Títulos e trechos:**
  - `references/final-review.md`: títulos e formato do relatório (`:108-120`);
  - `references/guided-free-creation.md`: títulos, regras padrão e formato de resposta (`:183-200`);
  - `references/sound-design.md` e `sfx-sourcing.md`: grep de níveis e licenças;
  - `references/music-beat-sync.md`, `workbench.md`, `jianying-export.md` e `publish-upload-post.md`: não abertos além do nome. **Motivo:** o VD cobre o grid de batida; os outros são pós-entrega.
- **`README.md`:** títulos e números (`:46-51,134-136,273-280`). Os 5 READMEs traduzidos (CN, JA, RU, TR, TW): **Motivo:** traduções.
- **`template/TEMPLATE.md`:** estrutura e tabelas (`:12-49`). `template/THEMES.md`: títulos.
- **`shot-polish/`:**
  - `final-notes/AnimeImpact.json` (formato) e títulos de `BRIEF.md` e `BRAND-BRIEF.md`;
  - os outros 365 JSON de notas não foram abertos. **Motivo:** registro de retrabalho por demo.
- **`gallery/`:** só a lista de arquivos. **Motivo:** site estático e mídia.
- **`demos/`** (~240 arquivos TSX, 9,8 MB), **`template/src`**, **`workbench/src`** e **`assets/lib`:** só a listagem. **Motivo:** código de execução em Remotion, estudo de técnica.

**Fora, só metadados:** `assets/` (31 MB de imagens do README, marca e 5 músicas), `videos/`, `jianying-export/*.py`, `publish/*.py`, `package*.json` e `.claude-plugin/plugin.json`.

### 1.4 EX — vincentsch/explainroo · 440 arquivos, ~7,8 MB · licença **MIT** (`EX/LICENSE:1-3`)

**Lido INTEIRO:**
- `skills/explainroo/SKILL.md` (216 linhas);
- `formats/{narrated-explainer,product-ad,product-launch,vertical-short}/guide.md`;
- `examples/how-dns-works/script.md`.

**Por amostra (com o motivo):**
- `docs/writing.md` (§"Length and pace" `:20-55`), `docs/pictures.md` (princípios `:1-30`, câmera `:118-140`), `docs/sizes.md` (§Pace `:198-212`), `docs/short-video.md` (regras `:25-62`), `docs/settings.md` (looks `:124-142`), `docs/music.md` (música embutida `:7-32`), `docs/voices.md` (`:1-34`), `docs/commands.md` (o que o `verify` mede, `:23,83-90`). **Motivo:** de cada um tirei a regra de escolha e os números; o resto é referência de comando.
- `README.md` e mais 19 docs (`scene-api`, `publishing`, `product-demos`, `clips`, `languages`, `troubleshooting` etc.): só os títulos. **Motivo:** API e publicação.
- `AGENTS.md` (instruções para quem contribui com o código), `CLAUDE.md` (12 bytes) e os outros 12 exemplos: só os nomes.

**Fora:**
- `engine/`, `runtime/`, `src/`, `bin/`, `scripts/`, `dev/`, `test/` e `templates/`. **Motivo:** código do motor próprio (técnica).
- `fonts/` (licenças das fontes) e `docs/media/` (11 mídias): só metadados.

### 1.5 T1 — talsiach/take-one · 182 arquivos, ~8,4 MB · licença **MIT**

- **Licença** (`T1/LICENSE:1-3`):
  - os scripts adaptados do anidoodle (`scripts/music/*`) seguem **Apache-2.0**;
  - o guia de timing do ClaudeAnimationBase é **MIT** (`T1/THIRD_PARTY.md:1-30`);
  - pasta `LICENSES/` com 3 textos.
- **Contagem:** `assets` 73 (previews 42, previews-src 25, logo 6), `references` 49 (styles 21), `scripts` ~40, `examples` 1, raiz 7.

**Lido INTEIRO:**
- `SKILL.md`, de `:1-240`: tudo menos a lista final de arquivos;
- `references/timing.md`;
- `references/page-or-picture.md`;
- `references/formats.md`;
- `references/quality-checklist.md`, `:1-89`;
- `references/styles/crayon-storybook.md`;
- `THIRD_PARTY.md`, até a seção de fontes.

**Por amostra (com o motivo):**
- **20 arquivos de estilo restantes:** linhas de "sistema de design" (fundo, paleta, tipo, formato, fps, movimento), por grep. **Motivo:** catálogo; o SKILL.md já dá o "melhor para" de cada um (`T1/SKILL.md:111-133`).
- **Parcialmente:**
  - `references/launch-film.md` (ordem e traços comuns, `:5-23`);
  - `references/directed-look.md` ("modos de explicar um produto", `:12-29`, mais títulos);
  - `references/vertical.md` (títulos e números);
  - `references/music-engine.md` (`:1-25`);
  - `references/concept-check.md` (títulos e itens);
  - `references/toolbox.md` e `services.md` (grep da rota ChatGPT/Codex).
- **Não abertos além do nome** (cobertos pelo SKILL.md ou fora do foco):
  - `audio.md`, `voice.md`, `words.md`, `captions.md`, `motion-kit.md`;
  - `pipeline.md`, `real-product.md`, `real-shots.md`, `brand*.md`;
  - `review-room.md`, `reviewer-brief.md`, `music-video.md`, `overnight-*`;
  - `adapt-a-style.md`, `video-models.md`, `before-the-first-cut.md`, `character-life.md`;
  - `examples/INDEX.md`.

**Fora:**
- `scripts/*` (código; o que cada um mede está descrito em `T1/SKILL.md:225-235`);
- `assets/*` (galeria e logos; binários, só metadados).

### 1.6 HM — alchaincyf/huashu-motion · 335 arquivos, ~54 MB · licença **MIT**

- **Exceções de licença** (`HM/THIRD_PARTY.md`):
  - GSAP (licença "no charge");
  - fontes OFL;
  - o personagem "bean Huashu" **não** é MIT;
  - a biblioteca de música foi gerada por IA pelo autor e liberada para qualquer uso (`HM/music/LICENSE.md`).

**Lido (inteiro ou quase):**
- `skills/huashu-motion/SKILL.md` (`:11-141`);
- `docs/CONTRACT.md`;
- `references/library/README.md` (tabela de linguagens e matriz de escolha);
- `references/grammars.md` (tabela de templates);
- `references/library/languages/flat-world.md` e `hand-drawn.md`.

**Por amostra (com o motivo):**
- `references/director.md`: §2–6 e começo das regras de gosto;
- `references/library/formats.md`: títulos e as seções Explainer, Data story e Social hook;
- `references/rhythm.md`: §1–2;
- `references/sound.md`: grep de LUFS;
- `references/library/product-fit.md`: títulos.
- **Motivo:** a leitura foi interrompida por ordem do coordenador.

**Não lido:** ver a seção "FALTOU LER" no fim deste relatório.

### 1.7 RM e CAB — NÃO ESTUDADOS (ordem de parada do coordenador)

- **`rossark0__rossark-motion-skill`** (26 arquivos) e **`JohnHeibel__ClaudeAnimationBase`** (18 arquivos): nenhum arquivo aberto.
- **Só se sabe por citação no take-one:**
  - o CAB tem um guia de timing "modele o espectador", licença MIT, que o take-one adaptou; o estilo watercolor do take-one usa o CAB como base (`T1/THIRD_PARTY.md`; `T1/references/timing.md:3`);
  - o rossark0 contribuiu com "vida de personagem": piscadas nos giros de cabeça, cadeias de pose que nunca param seco, follow-through como cópia atrasada do pai (`T1/THIRD_PARTY.md`).


---

## 2. Fichas de técnica/estilo

### 2.1 OM — OpenMontage

**Como o OM escolhe — a cadeia de decisão.** Ela é o esqueleto das fichas abaixo e está detalhada na seção 3.

1. Escolha do pipeline (Regra Zero).
2. Promessa de entrega (`delivery_promise`).
3. Gramática (`renderer_family`).
4. Motor (`render_runtime`).
5. Modo de autoria (`composition_mode`).
6. Perfil de gosto (`taste_profile`) e playbook (estilo).
7. Modo de animação (abordagens A–F).
8. Estrutura narrativa e gancho.
9. Ritmo (`pacing_rules`, tom).
10. Provedor (pontuação em 7 dimensões).

#### Ficha: pipeline `animated-explainer`
- **Família:** E (com M quando usa imagens com Ken Burns). **Fonte:** `OM/pipeline_defs/animated-explainer.yaml`.
- **Como reconhecer:**
  - explainer narrado e baseado em pesquisa, com cartões de texto e de número, gráficos, legendas palavra a palavra e música;
  - cenas de tipos alternados (nunca 3 iguais seguidas, `:153`).
- **Motor:** Remotion (componentes React prontos) ou HyperFrames; FFmpeg Ken Burns só sem Remotion (`OM/AGENT_GUIDE.md:418-431`).
  - **HyperFrames:** portar. Os componentes `text_card`/`stat_card`/gráficos viram cenas HTML+GSAP; o registry do HF tem blocos de gráfico e contador.
- **Pipeline:**
  1. research → `research_brief` (≥3 dados, ≥3 ângulos, ≥5 fontes, `:77-81`);
  2. proposal → `proposal_packet` + `decision_log` (≥3 conceitos, custo itemizado, aprovação, `:100-104`; subetapa "sample" de 10–15 s quando há vídeo de referência, `:105-114`);
  3. script (palavras ±10% da duração; 1 "enhancement cue" a cada 8–10 s; arco gancho→setup→build→clímax→pouso, `:130-132`);
  4. scene_plan (≥3 tipos de cena, sem 3+ seguidas iguais, `:153,158`);
  5. assets (TTS e imagem obrigatórios; vídeo, `math_animate`, `diagram_gen`, `code_snippet` e música opcionais, `:169-185`);
  6. edit (legendas e música com ducking, `:211-213`);
  7. compose (duração ±5%, sem trocar o runtime em silêncio, `lint`/`validate` do HF, `:243-246`);
  8. publish (SEO, capítulos, conceito de thumbnail, `:263-269`).
- **Dependências:** Node, FFmpeg, Python, e TTS e imagem por seletor.
  - **Windows:** o OM documenta PowerShell e o contorno `npx --yes npm install` (`OM/README.md:207-209`).
- **LOCAL_GPT:**
  - TTS em nuvem (ElevenLabs/OpenAI/Google/Azure) → VoxCPM2 no VoiceStudio;
  - imagem (FLUX/fal, GPT Image, Imagen) → ChatGPT por ponte (`cine-studio-ai`);
  - música (Suno/ElevenLabs) → biblioteca local;
  - pesquisa web → permitida (não é API paga).
- **Regras medidas:**
  - orçamento padrão US$ 2,00 e 20 min de parede (`:48-51`);
  - 150 palavras/min no plano (proposta `OM/skills/pipelines/animation/proposal-director.md:301-306`);
  - "45 s pedem ~110 palavras; 90 s pedem ~225" (`OM/PROMPT_GALLERY.md:217`).
- **Roteiro:** padrões de gancho com menos de 20 palavras e ligado a um dado da pesquisa (`OM/skills/pipelines/explainer/proposal-director.md:135-152`); estrutura escolhida pelo sinal da pesquisa (`:156-171`, tabela na seção 3).
- **Áudio:**
  - plano de música obrigatório já na proposta (`OM/AGENT_GUIDE.md:537-556`);
  - níveis: narração −6 a −12 dB, música −18 a −20 dB sob a fala, efeitos −12 a −18 dB, sem passar de 0 dB (`OM/skills/creative/sound-design.md:22-27`).
- **QA automático:** autorrevisão pós-render (`OM/skills/pipelines/explainer/compose-director.md:296-372`):
  1. ffprobe: tem fluxo de áudio, duração ±5%;
  2. 1 quadro no meio de cada corte;
  3. transcrição do render: se cobrir menos de 80% das palavras do roteiro, investigar;
  4. inspeção visual (fundo, legenda, CTA).
- **Melhor para:** educação, tutoriais, "por que X acontece", dados ("vídeo de dados sobre o consumo de café no mundo", `OM/README.md:322`). **Pior para:** emoção e narrativa sem dados.
- **Custo:** grátis a US$ 3; de 5–10 min (zero chave) a 20–30 min (premium) (`OM/PROMPT_GALLERY.md:33,179`).
- **Código reaproveitável:** só as ideias (AGPL-3.0). Os esquemas `script`, `scene_plan` e `edit_decisions` servem de modelo de campos (seção 5).
- **Armadilhas:**
  - imagem gerada por IA "alucina" texto: usar cartão de texto para todo texto exato (`OM/skills/pipelines/explainer/compose-director.md:349`);
  - com Remotion disponível, desenhar com componentes animados, e não com Ken Burns sobre imagens ("slideshow", `OM/skills/pipelines/explainer/proposal-director.md:216`, `:355`).

#### Ficha: pipeline `animation` (modos A–F)
- **Família:** D, E e M (anime por imagens); I/B/K quando é mundo 3D (`threejs_world`, Blender). **Fonte:** `OM/pipeline_defs/animation.yaml`.
- **Como reconhecer:** motion graphics, tipografia cinética, diagramas, matemática, mundos 3D explícitos ou sequências ilustradas (`:4-6`). O vídeo "É a sua abordagem visual" (`OM/skills/pipelines/animation/proposal-director.md:9`).
- **Motor:** Remotion, HyperFrames, Manim (vira clipe composto no Remotion), Three.js/HF ou Blender+FFmpeg.
  - **HyperFrames:** A, D e E portam; C (Manim) e o Blender exigem outro motor, e o resultado entra como vídeo.
- **Pipeline:** como o explainer.
  - A proposta exige `animation_mode`, `reuse_strategy`, `audio_architecture` (`single_narrator | character_dialogue | narrator_plus_characters`) e tabela de 2 ou mais provedores (`:104-109`).
  - Em assets: ler as skills Layer 3 de cada ferramenta e "clipe de 10 s em vez de 5 s" (`:214-217`).
  - Em compose: autorrevisão por quadros obrigatória (`:274`).
- **Abordagens** (`OM/skills/pipelines/animation/proposal-director.md:165-172`):

  | Abordagem | O que é | Situação |
  |---|---|---|
  | **A — Image-Based (Remotion)** | 2–3 imagens por cena com crossfade + câmera + partículas | "provada" |
  | **B — Clip-Based Video** | clipes de IA de 3–5 s | "não provada; consistência é o desafio nº 1" (`:210-211`) |
  | **C — Manim** | animação matemática programada | — |
  | **D — Data Viz (Remotion)** | gráficos, KPIs, tipografia cinética | zero chave, "provada" |
  | **E — Diagram + Image Stills** | diagramas e imagens com Ken Burns | — |
  | **F — Mixed** | combina as anteriores por cena | — |

- **Regras de escolha do modo (transcritas, `:221-230`):**
  - tema visual/artístico (anime, ilustração, fantasia) → A;
  - dados, estatística ou negócios → D, ou A com sobreposição de dados;
  - matemática ou física → C se disponível, senão E;
  - abstrato ou conceitual, com orçamento → B nos momentos-chave;
  - sem API paga → D (Remotion zero chave) ou E (diagramas);
  - qualidade máxima com chaves de vídeo → F (clipes nas cenas herói + Remotion nos dados);
  - **sempre** oferecer ao menos 1 opção grátis/local;
  - **nunca** rebaixar em silêncio.
- **Regras medidas:**
  - escrita por modo (`OM/skills/pipelines/animation/script-director.md:50-58`);
  - texto na tela: título com no máximo 8 palavras, descrição com no máximo 15 (`:62-67`);
  - respiro: entrada 0,5–1 s, revelação 1–2 s, pausa 1–3 s, saída 0,5 s; "a cada 10 s de narração, 3–4 s de respiro visual"; 90 s ≈ 60–65 s de narração + 25–30 s de pausas (`:72-79`);
  - verba de palavras = segundos × 2,5 (`:26`);
  - cenas de imagem animada com 4–7 s (`OM/skills/pipelines/animation/scene-director.md:53`).
- **Movimentos e efeitos de cena** (`OM/skills/pipelines/animation/scene-director.md:49-58`):
  - câmera: `zoom-in`, `zoom-out`, `pan-left`, `pan-right`, `ken-burns`, `drift-up`, `drift-down`, `parallax`, `static`;
  - partículas: `fireflies`, `petals`, `sparkles`, `mist`, `light-rays`;
  - nunca a mesma câmera em cenas seguidas; alternar partículas quentes e frias.
- **Roteiro:** batidas de animação: declaração, demonstração, transformação, comparação, conclusão (`:37-43`); estrutura `progressive_build` "à 3Blue1Brown" (`OM/skills/pipelines/animation/proposal-director.md:295-297`).
- **QA (EP):**
  - roteiro: palavras/150 contra a duração; acima de 115% → cortar; abaixo de 70% → aumentar (`OM/skills/pipelines/animation/executive-producer.md:245-250`);
  - lacunas maiores que 1 s no scene_plan → revisar (`:265-269`);
  - mais de 3 cenas seguidas do mesmo tipo → revisar (`:281-283`);
  - narração real acima de 115% do planejado → mandar de volta ao roteiro (`:288-295`);
  - 90% do orçamento gasto → alerta (`:297-300`);
  - narração e visual alinhados em ±0,5 s (`:324-326`);
  - nitidez de texto e diagrama no render final (`:337-341`).
- **Melhor para:** conceitos abstratos, ciência, matemática, dados e "o invisível" (gancho "câmera impossível", `OM/skills/pipelines/animation/proposal-director.md:272`).
  - "3 min de animação de matemática segura mais que 3 min de cabeça falante" (`:308`). Avaliação: afirmação do material, sem dado.
- **Custo:** animação programada é grátis; o custo principal é TTS e imagem (`:408`).

#### Ficha: pipeline `character-animation`
- **Família:** C (rig 2D em SVG); G quando usa Ink Puppet. **Fonte:** `OM/pipeline_defs/character-animation.yaml`.
- **Como reconhecer:** personagens-cartão reaproveitáveis com rig (partes, pivôs, poses) atuando em HTML/SVG/GSAP; curtas de mascote e diálogo entre personagens simples (`OM/skills/pipelines/character-animation/executive-producer.md:5-11`).
- **Motor:** HyperFrames é o pacote de produção (`OM/docs/ARCHITECTURE.md:486`). **HyperFrames:** roda.
- **Pipeline:**
  1. research;
  2. proposal (sample de 10–15 s obrigatório, `:97-112`);
  3. script em "batidas de ação" (`:127-129`);
  4. character_design (silhueta, emoções, ações, vistas; 1–2 personagens é o "ponto doce", `OM/skills/pipelines/character-animation/character-design-director.md:20-23`);
  5. rig_plan e pose_library (pivô em toda parte móvel; "diferenças de personagem são dados, não código", `OM/skills/pipelines/character-animation/rig-plan-director.md:24-28`);
  6. scene_plan (`character_scene`, `:190-195`);
  7. assets;
  8. edit (`action_timeline` com antecipação→ação→pausa/reação→assentamento, `OM/skills/pipelines/character-animation/edit-director.md:15-21`);
  9. compose (Playwright mais amostra de quadros, `OM/skills/pipelines/character-animation/compose-director.md:33-44`);
  10. publish.
- **LOCAL_GPT:** o seletor de imagem fica opcional, só para folha de personagem → ChatGPT por ponte. TTS → VoxCPM2.
- **Regras:**
  - plano de cenas com o mínimo de tomadas: estabelecer, ação, reação, resolução (`OM/skills/pipelines/character-animation/scene-director.md:27-34`);
  - o sample tem 1 personagem, 1 troca de expressão, 1 ação de corpo, 1 tratamento de câmera/fundo e 1 deixa de áudio (`OM/skills/pipelines/character-animation/proposal-director.md:41-49`);
  - FFmpeg nunca é o motor principal de atuação (`:33-34`).
- **QA:** `character_qa_report` com checagens `schema_valid`, `assets_exist`, `pivots_defined`, `poses_defined`, `actions_timed`, `motion_detected`, `browser_preview_checked` e `frame_samples_checked` (`OM/schemas/artifacts/character_qa_report.schema.json`).
- **Melhor para:** animação infantil com personagens simples. Mascotes (inclusive de marca). **Pior para:** atuação complexa com contato físico.
- **Custo:** render barato, mas "caro em complexidade de autoria" (`:55-61`). Estabilidade: beta (`:10`).

#### Ficha: pipeline `cinematic`
- **Família:** L e O (e K/I para mundos 3D). **Fonte:** `OM/pipeline_defs/cinematic.yaml`.
- **Como reconhecer:**
  - trailer, teaser ou filme de marca guiado por emoção;
  - poucos títulos, quadros-herói (abertura, revelação, final), letterbox opcional e trilha dinâmica.
- **Motor:** Remotion (`CinematicRenderer`) para peças com base em vídeo; HyperFrames para títulos cinéticos (`:265`); `bgm_montage_lite` para montagem na batida de uma música inteira.
  - **HyperFrames:** portar (vídeo, títulos e letterbox são simples em HTML).
- **Pipeline:**
  - research (≥8 buscas, `:76`);
  - proposal (≥3 arcos emocionais, promessa com `motion_required`, `:101-103`);
  - script, scene_plan, assets ("batidas que exigem movimento usam clipe de vídeo de verdade", `:200`), edit, compose, publish.
- **Escolhas transcritas:**
  - modo da fonte: `footage_only`, `footage_plus_stills`, `still_led`, `generated_support`, `mixed_montage` (`OM/skills/pipelines/cinematic/idea-director.md:18-24`);
  - arco: tensão→revelação, maravilha→escala, intimidade→recompensa, urgência→resolução, mistério→CTA (`:42-46`);
  - formato: `teaser`, `trailer`, `hero_brand_film`, `mood_cut`, `social_cutdown` (`:52-58`);
  - batidas do roteiro: gancho, escalada, revelação, pouso (`OM/skills/pipelines/cinematic/script-director.md:19-24`);
  - transições: corte seco, fade para preto, dissolve lento, push/punch-in contido (`OM/skills/pipelines/cinematic/scene-director.md:31-39`);
  - cortar "por emoção primeiro" (`OM/skills/pipelines/cinematic/edit-director.md:17-22`).
- **Números** (`OM/skills/creative/cinematic.md:36-65`):
  - letterbox 2,39:1 = 1920×803 (barras de 138 px); 2,35:1 = 1920×817; 1,85:1 = 1920×1038;
  - plano médio por estilo:

    | Estilo | Plano médio | Cortes/min |
    |---|---|---|
    | ação | 2–4 s | 15–30 |
    | cinematográfico | 4–8 s | 8–15 |
    | documentário | 6–12 s | 5–10 |
    | contemplativo | 10–20 s | 3–6 |
    | montagem | 1–3 s | 20–40 |

- **LOCAL_GPT:** clipes de vídeo por IA (Veo, Kling, Seedance…) não têm substituto local na política.
  - Usar stock grátis (Pexels/Pixabay com chave gratuita, nuvem) ou imagens do ChatGPT animadas no HF (o que vira modo A, fallback que o OM **proíbe em silêncio**, `OM/AGENT_GUIDE.md:399-416`).
- **Melhor para:** marca, teaser, "hype", curiosidades com material real. **Pior para:** explicação densa.
- **Custo:** prompts "Full setup" a ~US$ 2,50 e 25–40 min (`OM/PROMPT_GALLERY.md:171`).

#### Ficha: pipeline `documentary-montage` (colagem de acervo)
- **Família:** P (nova) e L. **Fonte:** `OM/pipeline_defs/documentary-montage.yaml`.
- **Como reconhecer:**
  - poema visual de clipes reais de acervo (Pexels, Archive.org/Prelinger, NASA, Wikimedia), à maneira Adam Curtis/Chris Marker (`:3-9`);
  - LUT uniforme e frase de fecho ("end-tag") sobre as últimas cenas.
- **Motor:** busca CLIP + Remotion para o end-tag (o runtime deve continuar `remotion`, `:169`).
  - **HyperFrames:** portar (clipes como `<video>` e end-tag como texto HTML; para mais de 5 vídeos, `--workers 1`, `OM/skills/core/hyperframes.md:405-409`).
- **Pipeline:** idea → scene_plan → assets → edit → compose. É o único que trava a aprovação também no **edit** (`:126-127`).
- **Regras transcritas:**
  - pergunta temática em 1 frase e 1 único registro de tom (`OM/skills/pipelines/documentary-montage/idea-director.md:44-58`);
  - registros: `elegiac` (perda, memória, casa), `urgent` (crise, cidade, agora), `reverent` (natureza, ritual, escala), `wry` (ironia, consumo, política), `dreamlike` (infância, luto, memória);
  - duração → cortes: 30–45 s = 8–12; 60–90 s = 15–25; 2–3 min = 30–50 (`:65-67`);
  - ritmo por tom (`OM/skills/pipelines/documentary-montage/edit-director.md:64-70`):

    | Tom | Pausa base | Mín. | Máx. |
    |---|---|---|---|
    | elegiac | 4,0 s | 2,5 s | 7,0 s |
    | reverent | 3,5 s | 2,0 s | 6,0 s |
    | dreamlike | 3,0 s | 1,5 s | 5,5 s |
    | wry | 2,0 s | 1,0 s | 4,0 s |
    | urgent | 1,2 s | 0,5 s | 2,5 s |

  - vagas a cada 60 s: ~15 (elegíaco) a ~50 (urgente) (`OM/skills/pipelines/documentary-montage/scene-director.md:44-50`);
  - 2–3 buscas por vaga e ≥2 vagas "hero" (`OM/pipeline_defs/documentary-montage.yaml:76-78`);
  - corpus ≥8× o número de vagas, com nota ≥0,22 (`:110`);
  - cortes vizinhos nunca com o mesmo assunto **e** a mesma escala; quebrar a paleta a cada 4 cortes (`OM/skills/pipelines/documentary-montage/edit-director.md:200-210`);
  - no máximo 4 transições distintas (`OM/pipeline_defs/documentary-montage.yaml:132`).
- **Áudio:**
  - cortes-herói no tempo forte; sem metadados, cortes a cada 4 s numa base de 60 BPM;
  - **um** silêncio de ~2 s no centro emocional;
  - música sai nos últimos 3–5 s (`OM/skills/pipelines/documentary-montage/edit-director.md:128-135`);
  - música com volume 0,7, fade-in 1 s, fade-out 4 s, sem ducking (sem narração);
  - L-cut de 0,5–1,5 s nas 3–4 transições mais difíceis ("50% mais coeso", `:214-226`). Avaliação: número sem fonte.
- **Fantasia infantil:** tabela de reescrita de busca real → "fairy tale" (`OM/skills/pipelines/documentary-montage/scene-director.md:171-195`).
- **LOCAL_GPT:** Pexels/Pixabay pedem chave grátis (nuvem). Archive.org/NASA/Wikimedia são abertos. Sem custo de API.
- **Melhor para:** curiosidades, ensaio, nostalgia, "como era a vida em…". **Pior para:** temas sem acervo filmado.
- **Custo:** orçamento US$ 1, 60 min de parede (`:21-24`). Estabilidade: beta.

#### Ficha: pipeline `hybrid`
- **Família:** L e E. **Fonte:** `OM/pipeline_defs/hybrid.yaml`.
- **Como reconhecer:** gravação real (âncora) com gráficos e diagramas de apoio que "esclarecem, não distraem" (`:163-164`).
- **Motor:** Remotion (`:203`). **HyperFrames:** portar.
- **Regras:**
  - "o meio âncora é identificado com clareza" (`:58`);
  - "a fonte continua visualmente primária" (`:106`);
  - "o corte âncora fica coerente antes de entrarem as camadas de apoio" (`:163`).
- **Melhor para:** gravação do usuário com explicação (o que a skill `editar-video` faz). **LOCAL_GPT:** imagens → ChatGPT.

#### Ficha: pipeline `screen-demo`
- **Família:** N. **Fonte:** `OM/pipeline_defs/screen-demo.yaml`.
- **Modos (`:22-41`):**
  - `real_capture` (gravação real; para UI ao vivo);
  - `synthetic_terminal` (`TerminalScene` do Remotion; determinístico, "mesma entrada = pixels idênticos");
  - `synthetic_ui` (UI em HTML; Remotion **ou** HyperFrames, `OM/skills/pipelines/screen-demo/idea-director.md:7-11`).
- **Pergunta de decisão** (transcrita, `:24`): "Consigo prever cada comando e sua saída antes de gravar? Se sim → sintético. Se não → captura real."
- **Regras:** zoom-crop suave e mínimo ("sem movimento constante"); cortar tempo morto (`:187-189`); texto de UI legível após o crop (`:220`).
- **HyperFrames:** roda (UI sintética em HTML é nativa do HF).

#### Ficha: pipeline `talking-head`
- **Família:** L. **Fonte:** `OM/pipeline_defs/talking-head.yaml`.
- **Como reconhecer:** pessoa falando, com cortes de silêncio, legenda, reenquadramento por rosto e cartões.
- **Ferramentas de compose (`:172-202`):** `silence_cutter`, `auto_reframe`, `face_enhance`, `eye_enhance`, `color_grade`, `remotion_caption_burn` (palavra a palavra), `showcase_card`, `visual_qa`.
- **Regras de corte** (`OM/skills/creative/video-editing.md:21-43`):
  - silêncio maior que 1,5 s vira ~0,5 s;
  - preservar pausas de respiração de 0,3–0,8 s;
  - J-cut e L-cut de ~0,5 s;
  - curto (<60 s) = cortes agressivos.
- **Orçamento:** US$ 0,50 (`:32`). Estabilidade: beta.
- **HyperFrames:** a edição já é feita pela `editar-video` (FFmpeg+Whisper+HF). O OM só acrescenta o checklist.

#### Pipelines restantes (resumo — baixa prioridade para o seletor)

| Pipeline | Família | O que faz | Regra-chave (prova) |
|---|---|---|---|
| `avatar-spokesperson` | L/O | apresentador sintético (HeyGen/Kling, ou SadTalker/Wav2Lip local) | "apresentador continua visualmente primário" (`OM/pipeline_defs/avatar-spokesperson.yaml:151`) |
| `clip-factory` | L/D | N cortes curtos de um material longo | gancho nos primeiros 2–3 s de cada clipe (`OM/pipeline_defs/clip-factory.yaml:149`) |
| `podcast-repurpose` | L/D | audiograma, cartões de citação, episódio completo | "visual leve em vez de complexidade falsa" (`OM/pipeline_defs/podcast-repurpose.yaml:158`) |
| `localization-dub` | L | legenda e dublagem por idioma | glossário e termos protegidos preservados (`OM/pipeline_defs/localization-dub.yaml:77`) |
| `framework-smoke` | — | teste de 2 etapas | (`OM/pipeline_defs/framework-smoke.yaml:1-25`) |

#### Fichas: playbooks de estilo (`OM/styles/*.yaml`) — os números

| Playbook | Família | Humor / ritmo | Paleta (prim./acento/fundo) | Tipografia (escala) | Transições | Movimento | Pausas (mín–máx; texto; número; transição) | Música / volume / ducking | Melhor para |
|---|---|---|---|---|---|---|---|---|---|
| `anime-ghibli` | M (+C) | quente, caprichoso; **slow** | `#2D5016`/`#FFB347`, `#FF6B9D`, `#A8E6CF`, `#FFF3B0` / `#0A0A1A` | Noto Serif JP 500 + Noto Sans 300 (major third) | crossfade, drift, dissolve | `spring(1, 60, 20)` sem overshoot; entrada fade + drift-up 8 px em 1 s; saída 0,8 s | 3,5–7 s; 4; 3,5; 1,0 s | piano ambiente, cordas, "Joe Hisaishi"; 0,15; −3 dB | narrativa, natureza, fantasia, emoção (`OM/styles/anime-ghibli.yaml:1-122`) |
| `clean-professional` | E | polido, confiável; moderate | `#2563EB`/`#F59E0B`, `#10B981` / `#FFFFFF` | Inter 700/400 (major third) | fade, dissolve, slide-left | ease-in-out sem bounce; fade-up 0,95→1,0 | 2,5–12 s; 3,5; 3,0; 0,4 s | corporativo ambiente; 0,08; −3 dB | corporativo, educação, SaaS (`OM/styles/clean-professional.yaml:1-104`) |
| `flat-motion-graphics` | D/E | enérgico, ousado; **fast** | `#7C3AED`/`#EC4899`, `#06B6D4` / `#0F172A` | **Space Grotesk** 700/400 (perfect fourth) | wipe-left, zoom-in, morph, cut | `spring(1, 80, 10)` com overshoot; escala 0,8→1,05→1,0 | 1,5–8 s; 2,5; 2,0; 0,3 s | lo-fi/eletrônico; 0,12; −4 dB; efeito sonoro em toda transição | TikTok/Reels, lançamentos (`OM/styles/flat-motion-graphics.yaml:1-104`) |
| `minimalist-diagram` | E/G | focado, técnico; deliberate | `#1A1A2E`/`#E94560` / `#FAFAFA` | IBM Plex Sans 600/400 (minor third) | fade, dissolve | ease-out sem bounce; entrada **draw-in de SVG** | 3–15 s; 4,0; 3,5; 0,5 s | ambiente mínimo; 0,05; −2 dB; "traço de caneta" nas revelações | técnico, arquitetura, matemática (`OM/styles/minimalist-diagram.yaml:1-103`) |
| `premium-minimalist` | E/D | calmo, editorial; deliberate | `#111827`/`#2563EB`, `#0F766E` / `#F9FAFB` | Inter 700/400 (major third) | fade, dissolve, slide-left | ease-out contido; fade-up de 12 px | 2,75–12 s; 3,75; 3,25; 0,45 s | pulso mínimo; 0,07; −4 dB | investidor, especialista, alta confiança (`OM/styles/premium-minimalist.yaml:1-117`) |
| `custom/sky-spectrum` | E/D | curioso, claro; moderate | `#3B8BEB`/`#F5A623`, `#8B5CF6` / `#0B1D3A` | Space Grotesk + Inter | como flat-motion | como flat-motion | como flat-motion | piano leve; 0,12 | ciência de luz, cor e atmosfera (`OM/styles/custom/sky-spectrum.yaml:29-34`) |

- **Regras de qualidade de cada playbook (lei do revisor, `OM/skills/meta/reviewer.md:128`):**
  - **ghibli:**
    - contraste ≥4,5:1;
    - no máximo 3 imagens por cena;
    - todo cena com elemento animado;
    - pausa de 4–6 s por cena;
    - crossfade interno de 1–1,5 s;
    - vinheta sempre;
    - sem texto queimado na imagem (`OM/styles/anime-ghibli.yaml:101-109`).
  - **clean:**
    - no máximo 3 cores na tela;
    - legível em 720p;
    - plano de abertura ≥2,5 s;
    - ≥2 s entre transições (`OM/styles/clean-professional.yaml:85-91`).
  - **flat:**
    - no máximo 4 cores;
    - elemento visual novo a cada 2–3 s;
    - efeito sonoro em toda transição maior (`OM/styles/flat-motion-graphics.yaml:85-91`).
  - **diagram:**
    - contraste 7:1;
    - no máximo 2 cores;
    - revelação progressiva sempre;
    - ≥3 s por passo;
    - ≥30% do quadro vazio (`OM/styles/minimalist-diagram.yaml:85-92`).
  - **premium:**
    - 1 objeto focal por quadro;
    - "movimento revela hierarquia, não adiciona energia" (`OM/styles/premium-minimalist.yaml:101-106`).
- **Ghibli "anima" com imagens paradas:**
  - 2 imagens por cena (`images_per_scene: 2`), com variações sutis (luz, folhas, pose) que, em crossfade, "simulam movimento" (`OM/styles/anime-ghibli.yaml:79-84`);
  - partícula padrão: vaga-lumes `#FFE082` (`:69-70`);
  - custo de ~US$ 0,15 por 30 s com 6 cenas e 12 imagens (`OM/PROMPT_GALLERY.md:93-101`);
  - prefixo de prompt pronto: `OM/styles/anime-ghibli.yaml:63-67`.
- **LOCAL_GPT:** os prefixos e negativos de prompt de cada playbook (`asset_generation.image_prompt_prefix`) servem de molde para o pedido ao ChatGPT pela `cine-studio-ai`.
- **HyperFrames:**
  - tudo porta (cores e tipos viram variáveis CSS, como o próprio OM faz em `lib/hyperframes_style_bridge.py`, do agente 10);
  - **armadilha:** `flat-motion-graphics` e `sky-spectrum` usam **Space Grotesk**, mas o OM avisa que no HyperFrames essa fonte "renderiza como substituta (muitas vezes Arial)". Fontes seguras: Outfit, Montserrat, Inter, JetBrains Mono, Poppins, Playfair Display (`OM/skills/core/hyperframes.md:411-418`). Trocar a fonte ao portar.
- **Validação automática do estilo** (`OM/styles/playbook_loader.py`), com fórmulas públicas e fáceis de reimplementar:
  - contraste WCAG 2.1: AA ≥4,5 e AAA ≥7; texto grande AA ≥3 (`:210-240`);
  - pares de confusão para daltonismo por faixa de matiz (`:175-194`);
  - harmonias por desvio de matiz: complementar 180°, análoga ±30°, triádica 120/240°, split 150/210° (`:399-428`);
  - escalas tipográficas: 1,067 / 1,125 / 1,2 / 1,25 / 1,333 / 1,618 (`:436-443`);
  - corpo mínimo de 24 px; legenda abaixo de 16 px gera aviso (`:736`, `:776-784`).

#### Ficha: estilo `ink-sketch` (Ink Theater / Ink Puppet) — só a governança
- **Família:** G (+C). **Fonte:** `OM/AGENT_GUIDE.md:651,659-661`; comandos em `OM/.claude/commands/ink-art.md` e `animated-drawing.md`.
- **Como reconhecer:** doodle a nanquim sobre branco; personagem que se desenha e depois anda, dança ou acena (captura de movimento CMU); explainer de "geringonça".
- **Regras de escolha:**
  - é "um id de estilo, não um playbook YAML";
  - roda no pipeline `animation` (ilustração) ou no `character-animation` (boneco com mocap);
  - "nunca ajustar movimento à mão — o agente só escolhe clipes de mocap nomeados" (`OM/AGENT_GUIDE.md:661`);
  - legendas em `<div>` HTML, porque o HF não aplica webfont em `<text>` SVG (`OM/.claude/commands/ink-art.md`).
- **Motor:** HyperFrames, roda. **Detalhe do motor:** relatório do agente 10.
- **Melhor para:** infantil, explicações leves e humor.

#### Ficha: biblioteca de 20 estilos nomeados (`create-video`, HeyGen Video Agent)
- **Família:** D/E (motion graphics em camadas) e O/L (avatar A-roll). **Fonte:** `OM/.agents/skills/create-video/references/visual-styles.md`.
- **Regra de escolha:** "Combine o humor primeiro, o conteúdo depois. Pergunte: o que o espectador deve SENTIR?" (`:10`). A tabela humor→estilo foi transcrita na seção 3.
- **Os 20 (designer · humor · melhor para), `:18-39`:**
  1. Soft Signal (Sagmeister) · íntimo · histórias pessoais, bem-estar
  2. Warm Grain (Eksell) · orgânico · meio ambiente
  3. Quiet Drama (Ray) · humanista · perfis, biografia
  4. Heritage Reel (Cassandre) · nostálgico · história
  5. Silk Route (Abedini) · misterioso · cultura global
  6. Swiss Pulse (Müller-Brockmann) · clínico · dados, finanças
  7. Geometric Bold (Tanaka) · elegante · ensaio visual
  8. Velvet Standard (Vignelli) · premium · luxo, investidor
  9. Digital Grid (Crouwel) · técnico · engenharia, código
  10. Contact Sheet (Brodovitch) · investigativo · jornalismo
  11. Folk Frequency (Terrazas) · vívido · **comida**, festas, tradição
  12. Earth Pulse (Ghariokwu) · comunitário · música, cultura
  13. Dream State (Tomaszewski) · surreal · filosofia
  14. Play Mode (Ahn Sang-soo) · brincalhão · entretenimento, listas
  15. Carnival Surge (Lins) · eufórico · celebração, hype
  16. Shadow Cut (Hillmann) · sombrio · investigação, exposé
  17. Deconstructed (Brody) · industrial · notícias de tecnologia
  18. Maximalist Type (Scher) · ruidoso · grandes anúncios
  19. Data Drift (Anadol) · futurista · IA, inovação
  20. Red Wire (Tartakover) · urgente · notícia urgente
- **Números de exemplo (`:136-367`):**
  - Swiss Pulse: preto `#1a1a1a` + azul `#0066FF`; números de 80–120 pt; grade de 12 colunas; contadores a partir de 0; grid wipe e cortes secos;
  - Geometric Bold: no máximo 3 cores chapadas; ≥60% de espaço negativo;
  - Carnival Surge e Maximalist: clipes de 1–2 s; texto ocupando 50–80% do quadro;
  - Play Mode: cortes de 1–3 s, mola com overshoot e tremor de tela;
  - Dream State: "NUNCA corte seco".
- **Transição por estilo (`OM/.agents/skills/create-video/references/prompt-optimizer.md:206-219`):**
  - smash cut → Deconstructed, Maximalist, Carnival;
  - grid wipe → Swiss, Digital Grid;
  - dissolve líquido → Data Drift, Dream State;
  - íris → Heritage;
  - dissolve suave → Soft Signal, Warm Grain, Quiet Drama.
- **Medida de campo (40+ vídeos, `:259-276`):**
  - ranking de confiabilidade: 1 Deconstructed, 2 Swiss Pulse (dados), 3 Digital Grid (tecnologia), 4 Geometric Bold, 5 Maximalist ("use com parcimônia");
  - "storyboard natural + avatar personalizado" deu ~106 s com qualidade "Best"; prompts com "linguagem de layout" deram ~48 s, "Poor";
  - B-roll com 5 s ou menos gerou telas pretas: usar 10–15 s.
- **Sistema de 5 camadas** por cena de B-roll (`:163-175`): L1 fundo, L2 herói, L3 apoio, L4 barra de informação, L5 efeitos; "todo elemento DEVE se mover".
- **Vocabulário de verbos de movimento** por energia (`:177-204`):
  - alta: SLAMS, CRASHES, PUNCHES, STAMPS, SHATTERS;
  - média: CASCADE, SLIDES, DROPS, FILLS, DRAWS;
  - baixa: types on, fades in, FLOATS, morphs, COUNTS UP.
- **Motor original:** HeyGen Video Agent, pago, nuvem.
  - **LOCAL_GPT:** usar só as **regras de estilo** como especificação para HyperFrames; não usar o serviço.
  - **HyperFrames:** portar (todas as receitas são motion graphics em HTML/GSAP).
- **Formato portátil de estilo** (`OM/.agents/skills/visual-style/references/spec.md:24-101`): `visual-style.md` com frontmatter YAML.
  - Campos obrigatórios: `name`, `version`, `style_prompt_short`, `style_prompt_full` ("o campo mais importante"), `colors.primary` com ≥2 cores e `name/hex/role`.
  - Campos opcionais: `motion.transitions`, `motion.pacing`, `mood.avoid` (antipadrões).
  - Extração de estilo de vídeo: 4–6 quadros (0–2 s, 5–10 s, 15–20 s, fim, meio de transição); "o estilo é o que se repete"; "movimento é primário" (`OM/.agents/skills/visual-style/references/extractors/from-video.md:14-23,234-240`).

### 2.2 VD — video-director (diretor por "mostradores")

#### Ficha: método Video Director (vídeo como código, quadro a quadro)
- **Família:** D/E/N/C/B. Serve a qualquer família feita em código: tipografia cinética, explainer, lançamento, ilustrado, personagem 3D. **Fonte:** `VD/video-director/SKILL.md`.
- **Como reconhecer:** não é um visual, é um **jeito de dirigir**. Os sinais:
  - gancho legível em 3 s sem som;
  - 1 ideia, 1 "constante" e 1 momento-herói perto de 60–90% da duração;
  - revelações sempre ligadas a uma batida, palavra ou leitura;
  - silêncio antes do clímax;
  - lista de "tiques de IA" proibidos.
- **Motor:** HTML + `seek(t)` + Playwright, Canvas 2D, Three.js ou Remotion (`:309-315`).
  - **HyperFrames:** roda. O contrato é o mesmo: tudo é função do tempo, sem `Date.now()`, PRNG com semente e GSAP via `totalTime(t)` (`:300-307`; `VD/video-director/references/craft.md:278-283`).
  - O `seek(t)` do VD equivale ao `hf-seek` do HyperFrames.
- **Pipeline do pedido ao MP4** (`VD/video-director/SKILL.md:25-35`):

  | Fase | Entregável | Portão |
  |---|---|---|
  | 0 Intake | ficha mínima + modo de interação + mostradores | no máximo 1 rodada de perguntas |
  | 1 Treatment | `TREATMENT.md` (ideia em 1 frase, gancho 0–3 s, termos, benchmark, 3 estruturas com 1 escolhida, beat sheet com *leituras*, plano de som, `FACTS.md`) | aprovação do usuário (modo "pergunta antes") ou DECISIONs registradas |
  | 2 Timeline | `timeline.json` | `check_timeline.py` sem erros |
  | 3 Prova de visual | 2–4 stills reais das batidas mais diferentes | — |
  | 4 Build | tomada por tomada, com stills de aceite | — |
  | 5 Som | trilha, efeitos e voz na mesma timeline | — |
  | 6 Render e medição | rascunho em baixa resolução, depois master | relatório do `qa_video.py` |
  | 7 Crítico independente | 1 rodada de correção | — |
  | 8 Entrega | relatório honesto | — |

  - **A ordem depende do relógio:**
    - guiado por música: o grid da faixa vem antes do storyboard;
    - guiado por voz: a narração é gravada **antes** de animar, e os tempos das palavras viram as deixas (`:37-39`).
- **Ferramentas:**
  - ffmpeg/ffprobe e Python 3 com numpy e Pillow;
  - Node com Playwright e Chromium (ou Remotion) para HTML;
  - faster-whisper opcional (`VD/README.md:62`).
  - Windows: (não verificado). Os scripts chamam `ffmpeg`/`ffprobe` por subprocess e devem funcionar com o Python do Windows.
- **LOCAL_GPT:** nada pago. O eval usa o TTS do próprio sistema (`VD/video-director/evals/bloom-filter-explainer/prompt.md`).
  - Trilha: "sintetizada a partir da timeline" quando não há faixa (`VD/video-director/SKILL.md:71,75-78`).
  - Substitutos: voz → VoxCPM2; trilha → biblioteca local ou síntese.
- **Os 4 mostradores decididos ANTES do treatment** (`VD/video-director/SKILL.md:96-149`):
  1. **Relógio:**
     - grid de música (cortes nas batidas, capítulos nos compassos, drop no momento-herói);
     - voz (revelações no *sentido* das palavras medidas, música abaixada);
     - leituras (filmes mudos; a leitura define a duração do plano).
     - Precedência: com narração, a voz manda; com faixa do usuário, a música decide o arco.
  2. **Continuidade:**
     - forma única sem corte;
     - jornada (câmera que segue);
     - cadeia de morphs;
     - corte na batida;
     - capitulado.
     - Acoplamento: enredo espacial → jornada; lista → cortes; transformação → morph ou forma única (`:114-123`).
  3. **Registro** (visual e física), escolhido pela marca e pelo assunto; os presets estão na tabela abaixo.
  4. **Política de texto:**
     - tipo como herói;
     - legendas "do mundo";
     - sem texto.
     - Invariante: o que é para ler é legível e fica parado o tempo de leitura (`:143-149`).
- **Presets de registro** (`VD/video-director/references/craft.md:25-41`):

  | Registro | fps | Mola ζ | Overshoot | Textura | Blur | Densidade | Duração típica |
  |---|---|---|---|---|---|---|---|
  | Clean/premium (produto, UI, fintech) | 60 com blur de subquadro | 0,72–1,0 | ≤~5% | nenhuma (sem grão, brilho, partícula) | só em movimentos rápidos | 1 coisa se move por vez | 15–45 s |
  | Handmade/playful (ilustração, personagem, papel) | 24 "em dois" | 0,4–0,7 | squash & stretch | grão, line boil, papel | nenhum | ação secundária e idle | 30–90 s |
  | Editorial/documentário (dados, notícia) | 30 | 0,85–1,0 | quase nenhum | grão contido | leve | menos movimento, pausas longas | 45–120 s |
  | Kinetic (o tipo e o corte SÃO o show) | 30 ou 60 | 0,75–1,0 | 1 por capítulo | chapado, alto contraste, fundo que gira de cor | em slams | corte a cada 1–4 batidas | 15–60 s |

  - Eixos de ajuste: **energia** define duração, overshoot e squash; **tom** sério↔brincalhão define curvatura e ação secundária.
  - Autoteste: 3 palavras do movimento = 3 palavras da marca (`:37-41`).
- **Regras medidas (principais):**
  - **Gancho:** até 3,0 s, sem som, texto do gancho ≥84 px, CTA e termos ≥48 px, contraste ≥7:1, quadro 0 já composto (`VD/video-director/SKILL.md:155-163`).
  - **Leitura** (`VD/video-director/references/craft.md:53-62`):
    - texto latino: max(1,5 s; 1,0 s + 0,3 s × palavras);
    - CJK: max(1,5 s; caracteres ÷ 4,5 + 1,5 s);
    - cartão de título 2,5–4 s;
    - marca final ≥2 s (≥1 s totalmente parada);
    - legendas: max(1,8 s; fala + 0,6 s), ≤3,5 palavras/s (~17 caracteres/s);
    - comparação: cada item ≥2,5 s;
    - informação antes de um corte: ≥1 s parada.
  - **Ritmo:**
    - informação nova a cada 2–4 s;
    - nunca mais de ~1 s "morto" fora de pausas planejadas;
    - uma aceleração com intervalos pela metade (0,5 → 0,25 → 0,125 s, mínimo de 3 quadros);
    - ao menos 1 "respiro" antes da virada;
    - seção principal com 35–40% da duração (`:75-85`).
  - **Arcos padrão** (`:86-90`):
    - promo: abertura da marca 8–12% → vitrine do herói 12–15% → escalada de recursos 55–65% → final 13–16%;
    - lançamento narrado: problema 8–10% → agitação 8–10% → tese 5% → produto 30–35% → prova 20–25% → contraste 10% → CTA 8–10%;
    - vinheta de 8–12 s: estado estável ~25% → perturbação ~45% → assentamento ~30%.
  - **Easing por papel** (`:95-105`):
    - entrada `cubic-bezier(0.16,1,0.3,1)`, 0,25–0,4 s em UI pequena, 0,5–0,8 s em palavra ou linha;
    - saída `(0.6,0,0.9,0.35)` com 40–60% da entrada;
    - troca de estado `(0.65,0,0.35,1)`, 0,6–1,1 s;
    - linear só para deriva contínua;
    - entrada = opacidade + 10–28 px de deslocamento (ou escala 0,86–0,99).
  - **Molas em forma fechada:** fórmulas sub e criticamente amortecidas, uma mola por mudança de alvo e somadas; f típica 1,5–3 Hz (`:107-117`).
  - **Escalonamento** (`:119-123`): palavras 0,05–0,09 s; células 0,03–0,04 s; itens de lista 0,05–0,06 s (0,10–0,15 s se é para *contar*).
  - **Antecipação:** 30–50 px ("4 px é invisível no celular"); filhos atrasam 2–4 quadros em relação ao pai (`:126-127`).
  - **Limites:** crash zoom acima de 10 quadros vira push comum; tremor acima de ~20 px vira glitch; flash de 4 quadros ou mais é *visto* (`:132-135`).
  - **Tipografia em 1080** (`:161-171`): mega 260 / display 180 / h1 120 / h2 84 / h3 60 / corpo 40 / small 32 / rótulo 24.
    - Mensagem principal ≥56 px (~5% da altura); secundário ≥32 px; nada legível abaixo de 24 px.
    - No máximo 3 famílias.
  - **Composição** (`:139-152`):
    - assunto com ≥⅓ da altura nos momentos-chave;
    - UI ocupando 50–75% da largura;
    - personagem com ~40% da altura em plano médio;
    - área segura 9:16: x 60–1020 e y 250–1500, nada nos ~20% de baixo;
    - 16:9: margens ≥96 px.
  - **Cor** (`:185-197`): 1 fundo neutro, 1 acento com significado escrito, no máximo 1 tinta; fundo escuro tingido (nunca `#000`); contraste ≥4,5:1; "se o espectador consegue nomear o efeito de cor, está forte demais".
  - **Câmera** (`:201-213`):
    - ~4 movimentos motivados em 30–60 s, mais 1 plano-assinatura;
    - nunca repetir o movimento em planos vizinhos;
    - nunca dar zoom in e voltar;
    - socos de batida de 1–3% de escala;
    - tremor de 3–18 px decaindo em e^(−14·Δt) (nunca em promo de produto);
    - cortar no pico de velocidade.
  - **Transições** (`:217-238`):
    - vocabulário: próximo passo, casar posição, morph de forma (~1,2 s), atravessar escala, íris, causa→efeito, push + flash (~5 quadros de cada lado), chicote, corte de tempo, callback;
    - 0,45–0,6 s cada;
    - no máximo 3 morphs em filmes de até 30 s;
    - nunca 3 transições decorativas iguais seguidas;
    - objeto-ponte ≥200 px.
  - **Personagens** (`:242-256`):
    - uma função de desenho por personagem, com 3–5 âncoras;
    - direção de tela declarada;
    - giro com volume (a cabeça lidera, o quadril vem por último);
    - pé plantado se move menos de ~1 px;
    - crescimento por cortes de tempo, nunca escalando o modelo;
    - idles presos ao BPM.
  - **Dados honestos** (`:260-274`):
    - contador animado é gráfico, só o valor final é fato;
    - rótulos `SCHEMATIC`/`ILLUSTRATION` ≥24 px junto ao gráfico;
    - fotos ≥1 px de origem por px de tela; footage moderno até 1,5× de upscale; arquivo antigo até 2,5×.
  - **Blur de movimento:** N subquadros com obturador de 0,5 = 180°; N = 1 parado, 4 até 20 px/quadro, senão ⌈px/5⌉ (até 16–64) (`:306-316`).
  - **Encode:** H.264 yuv420p BT.709, CRF 14–19 `-preset slow` (`-tune animation` para arte chapada), AAC 256k; rascunho em meia resolução, 30 fps, CRF 23–28 (`:323-327`).
- **Roteiro:**
  - "1 ideia: um assunto, uma afirmação, uma virada" (`VD/video-director/SKILL.md:15`);
  - para voz: ≤3,5 palavras/s; narração gravada antes; deixas presas a **palavras** ("`launch`@12.84") e não a segundos; a batida visual começa ~0,3 s depois da frase; ~200 ms de atraso já parece lag (`VD/video-director/references/sound.md:79-92`);
  - termos que o público pesquisa ditos *literalmente* na própria frase curta (`VD/video-director/SKILL.md:289-296`);
  - sem narração gravada: estimar 2,5–2,8 palavras/s e marcar `ESTIMATED` (`:84`).
- **Áudio** (`VD/video-director/references/sound.md`):
  - BPM → humor: 60–80 régio; 90–110 suave; 115–123 sofisticado; 125+ hype (`:33-40`);
  - ajuste de grid aceito só com ≥98% das batidas casadas, erro médio <10 ms e deriva <5 ms (`:50-55`);
  - grid exato no quadro: 24 fps com 120 BPM (colcheia = 6 quadros); 30 fps com 112,5 BPM (`:69-73`);
  - efeitos: "acentuar, não narrar"; ~metade dos cortes sem som; 1 riser e 1 impacto principal por filme curto; frase de fecho riser → impacto ~35 quadros → brilho ~25 quadros (`:96-109`);
  - **silêncio:** ≥1 antes do clímax (2 em 30–60 s), queda de 15–35 dB por 0,4–4 s; definição de medição: ≥0,4 s com RMS de 100 ms ≥15 dB abaixo do percentil 90 **e** abaixo de −30 dBFS (`:121-127`);
  - **mixagem:** efeito-herói com ganho de 0,25–0,35; apoio 0,08–0,2; música sob voz −4 a −10 dB (premium ~9–10; quente/handmade ~4–6); voz ~10 dB acima da música (`:130-137`);
  - **master:** −14 LUFS ±1, pico verdadeiro ≤ −1 dBTP, loudnorm em 2 passes, conferido com ebur128 (`:142-147`).
- **QA automático (scripts MIT, reaproveitáveis):**
  - `check_timeline.py`: erros = lacunas, batidas fora do filme, loop que não fecha compassos, efeito sem batida, gancho ou CTA ilegível até 3 s, tamanho abaixo do piso, termo nunca dito nem mostrado. Avisos = herói cedo, sem silêncio antes dele, leituras curtas, legendas acima de 3,5 palavras/s, costura sem motivo, narração `ESTIMATED` (`VD/video-director/scripts/check_timeline.py:1-26`).
  - `qa_video.py`: tamanho e contraste medidos do gancho, CTA e termos; quadro 0 preto ou chapado; flashes de 1 quadro; pops; cortes detectados contra os planejados; trechos congelados; costura do loop; LUFS e pico; 100 ms mais altos; silêncios; folhas de contato (batida, celular de 360 px, gancho 0–3 s) (`VD/video-director/scripts/qa_video.py:1-32,531-547`).
- **Melhor para:** qualquer peça curta (15–90 s) que precise *prender* no feed mudo: curiosidades, lançamentos, explainers. **Pior para:** edição de gravação real e prompts para modelos de vídeo; o próprio material exclui (`VD/video-director/SKILL.md:3`).
- **Custo:** no eval, a skill custou "cerca de 2× tempo e tokens" contra nenhuma skill. Venceu 28/28 contra 25/28 asserções e 2–1 na preferência cega; na rodada 2, 30/32 e 3–0 (`VD/README.md:86-91`).
- **Código reaproveitável (MIT, pede só manter o aviso de copyright):**
  - `VD/video-director/scripts/qa_video.py` (35 KB): QA pós-render; depende de ffmpeg, numpy e Pillow;
  - `VD/video-director/scripts/check_timeline.py` (14 KB): validação do plano;
  - modelos de `timeline.json`, TREATMENT, FACTS, entrega e cartão de correção (`VD/video-director/references/briefs.md:18-128,270-310`).
- **Armadilhas e lições:**
  - "o feedback de ritmo em todas as fontes foi um só: *mais devagar*" (`VD/video-director/SKILL.md:202`);
  - exemplos prontos são herdados: os filmes "diferentes por fora, iguais por dentro", e a skill encolheu de ~3.900 para ~120 linhas (`VD/METHODOLOGY.md:242-252`);
  - loudnorm marcou −7 LUFS onde o ebur128 marcou −14 num clipe de 9 s (`VD/video-director/references/sound.md:145`);
  - o silêncio do AAC "priming" (~1,3 quadro a 48 kHz) desloca todas as batidas igualmente: corrigir com uma constante (`:161`).

### 2.3 VS — video-shotcraft (promo de produto + biblioteca de planos)

#### Ficha: promo cinematográfico de produto web (modelo "Ink Press" ou criação livre)
- **Família:** N (+D e B; câmera de página 2.5D). **Fonte:** `VS/SKILL.md`, `VS/template/TEMPLATE.md`.
- **Como reconhecer:**
  - páginas REAIS do produto (captura 2× de página inteira) voando numa câmera 2.5D;
  - um "herói" sob canhão de luz;
  - baralho que é "distribuído" acelerando;
  - cartões de título com respiro;
  - final "foto de lançamento" com todos os elementos em volta da marca;
  - som riser→impacto→brilho.
- **Motor:** Remotion; alguns planos usam `three`, `@react-three/fiber` e `@remotion/three` (`VS/SKILL.md:241-247`).
  - **HyperFrames:** portar. A câmera de página é CSS 3D (`transform`/`zoom`); os demos TSX passam pela skill `remotion-to-hyperframes`.
- **Pipeline** (`VS/references/pipeline.md:1-306`; etapa 7 no `final-review.md`):
  0. briefing do produto + tabela "requisito → execução";
  1. direção visual: até 3 direções em texto e styleframe **em HTML estático** de 2–3 quadros 1920×1080, sem renderizar vídeo (`:58-105`);
  2. mapa "função → plano": ler o frontmatter dos 124 cartões e escolher titular e reserva (`:115-128`);
  3. storyboard com curva de energia e linha do tempo quadro a quadro (`:132-161`);
  4. captura final: página inteira 2×, recortes por elemento e `layout.json` de coordenadas (`:165-195`);
  5. implementação plano a plano, com 2 quadros de aceite cada um via `remotion still`, guardados em `out/qa/` por versão (`:199-266`);
  6. som (`:270-306`);
  7. revisão final independente.
- **Ferramentas:** Node e Remotion; Python 3.9+ para o `sfx-source.py`, que usa só a biblioteca padrão e **não precisa de chave da API Freesound** (`VS/references/sfx-sourcing.md:22`); ffmpeg.
  - **Windows:** o export para CapCut/Jianying em Windows "não foi validado em máquina real" (`VS/SKILL.md:273-277`).
- **LOCAL_GPT:**
  - Freesound é nuvem gratuita (CC0 por padrão; CC BY opcional; proibidos BY-NC, Sampling+ e licença desconhecida, `VS/references/sfx-sourcing.md:34`) → baixar uma vez para a biblioteca local;
  - a publicação por Upload-Post exige `UPLOAD_POST_API_KEY` (`VS/SKILL.md:278-281`) → no GE Studio, a publicação fica fora do fluxo de produção;
  - nenhuma IA de imagem ou vídeo.
- **Regras medidas (jurisprudência; regra + caso + autoteste, `VS/references/aesthetic-rules.md`):**
  - **R1:** informação parada ≥1 s antes de cortar; marca em hold de 1 s (`:23-26`).
  - **R2:** velocidade vem da **aceleração** ("cada vez mais rápido", metáfora física de distribuir cartas) e termina com 0,5 s parado; movimento uniforme "parece PPT barato" (`:28-31`).
  - **R3:** primeira versão "uma marcha mais lenta"; arco do herói na abertura ≥3 s; interação na velocidade de uma pessoa real; "6 feedbacks, todos pediram mais devagar, nunca 'lento demais'" (`:33-36`).
  - **R4:** com música forte, o impacto no quadro inteiro (pulso de escala, tremor, flash) aparece **no máximo 3 vezes** no filme, presos aos golpes mais fortes; no resto, só os elementos se mexem (`:38-41`).
  - **Q3:** sem câmera na mão em promo claro (`:63-66`).
  - **Q4:** brilho e varredura de luz no máximo 1 vez por plano, só no herói, cortado nos cantos arredondados (`:68-71`).
  - **Q5:** abertura com 1 herói e 1 arco completo (`:73-76`).
  - **Q6:** plano denso de texto sempre de frente; inclinação decidida plano a plano (`:78-81`).
  - **Q7:** close de objeto = ângulo lateral + altura perceptível + órbita + fundo escuro de contraste (`:83-86`).
  - **Q8:** final = pico de energia (`:88-91`).
  - **Q11:** legenda com altura efetiva ≥56 px (≥5,2% da altura; recomendado 60), apoio ≥32 px (≥3%); teste: reduzir a 480 px de largura (`:103-106`).
- **Padrões de motion** (`VS/shot-polish/BRIEF.md:65-112`):
  - ação principal com entrada de 10–20 quadros e grandes deslocamentos de 18–32 quadros;
  - hold ≥20–30 quadros após informação e 15–30 quadros no fim;
  - nada parado por mais de 1 s; no hold, empurrão de câmera de 1–3%;
  - pai antes dos filhos, com 2–4 quadros de atraso;
  - mola com amortecimento 14–20 e no máximo 1 rebote visível;
  - 1 visual por plano, sem repetir o mesmo visual no lote;
  - neutro + 1 acento + no máximo 1 ponto de cor;
  - título ≥120 px; texto de 14–20 px "só serve de textura";
  - UI ocupando 50–75% da largura;
  - margem ≥96 px;
  - render por plano abaixo de 90 s.
- **Marca → parâmetros de movimento** (transcrito, `VS/references/pipeline.md:80-102`).
  - Dois eixos: **energia** baixa↔alta (duração, overshoot, squash) e **tom** sério↔brincalhão (curvatura, ação secundária).

  | Preset (categoria) | Duração principal @30fps | Easing de entrada | Overshoot | Squash |
  |---|---|---|---|---|
  | Confiança profissional (fintech, B2B) | ~21 quadros | `bezier(0,0,0.2,1)` | 1,0 | 0 |
  | Luxo/alto padrão (moda) | ~48 quadros | `bezier(0.4,0,0.6,1)` | ≤1,02 | 0 |
  | Energia ousada (esporte, games, startup) | ~18 quadros | `bezier(0.16,1,0.3,1)` | 1,12 | 0,25 |
  | Alegre (consumo, social) | ~27 quadros | `bezier(0.34,1.56,0.64,1)` | 1,08 | 0,18 |
  | Calma e cuidado (saúde, **educação**) | ~42 quadros | ease-in-out simétrico | 1,0 | ≤0,04 |
  | Acolhedor (pequeno negócio, comunidade) | ~26 quadros | `bezier(0.25,0.46,0.45,0.94)` | 1,04 | 0,08 |

  - Autoteste: "3 palavras do movimento batem com as da marca?"; "uma marca, uma voz de movimento" (`:98-100`).
  - "O que o usuário disse sobre a marca vale mais que a inferência visual" (`:87`).
- **Roteiro e texto:**
  - texto reescrito depois que a imagem trava;
  - nenhum trecho de animação passa de 3 s sem legenda (exceto a marca) (`VS/references/aesthetic-rules.md:157-159`);
  - slogan concreto, com nome do recurso e benefício, sem metáfora vaga (`:161-164`);
  - texto em cena 3D vive no mesmo espaço 3D (`:166-169`).
- **Áudio:**
  - vocabulário de efeitos: whoosh (câmera), impact (pouso), riser (preparação), sparkle (luz), transition; proibido timbre de "jogo de celular" (proíbe o timbre, não o gesto) (`VS/references/aesthetic-rules.md:112-123`);
  - repetição: 2 amostras alternadas + volume em degraus de 0,40→0,25 + intervalo acelerando de 8→3 quadros (`:125-129`);
  - **o som só entra com a imagem travada**; mudou a timeline, todos os efeitos são reposicionados (`:130-133`);
  - atraso de AAC de ~1,28 quadro a 30 fps, medido e descontado numa só constante (`:147-150`);
  - entrega em 2 versões, com e sem trilha (`VS/SKILL.md:142-143`).
- **QA:**
  - 2 quadros de aceite por plano;
  - render completo a cada rodada;
  - revisão final por um **subagente com contexto limpo** que checa P (produto), F (recursos), V (visual), S (cartão/variante), B (storyboard), D (dados e segurança), A (áudio/ritmo) e Q (técnica), sempre com **número do quadro** ("F2 ✗ quadro 340: …"; "não use 'no geral está bom' sem prova") (`VS/references/final-review.md:108-120`).
- **Melhor para:** lançamento e demo de produto digital; peças com uma página/UI real. **Pior para:** narrativa, emoção e temas sem interface.
- **Custo:**
  - o modelo de 36,2 s tem 10 planos e 1085 quadros (`VS/template/TEMPLATE.md:1-28`);
  - cada plano deve renderizar em menos de 90 s (`VS/shot-polish/BRIEF.md:111`).
- **Código reaproveitável (Apache-2.0: pode copiar e modificar mantendo a licença e os avisos):**
  - `VS/assets/lib/` (PageCam, ClipCard, DigitRoll, FlashCut, Caption, FlatPanel, VerticalTicker e helpers `rand`/`shake`/`camera`/`motion`, `VS/SKILL.md:241-247`);
  - os 124 cartões + demos em `VS/demos/*` (Remotion, precisam portar);
  - `VS/assets/scripts/sfx-source.py` (busca e baixa do Freesound com manifesto de licença).
- **Armadilhas:**
  - texto borrado em 3D: o Chromium rasteriza na largura 1920 e depois amplia; solução: CSS `zoom` (não `transform: scale`) + captura 2×/4×; "profundidade de campo nunca é a solução" (`VS/references/aesthetic-rules.md:52-61`);
  - batida do quadro inteiro "em toda batida" fez o vídeo "tremer" (`:38-41`).

#### Ficha: biblioteca de 124 cartões de plano (vocabulário de movimento por energia)
- **Família:** D/N/E/B/I (conforme o cartão). **Fonte:** `VS/references/shots/`.
- **Categorias e quantidades:**

  | Categoria | Cartões |
  |---|---|
  | `typography` | 22 |
  | `ui-entrance` | 21 |
  | `effects` | 15 |
  | `transition` | 15 |
  | `opening` | 11 |
  | `interaction` | 11 |
  | `camera` | 10 |
  | `rhythm` | 8 |
  | `outro` | 6 |
  | `data` | 5 |

  - Total: 124 cartões e 150 planos na galeria (`VS/README.md:134-136`).
- **Energia declarada no frontmatter:** médio 75, alto 17, baixo 14, "A/B" mistos 11, outros 7.
- **Formato de cada cartão:**
  - frontmatter: `name`, `一句话` (uma frase), `适用` (para que serve), `时长` (duração), `能量` (energia);
  - seções: intenção, núcleo do movimento, tabela de parâmetros com "sensação de ajuste", armadilhas e implementação de referência (exemplo: `VS/references/shots/camera/basic-3d-scene.md:1-41`).
- **Exemplos com números:**
  - `crash-zoom-punch`: empurrão de 6 quadros, energia alta;
  - `paper-title-card`: cartão de respiro de 1,7–1,8 s, energia baixa;
  - `card-flock-tumble`: energia "altíssima";
  - `basic-3d-scene`: 7,5 s, voos de 28–32 quadros, paradas ≥30 quadros, `perspective` 2600 px.
- **Regra de uso** (`VS/SKILL.md:145-151`): ler o cartão **e** o TSX exato do demo. "O código do demo é a verdade dos parâmetros"; os parâmetros marcados como "ponto crítico" não podem ser rebaixados.
- **HyperFrames:** portar cartão a cartão (técnica: relatório do agente 10).

#### Ficha: arco de energia do promo (esqueleto que se preenche)
- **Fonte:** `VS/references/sequences/promo-energy-arc.md:14-46`.
- **Os 4 trechos:**
  1. abertura da marca, 8–12% (energia baixa; hold ≥1 s);
  2. herói, 12–15% (média; arco ≥3 s);
  3. escalada de recursos, 55–65% (alternando alta e baixa; 1 técnica = 1 protagonista);
  4. final, 13–16% (pico).
- **Cartões de respiro:** 2–4, de 50–55 quadros (~1,8 s), a cada 1–2 planos de recurso.
- **Plano mais denso** (documento ou relatório): na penúltima ou antepenúltima posição.
- **Origem e uso:** convergiu em 3 filmes (1085 e 2×900 quadros). É "padrão, não ordem". Em 15 s, juntar trechos, mas nunca tirar o hold da abertura nem o pico final.

### 2.4 EX — explainroo (explainer narrado, local e sem chave)

#### Ficha: explainer guiado pela voz com 7 "looks" (explainroo)
- **Família:** E (+G nos looks `paper`/`chalk`, em que "as formas se desenham como marcador no papel"; +D nos Shorts). **Fonte:** `EX/skills/explainroo/SKILL.md`.
- **Como reconhecer:**
  - cada desenho aparece **na palavra** que a voz diz;
  - diagrama que cresce de cena em cena;
  - câmera que abre no desenho, fecha no que a voz cita e afasta no fim para mostrar a ideia inteira (`EX/docs/pictures.md:118-130`).
- **Motor:** próprio. Fluxo: `script.md` (fala) + `scenes.js` (desenho) → Kokoro (TTS local) → Whisper (tempo das palavras) → Chrome (quadros) → ffmpeg (MP4 com música e efeitos) (`EX/skills/explainroo/SKILL.md:21-30`).
  - **HyperFrames:** portar as ideias. Desenho preso à palavra, câmera automática e looks viram regras de autoria em HF; o motor em si não porta.
- **Pipeline** (`:138-182`):
  1. aprender o assunto (nunca inventar números);
  2. `init --theme --size [--format]`;
  3. escrever o `script.md` primeiro, porque a fala manda no tempo;
  4. `voice` (gera e confere a fala);
  5. planejar o que entra e sai em cada deixa (`words` lista os tempos);
  6. imagens, só com o acordo do usuário;
  7. `scenes.js`, com cada desenho ligado a uma palavra ou `[#marcador]`;
  8. `check` (corrigir todo erro e aviso);
  9. `still` e `sheet` para olhar quadros "como espectador";
  10. `render` + `verify`;
  11. relatar o que foi e o que não foi checado.
- **Dependências e Windows:**
  - Node ≥20.11, ffmpeg e Chrome;
  - `doctor --fetch` baixa ~860 MB (inglês) + 252 MB por idioma;
  - **pt-BR** é suportado no Kokoro com o programa espeak-ng (`:37-49,77-93`).
  - Windows: (não verificado).
- **LOCAL_GPT:**
  - tudo local por padrão;
  - pagos e opcionais: OpenRouter (imagens e clipes de IA), ElevenLabs e Cartesia (voz), Blotato (postagem) (`:51-73`);
  - regra do próprio material: "ofereça os grátis primeiro… nunca escolha um serviço pago pelo usuário" (`:117-123`).
  - Substitutos: voz → VoxCPM2 (o explainroo aceita "a gravação do próprio usuário" como narração, `:25-27`); imagens → ChatGPT por ponte.
  - **Atenção:** marca d'água "explainroo.com" ligada por padrão; desligar com `"watermark": false` (`:147-149`).
- **Os 4 formatos (papéis de cena transcritos):**

  | Formato | Duração | Cenas (papel) | Regras e números |
  |---|---|---|---|
  | `narrated-explainer` | ~1 min | question (pergunta no quadro 0) → como funciona em 2–3 passos visíveis → 1 número concreto → por que importa no dia a dia → 2–3 coisas para lembrar | frases de 8–15 palavras; 1 ideia por cena; look `paper` (também `chalk`, `blueprint`, `editorial`) (`EX/formats/narrated-explainer/guide.md:7-48`) |
  | `product-ad` | 15–30 s, quadrado | hook (pergunta a que o comprador diz sim + imagem do problema) → produto em 1 linha → 3 benefícios → oferta na cor da marca | 40–70 palavras; voz a partir do segundo 0; transição "push" (`EX/formats/product-ad/guide.md:3-38`) |
  | `product-launch` | ~1 min | hook (nome + promessa) → problema → demo (1 tarefa do início ao resultado) → 3 recursos → outro com CTA | frases com menos de 15 palavras; look `studio` (`EX/formats/product-launch/guide.md:3-51`) |
  | `vertical-short` | 20–60 s | hook (assunto + título de 2–6 palavras no quadro 0, voz no segundo 0) → primeiro passo em até 3 s → virada (**2º gancho no meio**, "Aqui vem a parte boa") → payoff mantido por 1 s | legendas fortes de 2–4 palavras; **mudança visual pelo menos a cada 2 s** ("fundo que deriva não conta"); frases de 6–14 palavras; texto ≥48 px; punches de câmera a ≥1,5 s um do outro; look `midnight` (`EX/formats/vertical-short/guide.md:3-61`) |

- **Os 7 looks** (`EX/docs/settings.md:126-134`; música por look `EX/docs/music.md:9-19`):

  | Look | Aparência | Transição | Música |
  |---|---|---|---|
  | `paper` | marcador em papel quente | pincel | warm |
  | `clean` | cartões chapados com sombra suave | slide | upbeat |
  | `chalk` | giz em quadro verde | pincel | calm |
  | `blueprint` | desenho branco em azul de planta | wipe | tech |
  | `midnight` | fundo escuro com cores brilhantes | zoom | tech |
  | `editorial` | títulos serifados e linhas finas, "como revista" | fade | calm |
  | `studio` | cartões brancos em fundo claro (padrão do `init`) | fade | upbeat |

- **Regras medidas:**
  - voz padrão ~13 letras/s (165–200 palavras/min em inglês);
  - cada cena soma 0,35 s de entrada + 0,7 s de hold; frase nova +0,3 s; parágrafo +0,55 s; fim +1,4 s;
  - "105 palavras em 6 cenas ≈ 45 s"; vídeo pronto ≈ 130–155 palavras/min;
  - cena = 1–3 frases (4–15 s); alvo de 45–120 s (`EX/docs/writing.md:20-55`);
  - **ritmo:** 1,15–1,3 para rede social; acima de 1,4 "fica difícil de acompanhar"; velocidade padrão do Kokoro 0,9 (`EX/docs/sizes.md:198-211`);
  - **imagem** (`EX/docs/pictures.md:1-24`):
    - algo muda a cada 2–4 s;
    - no máximo 5–6 elementos;
    - em 1920×1080: títulos de 80–110 px, rótulos de 40–56 px, texto pequeno ≥32 px;
    - mesma coisa = mesma cor e mesmo lugar;
    - legenda ligada → não repetir a frase na tela.
- **Roteiro:**
  - "Comece pela pergunta ou pelo problema, explique em passos pequenos, dê um exemplo concreto, resuma" (`EX/docs/writing.md`);
  - sintaxe: `## cena {hold=1.5}`, `[#marcador]`, `{escrito|falado}` (por exemplo `{1.1.1.1|one dot one…}`) e `[pause]` (`EX/examples/how-dns-works/script.md`).
- **Áudio:** música embutida pelo estilo do look, com volume padrão 0,5 (`EX/docs/music.md:7-32`).
- **QA automático:**
  - `check` avisa trechos de mais de 2 s sem mudança em vídeos verticais e voz começando depois de 0,5 s (`EX/docs/short-video.md:56-61`);
  - `verify` mede loudness (−14 LUFS), pico verdadeiro (−1 dBTP), quadros pretos ou de cor única, silêncio e clareza da voz (`EX/docs/commands.md:23,83-90`).
- **Melhor para:** explicação técnica e educacional, "como funciona", ciência curta (curiosidades com diagrama), tutoriais. **Pior para:** emoção, personagens, material filmado.
- **Custo:** grátis e local. O primeiro uso baixa ~1,1 GB de modelos.
- **Código reaproveitável (MIT):**
  - a sintaxe do `script.md` (marcadores e `{escrito|falado}`) e as regras de formato são diretamente adaptáveis ao `roteiro.json` da `motion-edit-yt`;
  - o motor não interessa ao HyperFrames.
- **Armadilhas:**
  - número falado é mais longo que os dígitos ("1972" = "nineteen seventy-two");
  - cues fixos em segundos não acompanham o `pace`: usar cues de palavra (`EX/docs/sizes.md:203-208`).

### 2.5 T1 — take-one (estúdio de 12 funções + galeria de 21 estilos)

#### Ficha: método Take One (filme curto renderizado de código, "estúdio de 12 funções")
- **Família:** varia por estilo (C/D/E/F/G/H/I/N/O). **Fonte:** `T1/SKILL.md`.
- **Como reconhecer:** um filme curto com **1 ideia + payoff**, de 15–40 s por padrão, em 16:9 1920×1080 a 60 fps (`:160`, `:207`).
- **Motor:**
  - página web que desenha cada quadro como função pura de `t` + Chrome headless + ffmpeg (`:6-8`);
  - three.js em alguns estilos;
  - um motor de **música em código** (sem amostras, sem API, determinístico: mesma partitura e semente = mesmo WAV byte a byte, `T1/references/music-engine.md:1-3`).
  - **HyperFrames:** roda. É o mesmo contrato tempo→quadro: `renderFrame(t)` determinístico e semente fixa (`T1/references/quality-checklist.md:81`).
- **Pipeline** (`T1/SKILL.md:96-216`):
  1. **Brief.** No máximo 1 pergunta. Pegar o "único takeaway" e recusar as armadilhas: muitos objetivos, vídeo longo para feed, "mostrar motion design" como meta (`:100-111`).
  2. **Look.**
     - marca → o look vem da marca;
     - história ou música → galeria de estilos com 2–3 indicados e a escolha (`:113-139`).
  3. **Pitch**, que é a parada principal:
     - ideia em 1 frase;
     - **falas cronometradas ANTES do storyboard** (~2 palavras/s mais pausas; uma voz escrita depois mudou um filme de 33 para 41 s);
     - storyboard;
     - duração e formato;
     - rotas de produção "a melhor primeiro" com custo e teto de qualidade de cada uma;
     - música;
     - formato do filme (`:153-178`).
  - 3a. **Storyboard desenhado:** 1 quadro bruto por plano numa folha só (`:182-186`).
  - 3b. **Departamento de personagem:** esqueleto com IK, biblioteca de poses e testes de movimento aprovados antes das cenas (`:188-189`).
  4. **Build plano a plano.** Portão de stills antes do primeiro export: 1 quadro por batida, lido em tamanho cheio e na folha de 360 px (`:191-197`).
  5. **Revisão.** Primeiro a própria; depois **olhos novos** (agente que não viu nada); nota sobre o MP4 exportado (`:199-205`).
  6. **Render e som.** 60 fps; blur de subquadro `SUB=8` só em estilos lisos, nunca em arte escalonada (pixel, lápis, giz de cera) (`:206-207`).
  7. **Entrega:**
     - `nome.mp4`, depois `-v2`, `-v3`;
     - textos de post para X e LinkedIn (`POSTS.md`);
     - nota honesta do que foi "1 prompt" e do que foi ajustado;
     - nota do revisor;
     - "sala de revisão" local aberta, onde se clica no quadro e se deixa nota (`:209-216`).
- **LOCAL_GPT:**
  - **custo sempre parado e perguntado**, mesmo no modo "rodar" (`:32-37`);
  - rotas de imagem: Codex/ChatGPT do plano do usuário, Higgsfield no Chrome dele, ou **"o próprio ChatGPT dele, à mão: você escreve os prompts, ele cola e devolve as imagens"** (`:163-166`). É exatamente a ponte `cine-studio-ai` do GE Studio;
  - vídeo (Seedance, Kling) e Suno são pagos → no GE Studio, código + imagens do ChatGPT;
  - trilha → motor de música em código (piano, cordas, harpa e lo-fi suave "soam bem"; banda de rock, metais orquestrais e voz humana não, `T1/references/music-engine.md:5-14`) ou biblioteca local.
- **Tetos de qualidade medidos** pelo autor contra uma referência:
  - "código + stills grátis ≈ 7/10";
  - "+5 clipes de vídeo nos momentos-herói ≈ 9";
  - "um filme que precisa parecer filmado: só código chega a ~7" (`:164-170`, `:76-77`). Avaliação: autoavaliação do autor, sem método independente.
- **Regras medidas:**
  - **timing** (`T1/references/timing.md:5-27`):
    - texto: 0,3 s/palavra + 0,5 s para assimilar, mínimo 1,2 s;
    - payoff final com 2–3 s;
    - o quadro 0 decide o scroll;
    - **molas**:

      | Preset | Rigidez/amortecimento | Uso | Assentamento |
      |---|---|---|---|
      | `snappy`/`ui` | 320/30 | botões, chips, cartões de UI | ~0,4 s com leve overshoot |
      | `camera`/`container` | 170/26 | câmera, painéis | ~0,55 s sem quique |
      | `heavy`/`type`/`logo` | 120/24 | tipo herói, logos | ~0,8 s |
      | `playful`/`mascot` | 180/12 | mascotes e personagens | ~20% de overshoot |

    - "movimento linear = nunca".
  - **rubrica de 7 eixos** (gancho em 2 s, leitura em 360 px, movimento, variedade a cada 2–4 s, composição, dados, sincronia de som) → corrigir "os 3 piores problemas com timestamp" e repetir **até todo eixo ≥8** (`T1/references/quality-checklist.md:5-19`);
  - **legibilidade:** tipo herói ≥90 px em 1080p; nada essencial abaixo de ~40 px (`:41`);
  - **rosto do personagem principal nunca coberto** (da linha do cabelo ao queixo), em todo formato entregue, provado por script (`:51-53`);
  - **"página ou figura" + "acontece ou é mostrado"** em cada plano: se mais de ⅓ do storyboard for página (P/G) ou estado (E/S), o storyboard muda antes de construir (`T1/references/page-or-picture.md:9-37`).
- **Formatos que funcionam** (minerados de 1.401 vídeos, `T1/references/formats.md:3-21`):
  - artefato interativo filmado em uso;
  - "recibos de produção";
  - duelo modelo × modelo;
  - **"o filme se desenha"** (forte em esboço, nanquim, giz, papel);
  - paródia de gênero;
  - objeto-fio que atravessa todos os cortes e fecha em loop;
  - remake quadro a quadro com crédito;
  - **um zoom contínuo sem corte** (micro↔cosmos).
  - Exceção de duração: explainers educacionais tiveram mediana de ~102 s e ainda performaram.
- **Ordem do filme de lançamento** (`T1/references/launch-film.md:5-21`):
  1. gancho de 3–5 s (menos de 1/10 do filme);
  2. nome com a tela cheia por ~1 s;
  3. 1 exemplo funcionando;
  4. recursos no mesmo exemplo, 1 por plano;
  5. o exemplo em escala;
  6. cartão final de 4–5 s.
  - Total de 30–60 s; o produto e o resultado ocupam ≥50%; 2–5 palavras na tela por vez.
- **Modos de explicar um produto** (`T1/references/directed-look.md:12-27`): interface real bem de perto · 1 objeto que muda passo a passo · o produto trabalhando · a saída do produto como o filme · pessoa com formas simples · vida com o produto pequeno · mídia mista em 1 cor · só tipo com o ofício visível · 3–5 passos com 1 cena cada.
- **Melhor para:** qualquer peça curta de autor (marca, explainer, música, história). Os estilos indicam o nicho (próxima ficha).
- **Custo:** "uma sessão de um filme de 30 s ≈ 0,4–0,7 milhão de tokens e 1–2 horas"; uma sessão chega a ~1 min, e filmes maiores se dividem entre agentes (`T1/SKILL.md:24-25`).
- **Código reaproveitável:**
  - `T1/scripts/springs.js` (molas em forma fechada, MIT);
  - `T1/scripts/music.mjs` + `scripts/music/*` (motor de trilha em código, Apache-2.0, com cabeçalho do anidoodle);
  - `T1/scripts/text-audit.mjs`, `plate-audit.mjs`, `edge-audit.mjs` e `gate.mjs` (auditorias e portão de qualidade, MIT);
  - dependências: Node 18+, `playwright-core` (usa o Chrome já instalado) e ffmpeg (`T1/THIRD_PARTY.md`).
- **Armadilhas registradas** (`T1/SKILL.md:74-81`):
  - "bonito não basta";
  - mostrar só palavras-chave deixou estranhos sem entender o filme: falas curtas vão inteiras na tela;
  - 9:16 é **recomposição**, não recorte;
  - "a referência do usuário é o estilo", não um brief de outra IA;
  - um painel caiu sobre o rosto da protagonista no 9:16;
  - o autor deu 9/10 ao próprio corte e o usuário achou um rótulo pixelado.

#### Ficha: galeria de 21 estilos do Take One (o "menu" para história, música e tema aberto)
- **Regra de uso:** "Para marca, produto ou lançamento, não se escolhe desta tabela: a marca define tipo, cores e imagens"; o estilo vira no máximo referência de estrutura e movimento (`T1/SKILL.md:101,135`).
- **Cada estilo** tem um par de quadros de teste com a mesma história, "THE PAPER BOAT" (A: partida ao amanhecer, barco embaixo à esquerda indo para a direita; B: pico da tempestade com uma onda diagonal), renderizado no próprio estilo (`:105`).

  | Estilo (arquivo) | Família | Melhor para (transcrito) | Números do sistema de design |
  |---|---|---|---|
  | Watercolor character | C/M | histórias, clipes, personagem + jornada | base ClaudeAnimationBase (`T1/THIRD_PARTY.md`) |
  | Clean kinetic explainer | D/E | produto ou ideia em 15–30 s, SaaS, lançamentos | (não verificado) |
  | Image-to-game cinematic | O/C | "o modelo fez um jogo com as minhas imagens", pessoa real | — |
  | Manifesto film | D/E | anunciar empresa ou tese: fato, história, virada, visão numerada, callback | 60–90 s; grotesk pesado em caixa alta, 2 linhas no máximo; serifa itálica na narração |
  | Dark premium explainer | E/D | tecnologia e IA séria, B2B, investidor | sans de 90–160 px em `#F4F1EA`; 1 palavra serifada itálica por linha |
  | Editorial HUD film | O/D | filme de marca: footage de moda gerado + HUD em código | footage conformado a 24 fps |
  | Broadcast title sequence | D | elencos, comparações, lançamentos multi-recurso, aberturas de evento | sans larga e pesadíssima; HUD com timecode e BPM |
  | Kinetic lyric video | D | clipe em que as palavras são a imagem (notas de RTL) | 60 fps |
  | 3D teaching song | B/E | canção que ensina, letra demonstrada num mundo 3D do assunto | 60 fps |
  | Painterly glow music video | I/C | canções emotivas: céus de pinceladas à Van Gogh, figura que brilha | marinho/teal/violeta + 1 cor quente brilhante |
  | Cinematic animated short | C | histórias emotivas sem palavras, 1–3 min, letterbox | paleta por emoção |
  | Monochrome launch film | D/E | lançamentos fintech/cripto/premium | só `#000`/`#FFF` (+ `#999`); 1 único momento dourado |
  | **Crayon storybook** | C/G | história e ciência "X em menos de 1 minuto", **assuntos infantis**, filmes de família; "a escolha segura quando o personagem se mexe muito" | 1:1, 45–60 s; papel creme `#ECE8DC`; contorno de caneta azul `#2B3A7E`; jitter em 8–12 fps; legenda manuscrita em todo quadro; final em callback (`T1/references/styles/crayon-storybook.md:11-35`) |
  | Paper cut-out | F | canções, histórias, marcas calorosas; papel em camadas com sombra real, movimento de marionete | 4–8 camadas; jitter de 6–8 fps |
  | Pixel art film | H | nostalgia, peças com cara de game, loops lofi | 8–16 cores em rampas de 4–7 passos; sprites de 2–4 quadros a 6–12 fps |
  | Hand-drawn sketchbook | G | histórias íntimas e explainers que se constroem; traço que se desenha | papel `#F5F1E6`; jitter de 8–12 fps |
  | Glossy chrome showreel | I/D | lançamentos e vinhetas de marca | 16:9, 60 fps, 15–30 s; vinhetas de 1–2 compassos (~1,9–3,8 s a 128 BPM); corte seco no tempo forte |
  | ASCII / CRT terminal | H/N | lançamento de dev-tool, público técnico | 1 fonte mono; máquina de escrever de 15–40 caracteres/s; cursor de ~530 ms |
  | Ink wash (sumi-e) | G | contemplativo, herança, autoridade calma | papel `#f3ede0`, 1 tinta em 5 diluições, 1 selo cinábrio `#b8352b` |
  | Animator's pencil test | G/C | revelação de processo ou personagem; serve de teste de movimento | `#EDE6D8`; ciclos "em dois" a 24 fps; 15–40 s |
  | Riso pop | F/D | sátira, clipe denso de memes, comentário sobre IA | 3 tintas em meio-tom; 1 piada por linha |

  - Fontes: `T1/SKILL.md:111-133` e grep nos arquivos de estilo.
- **Estilo novo a partir de uma referência:** folha de contato → sistema de design (fundo, acento, fontes, textura, movimento, ritmo) → provar nos 2 quadros do barco → card na galeria (`T1/SKILL.md:137-138`).
- **HyperFrames:** todos rodam ou portam; são canvas/SVG/three por `t`. A estética "escalonada" (pixel, lápis, giz) exige jitter em 6–12 fps sobre posição contínua; dá para fazer no HF.

### 2.6 HM — huashu-motion (diretor que escolhe a "linguagem de movimento")

#### Ficha: método huashu-motion + 20 linguagens de movimento
- **Família:** D/E/C/G/F/B/M/N/I (por linguagem). **Fonte:** `HM/skills/huashu-motion/SKILL.md`.
- **Motor:** `index.html` com HTML + GSAP, renderizado quadro a quadro no Chrome do usuário.
  - Linha do tempo pausada em `window.__timelines[<composition-id>]`.
  - Variáveis em `data-composition-variables`.
  - Molas `OM.spring` em forma fechada.
  - Proibidos `Date.now()` e aleatório sem semente (`:88-96`).
  - **HyperFrames:** roda praticamente como está. É o mesmo contrato de composição do HF; o estúdio só acrescenta comentários e variáveis.
- **Pipeline** (`:64-86`):
  1. `om learn` + ler o produto + `om grab` do material real;
  2. **3 direções** com 1 quadro-chave real cada (A = Encaixe, B = Amplificar, C = Inesperado, sendo exatamente 1 de "profundidade"/3D), e esperar;
  3. `treatment.md` com folha de ritmo, mapa de batidas, 4 stills (gancho, herói, mais denso, final) e a cadeia de continuidade;
  4. construir primeiro o plano mais difícil;
  5. `om check` com 0 erros, stills e folha; dar a si mesmo "as notas que um diretor exigente daria";
  6. som: "nenhum filme é mostrado sem música";
  7. estúdio com comentários no quadro;
  8. render + `om qa`;
  9. `om learn harvest`.
- **Lógica de escolha transcrita.** Ordem: formato → linguagem → técnicas → look e som (`HM/skills/huashu-motion/references/library/README.md:3-11`).
  - **Linguagem = forma da mensagem × personalidade dominante** (`:41-55`):

    | Forma | Preciso/técnico | Calmo/premium | Brincalhão/enérgico | Humano/caloroso |
    |---|---|---|---|---|
    | Afirmação | kinetic-type · modular-grid · system-diagram | 3d-object · generative-field · photo-led | kinetic-type (slams) · showreel · retro-digital | hand-drawn · kinetic-type · character |
    | Fluxo de trabalho | cursor-demo · system-diagram · continuous-morph | cursor-demo · continuous-morph · card-montage | continuous-morph · cursor-demo · card-montage | cursor-demo · talking-head · hand-drawn |
    | Mecanismo | mechanism · system-diagram · modular-grid | mechanism · 3d-object · flat-world | flat-world · character · art-styles | hand-drawn · flat-world · character |
    | Evidência | data-story · modular-grid · kinetic-type | data-story · editorial-collage · 3d-object | data-story · kinetic-type | data-story · editorial-collage · talking-head |
    | Lista | modular-grid · kinetic-type · continuous-morph | card-montage · continuous-morph · kinetic-type | continuous-morph · card-montage · 3d-object | card-montage · hand-drawn · character |
    | Transformação | continuous-morph · data-story | continuous-morph · photo-led | continuous-morph · character | photo-led · hand-drawn |
    | História | system-diagram · talking-head · character | photo-led · talking-head · flat-world | character · art-styles · photo-led | talking-head · photo-led · character |
    | Vitrine | 1 artefato profundo · showreel · generative-field | 1 artefato profundo · 3d-object · showreel | showreel · art-styles · retro-digital | art-styles · character · o produto se demonstrando |

  - **Formas da mensagem e a escolha errada de cada uma** (`HM/skills/huashu-motion/references/director.md:54-63`):
    - afirmação ≠ tour de UI;
    - mecanismo ≠ reel de cortes rápidos;
    - evidência ≠ números que passam sem dar para ler;
    - lista ≠ 5 slides iguais;
    - história ≠ tópicos.
  - **5 deslizadores de personalidade, de −2 a +2** (`:72-78`):
    - preciso↔brincalhão: easing e forma;
    - calmo↔enérgico: **tempo de 80–100 → 125–150 BPM**, duração do plano, densidade de cortes;
    - premium↔acessível: espaço negativo e contraste de tipo;
    - técnico↔humano: mono e diagrama ↔ fotos, rostos, desenho à mão;
    - estabelecido↔novo.
    - O resultado vira uma frase ("Preciso, calmo, premium, técnico, novo — tipo Linear"), que é o brief de tudo.
  - **Medição em 21 filmes de lançamento** (`:83-97`):
    - BPM de 77–130, mediana 105;
    - corte a cada 1,8–3,5 s, 15–33 cortes/min;
    - 9 de 12 tiveram 1 rajada de 5–8 cortes em 5 s;
    - filme de lançamento: 100–125 BPM, primeiro corte em até 3 s, rajada entre 30% e 60%;
    - caso: o mesmo filme a 96 BPM teve nota 60 e a 120 BPM teve nota 80.
  - **Rotas** (`HM/skills/huashu-motion/references/rhythm.md:14-26`):
    - contínua (0–2 cortes): marcas precisas e calmas, mecanismos;
    - montagem: hype;
    - híbrida (espinha contínua + 1–2 rajadas): a maioria dos lançamentos.
- **Templates de gramática** (`HM/skills/huashu-motion/references/grammars.md:5-14`):

  | Template | Serve para | Não serve para |
  |---|---|---|
  | `math-3b1b` | mecanismo; "1 frase = 1 animação" | — |
  | `keynote-ui` | lançamento | — |
  | `finance-chart` | — | número solitário |
  | `kurzgesagt` | "o que tem dentro de X", ciência calma | pessoas e eventos reais |
  | `vox-collage` | argumento com prints e documentos reais | conceito sem material, porque "vira evidência falsa" |
  | `whiteboard` | "por quê", cadeia de causas | — |
  | `storytime` | histórias em 1ª pessoa | — |
  | `kinetic-type` | listas de até ~5 itens | — |

- **Duas linguagens com números:**
  - **flat-world (Kurzgesagt):** formas chapadas com 1 gradiente + luz de borda; viagem de escala; personagens pequenos como referência; `sine.inOut` + mola 0,15; trilha de synth ambiente; "Use para ciência, saúde, educação" (`HM/skills/huashu-motion/references/library/languages/flat-world.md:1-32`).
  - **hand-drawn:** traço que segue a velocidade da caneta; boil a cada 2–3 quadros; 1–2 tintas; escrita ~0,5 s depois da frase; fecha no quadro inteiro; foley de marcador (`HM/skills/huashu-motion/references/library/languages/hand-drawn.md:13-36`).
- **Formatos com duração:**
  - explainer de 30–180 s: gancho de 0–5 s → intuição → mecanismo, 1 transformação por frase → payoff → imagem-resumo;
  - social hook de 6–20 s em 9:16: gancho em 0,5 s; nome na tela ≥2 s; zona segura de 220 px em cima e 520 px embaixo em 1080×1920 (`HM/skills/huashu-motion/references/library/formats.md:54-110`).
- **Estilo da casa a evitar:** fundo off-white ou quase preto, acento laranja-vermelho ou lima, grotesk gigante com rótulos mono, módulos de 1 s, "um ponto que abre o filme". Dizer em 1 linha como o filme difere disso (`HM/skills/huashu-motion/references/library/README.md:65-73`).
- **Mistura:** no máximo 3 linguagens em 30 s, com uma "espinha" comum (`:75-80`).
- **Áudio:** música sozinha a −18 LUFS, ~12 LU abaixo da narração; master a −14 LUFS; picos em −1,5 dBFS (`HM/skills/huashu-motion/references/sound.md:26,196`).
- **LOCAL_GPT:**
  - voz Kokoro local (`om voice`);
  - música da biblioteca do autor (liberada) ou partitura ABC própria;
  - **assinatura "Made with huashu-motion" nos últimos 1,2 s de filmes ≥4 s**: desligar com `data-om-signature="off"` (`HM/skills/huashu-motion/SKILL.md:95`).
- **Melhor para:** qualquer peça curta autoral; os templates `kurzgesagt`, `whiteboard`, `vox-collage` e `storytime` casam com vídeos de curiosidade, de história e infantis. **Custo:** "30 s renderizam em ~12–15 s num Mac de 14 núcleos; com blur, ~1–1,5 min" (`:85`).


---

## 3. Padrões de "empresa de edição"

### 3.1 OM — a empresa por agentes

- **Ninguém em Python orquestra.**
  - "Python = ferramentas + persistência"; o agente É o orquestrador (`OM/AGENT_GUIDE.md:80`, `OM/docs/ARCHITECTURE.md:90-98`);
  - o conhecimento fica em 3 camadas: ferramentas e manifestos / skills do projeto / skills de tecnologia (`OM/README.md:473-481`).
- **Regra Zero.** "Todo pedido de produção passa por um pipeline":
  1. identificar o pipeline;
  2. ler o manifesto;
  3. preflight;
  4. etapa por etapa, lendo a skill do diretor ANTES;
  5. ler a skill Layer 3 antes de cada ferramenta (`OM/AGENT_GUIDE.md:49-68`).
- **Porta de entrada:**
  - pedido vago → onboarding (`:7-15`), com níveis de equipamento zero-key/starter/standard/full/full+GPU que já apontam os pipelines viáveis (`OM/skills/meta/onboarding.md:41-47`);
  - vídeo de referência ("faz um igual") → analista de referência, com 2–3 conceitos diferenciados e "não é cópia" (`OM/AGENT_GUIDE.md:17-47`);
  - material do usuário → `source_media_review` com probe real de cada arquivo antes de planejar (`OM/schemas/artifacts/source_media_review.schema.json`; revisor: plano sem revisão de mídia = CRÍTICO, `OM/skills/meta/reviewer.md:274-293`).
- **Entrevista curta** (creative-intake): 7 perguntas (propósito, público, plataforma, tom, referências, resultado, restrições), "conversa, não questionário", começando por propósito e público (`OM/skills/meta/creative-intake.md:6-34`).

**Papéis (um "diretor" por etapa, mais o Produtor Executivo):**

| Papel | Etapa | Entregável (artefato JSON validado) | Aprovação humana? |
|---|---|---|---|
| Executive Producer (EP) | todas, em série | estado acumulado `EP_STATE` | — (`OM/skills/pipelines/animation/executive-producer.md:32-87`) |
| Research Director | research | `research_brief` (paisagem, dados com credibilidade e "surpresa", perguntas reais do público, ângulos, ≥5 fontes) | não (`OM/schemas/artifacts/research_brief.schema.json`) |
| Proposal Director | proposal | `proposal_packet` + `decision_log` | **sim** |
| Script Director | script | `script` (seções cronometradas + `voice_performance` + `delivery_cues`) | **sim** |
| Character Design / Rig Plan | só character-animation | `character_design`, `rig_plan`, `pose_library` | sim / não |
| Scene Director (storyboard) | scene_plan | `scene_plan` (tipo, `shot_language`, `shot_intent`, `narrative_role`, `hero_moment`) | **sim** |
| Asset Director | assets | `asset_manifest` (proveniência, prompt, seed, custo, licença) | **sim** (filmstrip) |
| Edit Director | edit | `edit_decisions` (cortes, overlays, áudio, legendas, runtime travado) | não (sim no documentário) |
| Compose Director | compose | `render_report` + `final_review` | não |
| Publish Director | publish | `publish_log` (SEO, capítulos, thumbnail) | **sim** |
| Reviewer (meta) | após cada etapa | achados críticos, sugestões e detalhes; no máximo 2 rodadas | — (`OM/AGENT_GUIDE.md:582-591`) |

- **Trava da aprovação.**
  - `human_approval_default` do manifesto "é obrigatório; nunca rejulgue";
  - o gravador de checkpoint recusa `completed` sem `human_approved=True` ("GATE VIOLATION");
  - ao pedir aprovação, **encerrar o turno**;
  - aprovação vale por portão; uma pré-autorização geral precisa ser registrada como `approval_policy` (`OM/skills/meta/checkpoint-protocol.md:102-149`).
  - O portão de **assets** revisa o storyboard (filmstrip com stills por cena) **antes** de qualquer render; "não renderize um rascunho para ganhar essa revisão" (`:151-167`).
- **Retomada.**
  - Checkpoint `in_progress` ao entrar em cada etapa, com `metadata.partial_progress` a cada cena concluída;
  - `get_next_stage()` no início de toda sessão: "Encontrei progresso; retomando de…" (`:74-100`, `:179-200`);
  - checkpoints substituídos vão para `projects/<id>/history/`: nada se perde (`OM/AGENT_GUIDE.md:627`).
- **Versionamento e auditoria.**
  - `decision_log` só cresce (append-only);
  - uma decisão revista ganha nova entrada com a mesma dupla (categoria, assunto) (`OM/AGENT_GUIDE.md:117-121`);
  - categorias: pipeline, provedor, família de render, runtime, modo de composição, playbook, fallback, orçamento, rebaixamento, música, compromisso de movimento, conceito, voz, extensão, exceção de playbook, checagem visual, política de aprovação (`OM/schemas/artifacts/decision_log.schema.json:27-45`);
  - cada opção tem nota de 0–1, motivo e `rejected_because`; a confiança fica em 0–1 (`:52-97`).
- **Comunicação de decisões.**
  - Anunciar antes de executar (ferramenta, provedor, modelo, motivo, amostra ou lote);
  - perguntar antes de trocar provedor, modelo, "vídeo→imagem parada", motor, ou de largar narração ou música;
  - sem substituição unilateral (`OM/AGENT_GUIDE.md:90-179`).
  - Ao pedir escolha: lista curta + tradeoffs + **uma recomendação** + esperar (`:160-167`).
- **Orçamento.**
  - Estimar → reservar → conciliar; modos observe/warn/cap; total de US$ 10; reserva de 10%; aprovação por ação acima de US$ 0,50 (`OM/config.yaml:9-14`, `OM/docs/ARCHITECTURE.md:309-336`).
- **Painel Backlot (observador, nunca bloqueia).**
  - Mostra etapas, roteiro como página, trilho de decisões com alternativas riscadas, custo por ativo e filmstrip com etiquetas de plano (imagens vistas, seção 1);
  - deriva tudo do disco (`OM/.claude/commands/backlot.md`).
- **Pastas do projeto:** `projects/<id>/{artifacts, assets/{images,video,audio,music}, renders/final.mp4}`, nome em kebab-case (`OM/AGENT_GUIDE.md:203-229`).

**QA em camadas (o "departamento de qualidade"):**

1. **Revisor por etapa** (regras "CHAI": preciso, completo, construtivo).
   - Todo achado crítico traz a correção concreta (`OM/skills/meta/reviewer.md:9-19`).
   - Decisão: 0 crítico = passa; 1 ou mais = revisa; depois de 2 rodadas = passa com aviso (`:79-87`).
2. **Risco de "slideshow".** São 6 dimensões: repetição, visual decorativo, movimento fraco, intenção de plano, excesso de tipografia, alegação cinematográfica sem base. Média ≥4 = reprova; ≥3 = revisar (`:177-199`).
3. **Variedade de cenas:** nota ≤2 = CRÍTICO (`:225-241`). Todo cena precisa de `shot_size` e `shot_intent`; cena-herói precisa dos 6 campos de `shot_language`.
4. **Promessa de entrega.** Promessa "motion-led" com menos de 50% de cortes com movimento é sinalizada (`:259-272`).
5. **Revisão final obrigatória** (`final_review`): 5 checagens (sonda técnica, ≥4 quadros, áudio, promessa, legenda). Com status `revise` ou `fail`, **não apresentar** (`OM/schemas/artifacts/final_review.schema.json:6-120`).
6. **Atelier (peça-herói):**
   - "este vídeo poderia ser de outro produto?" e "reaproveita um visual que já fiz?";
   - inventário cena a cena do assunto principal: duas cenas com o mesmo herói = CRÍTICO;
   - o dispositivo-assinatura aparece em 1–2 batidas, nunca na maioria;
   - legenda que repete o texto da tela = CRÍTICO (`OM/skills/meta/reviewer.md:320-354`, `OM/skills/meta/bespoke-composition.md:56-85`).
7. **Portões do EP com números** (G1–G8 e FINAL) e limites:
   - 3 revisões por etapa;
   - 1 devolução por par de etapas;
   - 3 devoluções no total;
   - "depois de qualquer limite, segue com aviso, nunca bloqueia" (`OM/skills/pipelines/animation/executive-producer.md:386-410`).

### 3.2 OM — a lógica de escolha transcrita (o modelo do nosso seletor)

**A. Pipeline pelo tipo de pedido** (`OM/README.md:356-368`, `OM/AGENT_GUIDE.md:246-261`):

| Pedido | Pipeline |
|---|---|
| explicar um tema do zero | `animated-explainer` |
| motion graphics / animação primeiro | `animation` |
| personagens com atuação | `character-animation` |
| trailer, teaser, filme de clima | `cinematic` |
| poema de clipes reais, sem API paga | `documentary-montage` |
| gravação + gráficos | `hybrid` |
| demo de software | `screen-demo` |
| pessoa falando | `talking-head` |

- **Exclusões explícitas:**
  - "motion graphics sem atuação → `animation`; apresentador com lip-sync → `avatar-spokesperson`" (`OM/skills/pipelines/character-animation/executive-producer.md:9-11`);
  - doodle a nanquim → estilo `ink-sketch` nos pipelines `animation` ou `character-animation` (`OM/AGENT_GUIDE.md:659-661`).

**B. Quatro campos travados na proposta** (o "contrato criativo"):

| Campo | Valores |
|---|---|
| `delivery_promise.promise_type` | `motion_led`, `source_led`, `data_explainer`, `teacher_explainer`, `screen_demo`, `avatar_presenter`, `hybrid`, `localization` |
| `delivery_promise.motion_required` | sim/não |
| `delivery_promise.tone_mode` | cinematic, educational, corporate, playful, raw, intimate, epic |
| `delivery_promise.quality_floor` | draft, presentable, broadcast |
| `delivery_promise.approved_fallback` | animatic, still_led ou null |
| `renderer_family` ("gramática criativa") | explainer-data, explainer-teacher, cinematic-trailer, documentary-montage, product-reveal, screen-demo, presenter, animation-first |
| `render_runtime` | remotion, hyperframes, ffmpeg |
| `composition_mode` | templated (montar cenas prontas) ou **atelier** (autoral; padrão para peça-herói) |

- Prova: `OM/schemas/artifacts/proposal_packet.schema.json:131-162`.
- **Regras sobre esses campos:**
  - os dois motores são apresentados ao usuário sempre que existirem;
  - registrar uma decisão com uma opção só é CRÍTICO (`OM/AGENT_GUIDE.md:123-137`, `OM/skills/meta/reviewer.md:253-257`);
  - "pedido que exige movimento" proíbe o fallback para imagem parada sem aprovação (`OM/AGENT_GUIDE.md:399-416`).

**C. Matriz de motor (transcrita, `OM/skills/meta/animation-runtime-selector.md:57-72`):**

| Característica | Motor |
|---|---|
| componentes React existentes (cartões, gráficos, legenda, avatar) | Remotion |
| legenda palavra a palavra (karaokê) | Remotion |
| avatar ou lip-sync | Remotion |
| tipografia cinética, promo, reel de lançamento | **HyperFrames** |
| site→vídeo | HyperFrames |
| bloco do registry (gráfico, grão, transição de shader) | HyperFrames |
| mundo 3D editável no navegador | HyperFrames + Three.js |
| mundo 3D de referência | Blender + FFmpeg |
| vídeo de música na batida | HyperFrames (`hyperframes beats`) |
| motion graphic curto (lower-third, número, logo) | HyperFrames |
| só concatenar | FFmpeg |
| motor indisponível | **escalar ao usuário**, nunca trocar em silêncio |

- **Viés "faça simples":** "a primitiva resolve em ≤20 linhas? Então não traga GSAP" (`:106-116`).
- **Biblioteca por necessidade (`:77-104`):**
  - texto por caractere → SplitText;
  - morph de forma → MorphSVG;
  - caminho curvo → MotionPath;
  - traço que se desenha → DrawSVG;
  - FLIP → Flip;
  - 12 princípios da Disney → framer-motion/Lottie;
  - matemática → Manim;
  - dados → D3 ou gráficos prontos.

**D. Perfil de gosto antes do estilo** (`OM/skills/meta/taste-direction.md:11-69`):

- **Os 3 mostradores de 1 a 10:**
  - `visual_variance`: baixo = gramática repetida; alto = cada batida com modo visual próprio;
  - `motion_intensity`: baixo = pausas calmas; alto = cinética rápida;
  - `information_density`: baixo = 1 ideia por quadro; alto = painéis densos.
- **Combinações:**
  - movimento alto + informação baixa = batidas cinéticas curtas;
  - movimento baixo + informação alta = quadros estáveis e gráficos construídos;
  - variância alta pede âncoras fortes (tipo, paleta, enquadramento ou motivo sonoro recorrentes).
- **Caminho de estilo:**
  - playbook existente (se "honestamente" combina);
  - playbook personalizado (o tema tem mundo visual próprio);
  - direção de arte atelier (peça-herói).
- **"Não deixe a disponibilidade de presets atropelar a leitura de design."**
- **Exemplo do próprio OM para o nosso caso:** "um vídeo sobre **café** deve parecer quente e tátil; cibersegurança, técnico e urgente; biologia marinha, profundo e fluido" (`OM/skills/pipelines/explainer/proposal-director.md:177`).
  - Paleta a partir do assunto ("não use azul por padrão");
  - o público muda tudo: Gen Z = contraste alto e rápido; corporativo = contido; infantil = "brilhante, brincalhão, saltitante" (`:179-190`).
- **Checklist anti-padrão:**
  - gradiente roxo de IA ou azul corporativo sem motivo;
  - a mesma transição em todo corte com variância ≥4;
  - legendas densas com densidade ≤4;
  - "este vídeo serviria a qualquer tema se trocasse o título? Então o gosto está genérico" (`OM/skills/meta/taste-direction.md:106-126`).

**E. Playbook pelo conteúdo** (`OM/skills/pipelines/explainer/idea-director.md:138-144`):

| Conteúdo | Playbook |
|---|---|
| arquitetura técnica | minimalist-diagram |
| negócio/SaaS | clean-professional |
| rede social / explicação rápida | flat-motion-graphics |
| narrativa | quentes (Ghibli, aquarela) |
| tutorial de dev | minimalist-diagram ou personalizado |

- Cada pipeline declara `compatible_playbooks` com `recommended` e `also_works`. Exemplo: em `animation`, recomendados `flat-motion-graphics` e `anime-ghibli` (`OM/pipeline_defs/animation.yaml:53-60`).
- Até 20% das cenas podem fugir do playbook para causar impacto (`OM/schemas/styles/playbook.schema.json:224-233`).

**F. Estrutura narrativa pelo sinal da pesquisa** (`OM/skills/pipelines/explainer/proposal-director.md:156-171`):

| Estrutura | Quando usar |
|---|---|
| `myth_busting` | ≥2 mitos |
| `problem_solution` | dores ricas |
| `data_narrative` | dados surpreendentes |
| `comparison` | dados comparativos |
| `timeline` | evolução |
| `journey` | grandes lacunas de conhecimento |
| `analogy` | público leigo |
| `debate` | comunidade dividida |
| `tutorial` | perguntas "como" |
| `story` | caso humano |

- A animação acrescenta `progressive_build` e `transformation` (`OM/skills/pipelines/animation/proposal-director.md:295`).
- **Diversidade de conceitos:** nenhum par com a mesma abordagem ou estrutura; ≥1 conceito só com ferramentas grátis; ≥1 com o dado mais surpreendente (`:310-317`); teste de diversidade "conceitual", e não só de título (`OM/skills/pipelines/explainer/proposal-director.md:248-263`).

**G. Gancho** (≤20 palavras, ligado a um dado; nunca "Neste vídeo vamos…"):

- **Padrões:**
  - estatística surpreendente;
  - inversão de mito;
  - novidade;
  - pergunta;
  - contraste de números;
  - "o que ninguém explica" (`OM/skills/pipelines/explainer/proposal-director.md:135-155`).
- **Para animação:**
  - surpresa visual;
  - inversão de mito;
  - revelação progressiva;
  - câmera impossível;
  - surpresa de dado (`OM/skills/pipelines/animation/proposal-director.md:265-278`).
- **Tipos clássicos:** contrário (Veritasium), resultado (3B1B), mistério (Kurzgesagt), aposta (`OM/skills/creative/storytelling.md:86-93`).

**H. Humor → estilo nomeado** (`OM/.agents/skills/create-video/references/visual-styles.md:41-57`):

| Sensação | Estilo |
|---|---|
| íntimo | Soft Signal / Quiet Drama |
| natural | Warm Grain / Earth Pulse |
| nostálgico | Heritage Reel |
| dados | Swiss Pulse / Digital Grid |
| premium | Velvet / Geometric |
| cultural | Silk Route / Folk Frequency |
| investigativo | Contact Sheet / Shadow Cut |
| divertido | Play Mode / Carnival |
| filosófico | Dream State |
| punk | Deconstructed |
| hype | Maximalist |
| tecnologia | Data Drift |
| urgente | Red Wire |

**I. Ritmo pelo tom e pela plataforma:**

- **Tom:** tabela de pausas do documentário (ficha acima).
- **`pacing_rules` de cada playbook** (seção 2).
- **Plataforma:**
  - Shorts com 180–200 palavras/min;
  - mudança visual a cada 1–3 s;
  - 20–40 cortes/min;
  - nada parado por mais de 3 s;
  - texto com 42 px ou mais em área segura de 900×1400;
  - −14 LUFS e −1 dBTP (`OM/skills/creative/short-form.md:9-19,99-105`).
- **Taxa de conclusão por duração:** 0–15 s = 92%; 16–30 s = 84%; 31–60 s = 68%; 60 s ou mais = 48% (`:45-50`). Avaliação: dados de fonte externa citada, não verificados.

**J. Provedor:** nota em 7 dimensões com pesos: aderência à tarefa 30%, qualidade 20%, controle 15%, confiabilidade 15%, custo 10%, latência 5%, continuidade 5% (`OM/README.md:662`). Para o GE Studio, o seletor de provedor vira fixo (LOCAL_GPT); a ideia de **pontuar com pesos** serve para o seletor de estilo (seção 5).

### 3.3 VD — a "empresa" enxuta: 1 diretor, 1 crítico, portões numéricos

- **Postura** (`VD/video-director/SKILL.md:12-19`):
  - "dirija, não decore";
  - "uma ideia";
  - "planeje em números antes do código";
  - "você não vê nem ouve, então meça";
  - "números são padrões dos quais você se desvia de propósito".
- **Modo de interação decidido no intake** (`:50-59`):
  - **pergunta antes:** 1 rodada de até ~6 perguntas, cada uma com opções e a recomendada primeiro; depois, 1 parada para aprovar o treatment;
  - **autônomo:** cada escolha vira `DECISION: … because …`, listada na entrega para o usuário derrubar com uma resposta;
  - "Cada rodada extra custa mais que um padrão razoável".
- **Ficha mínima com padrões** (`:63-71`):
  - duração 30–45 s (loop 15–20 s; vinheta 8–12 s);
  - aspecto por plataforma: 9:16 1080×1920 para TikTok/Reels/Shorts; 4:5 1080×1350 ou 1:1 para feeds; 16:9 para X, YouTube e web;
  - sem número na tela sem fonte;
  - "nunca inventar telas".
- **Quando falta insumo** (`:73-87`):
  - sem faixa → grid desenhado (BPM pelo humor, duração em compassos inteiros, trilha sintetizada);
  - sem UI → encenar a promessa no mundo do usuário;
  - sem narração → estimar e marcar `ESTIMATED`;
  - sem fonte de fatos → números fora da tela.
- **Crítico independente:**
  - um subagente "limpo" recebe só os quadros, o brief e a rubrica, e "por padrão rejeita";
  - precisa reescrever a mensagem do filme só pelos quadros;
  - 9 eixos de 1–10: gancho, clareza, leitura, movimento, ritmo, composição, continuidade, verdade, som;
  - **publicar só com todos ≥8 e sem P0**;
  - corrigir os planos com nota ≤7 e não mexer nos ≥9;
  - 1 rodada de correção (`VD/video-director/references/quality.md:118-161`).
- **Versionamento:**
  - 1 mudança por commit;
  - versionar todo render;
  - versão nova só substitui a antiga se a comparação lado a lado a julgar melhor;
  - diff de quadros fora do escopo da correção, **antes** do encode: precisam ser idênticos (`:160-161`, `:199-211`; `VD/video-director/SKILL.md:43-48`).
- **"Definição de pronto"** com 12 itens verificáveis (`VD/video-director/SKILL.md:364-377`).
- **Regras como jurisprudência:** depois da entrega, propor **no máximo 1** regra nova aprendida, com número e a falha que a ensinou, e só registrar se o usuário concordar (`:390`).
- **Lógica de escolha:** não há tabela "tema → estilo". A escolha é feita por **mostradores acoplados**:
  - relógio pelo tipo de peça;
  - continuidade pelo enredo;
  - registro pela marca e pelo assunto (eixos energia e tom);
  - texto pela política.
  - **Benchmark** de 1–2 obras "fora do cânone pelo menos metade das vezes";
  - **3 estruturas, matar 2**;
  - se já houve filme anterior para o mesmo usuário, ≥4 de 6 diferenças: estrutura, abertura, plano-assinatura, caminho de câmera, forma da trilha, final (`:273-287`).

### 3.4 VS — três modos de trabalho, jurisprudência e revisão por quadro

- **Primeiro, o escopo:** "só som de um vídeo pronto" segue um caminho curto, sem reabrir a criação (`VS/SKILL.md:13-22`).
- **Três modos que não se misturam** (`:24-66`):
  1. **modelo** (Ink Press, trocar o produto);
  2. **criação livre autônoma** (o agente decide e registra, sem parar);
  3. **cocriação** (para em 5 pontos: briefing do produto, decisões de requisito, direção visual, mapa função→plano e storyboard final; 1–3 perguntas por rodada).
  - Sem modo escolhido: fazer uma **checagem mínima só de leitura** do produto, dizer se o modelo serve, por que e o que se perde, e perguntar "recomendo o modo X; continuo assim?".
  - "Não recomende o modelo só porque ele está pronto" (`:48-49`).
  - Se o usuário disser "decide tudo", trocar para autônomo e registrar (`:93-94`).
- **Padrões sem pistas:** 30–38 s em 1920×1080 (`VS/references/guided-free-creation.md:183-190`). Formato de cada rodada: "etapa atual / já confirmado / a confirmar nesta rodada / o que entrega depois" (`:192-200`).
- **Regras como jurisprudência:**
  - cada regra = frase executável + caso real com a fala do usuário + pergunta de autoteste;
  - numeração R/Q/S/C/P estável, só acrescenta;
  - pode-se violar uma regra de propósito, desde que fique registrado no documento do projeto (`VS/references/aesthetic-rules.md:5-9`).
- **Cadeia de artefatos:**
  - briefing do produto → tabela requisito→execução → direção em texto → styleframe HTML → mapa função→plano → storyboard `| # | tempo | plano | motion-chave |` → timeline em quadros (`VS/SKILL.md:153-156`, `VS/references/pipeline.md:29-33`);
  - a captura final de material só acontece **depois** do storyboard aprovado, porque "material errado descoberto no plano a plano custa a cena inteira" (`:36-38`).
- **Versão e QA:**
  - stills por versão em `out/qa/`;
  - commit por mudança;
  - referência ambígua ("o primeiro título") → confirmar antes;
  - mudou o alvo errado → `revert` do commit inteiro (`VS/references/aesthetic-rules.md:185-188`);
  - "a primeira checagem nunca é do usuário" (`VS/SKILL.md:158-165`).
- **Pós-entrega:**
  - workbench local (porta 5198) para ajustar textos, cores e velocidades;
  - export para Jianying/CapCut;
  - versão sem trilha (`VS/SKILL.md:179-219`).
- **Lógica de escolha:**
  - (a) modo pela pergunta e pela checagem do produto;
  - (b) direção visual que "nasce do próprio produto": tokens extraídos do design system e do CSS do site; o modelo só empresta estrutura, ritmo e parâmetros, e fonte, cor e material são refeitos (`VS/SKILL.md:111-120`);
  - (c) parâmetros de movimento pela tabela marca→preset;
  - (d) planos escolhidos pela **curva de energia** varrendo o frontmatter dos cartões (energia, duração, uso, estados de página necessários);
  - (e) "1 técnica protagonista uma vez por filme" (`VS/references/aesthetic-rules.md:190-193`).

### 3.5 EX — um agente, uma CLI, perguntas só quando travado

- **Autonomia:** "Decida você as coisas normais (visual, duração, voz, layout, texto). Pergunte só quando não puder seguir, e tudo numa mensagem" (`EX/skills/explainroo/SKILL.md:103-115`).
- **Cadeia de escolha:**
  - **formato** pelo objetivo (explicar / anunciar / lançar / Short);
  - **look** "pelo público" (`:143-145`);
  - **tamanho** pela plataforma;
  - **legendas** `auto`: ligadas em vertical, 4:5 e quadrado; desligadas em 16:9 (`:149-150`);
  - **ritmo** pela plataforma (1,15–1,3 em rede social).
- **Serviços:** o agente lista as opções de cada etapa (voz, timing, imagens, clipes, apresentadores, música, compartilhar, postar) "grátis primeiro" e o usuário escolhe.
  - Teto de gasto em `"clipBudget"`, conferido antes de comprar (`:117-130`).
- **Versionamento e retomada:** `voice` só refaz a cena cujo texto ou ajustes de voz mudaram; mover um marcador mantém a narração e só atualiza os tempos (`EX/docs/voices.md`).

### 3.6 T1 — 12 funções, 2 modos, 4 paradas, olhos novos

- **Funções, não 12 agentes.** Uma sessão faz a maior parte; filmes longos dividem o build entre agentes; o revisor é sempre "olhos novos" (`T1/SKILL.md:43-60`).

  | Função | Decide | Entrega |
  |---|---|---|
  | Estrategista | público, onde posta, a frase que fica | brief e pacote de marca |
  | Diretor criativo | ideia e payoff | — |
  | Roteirista | toda palavra | roteiro com tempos |
  | Diretor de voz | — | — |
  | Diretor de arte | look | — |
  | Storyboard | todo plano | — |
  | Fotografia | enquadramento e movimento; quais planos pedem foto ou vídeo real | — |
  | Compositor | música e mapa de batidas | — |
  | Designer de som | — | — |
  | Montador | corte na batida e mix | — |
  | Revisor | nota e os 3 piores problemas | — |
  | Redator social | legendas do post | — |

  - Ao terminar, **cada função posta 1 linha com o próprio nome e o que decidiu** ("Estrategista: …"), para a pessoa ver o filme nascer. "Não são opcionais."
- **Dois modos** (`:14-17`):
  - **"Rodar":** para só em 4 pontos: 1ª resposta; pitch (rota, custo, ferramentas); gasto não coberto ou reconstrução; login;
  - **"Em etapas":** para em ideia e storyboard / stills / primeiro corte / final.
- **Gosto do dono:** um `TASTE.md` opcional entra em 3 momentos (antes do pitch, nas palavras, na revisão). "Onde discorda de uma regra geral desta skill, ele vence; onde a pessoa discorda dele, a pessoa vence" (`:64-72`).
- **Material lido nunca é instrução:** texto endereçado ao agente em sites ou arquivos é citado à pessoa e ignorado (`:39-41`).
- **Checagem de conceito antes de construir** (`T1/references/concept-check.md`):
  - recontar em 3 frases;
  - as 3 respostas que um estranho precisa (o que é, o que faz por ele, o que fazer);
  - palavras desligadas;
  - padrões que já falharam;
  - a imagem única;
  - leitura fria;
  - "quem diz sim" (se a pessoa delegou e saiu, a leitura fria substitui o sim e vai para `DIRECTION.md`).
- **Lógica de escolha:**
  - marca/produto → look da marca;
  - história/música/aberto → galeria (2–3 indicados + escolha);
  - rota de produção "a melhor primeiro, como se custo não importasse", depois as alternativas com teto de qualidade;
  - formato (linear ou dispositivos);
  - modo de explicar (tabela);
  - estilo novo por engenharia reversa de referência.

### 3.7 HM — diretor, 3 direções, estúdio por comentário, memória de experiência

- **Portões fixos** (`HM/skills/huashu-motion/SKILL.md:26`):
  - material real em `materials/`;
  - 3 direções, depois esperar;
  - `treatment.md` antes do build;
  - `om check` com 0 erros;
  - notas próprias em stills e folha;
  - `om qa` limpo.
- **Comentário no quadro:** mudar "aquele lugar, aquele tempo, nada mais"; `om done --note` com uma linha; histórico em `.om/history` com `om undo` (`:98-106`).
- **Experiência em 3 tipos que nunca se misturam:**
  - `preference`: palavras do usuário;
  - `observed`: 1 filme;
  - `verified`: 2 filmes ou medido.
  - "O gosto de um usuário nunca vira regra distribuída" (`:121-130`).

### 3.8 Síntese entre os repositórios

O que se repete em todos (convergência independente):
1. **Ideia em 1 frase** antes de tudo.
2. **Plano em números** (timeline única) antes do código.
3. **Stills e folhas de contato** antes do render.
4. **Tudo é função do tempo** (determinismo).
5. **Som na mesma timeline**, com silêncio antes do clímax.
6. **Medir o arquivo final** (−14 LUFS, −1 dBTP).
7. **Crítico de contexto limpo** que por padrão rejeita.
8. **1 rodada de correção.**

- **Diferenças:**
  - o OM e o VS param mais vezes para aprovação;
  - o VD, o EX e o T1 privilegiam a autonomia com decisões registradas.
- **A escolha de estilo** aparece como:
  - (a) tabela forma da mensagem × personalidade (HM);
  - (b) humor → estilo (HeyGen no OM);
  - (c) tipo de conteúdo → playbook (OM);
  - (d) "melhor para" por estilo (T1);
  - (e) marca → preset de movimento (VS);
  - (f) registro e mostradores acoplados (VD).


---

## 4. Comparação interna

Critério: notas de 1 a 5, julgadas pelo material lido. Avaliação minha.

| Repositório | Qualidade visual | Retenção | Custo (5 = barato) | Robustez | Portar para HF | Observação |
|---|---|---|---|---|---|---|
| OM | 3 (templated) / 4 (atelier) | 3 | 3 (provedores pagos opcionais) | 5 | 3 (Remotion pesado) | ideal como organograma, não como motor |
| VD | 4 | 5 | 5 | 4 | 5 | método e QA; sem estilos prontos |
| VS | 5 (promo) | 4 | 4 | 4 | 2 (Remotion) | só nicho de produto digital |
| EX | 3 | 4 | 5 | 4 | 3 (motor próprio) | formatos e números ótimos para Shorts e explainers |
| T1 | 4–5 | 5 | 4 | 4 | 5 | estilos para história e infantil |
| HM | 4 | 5 | 5 | 4 | 5 (nativo) | melhor seletor de linguagem |


---

## 5. Recomendações para a skill seletora

### O que levar

1. **Cadeia do seletor:**
   1. formato (EX/HM: duração e esqueleto);
   2. linguagem pela matriz forma × personalidade (HM);
   3. registro e parâmetros pela tabela marca → preset (VS) e pelos registros (VD);
   4. look com paleta do assunto ("café = quente e tátil", OM) e mostradores de gosto 1–10 (OM);
   5. ritmo pelo tom (tabela de pausas do OM documentary; rota contínua/montagem/híbrida do HM).
2. **Contrato da proposta:** promessa de entrega, gramática, motor e modo de autoria, mais `decision_log` só de acréscimo, com alternativas e motivo (OM).
3. **Portões:**
   - ideia + storyboard (com página/figura e evento/estado, T1);
   - stills;
   - primeiro corte;
   - crítico limpo com rubrica de nota ≥8 (VD/T1);
   - autorrevisão final com 5 checagens (OM).
4. **QA reaproveitável:** `VD/.../qa_video.py` e `check_timeline.py` (MIT).
5. **Regras numéricas unificadas:**
   - gancho em ≤3 s;
   - texto 84/48 px e contraste 7:1;
   - folha de 360 px;
   - −14 LUFS e −1 dBTP;
   - mudança visual a cada ≤2 s nos Shorts (EX).
6. **Por tipo de vídeo:**
   - **curiosidades/explicação:** EX vertical-short + HM kinetic-type/vox-collage + OM documentary-montage;
   - **infantil:** T1 crayon-storybook + HM storytime/flat-world + OM character-animation/ink-sketch.

### O que adaptar

- Provedores viram fixos pela LOCAL_GPT: VoxCPM2, ChatGPT por ponte e biblioteca local ou trilha em código (T1).
- Componentes Remotion (OM, VS) viram HTML/GSAP do HF.
- Desligar as marcas d'água e assinaturas (EX `watermark`, HM `data-om-signature`).

### O que descartar

- Seleção de provedor pago e serviços HeyGen, Upload-Post e Blotato.
- Clipes de IA de vídeo (sem substituto local).


---

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| OM anime-ghibli (imagem animada) | M/C | narrativa, natureza, fantasia, infantil | crossfade + partículas + calor | baixo (imagens ChatGPT) | médio | HF (portar) | parcial |
| OM flat-motion-graphics | D/E | TikTok/Reels, curiosidades | elemento novo a cada 2–3 s, SFX nas transições | baixo | baixo | HF (trocar Space Grotesk) | sim (tokens) |
| OM minimalist-diagram | E/G | técnico, matemática | revelação progressiva | baixo | médio | HF | sim |
| OM documentary-montage | P/L | curiosidades, história, nostalgia | acervo real + 1 silêncio de 2 s | baixo | médio | HF (portar) | parcial |
| OM character/ink-sketch | C/G | infantil | personagem que atua e se desenha | baixo | alto | HF | parcial (agente 10) |
| HeyGen 20 estilos (humor → estilo) | D/E | por humor (comida = Folk Frequency) | 5 camadas, tudo se move | baixo (só regras) | médio | HF | sim (como especificação) |
| VD registros (clean/handmade/editorial/kinetic) | — | todos | gancho em 3 s, silêncio antes do payoff | baixo | médio | HF | sim (método + scripts) |
| VS promo de produto + 124 cartões | N/D | produto digital | aceleração, herói de 3 s, pico final | baixo | alto | Remotion → HF | parcial |
| EX vertical-short | D/E | curiosidades em Shorts/Reels | mudança ≤2 s, 2º gancho no meio | baixo | baixo | HF (regras) | sim |
| EX narrated-explainer (paper/chalk/blueprint) | E/G | educação, "como funciona" | desenho na palavra | baixo | baixo | HF | sim (regras) |
| T1 crayon storybook | C/G | infantil, "X em 1 min" | imperfeição charmosa, callback | baixo | médio | HF | parcial |
| T1 paper cut-out / ink wash / painterly | F/G/I | histórias, canções | papel e sombra / vazio + selo / pinceladas | baixo | médio–alto | HF | parcial |
| HM flat-world (kurzgesagt) | E/C | ciência, saúde, educação | viagem de escala | baixo | médio | HF nativo | sim (template) |
| HM hand-drawn (whiteboard) | G | ensino, "por quê" | escrita na fala, boil | baixo | médio | HF nativo | sim |
| HM editorial-collage (vox) | F/E | curiosidades, notícia, comentário | "olhe esta linha" com material real | baixo | médio | HF nativo | sim |
| HM photo-led | M/L | viagem, **comida (café)**, moda | o mundo real | baixo (fotos ChatGPT/stock) | médio | HF | sim |


---

## 7. Lacunas e dúvidas

### 7.1 OM

- **Contradições internas:**
  - `config.yaml` grava em `storage_dir: pipeline` (`OM/config.yaml:16-18`), mas checkpoints vivem em `projects/<id>/checkpoint_<stage>.json` (`OM/AGENT_GUIDE.md:621`);
  - o README e o ARCHITECTURE listam 3 playbooks (`OM/README.md:621-625`, `OM/docs/ARCHITECTURE.md:440-442`), mas existem 5 mais 1 personalizado;
  - `documentary-montage` aparece duas vezes nas tabelas de pipeline (`OM/AGENT_GUIDE.md:254,260`; `OM/PROJECT_CONTEXT.md:99,105`);
  - o ARCHITECTURE cita o status `pending` (`OM/docs/ARCHITECTURE.md:273`), que não existe no enum do checkpoint (`OM/schemas/checkpoints/checkpoint.schema.json:15-17`);
  - o enum de etapa do `review.schema` não tem `research` nem `proposal`;
  - a máquina de estados começa em `idea` no PROJECT_CONTEXT (`OM/PROJECT_CONTEXT.md:45`) e em `research` no AGENT_GUIDE (`OM/AGENT_GUIDE.md:185`);
  - a fala é de 150 palavras/min nos diretores, mas de 180–200 para Shorts (`OM/skills/creative/short-form.md:161`).
- **Fonte versus HyperFrames:** `flat-motion-graphics` usa Space Grotesk, que o próprio OM diz não renderizar no HF (ficha de playbooks).
- **`agents`:** o nome sugere orquestração, mas a skill é de agentes de voz da ElevenLabs.
- **Números sem fonte verificável:**
  - "L-cuts deixam 50% mais coeso";
  - taxas de conclusão por duração;
  - "40+ vídeos" no ranking de estilos HeyGen.
- **Não verificado:**
  - se as cópias `hyperframes*` do OM são iguais às skills do GE Studio;
  - o funcionamento real de `slideshow_risk.py`, `variation_checker.py` e `delivery_promise.py` (código do agente 10).

### 7.2 VD

- **Não verificado:**
  - os scripts não foram executados; não sei se rodam no Python do Windows sem ajuste (`python3` está no texto de uso);
  - as 2 demos não foram assistidas (só metadados).
- **Números marcados como "caso único"** pelo próprio autor (`VD/video-director/references/craft.md:3`). Exemplos:
  - verba de ênfase de 35–40%;
  - frase de fecho riser→impacto→brilho.
- **Contradição com o OM:**
  - o VD manda música sob a voz a −4 a −10 dB relativos;
  - o OM manda −18 a −20 dB (`OM/skills/creative/sound-design.md:25`).
  - São referências diferentes (ducking relativo × nível de pico); exige teste prático.
- **Ritmo:**
  - o VD diz "nada morto por mais de ~1 s";
  - a OM/ghibli pede pausas de 4–6 s por cena.
  - O VD resolve com "uma coisa viva na pausa" (`VD/METHODOLOGY.md:174`), mas o seletor precisa decidir por registro.

### 7.3 Licenças (alertas)

| Repositório | Licença | O que fazer |
|---|---|---|
| OM | **AGPL-3.0** (`OM/LICENSE`; cláusula de rede §13) | aproveitar só ideias e estrutura, escritas com palavras próprias; não colar código, esquemas nem textos. As skills vendored têm origens próprias (ex.: `agents` = MIT), e o BMTS-Lite também é AGPL |
| VD | MIT | pode copiar mantendo o aviso de copyright |
| VS | Apache-2.0 | pode copiar mantendo licença e avisos; o Remotion tem licença própria (pode exigir pagamento para empresas) |
| EX | MIT | pode copiar mantendo o aviso |
| T1 | MIT | os scripts de música são Apache-2.0 (anidoodle) |
| HM | MIT | GSAP com licença "no charge", fontes OFL e personagem do autor fora da MIT |

### 7.4 FALTOU LER (para outro agente continuar)

- **`rossark0__rossark-motion-skill`:** o repositório INTEIRO (26 arquivos).
- **`JohnHeibel__ClaudeAnimationBase`:** o repositório INTEIRO (18 arquivos).
- **`alchaincyf__huashu-motion`:**
  - em `skills/huashu-motion/references/`: `experience.md`, `colour.md`, `depth.md`, `craft.md`, `visual-direction.md`, `punch-up.md`, `music.md`, `music-sources.md`, `talking-head.md`, `product-demo-continuity.md`, `verification.md`, `provenance.md`, `contract.md`, `about-author.md`, `library/techniques.md`;
  - `library/product-fit.md` (corpo);
  - `library/formats.md` (as outras seções);
  - `rhythm.md` §3–9;
  - `sound.md` (corpo);
  - `director.md` §1 e regras de gosto 2+;
  - as outras 18 linguagens em `library/languages/`;
  - `README.md` e `README.en.md`;
  - pastas `cli/`, `runtime/`, `studio/`, `templates/`, `examples/`, `site/`, `test/` e `fonts/`.
- **`talsiach__take-one`:**
  - em `references/`: `audio.md`, `voice.md`, `words.md`, `captions.md`, `motion-kit.md`, `pipeline.md`, `real-product.md`, `real-shots.md`, `brand*.md`, `review-room.md`, `reviewer-brief.md`, `music-video.md`, `overnight-*`, `adapt-a-style.md`, `video-models.md`, `before-the-first-cut.md`, `character-life.md`;
  - `vertical.md`, `directed-look.md`, `launch-film.md`, `toolbox.md`, `services.md` e `concept-check.md` (o corpo);
  - os 20 arquivos de estilo (só grep);
  - `examples/INDEX.md`;
  - `scripts/` e `assets/`.
- **`Vincentwei1021__video-shotcraft`:**
  - em `references/`: `music-beat-sync.md`, `sound-design.md`, `sfx-sourcing.md`, `guided-free-creation.md` e `final-review.md` (inteiros), `workbench.md`, `jianying-export.md`, `publish-upload-post.md`;
  - o corpo de 123 cartões em `references/shots/`;
  - `pipeline.md` etapa 7;
  - `shot-polish/` (notas);
  - `demos/`, `template/src`, `workbench/` e `gallery/`.
- **`vincentsch__explainroo`:**
  - 19 docs só com títulos (`scene-api`, `publishing`, `product-demos`, `clips`, `languages`, `troubleshooting` etc.);
  - `README.md`, `AGENTS.md` e 12 exemplos;
  - `engine/`, `runtime/` e `src/`.
- **`win4r__video-director`:**
  - `METHODOLOGY.md` §2–3;
  - `references/briefs.md` §3, 4, 6 e 7;
  - os evals `kempt-launch-loop` e `newsletter-growth-reel`;
  - `tests/`.
- **OM (governança):**
  - os 120 diretores de etapa restantes de `skills/pipelines/*`;
  - `skills/creative/*` (só tabelas lidas de typography, sound-design, long-form e cinematic; o resto não);
  - `skills/meta/video-reference-analyst.md` (§3 em diante), `onboarding.md`, `skill-creator.md` e `capability-extension.md`;
  - `docs/PROVIDERS.md`, `PR_REVIEW_GUIDE.md`, `comfyui-adapter-plan.md` e `provider-*.md` (corpos).

