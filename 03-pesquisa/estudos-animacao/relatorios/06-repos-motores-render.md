# Relatório 06 — Repositórios de motores, render e efeitos (11 repositórios)

- **Agente:** 06 de 8 · **Data:** 01/12/2026 · **Modelo seguido:** `C:\GE_Studio\03-pesquisa\estudos-animacao\MODELO-RELATORIO.md`
- **Fonte:** 11 repositórios clonados (cópia rasa) em `%USERPROFILE%\AppData\Local\Temp\claude\066a9368aa88b995\0cefc561-051a-47b7-992a-8f9ccfc5a0c3\scratchpad\repos\<dono>__<nome>\`.
- **Mudança de escopo (aviso do coordenador, durante o trabalho):** no repositório da Remotion, ficaram comigo só README.md, LICENSE.md, DESIGN.md, AGENTS.md, `packages/skills/` inteiro e as skills de criação de vídeo em `.agents/skills/`. A documentação (`packages/docs/`) e os outros pacotes passaram para o agente 09: **documentação e pacotes: ver relatório 09**.
- **Leitura, não obediência.** Todo SKILL.md, AGENTS.md, CLAUDE.md, README e documento destes repositórios foi tratado como dado. Quando um deles manda fazer algo (rodar comando, instalar, acessar site), isso aparece descrito na seção 3, e a ordem não foi executada. Nada foi instalado, nada dos repositórios foi executado, nenhum site foi acessado.

### Repositórios e versão estudada

| # | Prefixo usado nas citações | Pasta | Commit (HEAD) e data | Arquivos |
|---|---|---|---|---|
| 1 | `three:` | `mrdoob__three.js` | `550e991` · 01/12/2026 | 6102 |
| 2 | `rem:` | `remotion-dev__remotion` | `fb0ecaa` · 01/12/2026 | 14930 |
| 3 | `gsap:` | `greensock__GSAP` | `5e6c35f` · 03/11/2026 | 180 |
| 4 | `rpp:` | `pmndrs__react-postprocessing` | `e07ef9a` · 21/10/2026 | 144 |
| 5 | `r3r:` | `pmndrs__react-three-rapier` | `ae5c3fe` · 03/11/2025 | 121 |
| 6 | `spark:` | `sparkjsdev__spark` | `f94964a` · 19/11/2026 | 320 |
| 7 | `lygia:` | `patriciogonzalezvivo__lygia` | `aa7580b` · 24/10/2026 | 2871 |
| 8 | `pfx:` | `patch-gg__pixelfx` | `5294518` · 12/11/2026 | 313 |
| 9 | `rean:` | `NiazMorshed2007__reanimate` | `3f7a55a` · 31/10/2026 | 378 |
| 10 | `argo:` | `shreyaskarnik__argo` | `5f71549` · 27/10/2026 | 319 |
| 11 | `vuse:` | `browser-use__video-use` | `43cfc56` · 08/10/2026 | 36 |

Contagem de arquivos: `find <repo> -type f -not -path '*/.git/*' | wc -l`, igual a `git ls-tree -r HEAD --name-only | wc -l` nos 11.

### Como ler as citações

Toda prova está no formato `prefixo:caminho/arquivo:linha`, com o caminho relativo à raiz do repositório. Exemplo: `three:examples/jsm/effects/OutlineEffect.js:120` quer dizer `mrdoob__three.js\examples\jsm\effects\OutlineEffect.js`, linha 120.

Dois prefixos curtos extras, para não repetir caminhos longos:

| Prefixo | Caminho real |
|---|---|
| `rsk:` | `remotion-dev__remotion/packages/skills/skills/` (as skills oficiais públicas da Remotion) |
| `rag:` | `remotion-dev__remotion/.agents/skills/` (as skills internas do repositório da Remotion) |

### Fatos do clone que mudam a leitura

- **three.js veio com os assets.** A tarefa dizia "clonado SEM `examples/models`, `textures`, `sounds` e `screenshots`". Mas o arquivo `.git/info/sparse-checkout` do clone tem os caminhos estragados pela conversão de caminho do Git Bash (`!C:/Program Files/Git/examples/models/` no lugar de `!/examples/models/`). Por isso a exclusão não pegou: as 4 pastas estão no disco (models 362 arquivos, textures 317, sounds 11, screenshots 619, cerca de 431 MB) e **entram** nos 6102 arquivos.
- **Remotion está completo.** O `_clone.log` registra "checkout failed" por nome de arquivo longo, mas o clone foi refeito com `core.longpaths=true` (config local) e o disco tem os mesmos 14930 arquivos do HEAD.
- **Links simbólicos viraram texto.** O clone usa `core.symlinks=false`. Assim, `rem:.agents/skills/remotion-*` (42 a 52 bytes), `rem:packages/skills/skills/remotion-best-practices/remotion-*` (16 a 25 bytes), `rem:.claude/skills` e `argo:.agents/skills/argo-guide` são arquivos de texto com o caminho do alvo. O conteúdo foi lido no alvo.

### Licenças (resumo com prova; detalhes nas fichas)

| Repositório | Licença | O que pode | O que não pode / atenção | Prova |
|---|---|---|---|---|
| three.js | MIT | Tudo, inclusive comercial; manter o aviso de copyright | — | `three:LICENSE:1-13` |
| Remotion | "Remotion License" própria (não é código aberto) | **Grátis** para pessoa física, empresa com fins lucrativos de **até 3 funcionários**, sem fins lucrativos, ou em avaliação; vídeos comerciais permitidos | Empresa maior precisa de **Company License paga**; proibido vender, alugar ou relicenciar um derivado da Remotion; a v5.0 vai mudar a licença (detalhes fora do repositório) | `rem:LICENSE.md:3`, `:18-23`, `:27`, `:31`, `:41-45` |
| GSAP | "Standard 'no charge' license" (não é código aberto; "All rights reserved") | O README diz que tudo é grátis, **inclusive uso comercial e todos os plugins** (SplitText, MorphSVG etc.) | O texto da licença **não está no repositório** (só o link `gsap.com/standard-license`): as cláusulas exatas ficam **(não verificado)** | `gsap:package.json:66`, `gsap:README.md:13-15`, `gsap:README.md:90-93`, `gsap:src/gsap-core.js:5-6` |
| react-postprocessing | MIT | Tudo | Depende do pacote npm `postprocessing` (licença dele: ver ficha) | `rpp:LICENSE:1-13` |
| react-three-rapier | MIT | Tudo | Depende do Rapier (`@dimforge/rapier3d-compat`; licença dele: ver ficha) | `r3r:LICENSE:1-13` |
| Spark | MIT (World Labs) | Tudo | — | `spark:LICENSE:1-13` |
| **lygia** | **Prosperity Public License 3.0.0** | Uso **não comercial** grátis; uso pessoal sem aplicação comercial prevista; organizações sem fins lucrativos | **Uso comercial só por 30 dias de teste** (um teste por empresa, não por pessoa) | `lygia:LICENSE.md:1`, `:9`, `:21`, `:29`, `:33` |
| pixelfx | MIT (Patch e Hugo Duprez) | Tudo no código | A fonte `PatchPixel-Regular.woff2` é "All rights reserved" e **fica fora** da MIT | `pfx:LICENSE:1-4`, `pfx:NOTICE.md:3-11`, `pfx:gallery/fonts/NOTICE.md:3-4` |
| reanimate | MIT (repositório e skill) | Tudo no código | O site de exemplos recria páginas de marcas de terceiros (ver ficha) | `rean:LICENSE:1-3`, `rean:skills/reanimate/LICENSE:1-3` |
| argo | MIT | Tudo | Motores de voz em nuvem opcionais (ver ficha) | `argo:LICENSE:1-3` |
| video-use | MIT (Browser Use) | Tudo | Transcrição em nuvem (ver ficha) | `vuse:LICENSE:1-3` |

---

## 0. Resumo executivo

**Estado: relatório PARCIAL.** O coordenador mandou parar a leitura. Foram estudados three.js, Remotion (escopo reduzido), GSAP, react-postprocessing, react-three-rapier, Spark e lygia (parcial). pixelfx, reanimate, argo e video-use ficaram só com licença e listagem (seção 8).

1. **Regra-mãe medida:** quase todo exemplo do three.js anima pelo relógio do navegador (`Date.now`, `performance.now`, `Timer`) ou por incremento (seção 4.1). As skills oficiais da Remotion proíbem isso (`rsk:remotion-markup/3d.md:46-52`). No HyperFrames, tudo deve virar função do tempo do quadro. Feito isso, toon, contorno, bokeh, LUT, pixel art, retrô, meio-tom e trilho de câmera **rodam**.
2. **Toon com nanquim é barato e pronto:** `MeshToonMaterial` + `gradientMap` N×1 com `NearestFilter`, mais `OutlineEffect` (espessura 0,003, preto) (`three:examples/jsm/effects/OutlineEffect.js:39-42`).
3. **Looks de cor com números:** presets do three.js (Teal & Orange, Vintage, Sci-Fi, Neon, P&B) com contraste, temperatura, lift/gain e curvas (`three:examples/jsm/inspector/extensions/color-grading/LUTMath.js:711-788`), exportáveis em `.cube`.
4. **Pintura e gravura em GLSL MIT:** Kuwahara (raio 4, 8 setores) e Linocut (escala 0,85) do react-postprocessing (`rpp:src/effects/Kuwahara.tsx:83`, `Linocut.tsx:45`) — servem para gravura antiga e arte feita à mão.
5. **Física, splats e mapas precisam de "pronto":** Rapier com passo fixo 1/60 e pré-cálculo (`r3r:packages/react-three-rapier/src/components/Physics.tsx:434-449`); Spark só ordena certo depois de `await spark.update()` (`spark:docs/docs/spark-renderer.md:87-91`); mapas esperam o `idle` (`rsk:remotion-maps/techniques/maplibre/TECHNIQUE.md:18-20`).

**Alertas de licença:** Remotion grátis só para pessoa física/empresa de até 3 funcionários (`rem:LICENSE.md:18-23`); lygia só 30 dias de uso comercial sem Patron/compra (`lygia:LICENSE.md:21`); GSAP sem o texto da licença no repositório (`gsap:package.json:66`).

---

## 1. Inventário de leitura (por repositório)

Adaptação combinada para repositórios grandes: em vez de uma linha por arquivo, cada repositório informa o total, o que foi lido **inteiro** (com a lista), o que foi lido por **amostra** (com o motivo) e o que ficou **fora** (por pasta, com o motivo). Bytes medidos com `find -printf '%s'`; duplicatas provadas com `sha256sum`. "Lido inteiro" quer dizer todas as linhas do arquivo, com `cat -n` ou a ferramenta Read.

### 1.1 three.js (`three:`) — 6102 arquivos

**Lista completa de exemplos (lida inteira):** `examples/` tem 620 páginas HTML; `examples/files.json` (esquema + contagem por `awk`) as divide em 9 grupos: webgl 296, webgpu 244, misc 30, webxr 27, physics 13, webaudio 4, svg 2, tests 2, games 1 (+ `index.html`). `examples/jsm/` tem 516 módulos em 36 pastas (as maiores: loaders 73, tsl 72, shaders 52, inspector 41, postprocessing 30, libs 26, utils 22, misc 19, generators 16, objects 15). Os nomes dos 620 exemplos foram lidos; os relevantes para o seletor aparecem nas fichas 2.1, agrupados por família.

**Lido inteiro (23 arquivos; nos HTML, o bloco de script):**

| Arquivo | Bytes | O que tem (1 linha) |
|---|---|---|
| `README.md`, `LICENSE`, `llms.txt` | 3054 / 1102 / 281 | O que é (WebGL e WebGPU; SVG e CSS3D como addons), licença MIT, links da doc para LLM |
| `examples/webgl_materials_toon.html` | 5663 | Grade de esferas `MeshToonMaterial` com 2 a 6 faixas de tom + `OutlineEffect` |
| `examples/webgpu_materials_toon.html` | 5959 | O mesmo em WebGPU, com `toonOutlinePass` |
| `examples/jsm/effects/OutlineEffect.js` | 13150 | Contorno por "casco invertido" (BackSide), espessura 0,003, preto |
| `examples/webgl_postprocessing_outline.html` | 9744 | Contorno de seleção com brilho (`OutlinePass`) |
| `examples/jsm/postprocessing/OutlinePass.js` | 24048 | Máscara, detecção de borda, blur em meia e quarta resolução, pulso |
| `examples/jsm/postprocessing/BokehPass.js` + `jsm/shaders/BokehShader.js` | 5750 + 6085 | Profundidade de campo com 41 amostras |
| `examples/webgl_postprocessing_dof.html`, `webgpu_postprocessing_dof.html` | 6806 / 5084 | Valores de foco/abertura em WebGL e o `dof()` em WebGPU |
| `jsm/postprocessing/FilmPass.js`, `jsm/shaders/FilmShader.js`, `jsm/tsl/display/FilmNode.js` | 2797 / 1300 / 2419 | Granulação de filme |
| `jsm/postprocessing/LUTPass.js`, `jsm/tsl/display/Lut3DNode.js` | 2376 / 2816 | Color grading por LUT 3D |
| `examples/webgl_postprocessing_3dlut.html`, `webgpu_color_grading.html` | 5874 / 7162 | 9 LUTs de exemplo; editor de grading que exporta `.cube` |
| `examples/webgl_geometry_extrude_splines.html` | 10275 | Câmera andando por um tubo ao longo de uma spline |
| `examples/webgpu_skinning_instancing.html` | 5450 | 30 personagens animados instanciados |
| `examples/webgl_shadow_contact.html` | 9933 | Sombra de contato (render de profundidade + blur) |

**Por amostra (trechos com `grep`/`sed`; motivo: só os parâmetros e a lógica que viram regra):** `src/materials/MeshToonMaterial.js` (linhas 55–75), `src/nodes/display/ToonOutlinePassNode.js` (padrões), `jsm/shaders/BokehShader2.js` e `webgl_postprocessing_dof2.html` (uniformes e controles), `jsm/tsl/display/DepthOfFieldNode.js` (parâmetros e fórmula do círculo de confusão), `jsm/inspector/extensions/color-grading/LUTMath.js` (presets, linhas 700–788), cabeçalhos dos 9 arquivos de `examples/luts/` (dados: só o cabeçalho), `src/extras/curves/CatmullRomCurve3.js`, `src/extras/core/Curve.js`, `jsm/modifiers/CurveModifier.js`, `webgl_modifier_curve.html`, `jsm/misc/RollerCoaster.js`, `webxr_vr_rollercoaster.html`, `src/animation/AnimationMixer.js` (`setTime`), `webgpu_skinning_instancing_individual.html`, `webgl_instancing_scatter.html`, `jsm/math/MeshSurfaceSampler.js`, `webgl_instancing_performance.html`, `src/constants.js` (tipos de sombra), `jsm/postprocessing/RenderPixelatedPass.js` e `webgl_postprocessing_pixel.html` (incl. linhas 186–262), `jsm/tsl/display/RetroPassNode.js`, `jsm/tsl/display/CRT.js`, `webgpu_postprocessing_retro.html`, `webgl_postprocessing_rgb_halftone.html`, `webgpu_tsl_halftone.html`, `webgl_postprocessing_sobel.html`, `webgl_effects_ascii.html`, `webgpu_gaussian_splat.html`, `jsm/objects/GaussianSplat.js`, `webgpu_renderer_pathtracer.html`.
- **Manual** (`manual/pages/`; não existe pasta `en/`): `shadows.html` lido como texto (tags e linhas de código filtradas); `materials.html`, `lights.html`, `post-processing.html`, `how-to-use-post-processing.html`, `webgpu-postprocessing.html` e `rendering-on-demand.html` por amostra de termos. Os outros 53 capítulos ficaram fora: são de fundamentos, carregadores, VR e otimização.
- **Imagens (binário: olhei a imagem):** `examples/screenshots/webgl_materials_toon.jpg`, `webgl_postprocessing_pixel.jpg`, `webgpu_postprocessing_retro.jpg` e `webgpu_tsl_halftone.jpg` (descritas nas fichas).

**Fora, com motivo:**
- `src/` (760): código interno do motor, sem técnica nova; só os trechos acima.
- `docs/` (1689): referência de API gerada (HTML + `.md`) que repete o JSDoc dos módulos lidos; `docs/llms-full.txt` (387 KB) não foi lido.
- `examples/models` (362), `textures` (317), `sounds` (11) e 615 das 619 `screenshots`: assets binários (ver "Fatos do clone"); também `examples/fonts` (19), `ies` (5), `materialx` (29), `files` (2), `shaders` (1).
- Os outros cerca de 590 exemplos HTML e os outros módulos de `jsm/` (loaders, exporters, inspector, libs, webxr etc.): carregadores, exportadores, VR e demos de API, sem técnica nova para o seletor.
- `editor/` (143), `devtools/` (16), `build/` (6 bundles, 4,8 MB), `test/` (311), `tsl/` (18, site da linguagem TSL), `utils/` (38, scripts de build), `files/` (17, fontes e ícones do site), `manual/examples` (341), `manual/resources` (160), `.github/` (15) e 11 arquivos de configuração da raiz.

### 1.2 Remotion (`rem:`) — 14930 arquivos

**Escopo depois da divisão com o agente 09:** raiz (4 documentos), `packages/skills/` inteiro e as 9 skills de criação de vídeo de `.agents/skills/`. Documentação e pacotes: ver relatório 09.

**Lido inteiro: 160 arquivos, cerca de 434 KB** (os 4 documentos da raiz, os 132 de `packages/skills/` com as exceções listadas abaixo, as 10 skills internas e os 14 links simbólicos):

| Arquivo ou grupo | Bytes | O que tem (1 linha) |
|---|---|---|
| `README.md` | 4723 | Promessa do produto (vídeo por agente, interativo e por código), links e aviso de licença especial |
| `LICENSE.md` | 2898 | Licença Remotion: grátis para pessoa física e empresa de até 3 funcionários; Company License para as demais |
| `DESIGN.md` | 3516 | Identidade da marca: azul `#0B84F3`, fonte GT Planar ss03, tema de código GitHub Dark com 8 cores, captura de código a 3× em PNG |
| `AGENTS.md` | 1829 | Comandos do monorepo (bun, turbo), estilo de código e como renderizar vídeos de teste |
| `packages/skills/README.md`, `package.json`, `tsconfig.json` | 4853 | Lista das 14 skills públicas e como instalá-las |
| `packages/skills/scripts/*.ts` (5) | 18876 | Scripts que sincronizam links simbólicos, README e links entre skills (manutenção, sem técnica de vídeo) |
| `rsk:remotion-best-practices/` (16) | 6701 | Roteador: qual skill carregar para cada pedido; abrir o Studio; só renderizar com pedido explícito |
| `rsk:remotion-create/` (5) | 5661 | Criar projeto (`create-video --blank`), abrir o Studio antes de animar, regras de layout para vídeo (área segura e tamanhos) |
| `rsk:remotion-markup/` (37: SKILL.md e 33 referências) | 134252 | O núcleo: animação por quadro, transições, motion blur, efeitos, cor/LUT, 3D, áudio, fontes, legendas, matting, silêncio |
| `rsk:remotion-maps/` (23) | 109555 | Mapas: estático, MapLibre, Mapbox, MapTiler e Cesium (voo 3D), com componente, script de rota e números testados |
| `rsk:remotion-captions/` (6) | 16870 | Formato `Caption`, transcrição local com Whisper WebGPU, exibição e importação de .srt |
| `rsk:remotion-interactivity/` (5) | 24741 | Como escrever o código para o Studio editar camadas, tempos e keyframes |
| `rsk:remotion-render/` (5) | 27168 | Render, chave de licença no render, vídeo transparente e exportação OpenTimelineIO para DaVinci/Premiere |
| `rsk:remotion-saas/` (6) | 8923 | Player, templates de app e opções de render em servidor (Lambda, Vercel, Node) |
| `rsk:remotion-elements/` (3) | 7156 | Instalar "Elements" (componentes prontos) por URL, com teste a seco antes |
| `rsk:remotion-multimedia/` (6) | 7323 | Duração e dimensões de mídia com Mediabunny |
| `rsk:remotion-docs/`, `remotion-studio/`, `remotion-upgrade/`, `remotion-license/` (12) | 11885 | Buscar docs (Algolia), abrir o Studio, atualizar versões, links da licença |
| `rag:` remotion-new-markup, timeline-layout-reveal, add-effect, add-sfx, visual-mode, product-recording, homepage-video-assets, experts (+ `agents/openai.yaml`), interactivity-best-practices (10) | 36901 | As skills internas de criação de vídeo pedidas na tarefa |
| `rag:remotion-*` (14 links simbólicos em texto) | 42 a 52 cada | Apontam para `packages/skills/skills/remotion-*`; o conteúdo foi lido no alvo |

**Por amostra ou de forma especial:**
- `rsk:remotion-maps/techniques/cesium/assets/cesium-path.json` (12628 B) e `sample-river.geojson` (6624 B): **esquema + amostra** (são só listas de coordenadas `[lng, lat]`; lidas as primeiras linhas). `city-path.json` (235 B) foi lido inteiro.
- `remotion-icon.svg`: **14 cópias idênticas** (mesmo sha256 `38290921…`); uma foi aberta (ícone da marca).
- `render-stability.md`: **3 cópias idênticas** (sha256 `7fc711af…`) nas técnicas mapbox, maplibre e maptiler; lida uma vez.
- `rsk:remotion-maps/techniques/mapbox/TECHNIQUE.md`: lido por `diff` contra o da MapLibre (lido inteiro) mais as linhas 300–440 inteiras. A diferença é o token da Mapbox e a câmera por pitch/bearing.

**Fora, com motivo:**
- `.agents/skills/`: as outras **59 skills de manutenção do repositório** (86 arquivos). Nomes: accept-web-renderer-prs, add-bug, add-cli-option, add-expert, add-new-package, add-webcodecs-bug, canvas-capture-extension, checkout, convert, deprecate-api, docs, docs-demo, find-unplanned-issues, fix-dependabot, fix-root-cause, flake, formatting, gh-stack, import-canvas-capture, issue, issue-management, merge, no-comments, no-pointer, nullable-new-params, offload-r2, player-example, pr, pr-name, pr-ready, react-scan, release, skill-locations, studio, studio-checklist, studio-config-option-lifecycle, studio-css-reset, studio-diagnostics, studio-loop, studio-mode, studio-perf, triaging-external-prs, update-chrome-binaries-test-region, update-codex-plugin, update-ffmpeg, update-from-upstream-main, update-legal-pdfs, update-stars, update-version, upgrade-caniuse, upgrade-mediabunny, upload-element-previews, upload-r2, v5-breaking-changes, vercel, version, video-report, web-renderer-test, writing-docs, writing-tests. São de PR, release, testes, docs e infraestrutura, sem técnica de vídeo.
- `packages/` exceto `skills/` (14632 arquivos, incluindo `packages/docs/` com 2423): **agente 09**.
- `.claude/` (2), `.codex/` (1), `.pi/` (4 — extensões que monitoram PR e deploy na Vercel), `.circleci/`, `.githooks/`, `.github/`, `.vscode/`, `.zed/`, `patches/`, `scripts/` e os outros 20 arquivos da raiz (`bun.lock` de 4,2 MB, `package.json`, `turbo.json`, `publish.ts` etc.): configuração e manutenção do monorepo.

### 1.3 GSAP (`gsap:`) — 180 arquivos

O repositório é o pacote npm `gsap` 3.15.1 (`gsap:package.json:3`) em 4 formas do mesmo código: `src/` (34 arquivos, 907 KB), `esm/` (33, 992 KB, módulos ES gerados), `dist/` (76, 4,2 MB: 25 UMD + 25 minificados + 25 mapas + `all.js`) e `types/` (33 definições TypeScript), mais 4 arquivos na raiz. `src/SplitText.js` e `esm/SplitText.js` têm o mesmo sha256 (`99394c5f…`).

- **Lido inteiro:** `README.md` (6232 B: o que é, "100 % grátis inclusive comercial"), `package.json` (2329 B: versão, campo de licença), `SECURITY.md` (279 B), `types/ease.d.ts` (4440 B: todos os eases), `types/split-text.d.ts` (3277 B), `types/text-plugin.d.ts` (1686 B), `types/scramble-text-plugin.d.ts` (1997 B).
- **Por amostra** (motivo: código minificado ou longo; só os padrões, o relógio e as opções interessam): `src/gsap-core.js` (padrões, linhas 11–21; ticker, 888–954; eases, 1036–1092; controles de tempo, 1188–1372), `src/ScrambleTextPlugin.js` (acaso e velocidade), `src/CustomWiggle.js`, `src/CustomBounce.js`, `types/draw-svg-plugin.d.ts`, `types/morph-svg-plugin.d.ts`, `types/motion-path-plugin.d.ts`, `types/physics-2d-plugin.d.ts`, `types/custom-ease.d.ts`, `types/gsap-core.d.ts` (variáveis de timeline e stagger) e um `grep` de `Math.random` em todo o `src/`.
- **Fora:** `dist/` inteiro (builds e mapas de fonte, mesmo código de `src/`), `esm/` (cópia gerada), os outros 24 arquivos de `src/` (Draggable, ScrollTrigger, ScrollSmoother, Observer, Inertia, GSDevTools, Pixi, Easel, Flip etc.: interação e rolagem de página, sem uso em vídeo renderizado; Flip e Physics2D só pelos tipos) e os outros 22 arquivos de `types/`.

### 1.4 react-postprocessing (`rpp:`) — 144 arquivos

- **Lido inteiro (16):** `README.md` (4149 B), `LICENSE` (1090), `package.json` (2039: versão 3.2.2, dependências), `src/effects/Kuwahara.tsx` (4300), `src/effects/Linocut.tsx` (3357), `docs/introduction.mdx` (3030), `docs/effect-composer.mdx` (1643) e as páginas dos efeitos com shader próprio: `docs/effects/kuwahara.mdx`, `linocut.mdx`, `halftone.mdx`, `ascii.mdx`, `ramp.mdx`, `tilt-shift-2.mdx`, `water.mdx`, `lensflare.mdx`, `sharpness.mdx` (16,5 KB juntas).
- **Por amostra:** os 39 arquivos de `src/effects/` e `src/passes/` foram classificados por `grep` (shader próprio × só importa o pacote `postprocessing`); trechos de `src/effects/Water.tsx` (12–15), `Autofocus.tsx` (63–85), `LensFlare.tsx` (471–494, 691–728) e `src/EffectComposer.tsx` (246–283); só a **tabela de propriedades** de 16 páginas de `docs/effects/` (bloom, depth-of-field, glitch, noise, outline, god-rays, pixelation, chromatic-aberration, vignette, tone-mapping, scanline, dot-screen, color-depth, lens-distortion, shockwave, tilt-shift).
- **Imagens:** `bubbles.jpg` = `docs/bubbles.jpg` = `docs/logo.jpg` (mesmo sha256 `0b05773c…`) e `control.jpg` = `docs/control.jpg` (`51f3525f…`): capas do README, não abertas (binário: só metadados).
- **Fora:** `src/tests/` (30 testes unitários), as outras 13 páginas de `docs/effects/` e 4 de `docs/` (custom-effects, effect-group, selection, passes) — tratam de API React, seleção e AO, sem técnica nova; `src/util.tsx`, `wrapEffect.tsx`, `createEffectComponent.tsx`, `Selection.tsx`, `EffectGroup.tsx` (encanamento React); `.github/` (3), `pnpm-lock.yaml` (126 KB) e arquivos de configuração.

### 1.5 react-three-rapier (`r3r:`) — 121 arquivos

- **Lido inteiro (4):** `LICENSE` (1088 B), `packages/react-three-rapier/src/components/FrameStepper.tsx` (892), `demo/src/examples/manual-step/ManualStepExamples.tsx` (1103), `demo/src/examples/snapshot/SnapshotExample.tsx` (2117).
- **Por amostra** (motivo: só o que decide o passo da física e o "seek"): `packages/react-three-rapier/readme.md` (35496 B: os 40 títulos por `grep`, linhas 1–60, 608–622 e 975–1037), `packages/react-three-rapier/src/components/Physics.tsx` (padrões, 434–449; laço de passo, 574–645), `packages/react-three-rapier/package.json` (versões). Comparação feita no three.js: `three:examples/jsm/physics/RapierPhysics.js` (linhas 1–5, 88–105, 320–367).
- **Fora:** o resto de `packages/react-three-rapier/src/` (colisores, juntas, hooks, tipos: API React sem efeito na técnica), `tests/` (9), as outras 28 demos de `demo/src/examples/`, 6 modelos `.glb` e 3 PNG da demo, 5 JPG + `hero.svg` de `misc/` (ilustrações do README), o pacote `react-three-rapier-addons` (atrator; 6 arquivos), CHANGELOGs, `.changeset/`, `.github/`, `yarn.lock` (366 KB) e configurações.

### 1.6 Spark (`spark:`) — 320 arquivos

- **Lido inteiro (4):** `README.md` (6537 B), `LICENSE` (1108), `docs/docs/overview.md` (3433), `docs/docs/on-demand-rendering.md` (6151).
- **Por amostra** (motivo: só o que decide render quadro a quadro, efeitos e números): `docs/docs/spark-renderer.md` (linhas 18–63, 85–106), `docs/docs/new-spark-renderer.md` (`grep` de ordenação e workers), `docs/docs/dyno-overview.md` (1–30), `docs/docs/procedural-splats.md` (títulos e 151–260), `examples/splat-transitions/` (`main.js`, `effects/morph.js`, `effects/explosion.js`), títulos e nomes de efeito de `splat-reveal-effects`, `splat-shader-effects`, `splat-dissolve-effects`, `particle-animation` e `depth-of-field/index.html` (50–60), `.github/workflows/ci-windows.yaml` (1–30), `package.json` (versão, licença, three).
- **Fora:** `src/` (61 arquivos TS/GLSL: o motor), `rust/` (40: decodificadores e LoD em Rust/WASM), `dist/` (64: bundles de ~2,8 MB, mapas e tipos), `test/` (27, incl. 7 PNG de referência), os outros 15 documentos `.md` de `docs/docs/` (de 21) e 3 PNG de gráficos de LoD, as outras demos de `examples/` (43 pastas e arquivos no total: viewer, editor, VR, portais, LoD, controles) e 2 GIF de carregamento, `scripts/` (10), `package-lock.json` e configurações.

### 1.7 lygia (`lygia:`) — 2871 arquivos

- **Contagem por extensão:** 659 `.glsl`, 659 `.wgsl`, 580 `.hlsl`, 412 `.wesl`, 379 `.msl`, 94 `.cuh` (traduções das mesmas funções), 61 `.ts`, 9 `.md`, outros 12.
- **Lido inteiro:** `LICENSE.md` (3152 B).
- **Por amostra:** `README.md` (16255 B: linhas 1–60 e 205–226), `package.json` (linha 47), cabeçalhos (≈ primeiras 22 linhas) de `generative/fbm.glsl`, `filter/kuwahara.glsl`, `color/mixSpectral.glsl`, `simulate/grayscott.glsl`, `distort/grain.glsl`, `lighting/gooch.glsl`, `color/palette/pigments/winsor_acrylic.glsl`, `animation/spriteLoop.glsl`; nomes de todas as funções de `generative/`, `filter/`, `draw/`, `animation/easing/`, `simulate/`, `morphological/`, `distort/`, `color/` (palette e dither); `grep` da linha de licença nos 659 `.glsl`.
- **Fora (parada por ordem do coordenador):** ver seção 8 "FALTOU LER".

### 1.8 pixelfx (`pfx:`) — 313 arquivos

- **Lido inteiro:** `LICENSE`, `NOTICE.md`, `gallery/fonts/NOTICE.md`. **Resto não estudado** (parada por ordem do coordenador): ver seção 8. Pela listagem (só nomes, não verificado): `skills/pixelfx/SKILL.md`, `docs/AUTHORING.md`, `docs/CATALOG.md`, motor em `src/core/` (act, rig, sim, painter, particles, poses), 230 efeitos em `src/fx/` em 20 categorias (arcane, critters, explosions, fire, holy, ice, impacts, lightning, melee, moves, nature, pickups, projectiles, scifi, shadow, spawn, status, transitions, ui, water, weather) e ferramentas em `tools/` (render, check, compare, montage).

### 1.9 reanimate (`rean:`) — 378 arquivos

- **Lido inteiro:** `LICENSE`, `skills/reanimate/LICENSE`. **Resto não estudado:** ver seção 8. Pela listagem (não verificado): skill `skills/reanimate/` (SKILL.md, 5 referências: analysis, capture, implementation, verify, webgl; scripts capture/compare/easing/gl/frames/sheet) e um site com recriações de páginas de marcas (`site/public/examples/`: clerk, liveblocks, nextjs, resend, stripe, turborepo, vercel, workos) — alerta de marca a confirmar.

### 1.10 argo (`argo:`) — 319 arquivos

- **Lido inteiro:** `LICENSE`. **Resto não estudado:** ver seção 8. Pela listagem (não verificado): gravação de demo por Playwright (`src/record.ts`, `cursor.ts`, `camera-move.ts`, `narration.ts`), integração com HyperFrames (`src/hf/*`, `docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md`), 17 transições GLSL (`src/transitions/shaders/`), motores de voz em `src/tts/engines/` (elevenlabs, gemini, openai, sarvam = nuvem; kokoro, transformers, mlx-audio = a confirmar).

### 1.11 video-use (`vuse:`) — 36 arquivos

- **Lido inteiro:** `LICENSE`. **Resto não estudado:** ver seção 8. Pela listagem (não verificado): skill de edição (`SKILL.md`, `helpers/transcribe.py`, `render.py`, `grade.py`, `timeline_view.py`) e uma sub-skill Manim (`skills/manim-video/`, 14 referências).

---

## 2. Fichas de técnica/estilo

Cada ficha segue o modelo. Quando um campo não tem dado no material, aparece "—" ou "(não verificado)". "HF" = HyperFrames. A classificação **roda / portar / outro motor** segue um critério medido (seção 4.1): a técnica é função pura do tempo do quadro (roda), tem estado com passo fixo que pode ser pré-calculado (portar) ou depende de estado entre quadros, carga assíncrona ou outro runtime (portar com gancho de "pronto", ou outro motor).

### 2.1 three.js

**O que é:** biblioteca 3D em JavaScript com renderizadores WebGL e WebGPU (`three:README.md:9-11`), licença MIT (`three:LICENSE:1-13`). É o motor 3D que o HyperFrames já roda. **Regra geral para o HyperFrames:** quase todos os exemplos animam pelo relógio do navegador (`Date.now`, `performance.now`, `Timer`) e por incrementos (`rotation.x += 0.01`); a contagem está na seção 4.1. Para render quadro a quadro, trocar o relógio pelo tempo do quadro e os incrementos por funções do tempo. A técnica em si quase sempre **roda**.

#### Ficha: Toon (cel shading) com contorno de nanquim
- Família: A, B, C · Fonte: `three:examples/webgl_materials_toon.html`, `three:examples/jsm/effects/OutlineEffect.js`, `three:examples/webgpu_materials_toon.html`
- **Como reconhecer** (olhei `screenshots/webgl_materials_toon.jpg`): esferas em tons pastel com 2 a 6 faixas de luz chapadas (sem degradê) e um traço preto fino em volta, sobre fundo azul-arroxeado (`0x444488`, `webgl_materials_toon.html:61`). O visual de desenho animado 3D.
- **Motor:** three.js (WebGL: `OutlineEffect`; WebGPU: `toonOutlinePass`) · **HF: roda** (trocar o `Date.now()` da luz pelo tempo do quadro, `webgl_materials_toon.html:195`).
- **Pipeline:** (1) `MeshToonMaterial` com `gradientMap` = textura de N×1 pixels (`DataTexture` em `RedFormat`) (`webgl_materials_toon.html:80-103`); filtros `NearestFilter` são obrigatórios (`three:src/materials/MeshToonMaterial.js:62-73`); (2) render pelo `OutlineEffect` no lugar do `renderer.render` (`OutlineEffect.js:391-409`); (3) em WebGPU, `renderPipeline.outputNode = toonOutlinePass(scene, camera)` (`webgpu_materials_toon.html:87-89`).
- **Regras medidas:** contorno padrão **espessura 0,003, cor preta, alfa 1** (`OutlineEffect.js:39-42`; igual em `src/nodes/display/ToonOutlinePassNode.js:250-255`); a espessura é multiplicada por `pos.w`, então fica **constante na tela** e não encolhe com a distância (`OutlineEffect.js:82-89`); ajuste por material com `material.userData.outlineParameters = {thickness, color, alpha, visible}` (`OutlineEffect.js:262-270`); o contorno é o próprio modelo desenhado de novo pelo lado de trás (`BackSide`) (`OutlineEffect.js:155`); material sem normais não ganha contorno (`OutlineEffect.js:195-201`). Luz do exemplo: ambiente `0xc1c1c1` intensidade 3 + pontual 2 sem decaimento (`webgl_materials_toon.html:152-155`). O manual chama o resultado de "visual de 2 tons de desenho animado" (`three:manual/pages/materials.html:149-153`).
- **LOCAL_GPT:** nada pago.
- **QA automático:** —
- **Melhor para:** infantil, curiosidades com personagem, vídeo de marca com personagem em 3D; família A (cartão em cena 3D com nanquim) · **Pior para:** temas que pedem foto-realismo.
- **Custo:** baixo (o contorno desenha a cena duas vezes).
- **Código reaproveitável:** `three:examples/jsm/effects/OutlineEffect.js` (contorno por casco invertido, só three.js, MIT).
- **Armadilhas:** `OutlineEffect` só funciona com `WebGLRenderer`; no WebGPU usar `ToonOutlinePassNode` (`OutlineEffect.js:12-13`); materiais `wireframe` ou sem teste de profundidade não ganham contorno (`OutlineEffect.js:318`).

#### Ficha: Contorno de destaque com brilho (`OutlinePass`)
- Família: E (apontar uma peça), B · Fonte: `three:examples/webgl_postprocessing_outline.html`, `three:examples/jsm/postprocessing/OutlinePass.js`
- **Como reconhecer:** só o objeto escolhido ganha uma borda brilhante; a parte escondida atrás de outro objeto aparece em outra cor.
- **Motor:** three.js WebGL (`EffectComposer`); em WebGPU há `outline()` (`webgpu_postprocessing_outline.html`, não lido) · **HF: roda**, com uma troca: o pulso usa `performance.now()` (`OutlinePass.js:369-375`); usar `pulsePeriod = 0` e animar `edgeStrength` pelo tempo do quadro.
- **Regras medidas:** padrões `edgeStrength` 3, `edgeGlow` 0, `edgeThickness` 1, `pulsePeriod` 0, borda visível branca (1,1,1) e escondida (0,1; 0,04; 0,02) (`OutlinePass.js:73-140`); o efeito roda em **meia resolução** (`downSampleRatio` 2) e o brilho em um quarto (`:132`, `:153-190`); espessura máxima 4 e brilho máximo 4 (`:192-200`); no exemplo, faixas da interface: força 0,01–10, brilho 0–1, espessura 1–4, pulso 0–5 s (`webgl_postprocessing_outline.html:55-90`).
- **Melhor para:** explainer ("esta peça aqui"), anatomia, produto · **Custo:** baixo.
- **Código reaproveitável:** `three:examples/jsm/postprocessing/OutlinePass.js` (MIT).

#### Ficha: Profundidade de campo (bokeh)
- Família: A, B, K · Fonte: `three:examples/jsm/postprocessing/BokehPass.js`, `three:examples/jsm/shaders/BokehShader.js`, `three:examples/webgl_postprocessing_dof.html`, `three:examples/webgpu_postprocessing_dof.html`
- **Como reconhecer:** só um plano fica nítido; frente e fundo desfocados, como lente de cinema ou miniatura.
- **Motor:** three.js — três versões: `BokehPass` (WebGL, simples), `BokehShader2` (WebGL, "fotográfico") e `dof()` (WebGPU) · **HF: roda** (função pura da profundidade de cada quadro).
- **Regras medidas:**
  - `BokehPass`: desfoque = `clamp((focus + viewZ) × aperture, −maxblur, maxblur)`, média de **41 amostras** (`BokehShader.js:89-91`, `:144`); padrões do passe `focus` 1, `aperture` 0,025, `maxblur` 1 (`BokehPass.js:57-59`); no exemplo: foco 500, abertura 5 × 0,00001, `maxblur` 0,01 (`webgl_postprocessing_dof.html:153-165`).
  - `BokehShader2`: parâmetros de câmera real — `fstop` 0,9 (exemplo 2,2), distância focal 24 mm (exemplo 35), anéis 3 × 4 amostras, realce de brilhos `threshold` 0,5 / `gain` 2, franja cromática 0,7, opção de bokeh pentagonal (`three:examples/jsm/shaders/BokehShader2.js:25-55`; `three:examples/webgl_postprocessing_dof2.html:48-51`, `:211-235`). O ruído de dithering é por pixel (`rand(vUv)`), sem tempo (`BokehShader2.js:312-319`).
  - WebGPU `dof()`: círculo de confusão = `smoothstep(0, focalLength, |−viewZ − focusDistance|)` (`three:examples/jsm/tsl/display/DepthOfFieldNode.js:370-371`); exemplo: distância de foco 500, `focalLength` 200, `bokehScale` 10 (`webgpu_postprocessing_dof.html:117-121`).
- **Melhor para:** diorama/miniatura (infantil), retrato de personagem, produto; família A (personagem nítido e cenário desfocado) · **Custo:** baixo a médio.
- **Código reaproveitável:** `BokehPass.js` + `BokehShader.js` (MIT).
- **Armadilhas:** o `maxblur` padrão do passe (1) e o do shader (0,01) são diferentes (`BokehPass.js:59` × `BokehShader.js:29`): passar os valores sempre de forma explícita.

#### Ficha: Color grading por LUT, presets de "look" e granulação de filme
- Família: L, K, B, A (acabamento de qualquer cena) · Fonte: `three:examples/jsm/postprocessing/LUTPass.js`, `three:examples/jsm/tsl/display/Lut3DNode.js`, `three:examples/webgl_postprocessing_3dlut.html`, `three:examples/webgpu_color_grading.html`, `three:examples/jsm/inspector/extensions/color-grading/LUTMath.js`, `three:examples/jsm/postprocessing/FilmPass.js`, `three:examples/jsm/shaders/FilmShader.js`
- **Como reconhecer:** "look" de cinema (verde-azulado nas sombras e laranja na pele), filme antigo quente, sci-fi frio, neon ou P&B de alto contraste; grão de filme por cima.
- **Motor:** three.js (WebGL `LUTPass`; WebGPU `lut3D`) · **HF: roda** — o LUT é função pura da cor. O grão precisa de um ajuste (abaixo).
- **Pipeline:** (1) carregar `.cube`/`.3dl`/PNG com `LUTCubeLoader`/`LUT3dlLoader`/`LUTImageLoader` (`webgl_postprocessing_3dlut.html:101-132`); (2) `LUTPass` depois do `OutputPass` (`:141-148`); (3) para criar um LUT próprio: o editor "Color Grading" do Inspector exporta `.cube` (`webgpu_color_grading.html:119-130`), e "LUTs exportados operam em cores de tela, depois do tone mapping" (`:125-126`).
- **Regras medidas:**
  - LUT: intensidade 0–1, padrão 1; amostra recuada meio pixel para cair no centro dos texels (`LUTPass.js:13`, `:42-51`); os 5 `.CUBE` de exemplo têm `LUT_3D_SIZE 32` (cabeçalhos, ex. `three:examples/luts/Bourbon 64.CUBE:6`).
  - Presets (`LUTMath.js:711-788`): **Cinematic Teal & Orange** (contraste 1,15, temperatura 15, lift azul +0,08, gain vermelho +0,08, curva em S 0,25→0,2 / 0,75→0,82); **Vintage Warm Film** (exposição 0,1, contraste 0,92, saturação 0,85, temperatura 25, pretos levantados para 0,05 e brancos baixados para 0,95); **Cold Sci-Fi Blue** (contraste 1,2, temperatura −35, tint −10); **Cyberpunk Neon** (contraste 1,25, saturação 1,3, vibrance 0,4); **High Contrast B&W** (contraste 1,35, saturação 0).
  - Grão: `cor = base + base × clamp(0,1 + ruído, 0, 1)`, misturado pela intensidade (padrão 0,5) (`FilmShader.js:53-59`, `FilmPass.js:27`).
- **QA automático:** —
- **Melhor para:** curiosidades (sci-fi frio, cyberpunk), história (filme antigo quente), documentário (teal & orange) · **Custo:** baixo.
- **Código reaproveitável:** `LUTPass.js`, `Lut3DNode.js`, `LUTMath.js` (gerador e exportador de `.cube` sem dependências; MIT).
- **Armadilhas:** o grão do `FilmPass` soma `deltaTime` a cada render (`FilmPass.js:82`) e o `FilmNode` usa o `time` global do renderizador (`FilmNode.js:67`). Num render quadro a quadro, fixar `uniforms.time.value = tempo do quadro` (WebGL) ou passar um `uvNode` animado pelo tempo do quadro (WebGPU, `FilmNode.js:22-23`). Os LUTs de exemplo vêm de terceiros (RocketStock 2017, Presetpro 2018; `Bourbon 64.CUBE:1-2`, `Presetpro-Cinematic.3dl:1-3`): a licença deles não está no repositório (não verificado).

#### Ficha: Trilho de câmera em spline (e texto que corre por uma curva)
- Família: B, A, E (passeio de câmera), D (texto 3D em curva) · Fonte: `three:examples/webgl_geometry_extrude_splines.html`, `three:src/extras/curves/CatmullRomCurve3.js`, `three:src/extras/core/Curve.js`, `three:examples/jsm/modifiers/CurveModifier.js`, `three:examples/webxr_vr_rollercoaster.html`
- **Como reconhecer:** câmera em primeira pessoa deslizando sem trancos por um caminho curvo, olhando um pouco à frente na curva.
- **Motor:** three.js · **HF: roda** — a posição é função de `t` (0–1).
- **Pipeline:** (1) pontos de controle → `CatmullRomCurve3` (tipo padrão `centripetal`; `tension` 0,5 só no tipo `catmullrom`) (`CatmullRomCurve3.js:115-120`); (2) a cada quadro, `t = (tempo % 20 s) / 20 s` (`webgl_geometry_extrude_splines.html:306-308`); (3) posição por `getPointAt(t)`, que usa comprimento de arco (velocidade constante; 200 divisões por padrão) (`Curve.js:38`, `:83-85`); (4) orientação pelos quadros de Frenet do tubo, interpolados (`webgl_geometry_extrude_splines.html:315-326`); (5) câmera deslocada 15 unidades para fora da curva (`:324-330`) e mirando **30 unidades à frente** pelo comprimento de arco (`:337`); FOV 84° (`:197`).
- **Regras medidas:** volta completa em 20 s (`:307`); mirar à frente estabiliza a câmera (comentário em `:335`; a Remotion usa a mesma ideia no voo Cesium, ficha 2.2).
- **Variantes:** montanha-russa com velocidade que depende da inclinação (`velocity −= tangente.y × 1e-7 × delta`, limitada entre 0,00004 e 0,0002 por quadro, `webxr_vr_rollercoaster.html:232-243`) — é estado acumulado: **portar** pré-calculando o progresso quadro a quadro. `Flow` dobra um objeto (ex. texto 3D) ao longo da curva; o exemplo soma `moveAlongCurve(0.001)` por quadro (`webgl_modifier_curve.html:206`), mas o deslocamento é o uniforme `pathOffset` (`CurveModifier.js:105`, `:285-287`), que pode receber um valor absoluto calculado do tempo.
- **Melhor para:** passeio por cenário (ex.: loja ou fábrica), túnel de dados, abertura de vídeo · **Custo:** baixo.
- **Código reaproveitável:** o bloco `render()` de `webgl_geometry_extrude_splines.html:302-350` (MIT).

#### Ficha: Multidão e espalhamento por instâncias
- Família: B, A, J (multidão), I (campo de flores/partículas) · Fonte: `three:examples/webgpu_skinning_instancing.html`, `three:examples/webgpu_skinning_instancing_individual.html`, `three:examples/webgl_instancing_scatter.html`, `three:examples/webgl_instancing_performance.html`
- **Como reconhecer:** dezenas a milhares de cópias do mesmo personagem ou objeto, com cores e fases de animação diferentes.
- **Motor:** three.js (`InstancedMesh`, `BatchedMesh`, skinning em compute no WebGPU) · **HF: roda**, desde que a animação use `mixer.setTime(t)` no lugar de `update(delta)` (`three:src/animation/AnimationMixer.js:722-733`).
- **Regras medidas:**
  - Instanciado = **1 chamada de desenho** e 16 floats por instância; a versão "ingênua" faz uma chamada por objeto (`webgl_instancing_performance.html:56-64`, `:158-176`, `:234`); exemplo com 1000 cópias.
  - Multidão animada: 30 instâncias em grade de 5 com espaçamento 70; cor e "metalicidade" aleatórias por instância via `range()` (`webgpu_skinning_instancing.html:93-127`, `:100-111`). Com pose individual: deslocamento de tempo `duração × i / 30` e `mixer.setTime(decorrido + deslocamento)` por instância (`webgpu_skinning_instancing_individual.html:239`, `:299`, `:403-405`).
  - Espalhamento: 2000 flores amostradas na superfície com `MeshSurfaceSampler`; crescimento pela curva `|easeOutCubic(…)|` (cresce rápido, fica muito tempo cheia, some rápido) (`webgl_instancing_scatter.html:36`, `:64-75`, `:200-250`).
- **Melhor para:** multidão (torcida, exército), curiosidades (escala: "1 milhão de…"), cenário vivo · **Custo:** médio.
- **Armadilhas:** as cores e posições usam `Math.random` (`webgl_instancing_scatter.html:107`, `:212`); para render repetível, passar um gerador com semente por `MeshSurfaceSampler.setRandomGenerator()` (`three:examples/jsm/math/MeshSurfaceSampler.js:162-164`).

#### Ficha: Sombras (mapa de sombra, sombra falsa e sombra de contato)
- Família: A, B, C · Fonte: `three:manual/pages/shadows.html`, `three:examples/webgl_shadow_contact.html`, `three:src/constants.js`
- **Como reconhecer:** sombra suave e escura logo abaixo do objeto, que some quando ele sobe (sombra de contato ou falsa); ou sombra projetada nítida (mapa de sombra).
- **Motor:** three.js · **HF: roda**.
- **Regras medidas:**
  - Custo: cada luz que projeta sombra redesenha a cena inteira; luz pontual redesenha 6 vezes (`shadows.html:39-50`, `:407-412`); solução comum: só uma luz direcional com sombra (`:51-54`).
  - Mapa de sombra padrão 512×512; área grande = sombra quadriculada (`:359-371`); tipos: `BasicShadowMap` 0, `PCFShadowMap` 1, `VSMShadowMap` 3; `PCFSoftShadowMap` está obsoleto desde a r186 (`three:src/constants.js:57-84`).
  - **Sombra falsa** (plano com textura redonda): usada em Animal Crossing Pocket Camp e Monument Valley; "eficaz e barata"; opacidade de 1 a 0,25 conforme o objeto sobe (`shadows.html:59-61`, `:209`, `:221-227`).
  - **Sombra de contato:** câmera ortográfica olhando para cima renderiza a profundidade num alvo de 512×512, depois blur horizontal + vertical de 3,5 e um segundo passe de 3,5 × 0,4 ("0,4 é o mínimo para sumir os artefatos"); plano 2,5 × 2,5, altura 0,3 (`webgl_shadow_contact.html:49-58`, `:117-122`, `:158`, `:257-317`).
- **Melhor para:** família A e C (cartões e personagens "pousados" no chão), produto em estúdio · **Custo:** baixo (falsa/contato) a médio (mapa de sombra).
- **Código reaproveitável:** `webgl_shadow_contact.html:257-327` (sombra de contato, MIT).

#### Ficha: Pixel art 3D (diorama pixelado com contornos)
- Família: H, B · Fonte: `three:examples/jsm/postprocessing/RenderPixelatedPass.js`, `three:examples/webgl_postprocessing_pixel.html`
- **Como reconhecer** (olhei `screenshots/webgl_postprocessing_pixel.jpg`): diorama em baixa resolução, chão xadrez, cubos de pedra com bordas de 1 pixel realçadas, cristal azul, poça de luz quente, fundo azul-marinho.
- **Motor:** three.js WebGL (há `pixelationPass` no WebGPU, `webgpu_postprocessing_pixel.html`, não lido) · **HF: roda**.
- **Regras medidas:** pixel de 6 px, borda por normal 0,3 e por profundidade 0,4 (`RenderPixelatedPass.js:65`, `:73`; `webgl_postprocessing_pixel.html:69`, `:83`); câmera ortográfica (`:51`); texturas com `NearestFilter` (`:274-275`); **"snapping"** para não tremer: câmera e objetos alinhados à grade de pixels, rotação dos objetos em passos de 15°, rotação da câmera em 9°, zoom em passos de 0,1 (`:83`, `:204-256`); brilho quantizado em 6 níveis (`:192-195`).
- **Melhor para:** curiosidades sobre games e tecnologia, infantil (estilo "jogo"), nostalgia · **Custo:** baixo.
- **Código reaproveitável:** `RenderPixelatedPass.js` e as funções de alinhamento do exemplo (MIT).

#### Ficha: Retrô de PS1 e TV de tubo (CRT)
- Família: H, I · Fonte: `three:examples/jsm/tsl/display/RetroPassNode.js`, `three:examples/jsm/tsl/display/CRT.js`, `three:examples/webgpu_postprocessing_retro.html`
- **Como reconhecer** (olhei `screenshots/webgpu_postprocessing_retro.jpg`): **uma caneca de café** fumegando sobre uma tábua de madeira, céu estrelado; imagem em baixa resolução com pontilhado (dithering) e linhas de varredura — o look de PlayStation 1 numa TV de tubo.
- **Motor:** three.js WebGPU (TSL) · **HF: roda** (HyperFrames roda WebGPU, conforme o contexto do estúdio).
- **Regras medidas:** resolução baixa padrão 0,25 (equivale a ~320×240), vértices "tremidos" e textura afim (`RetroPassNode.js:33`, `:243-245`); no exemplo: profundidade de cor 32 níveis com dithering Bayer + posterização, scanlines 0,3, vinheta 0,3, sangramento de cor 0,001, curvatura 0,02, distorção afim 0 (`webgpu_postprocessing_retro.html:315-343`); padrões das funções CRT: curvatura 0,1, sangramento 0,002, scanlines 0,3 com 240 linhas e velocidade 0, vinheta 0,4 (`CRT.js:10`, `:64`, `:109-111`, `:135-136`).
- **Melhor para:** "vídeo sobre café" em tom nostálgico/lo-fi; curiosidades (games, anos 90) · **Custo:** baixo.
- **Armadilhas:** scanlines com velocidade > 0 usam o `time` global (`CRT.js:117`); manter 0 ou alimentar com o tempo do quadro.

#### Ficha: Meio-tom (quadrinho), ASCII e detecção de borda (Sobel)
- Família: F (pop-art/quadrinho), I, G (traço) · Fonte: `three:examples/webgl_postprocessing_rgb_halftone.html`, `three:examples/webgpu_tsl_halftone.html`, `three:examples/webgl_effects_ascii.html`, `three:examples/webgl_postprocessing_sobel.html`
- **Como reconhecer** (olhei `screenshots/webgpu_tsl_halftone.jpg`): personagem e formas em laranja/pêssego com pontos de meio-tom verde-azulados nas sombras, fundo preto — visual de pop-art.
- **Motor:** three.js · **HF: roda**.
- **Regras medidas:** meio-tom RGB: forma 1, raio 4, rotação dos canais R/G/B em 15°/45°/30° (π/12, 3π/12, 2π/12), dispersão 0 (`webgl_postprocessing_rgb_halftone.html:129-138`); meio-tom TSL: 2 camadas de 140 e 180 pontos por altura de tela, cada uma com cor e direção de luz próprias (`webgpu_tsl_halftone.html:92-131`, `:159-169`); ASCII com a rampa de caracteres `' .:-+*=%@#'` invertida (`webgl_effects_ascii.html:72`); Sobel = luminância + operador de Sobel na resolução da tela (`webgl_postprocessing_sobel.html:97-107`).
- **Melhor para:** curiosidades em estilo HQ, explainer "hacker" (ASCII), traço de contorno sobre 3D · **Custo:** baixo.

#### Ficha: Gaussian splats e path tracing nativos do three.js
- Família: K · Fonte: `three:examples/webgpu_gaussian_splat.html`, `three:examples/jsm/objects/GaussianSplat.js`, `three:examples/webgpu_renderer_pathtracer.html`
- **Como reconhecer:** cena capturada do mundo real (nuvem de "manchas" fotográficas) ou render fotorreal com luz física.
- **Motor:** three.js WebGPU · **HF:** splats: **portar** (a ordenação é feita na GPU por *counting sort* no `onBeforeRender`, `GaussianSplat.js:102`, `:124`; arquivos `.splat` e `.spz`, `webgpu_gaussian_splat.html:47-49`); path tracer: **portar com gancho de "pronto"** — é progressivo (`maxSamples` 32) e vem de uma biblioteca externa baixada do jsDelivr (`three-gpu-pathtracer@0.0.28`, `webgpu_renderer_pathtracer.html:37`, `:93-102`); cada quadro do vídeo precisa esperar as 32 amostras (Avaliação).
- **Melhor para:** cenário real (curiosidades), produto · **Custo:** alto (assets de captura; tempo de render).
- **Comparação:** a Spark (ficha 2.6) é a biblioteca dedicada a splats.

### 2.2 Remotion

#### Visão geral: a Remotion como motor alternativo ao HyperFrames

- **O que é.** Motor de vídeo em React: cada quadro é uma página renderizada num Chrome sem janela, com Studio para pré-visualizar e editar (`rem:README.md:19-27`, `rsk:remotion-best-practices/SKILL.md:45-47`).
- **Prós, com prova.**
  - Ecossistema pronto: cerca de 79 efeitos de imagem (`rsk:remotion-markup/effects.md:55`, `:71-79`), transições com motion blur (`rsk:remotion-markup/transitions.md:188-191`), legendas com Whisper local (`rsk:remotion-captions/transcribe-captions.md:3-4`), mapas e voo 3D (`rsk:remotion-maps/SKILL.md:12-36`), exportação editável para DaVinci/Premiere (`rsk:remotion-render/opentimeline.md:3-10`).
  - Studio com edição visual de keyframes e tempos, desde que o código siga as regras de "markup editável" (`rsk:remotion-interactivity/SKILL.md:7-13`).
  - Binário de Windows publicado: existe o pacote `rem:packages/compositor-win32-x64-msvc/` (25 arquivos, visto na listagem; o conteúdo é do agente 09).
- **Contras, com prova.**
  - **Licença:** empresa com fins lucrativos de mais de 3 funcionários paga a Company License (`rem:LICENSE.md:18-23`, `:41-45`). A skill de render manda passar a chave de licença em todo render, e `--is-production=false` "para que a Remotion não cobre" os renders de teste, o que indica cobrança por uso (`rsk:remotion-render/SKILL.md:37-50`; os termos de cobrança estão fora do repositório: (não verificado)). A versão 5.0 vai mudar a licença (`rem:LICENSE.md:3`).
  - **Stack React/TypeScript + Node/Bun**, monorepo pesado (`rem:AGENTS.md:1-20`). O HyperFrames usa HTML puro.
  - **Rede:** as skills buscam docs na Algolia (`rsk:remotion-docs/SKILL.md:12-27`), apontam efeitos sonoros hospedados em `remotion.media` (`rsk:remotion-markup/sfx.md:13-49`) e deixam a Remotion baixar o próprio navegador (`rsk:remotion-render/SKILL.md:9-13`).
- **Licença para o GE Studio:** o uso é grátis se quem produz for pessoa física ou empresa de até 3 funcionários; vídeo comercial é permitido nesse caso (`rem:LICENSE.md:18-27`). Avaliação (critério: texto da licença): o uso comercial pela empresa só cabe na licença gratuita se ela tiver até 3 funcionários; com mais de 3 pessoas, passa a precisar da licença paga (conferir antes de usar a Remotion nos vídeos da empresa).
- **Boas práticas das skills oficiais que valem para qualquer motor** (inclusive o HyperFrames):
  1. Tudo anima a partir do número do quadro. Transição/animação CSS e timers do navegador não renderizam certo (`rsk:remotion-markup/SKILL.md:33-35`, `rsk:remotion-markup/3d.md:46-52`).
  2. Segundos viram quadros no ponto de uso (`2 * fps`), para não quebrar se o fps mudar (`rsk:remotion-markup/SKILL.md:27-31`).
  3. Segurar o quadro até fontes, mapas, Lottie e legendas carregarem (`delayRender`/`continueRender`) (`rsk:remotion-markup/local-fonts.md:58-81`, `rsk:remotion-markup/lottie.md:26-29`).
  4. Renderizar um quadro parado do meio antes do vídeo inteiro (`rsk:remotion-maps/techniques/cesium/TECHNIQUE.md:38`).
  5. Conferir pixels renderizados, não só a pré-visualização (`rsk:remotion-maps/techniques/maplibre/TECHNIQUE.md:26`, `rsk:remotion-maps/techniques/maptiler/references/render-stability.md:59-64`).
  6. Área segura e tamanho mínimo de texto: em 1080 px de largura, texto-chave a ≥ 80 px das laterais e ≥ 100 px do topo e da base; título ≥ 84 px; texto de apoio ≥ 44 px (`rsk:remotion-create/video-layout.md:1-9`).
  7. WebGL no render com `--gl=angle`, e concorrência 1 para mapas (`rsk:remotion-markup/effects.md:55-61`, `rsk:remotion-maps/techniques/maplibre/TECHNIQUE.md:476-482`).
  8. Em vídeo com transparência, provar que o alfa existe (`alphaextract` não pode sair todo opaco) (`rag:homepage-video-assets/SKILL.md:65-74`).

#### Ficha: Motion por quadro com `interpolate` + `Easing` (o padrão Remotion)
- Família: D, E (base de qualquer motion) · Fonte: `rsk:remotion-markup/SKILL.md`, `timing.md`, `timing-props.md`
- **Como reconhecer:** entrada rápida que desacelera sem quicar; escala que cresce de forma "uniforme" para o olho; opção de animação "aos saltos" (menos quadros por segundo de propósito).
- **Motor:** Remotion (React) · **HF: portar** — é matemática pura do tempo: `interpolate(frame, [a, b], [x, y], {clamp, easing})` vira uma função JS de `t = quadro/fps`, ou um tween GSAP pausado e posicionado pelo `hf-seek`.
- **Pipeline:** (1) pegar `fps` e escrever tempos como `segundos * fps` (`timing-props.md:3-5`); (2) keyframes inline com `extrapolateLeft/Right: "clamp"` (`timing.md:12-19`); (3) easing `Easing.bezier(...)` ou `Easing.spring({damping: 200})` (`timing.md:45-71`); (4) para escala, `output: 'perceptual-scale'` (`timing.md:73-84`); (5) se o estilo pedir, `posterize` (`timing.md:100-110`).
- **Ferramentas:** `remotion` (versão das skills 4.0.548, `rsk:remotion-markup/SKILL.md:4`).
- **LOCAL_GPT:** nada pago.
- **Regras medidas:** fade típico de 0,3 s (`timing.md:6-9`); entrada de título em 2 s com `bezier(0.16, 1, 0.3, 1)` (`SKILL.md:57-61`); `spring({damping: 200})` = "empurrão sem quique" (`timing.md:47-56`); n keyframes pedem n−1 easings (`timing.md:89-97`); `posterize: 3` amostra 1 quadro a cada 3 (`timing.md:109`); sem clamp, o valor passa do intervalo (`timing.md:12`).
- **Roteiro / Áudio:** —
- **QA automático:** —
- **Melhor para:** todo motion de frase e explainer · **Pior para:** —
- **Custo:** baixo.
- **Código reaproveitável:** os trechos de `rsk:remotion-markup/timing.md` (documentação sob a licença Remotion). Para o HyperFrames, reescrever como função JS (sem copiar código da Remotion).
- **Armadilhas:** chamar `useCurrentFrame()` no componente pai re-renderiza tudo a cada quadro; deixar no menor componente (`rsk:remotion-markup/SKILL.md:20-25`, `rag:remotion-new-markup/SKILL.md:18-32`).

#### Ficha: Transições de cena, light leak sobre o corte e motion blur
- Família: D, E, L · Fonte: `rsk:remotion-markup/transitions.md`, `motion-blur.md`, `light-leaks.md`
- **Como reconhecer:** cortes com fade, slide, wipe, flip ou "relógio"; mancha de luz quente que atravessa o corte; rastro de borrão nos deslizes rápidos.
- **Motor:** Remotion (`@remotion/transitions`, `@remotion/effects`, `@remotion/motion-blur`) · **HF:** transições: **portar** (dois clipes sobrepostos + GSAP/CSS dirigidos pelo tempo); light leak: **portar** (é um shader WebGL2; código no pacote do agente 09); motion blur por amostragem: **portar com cuidado** — exige desenhar a mesma cena em instantes fracionários e fazer a média, o que só funciona se a cena for função pura do tempo (Avaliação).
- **Pipeline:** (1) cenas em `TransitionSeries.Sequence`; (2) `Transition` com `presentation` + `timing`, ou `Overlay` para efeito sobre o corte; (3) somar a duração descontando as transições.
- **Regras medidas:** fade de 15 quadros (`transitions.md:42-45`); slide de 20 quadros (`transitions.md:218-221`); `springTiming` damping 200 em 25 quadros (`transitions.md:235`); duração total = soma das cenas − transições (60 + 60 − 15 = 105); overlay não muda o total (`transitions.md:240-247`); overlay de light leak de 20–30 quadros (`transitions.md:139`, `light-leaks.md:65`); `progress` 0→1 revela na 1ª metade e recolhe na 2ª; `hueShift` 0 = amarelo-laranja, 120 = verde, 240 = azul (`light-leaks.md:12`, `:76-78`); motion blur: `shutterAngle` 180 = meio quadro de exposição (1/60 s a 30 fps); `samples` 8 no componente (aceita 1 a 64) e 16 nas transições (`motion-blur.md:100-106`).
- **Melhor para:** explainers e listas com várias cenas; light leak em temas nostálgicos ou emotivos (Avaliação) · **Pior para:** cortes secos de humor.
- **Custo:** baixo (transições); médio (motion blur multiplica o custo de render pelo número de amostras).
- **Armadilhas:** `motionBlur` junto com `enterStyle`/`exitStyle` lança erro (`motion-blur.md:97-98`).

#### Ficha: Efeitos de imagem, correção de cor e LUT (`@remotion/effects`)
- Família: I, L, M; também H (`pixelate`), F (`paper`, `burlap`, `tear`) e G (`roughenEdges`) · Fonte: `rsk:remotion-markup/effects.md`, `color-correction.md`
- **Como reconhecer:** textura de papel, meio-tom, scanlines, aberração cromática, vinheta, "TV desligando", pixelização progressiva.
- **Motor:** WebGL2 na maioria; `cylinder()`, `sphere()` e `pageTurn()` em WebGPU; render com `--gl=angle` (`effects.md:55-61`) · **HF: portar** — o contrato `createEffect` (`setup`, `apply`, `cleanup`, `calculateKey`, `schema`) é um filtro de canvas que serve para qualquer canvas (`effects.md:101-112`). O código dos efeitos prontos está no pacote do agente 09.
- **Catálogo (76 nomes em 7 grupos, `effects.md:71-79`):** cor e tom (20), blur e rastros (6), luz (7: incl. `lightLeak`, `starburst`, `vignette`), distorção (12: incl. `chromaticAberration`, `fisheye`, `wave`), texturas (21: incl. `paper`, `burlap`, `halftone`, `scanlines`, `tvSignalOff`, `noise`), bordas (4: `outline`, `roughenEdges`, `shrinkwrap`, `tear`), pixelização e transição (6: incl. `pixelDissolve`, `venetianBlinds`).
- **Regras medidas (cor):** `exposure` ±5 stops; `temperature` e `tint` de −1 a 1; `contrast` com pivô 0,5 (`color-correction.md:18-27`); ordem interna: exposição → balanço de branco → regiões → contraste → saturação → vibrance (`:55-56`); exemplo de grade: exposure 0,25 · temperature 0,1 · tint −0,03 · shadows 0,15 · highlights −0,1 · contrast 1,1 · saturation 1,05 · vibrance 0,15 (`:39-48`); `levels` gamma de 0,01 a 10 (`:65-71`); `curves` de 2 a 32 pontos (`:73-78`); LUT só 3D `.cube` de tamanho 2 a 256, sem 1D e sem "intensidade" (`:164-169`).
- **Código reaproveitável:** o esqueleto de efeito 2D e WebGL2 em `rsk:remotion-markup/effects.md:116-260` (padrão de filtro com chave de cache e validação).
- **Armadilhas:** o canvas guarda alfa pré-multiplicado; despré-multiplicar antes de luminância ou limiar (`rag:add-effect/SKILL.md:355-358`); usar `growBounds` quando sombra ou blur vaza da borda (`effects.md:63-67`).

#### Ficha: Legendas por palavra com transcrição local
- Família: L, D · Fonte: `rsk:remotion-captions/*`
- **Como reconhecer:** legenda palavra a palavra sincronizada com a fala.
- **Motor:** Remotion + `@remotion/whisper-webgpu` · **HF: portar** — o formato JSON serve direto; o componente de exibição ("Basic Captions") é React e foi instalado de uma URL (`display-captions.md:18-31`).
- **Pipeline:** (1) transcrever cada arquivo de origem separado: `remotion whisper transcribe public/video.mp4` gera `video-captions.json` (`transcribe-captions.md:21-30`); (2) manter os tempos relativos ao arquivo de origem, não à composição (`:192-194`); (3) um componente por fonte legendada e cortes por `trimBefore` (`display-captions.md:36-46`).
- **Ferramentas:** Whisper na GPU, áudio 16 kHz mono (`transcribe-captions.md:45`); GPU compatível obrigatória (`:6`).
- **LOCAL_GPT:** local. Modelo `small.en` para inglês; para português, modelo multilíngue `small` com `language` (não há detecção automática) (`:161-165`).
- **Regras medidas:** tipo `Caption {text, startMs, endMs, timestampMs, confidence, pageBreakAfter}` (`SKILL.md:15-23`); espaço antes de cada palavra no `text` (`display-captions.md:146-148`).
- **Melhor para:** talking head e narração · **Custo:** baixo.

#### Ficha: Mapas animados (rota, câmera e voo 3D)
- Família: E (explainer geográfico); K no modo cidade do Cesium (malha fotorreal) · Fonte: `rsk:remotion-maps/**`
- **Como reconhecer:** linha de rota que se desenha de cidade a cidade com a câmera afastando e aproximando; ou voo de "helicóptero" por um cânion com inclinação nas curvas.
- **Motor:** MapLibre GL + Turf, Mapbox, MapTiler ou CesiumJS dentro da Remotion · **HF: portar com gancho de "pronto"** — o mapa carrega blocos (tiles) de forma assíncrona; a Remotion segura cada quadro até o evento `idle` (`maplibre/TECHNIQUE.md:18-20`, `:359-361`). O Cesium **não desenhou o globo** num Chromium headless controlado só pelo Playwright; funcionou dentro da Remotion (`cesium/references/3d-troubleshooting.md:3-26`). No HyperFrames isso exige teste (seção 7).
- **Escolha da técnica (`SKILL.md:12-36`):** estático (imagem + marcadores); MapLibre (sem chave, sem prédios 3D); Mapbox (token, globo e prédios 3D); MapTiler (chave; fronteiras, rios e rótulos como anotação); Cesium (voo sobre terreno ou cidade).
- **Pipeline MapLibre (rota de avião):** (1) `turf.greatCircle` com 100 pontos (`maplibre/TECHNIQUE.md:150-166`); (2) a cada quadro, `lineSliceAlong` até o progresso (mínimo 0,001 km) (`:179-190`); (3) viagem entre 20 % e 82 % da duração, com `bezier(0.645, 0.045, 0.355, 1)` (`:322-326`); (4) altitude da câmera 180 km → 2.200 km → 2.200 km → 180 km nos marcos 0 / 0,28 / 0,74 / 1 (`:327-336`); (5) render `--gl=angle --concurrency=1` (`:478-482`).
- **Regras medidas (visual):** linha 7 px `#111111`; marcador círculo 12 px `#f03b20` com borda branca de 4 px; rótulo 28 px com halo branco de 3 px (`maplibre/TECHNIQUE.md:263-301`).
- **Estabilidade:** chamar `jumpTo` a cada quadro faz satélite e relevo tremerem; usar uma "placa fixa" renderizada uma vez no maior zoom, com no máximo 4096 px por lado, e mover com CSS `translate` + `scale` ≤ 1; 1920×1080 → placa 3840×2160; 1080×1920 → cerca de 2700×3840 (`maptiler/references/render-stability.md:7-21`, `:50-57`).
- **Números do voo Cesium (rota testada "water-wars"):** 13 km em 24 s = 0,54 km/s ("8 s ficou extremamente apressado"); altitude 4600 → 4300 m; mira 1,5 km à frente; pitch 76° a partir do nadir (−14° no Cesium); inclinação máxima 0,13 rad (~7,5°) com ganho 0,6; exagero vertical 1,1; amortecimento da rota 0,45; 3 passes de Chaikin (`cesium/references/3d-flyover-architecture.md:96-108`, `cesium/TECHNIQUE.md:35`). Cidade: 700 → 500 m, mira 0,7 km, 4,5 km em 18 s, pitch 72 (`cesium/assets/example-Root.tsx:17-35`). "Câmera lenta renderiza rápido": cerca de 18 m por quadro mantém os blocos em cache (`3d-flyover-architecture.md:109-110`).
- **LOCAL_GPT:** MapLibre não tem chave, mas baixa estilo, blocos e o worker pela internet (`maplibre/TECHNIQUE.md:82-93`, `:93`); Mapbox (token), MapTiler (chave) e Google Map Tiles (chave **com faturamento**; vídeo de cidade limitado a 30 s e com o aviso "For promotional purposes only" na tela) são nuvem (`cesium/references/3d-data-sources.md:33-34`, `cesium/assets/CesiumFlythrough.tsx:175-179`, `:256-268`). Substituto local: a técnica "mapa estático" (imagem exportada uma vez + marcadores animados) (`static-map/TECHNIQUE.md:13-17`).
- **Melhor para:** curiosidades (geografia, rotas, "onde fica"); rotas históricas com GeoJSON próprio, porque geografia histórica ou disputada exige o "modo de dados próprios" e o registro da fonte e da data (`maptiler/references/map-data-sources.md:67-88`) · **Pior para:** infantil (Avaliação).
- **Custo:** médio (MapLibre); alto (Cesium: tempo de carga de blocos, chaves e limite de 30 s na cidade).
- **Código reaproveitável:** `rsk:remotion-maps/techniques/cesium/assets/flight-path.ts` (suavização de Chaikin sem dependências, 38 linhas) e `scripts/prep-cesium-path.mjs` (reamostra a 0,1 km, média móvel ±2,8 km e amortece a 0,45) — licença Remotion; a lógica é simples de reescrever.
- **Armadilhas:** no Cesium, chamar `viewer.render()` e nunca `scene.render()` (`3d-troubleshooting.md:17-19`); pitch do Cesium é o inverso do da MapLibre (`3d-flyover-architecture.md:93-94`).

#### Ficha: 3D dentro do vídeo (regra de determinismo)
- Família: A, B · Fonte: `rsk:remotion-markup/3d.md`
- **Motor:** `@remotion/three` (React Three Fiber) · **HF: roda a regra; o código precisa sair do React** (three.js puro).
- **Regras medidas:** `ThreeCanvas` com `width`/`height`; luz ambiente 0,4 + direcional 0,8 em [5, 5, 5] no exemplo (`3d.md:36-43`); nada anima sozinho e `useFrame()` é proibido (`3d.md:46-52`); rotação = quadro × 0,02 (`3d.md:59-60`); `Sequence` dentro do canvas com `layout="none"` (`3d.md:68-71`).
- **Melhor para:** qualquer cena 3D · **Custo:** depende da cena.

#### Ficha: Visualização de áudio (barras, onda e pulso do grave)
- Família: I, D (clipe musical, podcast) · Fonte: `rsk:remotion-markup/audio-visualization.md`
- **Motor:** `@remotion/media-utils` · **HF: portar** — analisar o áudio antes (FFT por quadro) e ler por tempo (Avaliação).
- **Regras medidas:** amostras em potência de 2 (32 a 1024) (`:83`); valores de 0 a 1, à esquerda o grave (`:84`); grave = média dos 32 primeiros de 128 valores; escala = 1 + grave × 0,5; opacidade = min(0,6; grave × 0,8) (`:144-158`); compensar com escala em dB de −100 a −30 (`:188-197`); onda com janela de 0,5 s (`:116-123`).
- **Melhor para:** música, podcast · **Custo:** baixo.

#### Ficha: Destaques e anotações "à mão" sobre texto
- Família: G, D, E · Fonte: `rsk:remotion-markup/text-highlights.md`
- **Como reconhecer:** marca-texto amarelo, círculo, sublinhado, risco, caixa e colchete traçados à mão sobre palavras.
- **Motor:** `@remotion/rough-notation` · **HF: portar** (SVG desenhado por progresso; GSAP DrawSVG imita).
- **Regras medidas:** 7 tipos: `Highlight`, `Circle`, `Underline`, `StrikeThrough`, `CrossedOff`, `Box`, `Bracket` (`:20`); progresso dirigido pelo quadro, no exemplo do quadro 15 ao 40 (`:36-39`); marca-texto `rgba(255, 236, 79, 0.62)` (`:35`).
- **Melhor para:** explainer, curiosidades, citação ou dado destacado · **Custo:** baixo.

#### Ficha: Vídeo real — matting, corte de silêncio, transparência e exportação para editor
- Família: L, M · Fonte: `rsk:remotion-markup/video-matting.md`, `silence-detection.md`, `ffmpeg.md`, `rsk:remotion-render/transparent-videos.md`, `opentimeline.md`
- **Motor:** Remotion + FFmpeg + modelos locais · **HF:** o matting e o corte de silêncio são etapas **antes** do render (geram arquivos), então servem para qualquer motor.
- **Regras medidas:**
  - Matting: `modnet` para pessoas; `ben2-base` (experimental, mais memória de GPU, fp16) para objetos; texto atrás da pessoa = base + texto + frente; a base ainda contém a pessoa, então blur forte deixa halo (`video-matting.md:22-23`, `:43-54`).
  - Silêncio: medir `loudnorm` → usar `input_thresh` como limiar no `silencedetect` com `d=0.5`; silêncios separados por menos de 0,2 s viram um bloco (`silence-detection.md:14-54`).
  - Corte com FFmpeg: re-encodar, senão o início congela (`ffmpeg.md:33-37`).
  - Transparência: ProRes 4444 `yuva444p10le` (para editor) ou VP9 `yuva420p` (para navegador) (`transparent-videos.md:19`, `:68`).
  - Exportação OTIO: DaVinci ≥ 18.5, Premiere ≥ 25.6; o que não é clipe nativo vira ProRes 4444 transparente; áudio processado em WAV 48 kHz 32-bit float; volume da Remotion é linear (dB = 20·log10) (`opentimeline.md:10`, `:29-35`, `:70`, `:81`, `:289`).
- **LOCAL_GPT:** local (modelos baixados uma vez do Hugging Face).
- **Melhor para:** talking head, B-roll, texto atrás da pessoa · **Custo:** médio.

#### Ficha: Gravação de produto e "revelação antes/depois"
- Família: N · Fonte: `rag:product-recording/SKILL.md`, `rag:timeline-layout-reveal/SKILL.md`
- **Como reconhecer:** demo de software com cursor real; varredura que revela a tela "depois" sobre a "antes".
- **Motor:** extensão Canvas Capture (Chrome) + Remotion · **HF:** a varredura por recorte **roda** (CSS `clip-path` ou GSAP); a extensão é interna da Remotion (código no pacote do agente 09).
- **Pipeline:** (1) Studio com `studioPixelRatio=4` (`product-recording/SKILL.md:26-34`); (2) a pessoa grava e baixa o arquivo; (3) o arquivo original guarda `REMOTION_CAPTURE_DATA` (cursor editável) e não pode ser re-encodado (`:67-68`); (4) importar como composição.
- **Regras medidas (revelação):** captura 1280×800 CSS a 2× = 2560×1600; painel de 336 px; varredura animando `cropRight` de 1 a 0; 6 s a 60 fps: segura 1,2 s, varre até 3,8 s e segura o resto (`timeline-layout-reveal/SKILL.md:21-25`, `:56-66`).
- **Melhor para:** tutorial de ferramenta, "antes e depois" · **Custo:** baixo.

### 2.3 GSAP

**O que é:** biblioteca de animação JavaScript sem dependências que anima CSS, SVG, canvas, WebGL e objetos quaisquer (`gsap:README.md:5-9`). O HyperFrames usa GSAP de forma nativa (contexto do estúdio). **Licença:** "Standard 'no charge' license" (`gsap:package.json:66`); o README diz que tudo é grátis, inclusive os antigos plugins pagos (SplitText, MorphSVG…) e o uso comercial (`gsap:README.md:13-15`); todo arquivo de `src/` traz "All rights reserved. Subject to the terms at https://gsap.com/standard-license" (`gsap:src/gsap-core.js:5-6`). O texto dessa licença **não está no repositório**: as restrições exatas ficam (não verificado).

#### Ficha: Timeline GSAP dirigida pelo tempo do quadro (eases, stagger, keyframes)
- Família: D, E, C, F, G (motion 2D de modo geral) · Fonte: `gsap:src/gsap-core.js`, `gsap:types/ease.d.ts`, `gsap:types/gsap-core.d.ts`
- **Como reconhecer:** entradas e saídas em cascata (stagger), quiques, elásticos, "molas" e paradas suaves.
- **Motor:** GSAP · **HF: roda** — a timeline pausada é posicionada por `seek()`/`totalTime()`/`progress()` (`gsap-core.js:1188`, `:1219-1227`, `:1372`).
- **Regras medidas (padrões do código):** duração 0,5 s (`gsap-core.js:17-21`); ease padrão `quad.out` (= `power1.out`) (`:1092`); em keyframes, `power1.inOut` (`:2291`); `back` com overshoot 1,70158 (`:1046`); `elastic` com período 0,3 (in/out) ou 0,45 (inOut) (`:1036-1038`); família de eases: Power0–4, Quad, Cubic, Quart, Quint, Strong, Sine, Expo, Circ, Back, Elastic, Bounce, SteppedEase, mais SlowMo, ExpoScaleEase e RoughEase (`types/ease.d.ts:87-109`). Timeline aceita `defaults`, `keyframes` e `stagger` (`types/gsap-core.d.ts:169-200`).
- **Relógio (por que pausar):** o ticker do GSAP compensa travadas: se um quadro demora mais de 500 ms, ele avança só 33 ms (`gsap-core.js:888-900`); `fps` padrão 240 (`:892`, `:953-954`); dorme depois de 120 quadros sem animação (`:12`). Em render quadro a quadro, nada disso pode decidir o tempo: a timeline precisa ficar pausada e ser posicionada pelo tempo do quadro.
- **Melhor para:** tipografia cinética, listas, infográficos, cartoon 2D · **Custo:** baixo.

#### Ficha: Texto animado (SplitText, TextPlugin, ScrambleText)
- Família: D · Fonte: `gsap:types/split-text.d.ts`, `gsap:types/text-plugin.d.ts`, `gsap:types/scramble-text-plugin.d.ts`, `gsap:src/ScrambleTextPlugin.js`
- **Como reconhecer:** palavra a palavra ou letra a letra entrando com máscara; texto "digitado"; texto embaralhado que se decifra.
- **Motor:** GSAP · **HF:** SplitText e TextPlugin **rodam**; ScrambleText **portar com semente** — sorteia letras com `Math.random` (`ScrambleTextPlugin.js:38`, `:93`, `:129`) e troca o embaralhado a cada 0,05 s ÷ `speed` (`:91`), então dois renders podem sair diferentes.
- **Regras medidas:** SplitText divide em `lines`, `words`, `chars`, com `mask` por linha/palavra/letra, `autoSplit` para refazer quando a fonte carrega, `aria` para acessibilidade (`split-text.d.ts:74-95`); ScrambleText usa letras maiúsculas por padrão (`ScrambleTextPlugin.js:90`) e tem `revealDelay`, `tweenLength`, `rightToLeft` (`scramble-text-plugin.d.ts:2-12`); TextPlugin tem `speed`, `delimiter` e `rtl` (`text-plugin.d.ts:2-12`).
- **Melhor para:** motion de frases (`motion-edit-yt`), títulos, ganchos de curiosidade (ScrambleText = "revelação") · **Custo:** baixo.
- **Armadilhas:** dividir letras quebra a junção do árabe (ver a regra da Remotion em `rsk:remotion-markup/arabic-text.md:26-30`); o mesmo vale para scripts que juntam letras.

#### Ficha: SVG — traço que se desenha, morph de formas e objeto seguindo caminho
- Família: G (desenho à mão), E (diagramas), C (cartoon vetorial), D · Fonte: `gsap:types/draw-svg-plugin.d.ts`, `gsap:types/morph-svg-plugin.d.ts`, `gsap:types/motion-path-plugin.d.ts`
- **Como reconhecer:** linha que se desenha sozinha; um ícone que se transforma em outro; avião, seta ou personagem percorrendo uma curva e girando junto.
- **Motor:** GSAP (DrawSVG, MorphSVG, MotionPath) · **HF: roda.**
- **Regras medidas:** DrawSVG anima `drawSVG` (0–100 % do traço) e mede o comprimento com `getLength()` (`draw-svg-plugin.d.ts:5-26`); MorphSVG: `type` `rotational` ou `linear`, `shapeIndex` (`auto` ou número), `map` por `size`/`position`/`complexity`, `precompile` (`morph-svg-plugin.d.ts:100-108`); MotionPath: `path`, `align`, `alignOrigin`, `autoRotate`, `curviness`, `start`/`end` (`motion-path-plugin.d.ts:258-272`); `arrayToRawPath` desenha uma curva por pontos com `curviness` (exemplo 0,5) (`:28-41`).
- **Melhor para:** whiteboard e "doodle" (G), mapas de rota simples em SVG (alternativa local à ficha de mapas da Remotion), explainer · **Custo:** baixo.

#### Ficha: Eases personalizados (CustomEase, CustomBounce, CustomWiggle) e física 2D
- Família: C, D, J · Fonte: `gsap:src/CustomWiggle.js`, `gsap:src/CustomBounce.js`, `gsap:types/custom-ease.d.ts`, `gsap:types/physics-2d-plugin.d.ts`
- **Como reconhecer:** tremidas de "susto", quiques com amasso (squash), arcos de lançamento.
- **Motor:** GSAP · **HF:** CustomEase, CustomBounce e Physics2D **rodam** (curvas fixas); CustomWiggle tipo `random` e RoughEase com `randomize` usam `Math.random` (`CustomWiggle.js:73-78`; `EasePack.js:81`, `:98`): **portar com semente** ou usar os tipos fixos.
- **Regras medidas:** CustomWiggle: 10 oscilações por padrão; tipos `easeOut`, `easeInOut`, `anticipate`, `uniform`, `random`; dá para separar `timingEase` e `amplitudeEase` (`CustomWiggle.js:14-17`, `:47-64`); CustomBounce: `strength` padrão 0,7, `squash` em % do tempo, `endAtStart` (`CustomBounce.js:41-43`, `:100-107`); CustomEase cria um ease a partir de um caminho SVG (`custom-ease.d.ts:28`); Physics2D: `velocity`, `angle`, `gravity`, `acceleration`, `friction` (`physics-2d-plugin.d.ts:3-8`).
- **Melhor para:** cartoon 2D (infantil), humor, impacto · **Custo:** baixo.

### 2.4 react-postprocessing

**O que é:** um invólucro React (`@react-three/fiber`) da biblioteca `postprocessing` (pmndrs) para montar cadeias de efeitos de tela sobre three.js (`rpp:README.md:9-14`). A vantagem declarada da `postprocessing` sobre os passes do three.js é **juntar vários efeitos num só passe** e desenhar com um triângulo que cobre a tela (`rpp:README.md:28-43`). Dependências: `postprocessing ^6.39.3` (par), `maath` e `n8ao` (`rpp:package.json:38-60`). **Medido:** dos 39 efeitos e passes, **30 só repassam** o efeito do pacote `postprocessing` (ex. `Vignette.tsx` tem 286 B) e **9 trazem GLSL próprio**: ASCII, Halftone, Kuwahara, LensFlare, Linocut, Ramp, Sharpness, TiltShift2 e Water (contagem por `grep` em `rpp:src/effects/`). Licença: MIT (`rpp:LICENSE:1-13`); a licença do pacote `postprocessing` não está no repositório (não verificado).

#### Ficha: Pós-processamento "pictórico" — pintura (Kuwahara), xilogravura (Linocut), meio-tom e ASCII
- Família: F (papel/gravura), G (traço), I · Fonte: `rpp:src/effects/Kuwahara.tsx`, `rpp:src/effects/Linocut.tsx`, `rpp:docs/effects/kuwahara.mdx`, `linocut.mdx`, `halftone.mdx`, `ascii.mdx`
- **Como reconhecer:** **Kuwahara** = áreas lisas viram pinceladas e as bordas ficam nítidas (pintura a óleo/guache); **Linocut** = preto e branco de alto contraste com linhas entalhadas em redemoinho (xilogravura, cordel); **Halftone** = pontos de impressão por canal (HQ); **ASCII** = imagem feita de caracteres.
- **Motor:** `postprocessing` + React · **HF: portar** — os shaders são GLSL puro do formato `mainImage(inputColor, uv, outputColor)` da `postprocessing` (`Kuwahara.tsx:33-78`, `Linocut.tsx:19-38`); em HyperFrames com three.js puro, usar a própria `postprocessing` sem React ou reescrever como `ShaderPass` (Avaliação). Nenhum dos dois usa tempo.
- **Regras medidas:**
  - Kuwahara anisotrópico (segue a direção da borda): raio 4 px, 8 setores; custo ≈ raio × setores × 3 amostras por pixel; "reduza os setores quando aumentar o raio" (`kuwahara.mdx:6`, `:23`, `:31-36`; `Kuwahara.tsx:83`); setores limitados a 2–8 (`Kuwahara.tsx:45`).
  - Linocut: `scale` 0,85 (largura e giro da linha), `noiseScale` 0, centro (0,5; 0,5), rotação 0; limiar por luminância com `smoothstep` (`Linocut.tsx:42-49`, `:31-35`); portado do TresJS (MIT) (`Linocut.tsx:7`).
  - Halftone: forma Dot/Ellipse/Line/Square, raio 4 px, rotação R/G/B de π/12, π/6 e π/4 (`halftone.mdx:36-41`) — porte do `HalftonePass` do three.js (`:8`).
  - ASCII: fonte arial, caracteres `" .:,'-^=*+?!|0#X%WM@"`, `fontSize` 54, célula de 16 px (`ascii.mdx:12-19`).
- **Melhor para:** arte feita à mão (Kuwahara = pintura a óleo; Linocut = gravura antiga), curiosidades históricas, estilo HQ (halftone), tecnologia (ASCII) · **Pior para:** texto pequeno (o filtro borra letras; Avaliação).
- **Custo:** baixo a médio (Kuwahara cresce com o raio).
- **Código reaproveitável:** `rpp:src/effects/Kuwahara.tsx:8-79` e `rpp:src/effects/Linocut.tsx:8-39` (GLSL, MIT; o Kuwahara cita Kyprianidis et al. e o artigo de Maxime Heckel, `Kuwahara.tsx:6-7`).

#### Ficha: Efeitos de lente e de atmosfera (bloom, profundidade de campo, tilt-shift, god rays, glitch, ruído, vinheta)
- Família: B, A, K, I, L · Fonte: tabelas de `rpp:docs/effects/*.mdx`, `rpp:src/effects/Water.tsx`, `Autofocus.tsx`, `LensFlare.tsx`, `rpp:src/EffectComposer.tsx`
- **Motor:** `postprocessing` · **HF:** os efeitos sem tempo **rodam**; os com tempo **portar** (abaixo).
- **Regras medidas (padrões):** Bloom limiar 0,9, suavidade 0,025, intensidade 1, blur por mipmap com raio 0,85 e 8 níveis (`bloom.mdx:58-67`); profundidade de campo: foco 3, faixa 2, `bokehScale` 1, meia resolução (`depth-of-field.mdx:31-36`); TiltShift2 (miniatura): blur 0,15, área nítida 0,5, faixa vertical de (0,5; 0) a (0,5; 1), 10 amostras (`tilt-shift-2.mdx:15-20`); god rays: 60 amostras, densidade 0,96, decaimento 0,9, peso 0,4, exposição 0,6 (`god-rays.mdx:41-45`); aberração cromática (0,001; 0,0005) (`chromatic-aberration.mdx:28`); vinheta offset 0,5 e escuridão 0,5 (`vignette.mdx:32-33`); tone mapping padrão **AgX** (`tone-mapping.mdx:46`); pixelation 30 (`pixelation.mdx:28`); color depth 16 bits (`color-depth.mdx:27`); shockwave velocidade 2, raio 1, onda 0,2, amplitude 0,05 (`shockwave.mdx:38-42`); MSAA padrão 4 (`effect-composer.mdx:17-18`). No README, a receita "bolhas": DoF (foco 0, focal 0,02, bokeh 2) + Bloom (limiar 0, suavidade 0,9) + Noise 0,02 + Vignette (offset 0,1, escuridão 1,1) (`rpp:README.md:66-71`).
- **Relógio e acaso:** o composer chama `composer.render(delta)` dentro de `useFrame` (`EffectComposer.tsx:265-283`); Water anima por `time × 0,7` e `time × 0,3` com frequência 6 × fator e amplitude 0,015 × fator (`Water.tsx:12-15`); LensFlare soma `deltaTime` e suaviza a opacidade (`LensFlare.tsx:491-494`, `:728`); Autofocus amortece o alvo com `smoothTime` e `delta` (`Autofocus.tsx:73-74`); Glitch dispara em intervalos sorteados de 1,5–3,5 s, com duração de 0,6–1 s, no modo esporádico (`glitch.mdx:35-42`). Em render quadro a quadro: delta fixo de 1/fps a partir do quadro 0, sem pular quadros, e semente para o glitch.
- **Melhor para:** acabamento "cinema" de cenas 3D; tilt-shift = maquete (infantil) · **Custo:** baixo.

### 2.5 react-three-rapier

**O que é:** invólucro React para o motor de física Rapier (WASM) dentro do `@react-three/fiber` (`r3r:packages/react-three-rapier/readme.md:23-25`); versão 2.2.0, dependência `@dimforge/rapier3d-compat` 0.19.2 (`r3r:packages/react-three-rapier/package.json:3`, `:28`). Licença MIT (`r3r:LICENSE:1-13`); a licença do Rapier não está no repositório (não verificado).

#### Ficha: Física de corpos rígidos com passo fixo (queda, quique, pilha, plinko, dominó)
- Família: J (física), B, E (demonstração de conceito físico) · Fonte: `r3r:packages/react-three-rapier/src/components/Physics.tsx`, `readme.md`, `FrameStepper.tsx`, demos `manual-step` e `snapshot`
- **Como reconhecer:** objetos que caem, batem, rolam e se empilham de forma crível; pêndulo de Newton, plinko, carro, corda.
- **Motor:** Rapier (WASM) via React · **HF: portar** — a simulação é estado acumulado. Duas saídas: (a) **pré-calcular** a simulação inteira com passo fixo e guardar posição/rotação de cada corpo por quadro (ler por tempo no render); ou (b) **refazer do quadro 0** até o tempo pedido. Para pular para um ponto, `world.takeSnapshot()` / `World.restoreSnapshot()` (`readme.md:1003-1027`). React → JS puro: usar o Rapier direto (`@dimforge/rapier3d-compat`).
- **Regras medidas:**
  - Padrões: passo **1/60 s**, interpolação ligada, laço `follow` (segue o render), gravidade (0; −9,81; 0), 4 iterações do solver, colisor padrão `cuboid` (`Physics.tsx:434-449`).
  - O laço acumula o tempo do quadro **limitado a 0,5 s**, roda passos fixos enquanto houver tempo acumulado e interpola o resto (`Physics.tsx:594`, `:620-645`).
  - `timeStep="vary"` (passo = delta do quadro) "impede a simulação de ser totalmente determinística" (`readme.md:616-622`).
  - Passo manual: `step(1/60)` pelo hook `useRapier`, com a física pausada (`readme.md:979-987`; `ManualStepExamples.tsx:15-30`).
  - Snapshot só funciona se o mundo restaurado for idêntico, inclusive na ordem de criação dos objetos (`readme.md:1008-1009`).
- **Armadilha medida no three.js:** o `RapierPhysics.js` do three.js baixa o Rapier 0.21.0 de um CDN e anda por `setInterval(step, 1000/60)` com `timestep = min(delta do relógio, 1/30)` (`three:examples/jsm/physics/RapierPhysics.js:3-5`, `:320-325`, `:367`): depende do relógio real, então **não serve como está** para render quadro a quadro.
- **LOCAL_GPT:** nada pago; o CDN pode ser trocado por arquivo local.
- **Melhor para:** curiosidades de física ("e se…"), infantil (blocos caindo, bolinhas), explainer de causa e efeito · **Pior para:** personagem com atuação (física não "atua").
- **Custo:** médio (pré-cálculo + armazenar trilhas); risco: resultado muda entre versões do Rapier (Avaliação).
- **Código reaproveitável:** o laço de acumulador de `Physics.tsx:574-645` (MIT) como modelo do passo fixo.

### 2.6 Spark

**O que é:** renderizador avançado de **3D Gaussian Splatting** para three.js, da World Labs (`spark:README.md:6`, `:29`), versão 2.4.0, MIT (`spark:package.json:3`, `:52`). Lê `.PLY`, `.SPZ`, `.SPLAT`, `.KSPLAT`; mistura splats com malhas; cada splat pode ser transformado, recolorido e animado; tem um sistema de "shader graph" (`dyno`) que gera e edita splats na GPU (`spark:docs/docs/overview.md:15-24`, `spark:docs/docs/dyno-overview.md:1-12`). Há CI em `windows-latest` (`spark:.github/workflows/ci-windows.yaml:1-17`).

#### Ficha: Cena fotorreal por gaussian splats + efeitos de partícula sobre ela
- Família: K (cena real capturada), I (dissolver, revelar, explodir em partículas), M (foto → nuvem de pontos) · Fonte: `spark:docs/docs/on-demand-rendering.md`, `spark:docs/docs/spark-renderer.md`, `spark:docs/docs/procedural-splats.md`, `spark:examples/splat-transitions/`, `splat-reveal-effects/`, `splat-shader-effects/`, `depth-of-field/`
- **Como reconhecer:** lugar ou objeto real (capturado com celular/drone) em que a câmera passeia livremente; ou a cena se desfaz em pontos coloridos, gira como redemoinho e se refaz em outra.
- **Motor:** Spark (three.js WebGL2 + workers em Rust/WASM) · **HF: portar com gancho de "pronto"** — a ordenação dos splats roda em worker e volta de forma assíncrona; cada resultado precisa de outro render para aparecer (`on-demand-rendering.md:3-17`). Para render offline, a própria doc manda **aguardar `spark.update({scene})` antes de renderizar**, o que garante a ordenação completa (`spark-renderer.md:87-91`, `:101-104`). Efeitos no tempo: as demos somam `time.value += dt × velocidade` (`examples/splat-transitions/effects/morph.js:193`) — trocar por `time.value = tempo do quadro`; o `SparkRenderer` aceita um `timer` próprio "para sincronizar efeitos de tempo" (`spark-renderer.md:36`).
- **Pipeline:** (1) capturar ou obter o splat (`.spz`/`.ply`); (2) `SparkRenderer` + `SplatMesh({url})` (`README.md:73-80`); (3) por quadro: posicionar câmera e efeitos pelo tempo → `await spark.update({scene})` → render → capturar.
- **Efeitos prontos nas demos (nomes medidos):** transições Explosion, Flow, Morph e Spherical (`examples/splat-transitions/effects/`); revelação Magic, Rain, Spread, Twister e Unroll (`splat-reveal-effects/index.html`); shaders Deep Meditation, Disintegrate, Electronic e Waves (`splat-shader-effects/index.html`); dissolver, animação de partículas, neve procedural (`src/generators/snow.ts`, não lido).
- **Regras medidas:** profundidade de campo da Spark: `apertureAngle` 0,02, `focalDistance` 5, e `apertureAngle = 2·atan(0,5 × apertureSize / focalDistance)` com `apertureSize` 0,1 (`examples/depth-of-field/index.html:50-60`); `sortRadial` (distância) × profundidade Z — a maioria das cenas foi treinada com Z (`spark-renderer.md:53`); intervalo mínimo entre ordenações 0 ms (`:54`); **texto em splats** (`textSplats`: fonte Arial 32 px, raio do ponto 0,8) e **imagem em splats** (`imageSplats`: raio 0,8, subamostragem 1) (`procedural-splats.md:151-218`).
- **LOCAL_GPT:** a biblioteca é local; os assets das demos vêm de URL remota (`README.md:121-124`). Capturar um splat próprio exige app de captura ou treino de 3DGS — fora do repositório (não verificado).
- **Melhor para:** curiosidades sobre lugares reais; "transformar a foto do ChatGPT em partículas" com `imageSplats` (ponte `cine-studio-ai`) e dissolver em outra cena · **Pior para:** estilos desenhados (splat é fotográfico).
- **Custo:** médio a alto (assets pesados, espera de ordenação por quadro). Risco: tempo de render (não verificado).
- **Código reaproveitável:** `spark:examples/splat-transitions/effects/*.js` (MIT) como modelo de transição por `dyno`.

### 2.7 lygia

#### Ficha: Biblioteca de funções de shader (ruído, pintura, pigmentos, simulação 2D) — com trava de licença
- Família: I, F, H, J · Fonte: `lygia:README.md`, `lygia:LICENSE.md`, cabeçalhos citados no inventário
- **O que é:** "a maior biblioteca de shaders", em funções reutilizáveis incluídas por `#include` (`lygia:README.md:5`, `:40-60`), em GLSL, HLSL, MSL, WGSL, WESL e CUDA.
- **Técnicas (pelos nomes medidos):** ruídos `cnoise`, `curl`, `fbm`, `gnoise`, `pnoise`, `psrdnoise`, `snoise`, `voronoi`, `worley`, `wavelet`, `gerstnerWave`; filtros `kuwahara`, `bilateral`, `edge`, `median`, `fibonacciBokeh`, `radialBlur`, `smartDeNoise`; 43 eases em `animation/easing/` + `spriteLoop`; simulação `grayscott` (reação-difusão), `latticeBoltzmann`, `rayleighTaylor`, `ripple`, `simpleAndFastFluid`; `distort/grain`, `marble`; paletas de pigmento (Winsor & Newton acrílica, Wada, Ridgway, Zorn, Macbeth); mistura de tinta `mixSpectral` (Kubelka-Munk), `mixRYB`, `mixOklab`; dither `bayer`, `blueNoise`; iluminação estilizada `gooch`.
- **Números:** fbm 4 oitavas, escala 2, amplitude 0,5 (`lygia:generative/fbm.glsl:10-15`); Gray-Scott 9 iterações (`lygia:simulate/grayscott.glsl:13-14`); Gooch quente (0,25; 0,15; 0) e frio (0; 0; 0,2) (`lygia:lighting/gooch.glsl:16-17`).
- **HF:** a técnica **roda** (GLSL puro, animado por `u_time`). **A licença é que trava.**
- **Licença (com prova):** dupla — Prosperity 3.0.0 + "Patron License" para patrocinadores e contribuidores, que "podem ignorar qualquer regra não comercial" (`lygia:README.md:216-220`; `lygia:package.json:47`); dá para comprar licença comercial permanente de uma versão (`:222`). A Prosperity só permite uso comercial por **30 dias de teste, um por empresa** (`lygia:LICENSE.md:9`, `:21`); uso pessoal "sem aplicação comercial prevista" não conta como comercial (`:29`). O texto da Patron License **não está no repositório** (não verificado). **Cabeçalhos por arquivo (medido nos 659 `.glsl`):** 379 citam Prosperity, **74 declaram MIT** (ex.: `color/blend/*`, `color/mixSpectral.glsl` "MIT 2023 Ronald van Wijnen" `:15`, `distort/grain.glsl` "MIT 2015 Matt DesLauriers" `:17`, `generative/snoise`, `cnoise`, `pnoise`, `psrdnoise`), 5 citam BSD e 202 não têm linha de licença. Se o cabeçalho MIT libera o arquivo dentro de um repositório Prosperity é questão jurídica (não verificado); o caminho seguro é usar a fonte MIT original citada no cabeçalho.
- **Avaliação para o GE Studio** (critério: texto da licença): vídeos da empresa são uso comercial previsto → sem patrocínio/contribuição ou compra, só os 30 dias de teste. **Substitutos MIT já estudados:** ruídos e Bayer do three.js (`three:examples/jsm/math/SimplexNoise.js`, `ImprovedNoise.js`, `jsm/tsl/math/curlNoise.js`, `voronoiNoise.js`, `Bayer.js`, vistos na listagem) e o Kuwahara do react-postprocessing (ficha 2.4).

### 2.8 pixelfx

Não estudado (parada por ordem do coordenador). Licença: MIT, exceto a fonte Patch Pixel, "All rights reserved" (`pfx:LICENSE:1-4`, `pfx:gallery/fonts/NOTICE.md:3-4`); `src/core/sim.js` adapta os VFX de pixel art do Sprite Fusion (MIT) e `src/core/act.js` adapta poses a 12 fps, hit-stops e alvo de palha "elástico" do Hollow Crown (MIT) (`pfx:NOTICE.md:3-8`). Pista para o próximo agente: `critters/`, `pickups/`, `ui/` (infantil). Ver seção 8.

### 2.9 reanimate

Não estudado. Ver seção 8.

### 2.10 argo

Não estudado. É o candidato mais direto para a família N (gravação de tela/demo de produto) e já tem integração declarada com HyperFrames (pelos nomes de arquivo; não verificado). Ver seção 8.

### 2.11 video-use

Não estudado. Ver seção 8.

---

## 3. Padrões de "empresa de edição"

Só da Remotion (os fluxos de reanimate, pixelfx, argo e video-use não foram estudados). Tudo abaixo é **descrição** do que os textos mandam fazer; nada foi executado.
- **Roteador:** uma skill-mãe decide qual skill carregar por pedido (criar, markup, mapas, legendas, render, licença) (`rsk:remotion-best-practices/SKILL.md:13-119`).
- **Aprovação e preservação:** preservar mudanças feitas pelo usuário fora da conversa (`rsk:remotion-best-practices/SKILL.md:7-11`); abrir o Studio antes de animar para o usuário acompanhar (`rsk:remotion-create/SKILL.md:40-42`); **só renderizar com pedido explícito** ("Render", "Export", "Give me the MP4") (`rsk:remotion-best-practices/SKILL.md:86-90`).
- **Checklists:** instalar Element em 4 passos com teste a seco antes (`rsk:remotion-elements/SKILL.md:38-45`, `:59-74`); exportação OTIO com inventário, verificação e relatório final de 5 itens (`rsk:remotion-render/opentimeline.md:39-49`, `:269-277`).
- **QA:** quadro parado do meio antes do vídeo (`rsk:remotion-maps/techniques/cesium/TECHNIQUE.md:38`); conferir pixels renderizados (`maplibre/TECHNIQUE.md:26`); provar alfa com `alphaextract` (`rag:homepage-video-assets/SKILL.md:65-74`); conferir sha256 público depois do upload (`rag:experts/SKILL.md:71-74`).
- **Lógica de escolha de técnica (seletor):** "escolha exatamente uma técnica a partir do plano pretendido" com tabela estático/MapLibre/Mapbox/MapTiler/Cesium (`rsk:remotion-maps/SKILL.md:9-36`); tabela de decisão "dado do provedor × GeoJSON próprio × híbrido" (`rsk:remotion-maps/techniques/maptiler/references/map-data-sources.md:6-21`); tabela "como os itens dividem o tempo" (Track × TransitionSeries × Sequence) (`rsk:remotion-interactivity/timeline-structure.md:15-21`).

---

## 4. Comparação interna

### 4.1 Critério medido "roda / portar / outro motor"

Contagem por `grep` de relógio e acaso nos exemplos lidos do three.js: `Date.now` em toon, DoF, DoF2, spline e scatter; `performance.now` em outline e montanha-russa; `Timer`/`getDelta`/`getElapsed` em multidão e pixel; `Math.random` em outline (5), DoF2 (5), scatter (2), montanha-russa (3); incrementos (`+= 0.0…`) em contato e scatter; `deltaTime` acumulado em `FilmPass` e `OutlinePass`. Regra: **função pura do tempo = roda** (shader com uniforme de tempo, GSAP pausado + seek, LUT, toon, bokeh); **estado com passo fixo = portar** (pré-calcular ou refazer do quadro 0: Rapier, montanha-russa, ScrambleText com semente); **estado assíncrono = portar com gancho de "pronto"** (Spark, mapas, path tracer, Cesium).

### 4.2 Comparação (critério explícito; notas são Avaliação)

| Técnica | Qualidade visual | Retenção (avaliação) | Custo | Robustez em render | Portar p/ HF |
|---|---|---|---|---|---|
| Toon + contorno (three.js) | alta para cartoon | alta em infantil | baixo | alta | roda |
| LUT + presets + grão | alta | média (acabamento) | baixo | alta (fixar o tempo do grão) | roda |
| Kuwahara/Linocut (rpp) | alta e rara | alta em arte feita à mão | baixo-médio | alta (sem tempo) | portar (GLSL) |
| Pixel art / retrô CRT | alta para nicho | alta em games/nostalgia | baixo | alta | roda |
| Trilho de câmera em spline | alta | média | baixo | alta | roda |
| Multidão instanciada | média-alta | média | médio | alta com `setTime` | roda |
| Física Rapier | alta | alta em "e se" | médio | média (versão, ordem) | portar (pré-calcular) |
| Gaussian splats (Spark) | muito alta | alta em lugares reais | alto | média (ordenação assíncrona) | portar com "pronto" |
| Mapas MapLibre/Cesium | alta | alta em geografia | médio-alto | média (rede, blocos) | portar com "pronto" |
| Motion GSAP (texto/SVG) | alta | alta em frases | baixo | alta (ScrambleText com semente) | roda |

---

## 5. Recomendações para a skill seletora

- **Levar:** (1) a regra "tudo é função do tempo do quadro" e o checklist de troca de relógio (seção 4.1); (2) toon + `OutlineEffect` como base da família A/B; (3) os 5 presets de cor do `LUTMath.js` como "looks" nomeados por nicho; (4) Kuwahara e Linocut (MIT) para o look de pintura e gravura; (5) o padrão "quadro do meio antes do vídeo" e "conferir pixels" da Remotion; (6) as regras de área segura e tamanho de texto (`rsk:remotion-create/video-layout.md:1-9`).
- **Adaptar:** física (pré-cálculo com passo 1/60), splats (`await spark.update()` por quadro), mapas (placa fixa + esperar `idle`; ou mapa estático local), ScrambleText/Wiggle/Glitch (semente), GSAP sempre pausado e posicionado por tempo.
- **Descartar ou evitar:** `RapierPhysics.js` do three.js como está (relógio real e CDN); lygia em vídeo comercial da empresa sem licença Patron/comercial; Mapbox/Google 3D Tiles (chave paga); efeitos sonoros hospedados em `remotion.media` (usar biblioteca local).
- **Remotion:** manter como motor alternativo só se o HyperFrames não cobrir (mapas Cesium, OTIO); a licença cobre produtor individual ou empresa de até 3 pessoas.

---

## 6. Dados para o seletor

| Estilo | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| Toon + contorno de nanquim | A, B, C | infantil, personagem de marca em 3D | cartoon "vivo" em 3D | baixo | baixo (não medido) | three.js | sim (trocar relógio) |
| Contorno de destaque com brilho | E, B | explainer, produto | aponta o detalhe | baixo | baixo | three.js | sim |
| Profundidade de campo (bokeh) | A, B, K | diorama, retrato | foco cinematográfico | baixo | baixo | three.js | sim |
| LUT + looks + grão | L, K, B, A | documentário, nostalgia, sci-fi | cor marcante | baixo | baixo | three.js | sim (fixar tempo do grão) |
| Trilho de câmera em spline | B, A, E | passeio por cenário, abertura | movimento contínuo | baixo | baixo | three.js | sim |
| Multidão instanciada | B, A, J | multidões (torcida), escala em curiosidades | quantidade | médio | médio | three.js | sim (`setTime`) |
| Sombra de contato / falsa | A, B, C | personagens no chão | "peso" visual | baixo | baixo | three.js | sim |
| Pixel art 3D | H, B | games, infantil | nostalgia | baixo | baixo | three.js | sim |
| Retrô PS1 + CRT | H, I | café lo-fi, anos 90 | nostalgia | baixo | baixo | three.js WebGPU | sim |
| Meio-tom / ASCII / Sobel | F, I, G | HQ, tecnologia | estilo gráfico | baixo | baixo | three.js / rpp | sim |
| Kuwahara (pintura) / Linocut (gravura) | F, G | arte feita à mão, história | arte "feita à mão" | baixo-médio | baixo | rpp (GLSL MIT) | portar |
| Física de corpos rígidos | J, B | curiosidades "e se", infantil | causa e efeito | médio | médio | Rapier | portar (pré-calcular) |
| Gaussian splats + partículas | K, I, M | lugares reais, foto → partículas | realismo / transformação | alto | alto | Spark | portar ("pronto") |
| Mapas animados / voo 3D | E, K | geografia, rotas históricas | "onde fica" | médio-alto | médio | MapLibre/Cesium (Remotion) | portar; Cesium exige teste |
| Motion GSAP de texto e SVG | D, G, E, C | frases, whiteboard | ritmo e revelação | baixo | baixo | GSAP | sim |
| Transições + light leak + motion blur | D, E, L | listas, multi-cena | ritmo | baixo-médio | baixo | Remotion → portar | portar |
| Legendas por palavra (Whisper local) | L, D | narração, talking head | leitura | baixo | baixo | Remotion / Whisper | portar (formato JSON) |

---

## 7. Lacunas e dúvidas

- Nenhuma técnica foi **testada** no HyperFrames; "roda/portar" é análise de código. Teste prático pendente: toon + contorno, `await spark.update()` por quadro, MapLibre esperando `idle`, Cesium (falhou em Playwright puro segundo `rsk:remotion-maps/techniques/cesium/references/3d-troubleshooting.md:3-26`).
- Licenças fora do repositório: texto da GSAP Standard License, Patron License da lygia, licença do pacote `postprocessing`, do Rapier e dos LUTs de exemplo do three.js (RocketStock, Presetpro).
- A frase da tarefa sobre o clone do three.js sem assets estava errada (ver "Fatos do clone").
- Tempo de render de cada técnica: não medido.
- A doc e os pacotes da Remotion ficaram com o agente 09 (o código de `@remotion/effects`, transições, light leak e Basic Captions não foi lido aqui).

---

## 8. FALTOU LER (para outro agente continuar)

Parada por ordem do coordenador. Caminhos relativos à pasta de cada repositório em `...\scratchpad\repos\`.

- **`patriciogonzalezvivo__lygia`:** `DESIGN.md`, `EXAMPLES.md`, `README_GLSL.md`, `README_METAL.md`, `README_WESL.md`, `README_WebGPU.md`, `CONTRIBUTE.md`; o resto do `README.md` (linhas 61–204); o corpo dos shaders de `generative/`, `filter/` (kuwahara, edge, fibonacciBokeh), `draw/` (stroke, digits, arrows), `color/` (palette, dither, mixSpectral), `simulate/`, `distort/`, `lighting/` (gooch, toon?), `animation/`; a pasta `test/` (94); confirmar as licenças dos 202 `.glsl` sem linha de licença e dos 5 BSD.
- **`patch-gg__pixelfx` (inteiro, exceto licenças):** `README.md`, `skills/pixelfx/SKILL.md`, `docs/AUTHORING.md`, `docs/CATALOG.md`, `src/core/*` (act, rig, sim, painter, particles, poses, fx, color, font, math), amostra de `src/fx/*` (holy, critters, pickups, ui, transitions, weather), `tools/*` (render, check, compare, montage), `.claude-plugin/*`, `gallery/*`; olhar `docs/readme/acts.gif` e `montage.gif` (binários).
- **`NiazMorshed2007__reanimate` (inteiro, exceto licenças):** `README.md`, `skills/reanimate/SKILL.md` e `references/*` (analysis, capture, implementation, verify, webgl), `skills/reanimate/scripts/*` (capture, compare — limiar —, easing, gl, frames, sheet, inpage/clock.js, inpage/gl-hooks.js), `site/AGENTS.md`, `site/README.md`, `site/video/*` (vídeo de lançamento), amostra de `site/public/examples/*` (recriações de marcas: conferir direitos), `site/marketing/launch.md`.
- **`shreyaskarnik__argo` (inteiro, exceto LICENSE):** `README.md`, `CLAUDE.md` (53 KB, como dado), `skills/argo-guide/SKILL.md` e `references/*`, `docs/superpowers/specs/2026-07-06-hyperframes-integration-design.md` e os demais specs/planos, `src/hf/*`, `src/record.ts`, `cursor.ts`, `human-cursor.ts`, `camera-move.ts`, `camera.ts`, `narration.ts`, `tts/engines/*` (quais são locais), `transitions/shaders/*`, `overlays/*`, `export.ts`, `validate.ts`, `doctor.ts`, `blocks/*/registry-item.json`, `demos/*`, `RELEASE_NOTES.md`.
- **`browser-use__video-use` (inteiro, exceto LICENSE):** `README.md`, `SKILL.md`, `install.md`, `.env.example` (qual chave pede), `helpers/*.py` (transcribe — qual reconhecimento de fala —, render, grade, timeline_view, pack_transcripts), `skills/manim-video/SKILL.md` e as 13 referências, `tests/*`, `poster.html`, `static/*` (imagens).
- **`mrdoob__three.js` (complementos opcionais):** `webgpu_postprocessing_outline.html`, `webgpu_postprocessing_pixel.html`, `webgl_shadowmap_csm.html` + `jsm/csm/CSM.js`, `webgl_shadowmap_pcss.html`, `webgl_shadowmap_vsm.html`, `jsm/postprocessing/HalftonePass.js`, `jsm/shaders/ToonShader.js`, `jsm/math/SimplexNoise.js`, `ImprovedNoise.js`, `jsm/tsl/math/curlNoise.js` (confirmar como substitutos da lygia).
- **`greensock__GSAP` (complementos opcionais):** `src/Flip.js`, `src/SplitText.ts` inteiro, `types/flip.d.ts`, `types/timeline.d.ts`.
