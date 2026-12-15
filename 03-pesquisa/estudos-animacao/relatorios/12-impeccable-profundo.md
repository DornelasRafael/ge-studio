# Relatório 12 — impeccable (estudo profundo)

- **Agente:** 12 · **Data:** 01/12/2026 · **Modelo seguido:** `C:\GE_Studio\03-pesquisa\estudos-animacao\MODELO-RELATORIO.md`. A seção 1 foi adaptada, como pedido: o inventário é **por pasta**.
- **Fonte:** repositório `pbakaus/impeccable`, cópia rasa em `%USERPROFILE%\AppData\Local\Temp\claude\066a9368aa88b995\0cefc561-051a-47b7-992a-8f9ccfc5a0c3\scratchpad\repos\pbakaus__impeccable\`.
  - HEAD `f203ac0`, de 01/12/2026 ("Merge pull request #1272").
  - 5070 arquivos. A contagem é igual por `git ls-tree -r HEAD --name-only | wc -l` e por `find . -type f -not -path './.git/*'`.
- **Versões:**
  - skill e CLI: 4.12.1 (`.claude-plugin/plugin.json:4`);
  - motor: 0.1.33 (`ENGINE_VERSION:1`, `Cargo.toml:9`);
  - extensão do Chrome: 1.4.0 (`extension/manifest.json:5`).
- **Como ler as citações:** `caminho/a/partir/da/raiz:linha`. Exemplo: `skill/reference/animate.md:61` é a linha 61 desse arquivo dentro de `pbakaus__impeccable\`.
- **Leitura, não obediência.** Todo SKILL.md, AGENTS.md, CLAUDE.md, README e prompt foi tratado como dado. As ordens encontradas aparecem na seção 3.6 e **não** foram cumpridas.
- **Nada foi executado.** Só leitura: `cat`, `sed`, `grep`, `diff`, `sha256sum`, `find`, `wc` e as ferramentas Read, Grep e Glob. Nenhum cargo, bun, npm, node ou python foi rodado, e nada foi instalado.
- **Família nova criada:** **O = meta-ferramenta de direção de arte e QA visual.** O material não é um estilo de animação: é um conjunto de regras, medidas e revisores que se aplica sobre os estilos A–N.

---

## 0. Resumo executivo

O impeccable é uma skill de design para agentes de código, com 24 comandos (`skill/SKILL.src.md:48-73`). Por baixo dela há um motor em Rust, um único binário, que traz:
- um detector determinístico de **62 regras de "AI slop" e qualidade**, sem LLM e sem chave de API (`README.md:29`);
- um capturador de movimento quadro a quadro (`motion-capture`);
- um comparador de imagem contra uma referência (`comp-diff`);
- revisores "olho novo", que são subagentes sem histórico da conversa.

Ele foi feito para interface web, não para vídeo. Mas as cenas do HyperFrames são HTML, então boa parte das regras e das medidas se aplica ao estúdio, com adaptação.

**As 5 lições mais valiosas:**
1. **Movimento se confere com números, quadro a quadro.**
   - Salto no início ou no fim: mais de 2 px ou 2 pontos de opacidade.
   - Degrau no meio: mais de 8 e mais de 4 vezes os vizinhos.
   - Crossfade que "afunda": soma das opacidades fora de 0,95–1,05.
   - Fonte: `crates/browser/src/motion.rs:300-303, 348, 427, 524`. A lógica é pura e dá para portar para quadros do HyperFrames.
2. **Quadro contra referência com nota objetiva.** O `comp-diff` pesa estrutura (SSIM), cor, detalhe e faixas, e dá um veredito por região: `match` (≥0,8), `drift` (≥0,6) ou `contradicted`. A aprovação humana ficou em torno de **68–73%** (`docs/COMP-FIDELITY.md:205`).
3. **O catálogo do genérico de IA está calibrado.** São 4 visuais em que toda IA cai (`skill/reference/new-work.md:58`), mais 62 regras com limiares (creme, roxo/ciano, brilho, kicker, serifa itálica, fontes batidas). E há um **aviso escrito para o próprio Claude**: temas quentes, infantis ou de livro saem em creme, serifa itálica e luz de abajur (`skill/reference/new-work.md:61`). Isso atinge em cheio os vídeos infantis e de tom familiar.
4. **Processo de revisão.**
   - O revisor é novo e não vê o histórico.
   - A prova é conferida antes do julgamento.
   - O veredito sai de um vocabulário fixo (ship/fix/rebuild/recapture), é derivado e nunca "sentido".
   - São no máximo 2 rodadas (`skill/reference/new-work.md:115-117`, `skill/agents/impeccable-finish-reviewer.md:41`).
5. **Escolha de estilo contra o padrão da categoria.**
   - Exclui a "página que a categoria sempre faz" e o oposto previsível dela.
   - Lista 7 candidatos em pelo menos 3 famílias de material.
   - Sorteia, oferece uma "saída canônica" e grava um contrato de direção (`skill/reference/new-work-world.md:7-13`, `skill/reference/new-work.md:66`).

**Licença:** Apache-2.0. Copiar exige levar a licença, o NOTICE e um aviso das mudanças (`LICENSE:95-122`). Há exceções com outras licenças: MPL-2.0, OFL e trechos derivados de MIT. Um manifesto declara "MIT" por engano (seção 5.6).

---

## 1. Inventário de leitura (por pasta)

**Legenda:**
- **inteiro:** li o arquivo todo;
- **amostra:** li só trechos (por faixa de linhas, `sed` ou `grep`), com o motivo;
- **fora:** não li, com o motivo;
- **cópia verificada:** comparei por hash ou diff e não reli.

### 1.1 Resumo por pasta

| Pasta | Arquivos | Inteiro | Amostra | Fora / cópia verificada |
|---|---|---|---|---|
| raiz | 19 | 15 | 0 | 4 fora |
| `skill/` (fonte da skill) | 65 | 54 | 8 | 3 fora |
| `plugin/` | 71 | 3 | 0 | 68 cópia verificada |
| `cursor-plugin/` | 73 | 4 | 0 | 68 cópia verificada + 1 ícone fora |
| cópias para IDEs (21 pastas + `vscode/` + configs) | 1379 | 6 | 4 | resto cópia verificada |
| `crates/` (motor Rust) | 638 | 4 | ~25 | ~609 fora |
| `cli/` | 7 | 2 | 2 | 3 (template igual) |
| `browser-bundle/` | 12 | 1 | 0 | 11 fora |
| `extension/` | 64 | 1 | 4 | 59 fora |
| `ui/` | 30 | 0 | 1 | 29 fora |
| `tests/` | 2637 | 9 | ~12 | ~2616 fora |
| `demos/` | 6 | 2 | 4 | 0 |
| `docs/` | 22 | 4 + 2 imagens | 15 | 1 (JSON) por esquema + amostra |
| `scripts/` | 47 | 1 | 1 | 45 fora |

Conta das cópias para IDEs (1379):
- 1368 em 21 pastas de harness: `.agent` 63, `.agents` 70, `.claude` 69, `.cursor` 69, `.devin` 63, `.dsh` 63, `.gemini` 64, `.github` 79, `.grok` 69, `.hermes` 65, `.kiro` 63, `.omp` 63, `.opencode` 64, `.pi` 63, `.qoder` 63, `.rovodev` 63, `.trae` 63, `.trae-cn` 63, `.veto` 63, `.vibe` 63 e `workspace` 63;
- 11 em `vscode` 2, `.impeccable` 4, `.claude-plugin` 2, `.cursor-plugin` 1, `.codex` 1 e `.cargo` 1.

Soma: 19 + 65 + 71 + 73 + 1379 + 638 + 7 + 12 + 64 + 30 + 2637 + 6 + 22 + 47 = **5070**.

### 1.2 Raiz (19)

**Inteiro (15):**

| Arquivo | Bytes | O que tem |
|---|---|---|
| `README.md` | 20790 | os 24 comandos, as 3 formas de rodar o detector, instalação, telemetria e licença |
| `README.npm.md` | 5558 | o CLI: categorias do detector, códigos de saída 0/1/2 e requisitos |
| `DESIGN.md` | 8266 | o sistema visual do próprio produto (tokens em oklch e "Named Rules") |
| `PRODUCT.md` | 5552 | público, posicionamento e a lista do que a marca evita |
| `NOTICE.md` | 1764 | terceiros: MIT (ios/android), OFL (fontes) e MPL-2.0 (autoconsent) |
| `LICENSE` | 10957 | Apache-2.0, texto padrão, "Copyright 2025 Paul Bakaus" (`LICENSE:179`) |
| `AGENTS.md` | 19127 | regras do repositório, build, testes e política de PR para IA |
| `CLAUDE.md` | 62270 | arquitetura v4, modos, plataformas, motor, testes, versões e releases |
| `ENGINE_VERSION` | 8 | `0.1.33` |
| `.bun-version` | 7 | `1.4.4` |
| `skills-lock.json` | 39 | vazio |
| `rust-toolchain.toml` | 277 | stable + wasm32 |
| `biome.json` | 152 | config do formatador |
| `Cargo.toml` | 2021 | workspace Rust, versão 0.1.33, Apache-2.0 |
| `package.json` | 4285 | scripts e os pacotes de plataforma, `windows-x64` incluído |

**Fora (4):**
- `Cargo.lock` (53230) e `bun.lock` (48456): são travas de dependências e não trazem regra de design.
- `.gitattributes` (3204) e `.gitignore` (5004): são configuração do git.

### 1.3 `skill/` — a fonte da skill (65)

O código-fonte da skill está aqui. As pastas de harness e o `plugin/` são **cópias geradas do último release**, não do `main` (`AGENTS.md:32`, `CLAUDE.md:142`). Por isso li o `skill/`.

**Inteiro (54):**
- `SKILL.src.md`: roteador, modos e leis gerais.
- `agents/`, os 5 agentes: `impeccable-motion-reviewer.md`, `impeccable-finish-reviewer.md`, `impeccable-asset-producer.md`, `impeccable-documenter.md` e `impeccable-manual-edit-applier.md`.
- `hermes-plugin/plugin.yaml`.
- `reference/`, 43 de 45 arquivos: `adapt`, `adapt.native`, `android`, `animate`, `audit`, `audit.native`, `bolder`, `clarify`, `colorize`, `component-review`, `craft-floor`, `craft`, `critique-rubric`, `critique`, `delight`, `distill`, `doctor`, `document`, `extract`, `foundations`, `generate`, `harden`, `hooks`, `init`, `ios`, `layout`, `mode-operate`, `mode-persuade`, `mode-read`, `new-work-comp`, `new-work-world`, `new-work`, `onboard`, `operate`, `optimize`, `overdrive`, `polish`, `quieter`, `region-map`, `routing`, `shape`, `typeset` e `visualize` (todos `.md`).
- `scripts/impeccable.cmd` (o lançador do Windows), `scripts/command-metadata.json`, `scripts/engine-checksums.txt` e `scripts/VERSION`.

**Amostra (8):**

| Arquivo | Motivo |
|---|---|
| `reference/live.md` (42687 B) | li as linhas 1-60 e 153-272, e o resto por trechos. É o protocolo do "modo ao vivo" no navegador; os eixos de variação estão nas linhas 157-193 |
| `reference/live-setup.md` | trechos; é configuração de servidor e CSP |
| `scripts/impeccable` | linhas 1-60 + `grep`; é o lançador POSIX, gêmeo do `.cmd` |
| `scripts/data/font-index.json` (1,1 MB) | esquema + amostra: impressões digitais de cerca de 3100 fontes do Google |
| `scripts/data/font-index-failures.json` | amostra |
| `scripts/live-browser.js` (580 KB) | cabeçalho; é a interface do modo ao vivo |
| `scripts/modern-screenshot.umd.js` | cabeçalho; é uma biblioteca minificada de terceiros |
| `hermes-plugin/__init__.py` | linhas 1-60; é a ponte de hook do Hermes |

**Fora (3):** `scripts/live-browser-dom.js`, `live-browser-ignores.js` e `live-browser-session.js`. São JS de navegador do modo ao vivo, sem regra de design.

### 1.4 Cópias da skill (`plugin/`, `cursor-plugin/` e harnesses): o que provei

**Método.** Calculei o sha256 de cada arquivo e comparei cada pasta com `plugin/skills/impeccable`. Depois normalizei o caminho do lançador (`.trae/skills/impeccable/scripts/impeccable` → token) e repeti o diff.

| Cópia | Arquivos | `.md` ainda diferentes depois de normalizar | Natureza da diferença |
|---|---|---|---|
| `.claude/skills/impeccable` | 63 | 2 (`SKILL.md`, `hooks.md`) | caminho e texto de pergunta |
| `.grok/skills/impeccable` | 63 | 3 (inclui `new-work.md`) | o bloco `<claude>` sai na cópia do Grok |
| `.agent`, `.cursor`, `.devin`, `.dsh`, `.gemini`, `.github`, `.hermes`, `.kiro`, `.omp`, `.opencode`, `.pi`, `.qoder`, `.rovodev`, `.trae`, `.trae-cn`, `.veto`, `.vibe`, `workspace/custom-skills` | 63 cada | 12 | o placeholder `{{ask_instruction}}` resolvido de outro jeito (ex.: "Ask the user directly…" no lugar de "Ask with the AskUserQuestion tool…") |
| `.agents/skills/impeccable` (Codex) | 69 | 30 | prefixo `$` no lugar de `/`, mais 6 arquivos `agents/*.toml` e `openai.yaml` |
| `cursor-plugin/skills/impeccable` | 63 | 18 | placeholders e `degraded/*` |

Fatos que saíram da verificação:
- `.trae` e `.vibe` ficam **idênticos**, salvo o `SKILL.md`, depois de normalizar o caminho.
- `cursor-plugin/LICENSE` tem o mesmo sha256 do `LICENSE` da raiz (`fc0673369dae07c045c4…`).
- Os 5 agentes em `.claude/agents`, `.cursor/agents`, `.grok/agents`, `.github/agents/*.agent.md`, `plugin/agents` e `cursor-plugin/agents` diferem do `skill/agents` só no frontmatter (`maxTurns` no lugar de `max-turns`, `codex-name` e `nickname-candidates`), de 8 a 21 linhas por arquivo.
- `plugin/` (Claude Code) **não é idêntico ao `skill/`**: é o release 4.12.1, já gerado. Removi as etiquetas `<!-- rule:… -->` e os placeholders e sobraram textos mais antigos em `critique.md` (62 linhas), `foundations.md` (39), `audit.md` e `audit.native.md` (13 cada), `craft-floor.md` (6) e `init.md` (4). Exemplo: no `skill/` atual, a crítica exige listar **todo** achado (F1, F2…), e o release ainda não tinha isso.
- **`vscode/` não é cópia.** Tem só 2 arquivos (`README.md` e `.vscodeignore`), e os dois foram lidos inteiros.

Arquivos de configuração das cópias:
- **Lidos inteiros:** `.claude/settings.json`, `plugin/hooks/hooks.json`, `cursor-plugin/hooks/hooks.json`, `.gemini/settings.json`, `.opencode/commands/impeccable.md`, `plugin/.claude-plugin/plugin.json`, `plugin/.grok-plugin/plugin.json`, `cursor-plugin/.cursor-plugin/plugin.json`, `.claude-plugin/*.json` (2), `.cursor-plugin/marketplace.json` e `.impeccable/config.json` + `live/config.json`.
- **Por amostra:** o `README.md` do `cursor-plugin` e os workflows `.github/workflows/ci.yml` (linhas 200-275) e `release-engine.yml` (só o nome).
- **Fora:** `cursor-plugin/assets/icon.png`; o resto de `.github` (templates de issue e `sheriff.yml`); `.impeccable/design.json` e `surfaces/*.md` (artefatos do site do próprio produto); `.codex/hooks.json`, `.agents/hooks.json`, `.cursor/hooks.json`, `.grok/hooks/*` e `.github/hooks/*` (manifestos de hook iguais em função aos que li).

### 1.5 `crates/` — o motor (638 arquivos, cerca de 380 mil linhas de Rust)

**Inteiro (4):**
- `crates/live/assets/antipatterns.json`: o registro das 62 regras, com id, nome, categoria, descrição e severidade;
- `crates/live/assets/README.md`;
- `crates/foundation/src/constants.rs`: fontes batidas, limites WCAG e travessão;
- `crates/browser/src/motion.js`: só a contagem de linhas e a parte usada pelo teste.

**Amostra, por trechos com número de linha (cerca de 25):**

| Arquivo | Trechos |
|---|---|
| `crates/foundation/src/registry.rs` | 1-60 e 650-993 + `grep` dos escopos |
| `crates/foundation/src/color.rs` | fórmula do contraste, 216-234 |
| `crates/browser/src/motion.rs` | 300-700 + `grep` |
| `crates/core/src/checks/rules.rs` | 847-972 e 2079-2160 + `grep` de constantes |
| `crates/core/src/checks/measures.rs` | 392-403, 435-455 e 1010-1090 |
| `crates/core/src/checks/text_rules.rs` | `grep` |
| `crates/core/src/checks/sampled_contrast.rs` | 1-120 |
| `crates/core/src/checks/html_patterns.rs` | 770-830 |
| `crates/core/src/browser/quality.rs` | 2270-2430, 2855-2880 e 3120-3150 |
| `crates/core/src/browser/page_checks.rs` | 2988-3010 |
| `crates/core/src/browser/visual.rs` | cabeçalho |
| `crates/comp-verbs/src/comp_diff.rs` | 40-130 |
| `crates/comp/src/metrics.rs` | 1-140 |
| `crates/comp-verbs/src/build_phase.rs` | constantes |
| `crates/cli/src/first_viewport.rs` | 1-60 + `grep` |

Também passei um `grep` por **todas** as constantes numéricas de `core/src` e `foundation/src`.

**Fora (cerca de 609):** o resto do Rust (parser, cascata, CDP, servidores, conta, MCP, live). É implementação. O comportamento observável dela está no `docs/CLI-CONTRACT.md` e nas constantes que já cobri.

### 1.6 `tests/` (2637)

**Inteiro:**
- `tests/oracle/README.md`;
- 6 dos 17 fixtures de movimento: `tests/fixtures/motion/smooth.html`, `crossfade-dip.html`, `entrance-replay.html`, `late-hover-lift.html`, `swap-while-growing.html` e `shadow-toggle.html`;
- `tests/fixtures/antipatterns/cream-palette.html`.

**Amostra:**
- `tests/motion-capture.test.mjs` (linhas 1-80);
- `tests/fixtures/antipatterns/motion.html` (cabeçalho e coluna "deve marcar/deve passar");
- `tests/skill-behavior/README.md` (1-40);
- listagem de `tests/fixtures/antipatterns` (316 arquivos, 242 `.html`), de `tests/oracle/cases` (22) e de `tests/oracle/workspaces`.

**Fora (cerca de 2616):**

| O quê | Motivo |
|---|---|
| `tests/oracle/golden/*` (1502 JSON) | fotos do comportamento do CLI, byte a byte |
| `tests/oracle/DELTAS.md` (644 KB) | diferenças revisadas |
| `tests/oracle/vectors` | vetores congelados |
| `tests/framework-fixtures` (283) | apps Vite/Next/Svelte do modo ao vivo |
| os outros `*.test.mjs` | build, extensão, release |

Nenhum deles traz regra de design nova: os fixtures repetem as regras do registro em duas colunas, "deve marcar" e "deve passar" (`tests/fixtures/antipatterns/motion.html:7-13`).

### 1.7 `docs/` (22)

**Inteiro (4):** `ENGINE.md`, `COMP-FIDELITY.md`, `STYLE.md` e `NATIVE-CAPTURE.md`.

**Imagens (2), "binário: olhei a imagem":**
- `docs/images/readme-without.webp`: o "sem impeccable". Página creme, título serifado fino com acento em itálico terracota, kicker em caixa alta espaçada ("A FAMILY HOUSE ABOVE THE SEA"), dois botões pílula, ilustração vetorial de formas primitivas (penhasco, casa e um círculo de sol) num card arredondado, e gradientes no lugar de fotos.
- `docs/images/readme-with.webp`: o "com impeccable". Gravura noturna em tela cheia da villa no penhasco, título condensado em caixa alta creme e vermelhão, um único CTA vermelho, uma faixa de meses no rodapé e abas laterais verticais.

**Amostra (15):**

| Arquivo | Trechos |
|---|---|
| `CLI-CONTRACT.md` (806 KB) | 1-260, 353-360, 476-553, 696-727, 2396-2493 e 3671-3700 |
| `WINDOWS-SIGNING.md` | 1-40 |
| `PORTING-GUIDE.md` | 64-124 |
| `RUNTIME-ENV.md` | 106-160 |

Os 11 restantes tiveram título e linhas iniciais lidos: `AGENTS-ENGINE`, `BUNDLE-SIGNING`, `COMP-GATE-INTEGRITY`, `CURSOR-PLUGIN`, `DEVELOP`, `HARNESSES`, `PLAN-REVIEW`, `SECURITY-REVIEW`, `VSCODE-EXTENSION`, `adr-live-variant-mode` e `openai-plugin-submission`.

**Esquema + amostra:** `comp-fidelity-review-2026-08-17.json`. São as anotações humanas da revisão de 32 builds.

### 1.8 Outras pastas

**`cli/` (7):**
- inteiro: `platform-packages/README.md` e `platform-packages/windows-x64/package.json`;
- amostra: `bin/cli.js` (linhas 1-40), o shim npm que acha e baixa o binário;
- os outros 4 `package.json` de plataforma seguem o mesmo template.

**`browser-bundle/` (12):** li inteiro o `README.md`. Os 11 `.js` ficaram de fora: são o lado da página do detector (sonda do DOM, overlay e amostragem de contraste), e as decisões ficam no Rust.

**`extension/` (64):**
- inteiro: `manifest.json`;
- amostra: `STORE_LISTING.md` (1-60), o cabeçalho de `walks/consent-rules.js` (MPL-2.0), o cabeçalho de `walks/agent.js` e as fontes OFL (só metadados);
- fora, 59 arquivos: conta e "Pro", "jornadas" (um agente que navega o site como persona), painel e ícones. É produto de navegador, sem regra nova.

**`ui/` (30):** amostra do `component-review/README.md`. Os 29 restantes são a página de revisão humana do kit de componentes, em TypeScript, com fontes OFL.

**`demos/` (6):**
- inteiro: `landing-demo/PRODUCT.md` e `package.json`;
- amostra: `DESIGN.md` (1-80), `DESIGN.json`, `index.html` (1-25) e `classic/index.html` (1-25).

As duas páginas da demo são **amostras de "slop"** de propósito, uma de cada geração:
- `index.html` é o padrão novo, com creme, Fraunces e acento pêssego/terracota;
- `classic/index.html` é o padrão antigo: fundo `#0a0a14`, roxo `#8b5cf6`, violeta, rosa, ciano e Inter.

**`scripts/` (47):**
- inteiro: `token-budget.json`, o limite de bytes por arquivo da skill;
- amostra: a listagem completa;
- fora: `build.js`, `release.mjs` e afins, que são build, release e assinatura.

---

## 2. Fichas de técnica/estilo

O impeccable não ensina um estilo de animação. Ele ensina **como dirigir e conferir** qualquer estilo. Por isso as fichas são de técnicas de direção e de QA, etiquetadas com a família nova **O**, mais a família de animação a que se aplicam. Os campos que o material não trata (roteiro, áudio, MP4) dizem "não se aplica", para não inventar.

#### Ficha F1: Movimento com propósito (o comando `animate`)
- **Família:** N (UI animada) e D/E por extensão, com O · **Fonte:** `skill/reference/animate.md`, `operate.md`, `quieter.md`, `overdrive.md`, `craft-floor.md:13` e `live.md:191`.
- **Como reconhecer:**
  - há **um** momento autoral por superfície e o resto fica quieto;
  - as chegadas desaceleram de forma exponencial;
  - não há bounce nem elastic por reflexo;
  - a saída é mais rápida que a entrada;
  - o stagger aparece só em listas, com atraso total limitado;
  - nunca há a mesma entrada em todas as seções (`skill/reference/craft-floor.md:13`).
- **Motor:** CSS, Web Animations API e View Transitions (`animate.md:69-72`) · **HyperFrames:** **portar**.
  - As regras de tempo e ease viram parâmetros de GSAP ou de keyframes.
  - "Conteúdo visível por padrão" (`animate.md:75`) e `prefers-reduced-motion` (`animate.md:81`) são regras de página web: num MP4 renderizado elas se invertem ou caem (seção 5.4).
- **Pipeline** (do material, que é para web):
  1. Achar o trabalho do movimento: confirmar uma ação, tornar legível uma mudança de estado, manter continuidade, dirigir a atenção ou encarnar o mundo visual (`animate.md:15-21`).
  2. Escrever a **tese de movimento**: momento focal, continuidade, feedback e orçamento. "Um fade-and-rise genérico… não é tese" (`animate.md:27-34`).
  3. Escolher o material pelo significado (`animate.md:38-46`):
     - continuidade → elemento compartilhado ou FLIP;
     - foco → blur e sombra limitados;
     - revelação → máscara ou clip-path;
     - energia → cor, gradiente ou shader;
     - estado → a menor mudança possível.
  4. Tempo e ease (tabela abaixo).
  5. Implementar no runtime existente, sem dependência nova para efeito simples (`animate.md:73`).
  6. Capturar normal e reduced (`animate.md:85-92`).
  7. Revisor de movimento novo (`animate.md:94`).
  8. Agir pela disposição; no máximo 2 rodadas (`animate.md:96`).
  - Para o estúdio, os passos 1–5 valem como direção. Os passos 6–8 pedem o port da ficha F2.
- **Ferramentas e dependências:** binário do motor + Chrome (só na captura). Windows: há binário x64 (seção 5.6).
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**

| Regra | Número | Prova |
|---|---|---|
| Feedback imediato | 100–150 ms | `skill/reference/animate.md:56` |
| Mudança de estado de rotina | 150–300 ms | `animate.md:57` |
| Layout, overlay, troca de tela | 300–500 ms | `animate.md:58` |
| Entrada focal autoral | 500–800 ms | `animate.md:59` |
| Saída mais rápida que entrada; chegada com `cubic-bezier(0.16, 1, 0.3, 1)` | — | `animate.md:61` |
| Telas de trabalho (Operate) | 150–250 ms; sem coreografia de carregamento | `skill/reference/operate.md:41-43` |
| Versão "mais quieta" | distâncias de 10–20 px em vez de 40 px; ease-out-quart; "nunca bounce ou elastic" | `skill/reference/quieter.md:72-75` |
| Eases "bons" no fixture | `cubic-bezier(0.25, 1, 0.5, 1)` (ease-out-quart) e `(0.16, 1, 0.3, 1)` (ease-out-expo) | `tests/fixtures/antipatterns/motion.html:46-48` |
| Ease "ruim" no fixture | `cubic-bezier(0.68, -0.55, 0.265, 1.55)` | `motion.html:24` |
| Bounce detectado | Bézier com y1 ou y2 fora de [−0,1; 1,1] | `crates/core/src/checks/rules.rs:2102` |
| Efeito ambicioso | mirar 60 fps; abaixo de 50, simplificar | `skill/reference/overdrive.md:104` |
| Hover | o elemento fica parado e um filho se move (`translateY(-2px)`) | `animate.md:65` |

  - **Avaliação** (critério: equivalência de curva conhecida, não está no material): em GSAP, `expo.out` ≈ `cubic-bezier(0.16,1,0.3,1)` e `quart.out` ≈ `cubic-bezier(0.25,1,0.5,1)`. Os `back.out`, `elastic` e `bounce` do GSAP equivalem ao que a regra chama de bounce.
- **Roteiro:** não se aplica · **Áudio:** só "som exige consentimento do usuário" (`skill/reference/overdrive.md:116`, `delight.md:55`). Num vídeo isso não se aplica.
- **QA automático:**
  - `bounce-easing` é advisory: mede o Bézier e o nome `bounce` na animação (`rules.rs:2079-2113`).
  - O movimento em si se confere pela ficha F2.
- **Melhor para:** N (demo de produto, UI animada), E (transição entre estados de gráfico) e D (frase com um único movimento focal). **Pior para:** animação de personagem (C/A), que o material não trata. Bounce literal é aceito quando **é o assunto**, como uma bola que quica (`skill/reference/hooks.md:64, 87`), o que importa para o infantil.
- **Custo de produção:** baixo, porque são regras.
- **Código reaproveitável:** `crates/core/src/checks/rules.rs:2079-2113` detecta o bounce por Bézier (Rust, Apache-2.0).
- **Armadilhas e lições:**
  - "A mesma entrada em toda seção" é o tique mais comum (`craft-floor.md:13`).
  - `will-change` ligado em repouso é defeito (`skill/reference/audit.md:30`).
  - Animar `width`/`height`/`top`/`left` por reflexo é evitado. A regra automática `layout-transition` foi **aposentada** em 07/10/2026 porque nenhum achado era prejudicial (`crates/foundation/src/registry.rs:878-882`).

#### Ficha F2: Conferência de movimento por quadros (`motion-capture` + revisor de movimento)
- **Família:** O, aplicada a D, E e N · **Fonte:** `docs/CLI-CONTRACT.md:2411-2478`, `crates/browser/src/motion.rs`, `crates/browser/src/motion.js`, `skill/agents/impeccable-motion-reviewer.md` e `tests/fixtures/motion/*.html`.
- **Como reconhecer:** a evidência é um filmstrip de 3 colunas com os quadros antes, primeiro animado, meios espaçados por igual, último animado e assentado (250 ms depois). Ela vem com um `report.json` de caixas, opacidade, recortes, sombra e ordem de pintura, e um `index.html` com régua de quadros (`CLI-CONTRACT.md:2430-2440`).
- **Motor:** Rust + Chrome via CDP · **HyperFrames:** **o verbo, como está, provavelmente não serve; dá para portar a lógica**.
  - O capturador congela e busca só as animações de `document.getAnimations()`: CSS e Web Animations (`tests/motion-capture.test.mjs:6-45`; trecho de congelamento em `CLI-CONTRACT.md:2426-2427`).
  - Ele usa uma janela fixa de 1000×760 (`CLI-CONTRACT.md:2421-2422`) e recusa animações infinitas ou com mais de 10 s (`CLI-CONTRACT.md:2472-2473`).
  - Tweens do GSAP e quadros guiados por `hf-seek` **provavelmente não aparecem** em `getAnimations()` (não verificado).
  - O que porta é a função **`analyze()`** (`motion.rs:332-565`). Ela é lógica pura sobre os dados de cada quadro (caixa x/y/w/h, opacidade, recorte, conteúdo, sombra, ordem de pintura), e o HyperFrames pode amostrar esses dados quadro a quadro com seek.
- **Pipeline** (do material):
  1. `motion-capture <url> --click <sel> --region <sel> --out-dir …/normal`.
  2. O mesmo com `--reduced-motion` (`skill/reference/animate.md:88-89`).
  3. Conferir os PNGs, o filmstrip e o report. Prova vazia, de região errada ou velha exige recaptura (`animate.md:92`).
  4. Chamar o revisor de movimento novo, sem histórico.
  5. A primeira linha da resposta é `disposition: ship|fix|recapture`, seguida de 5 seções: continuidade, craft, reduced_motion, material_fixes e keep (`impeccable-motion-reviewer.md:34-36`).
  6. Corrigir em um lote e recapturar os mesmos arquivos para uma passada de veredito: cada correção sai como resolvida, parcial ou não resolvida (`impeccable-motion-reviewer.md:40`).
- **Ferramentas e dependências:** binário + Chrome, Chromium ou Edge instalado (`README.npm.md:101`).
- **LOCAL_GPT:** nada pago. O capturador "não contata nenhum serviço remoto" (`CLI-CONTRACT.md:2418-2419`).
- **Regras medidas** (`crates/browser/src/motion.rs`):

| Achado | Regra numérica | Linha |
|---|---|---|
| distância entre dois quadros | o maior desvio de caixa (px) ou de opacidade × 100 | `motion.rs:300-303` |
| `start-jump` / `end-jump` | delta > 2 entre antes→primeiro ou último→assentado; ou um elemento com opacidade > 0,02 que aparece ou some nessas fronteiras | `motion.rs:339-376` (`d > 2.` em 348) |
| `clipped-midway` | recorte > 0,02 no meio, com < 0,01 no começo e no fim | `motion.rs:384-394` |
| `content-swap` | conteúdo visível muda enquanto o elemento (ou um ancestral) se move | `motion.rs:410-415` |
| `mid-step` | delta > 8 **e** > 4 × o maior dos vizinhos (mínimo 1). Um ease-out forte como `(0.16,1,0.3,1)` concentra o movimento no primeiro intervalo "de propósito" e não conta | `motion.rs:417-430` |
| `paint-order-flip` | a ordem de pintura de um par muda durante a animação | `motion.rs:434-445` |
| sombra liga/desliga | a sombra muda de estrutura ou de número em > 0,05 entre quadros de fronteira | `motion.rs:449-472, 486-498` |
| `entrance-replay` | animação CSS nova sobre conteúdo que já estava visível | `motion.rs:502-505`; `CLI-CONTRACT.md:2450-2451` |
| `crossfade-dip` | opacidade antiga + nova fora de [0,95; 1,05] em mais de um quadro (lavado ou superexposto) | `motion.rs:519-531, 544-546`; `CLI-CONTRACT.md:2453-2455` |
| `orphan-linger` | camada só-antiga ou só-nova ainda visível (> 0,05) mais de 20 ms depois do movimento | `motion.rs:532-540` |
| `end-paint-swap` | o item de cima troca quando as camadas de transição somem | `motion.rs:547-562` |
| `reduced-motion-ignored` | movimento > 2 px, reduced ≥ 90% do normal, duração ≥ 100 ms e duração reduced ≥ 90% | `motion.rs:670-673` |
| amostragem | 3–15 quadros animados (padrão 7); só ações click, hover, press e wait (≤ 2000 ms); até 20 passos | `CLI-CONTRACT.md:2415-2422` |

- **Regras do revisor** (`impeccable-motion-reviewer.md:27-30`):
  - sem prova válida não há veredito;
  - todo achado do report é correção, salvo se os quadros provarem o contrário;
  - os 5 formatos de falha são checados explicitamente;
  - "uma trajetória de caixa suave sozinha não prova nada";
  - a duração é julgada contra distância e consequência;
  - a saída é mais rápida que a entrada;
  - há um momento focal e o stagger total é limitado.
- **Roteiro e áudio:** não se aplica.
- **QA automático:** é esta ficha.
- **Melhor para:** D (tipografia cinética: saltos e degraus nas palavras), E (gráficos que se transformam) e N (UI). Também serve a qualquer família com transição entre cenas, pelo crossfade-dip e pelo orphan-linger.
- **Custo:** médio. O port do `analyze()` tem cerca de 250 linhas, e o HyperFrames precisa devolver os dados de cada quadro (não verificado).
- **Código reaproveitável:** `crates/browser/src/motion.rs:300-565` (heurísticas, Rust, Apache-2.0) e `tests/fixtures/motion/*.html` (17 casos-teste pequenos de cerca de 1 KB, ótimos para validar o port).
- **Armadilhas e lições:**
  - As medidas do DOM **não provam continuidade visual**: pseudo-elementos, máscaras, canvas e mudanças por timer exigem olho humano (`CLI-CONTRACT.md:2474-2478`).
  - Sem prova reduced não há ship.
  - Nunca julgar movimento por um único elemento ou uma única captura (`animate.md:92`).

#### Ficha F3: Detector anti-slop (62 regras determinísticas)
- **Família:** O, aplicada a D/E/F/M/N (cartões de título, infográficos, quadros com texto) · **Fonte:** `crates/live/assets/antipatterns.json`, `crates/foundation/src/registry.rs`, `crates/foundation/src/constants.rs`, `crates/core/src/**` e `docs/CLI-CONTRACT.md:118-360`.
- **Como reconhecer:** a saída é uma lista de achados, cada um no formato `{ antipattern, name, description, severity, category, file, line, snippet }` (`docs/CLI-CONTRACT.md:353`).
- **Motores** (`registry.rs:685-690`; modos em `CLI-CONTRACT.md:244`):
  - **regex** para CSS, JSX e TSX (só as regras de padrão);
  - **HTML estático**: parser + cascata, num ambiente fixo de `screen`, esquema claro e 1280×800, **um único estado** (`CLI-CONTRACT.md:38-44`); ele lê os pixels de uma imagem de fundo local sob o texto (`README.md:107`);
  - **navegador**: URL com Chrome via CDP, DOM, estilos computados e layout, com `--viewport` padrão de 1280x800 (`CLI-CONTRACT.md:172`);
  - **visual**: contraste lido em pixels da captura (`crates/core/src/browser/visual.rs:1-5`);
  - **`--cdp`** para apps de desktop.
- **Severidades** (`registry.rs:20-22`):
  - `error`: só `script-error` e `content-hidden-at-rest`;
  - `warning`: o padrão;
  - `advisory`: 16 regras. Ficam listadas à parte, **não contam como falha e não mudam o código de saída** (`CLI-CONTRACT.md:200-204`).
- **Saída:** códigos 0 (sem achado primário), 1 (alvo não escaneado) e 2 (achados) (`CLI-CONTRACT.md:217-220`); formatos `--json`, `--github` e `--sarif`.
- **Hook:** só um "nível imediato" de 12 regras interrompe cada edição (`registry.rs:665-682`): imagem quebrada, transbordo, texto colado na borda, baixo contraste, cinza sobre cor, texto minúsculo, texto em gradiente, glow e os 4 desvios de design system. As outras regras rodam numa passada profunda no fim da sessão (`skill/reference/hooks.md:7`).
- **Categorias:** 31 "slop" e 31 "quality" (contagem no `antipatterns.json`).
- **Motor:** binário Rust · **HyperFrames:** **portar com cuidado** (não verificado).
  - O estático lê o HTML da cena, mas não roda a timeline.
  - A URL roda os scripts; como as cenas costumam começar com opacidade 0, a regra `content-hidden-at-rest` (erro) dispararia em cena correta.
  - O caminho mais seguro é escanear um "instantâneo" do DOM num quadro-chave, com o seek aplicado e `--viewport 1080x1920`.
- **Pipeline:**
  1. `impeccable detect --json <arquivo|pasta|url>`.
  2. Para tipografia ou layout: `--scope type` ou `--scope layout` (`skill/reference/typeset.md:27`, `layout.md:28`).
  3. Triagem: problema real → corrigir; falso positivo com prova → ignorar o valor mais estreito possível, com motivo; dúvida → deixar o achado e explicar (`skill/reference/hooks.md:59-67`).
- **Ferramentas:** binário; Chrome para URL.
- **LOCAL_GPT:** grátis. Existe um "Pro rule pack" fechado e pago, que roda num binário separado quando há login com direito (`docs/RUNTIME-ENV.md:136-139`). → Usar só o binário aberto, sem login.
- **Regras medidas** que importam para quadros de vídeo:

| Regra (id) | Limiar | Prova |
|---|---|---|
| `low-contrast` | 4,5:1 normal; 3:1 grande. Grande = ≥ 24 px, ou ≥ 18,67 px em negrito (18 pt / 14 pt × 96/72) | `antipatterns.json:232-237`; `constants.rs:200-203` |
| perto da barra = advisory | 4,2 (normal) / 2,8 (grande) | `crates/core/src/checks/rules.rs:847-850` |
| fórmula | WCAG: luminância relativa com gama 2,4 e (L1+0,05)/(L2+0,05) | `crates/foundation/src/color.rs:216-234` |
| contraste sobre imagem | grade 6×6 = 36 pontos; precisa de ≥ 75% de pontos lidos; falha se ≥ 90% falham | `crates/core/src/checks/sampled_contrast.rs:20-33` |
| `gray-on-color` | cinza sobre fundo colorido | `antipatterns.json:226-231` |
| `cream-palette` | menor canal ≥ 209, R ≥ G ≥ B, "calor" R−B entre 6 e 48 | `crates/core/src/checks/measures.rs:392-403` |
| `ai-color-palette` | gradiente roxo/violeta, ou ciano sobre escuro; o roxo vai de 260–310° (alargado para 250–320°) | `antipatterns.json:32-37`; `rules.rs:953-961` |
| `dark-glow` | halo colorido sem deslocamento; força ≥ 3 px; área ≤ 2× o elemento; "levanta" a superfície ≥ 20/255 | `rules.rs:2123, 2130, 2155` |
| `radial-halo` / `radial-spotlight-glow` | alfa efetivo ≥ 0,14 e contraste ≥ 1,30 | `measures.rs:297, 303` |
| `flat-type-hierarchy` | passos < 1,25× entre os papéis (mínimo 3 papéis); advisory se o peso separa ≥ 200 em 80% dos títulos | `rules.rs:2362-2380` |
| `oversized-h1` | ≥ 72 px **e** ≥ 40 caracteres **e** ≥ 28% da altura ou ≥ 25% da área do viewport | `measures.rs:435-455` |
| `extreme-negative-tracking` | < −0,07 em (< 40 px) ou < −0,09 em (≥ 40 px) | `crates/core/src/checks/text_rules.rs:347-354` |
| `wide-tracking` | > 0,05 em em texto corrido | `antipatterns.json:316` |
| `tight-leading` | entrelinha < 1,3 em texto de várias linhas (títulos ficam isentos) | `crates/core/src/browser/quality.rs:2873`; `antipatterns.json:260` |
| `line-length` | máximo de 80 caracteres; marca quando ≥ 2 linhas passam de 85 | `quality.rs:3748, 2304-2307` |
| `cramped-padding` | vertical < max(4 px, 0,3 × fonte); horizontal < max(8 px, 0,5 × fonte); ideal 12–16 px | `quality.rs:2400-2401`; `antipatterns.json:248` |
| `body-text-viewport-edge` | < 16 px da borda (12 px em telas ≤ 480 px); ideal 24–32 px | `antipatterns.json:254` |
| `tiny-text` / `undersized-ui-text` | corpo < 12 px; texto funcional < 11 px (10 px só em letra miúda legal) | `antipatterns.json:298, 304` |
| `all-caps-body` | ≥ 80 caracteres em caixa alta | `antipatterns.json:310` |
| `monotonous-spacing` | ≥ 10 amostras; um valor em > 60% e ≤ 3 valores distintos | `crates/core/src/checks/html_patterns.rs:782, 803` |
| `em-dash-overuse` | ≥ 8 travessões, perto de 1 a cada 500 caracteres | `constants.rs:205-208` |
| `content-hidden-at-rest` | ≥ 200 caracteres, ≥ 150 ocultos e > 30% ocultos | `measures.rs:1049-1051` |
| `overused-font` | inter, roboto, open sans, lato, montserrat, arial, helvetica, fraunces, instrument sans/serif, geist (sans/mono), mona sans, plus jakarta sans, space grotesk, recoleta; a face precisa pintar ≥ 5% dos caracteres | `constants.rs:85-105`; `crates/core/src/browser/page_checks.rs:115` |
| `kicker-above-heading` | rótulo minúsculo, espaçado e em caixa alta logo acima do título: "banido de vez" | `antipatterns.json:144-149`; `crates/core/src/checks/text_rules.rs:245-254` |
| `gpt-thin-border-wide-shadow` | ≥ 3 cards em fila com fio + sombra de blur ≥ 32 px | `measures.rs:482-486` |
| `organic-clip-path` | `polygon()` com ≥ 10 vértices fora de grade, ou `path()` com ≥ 3 curvas | `docs/COMP-FIDELITY.md:63` |
| `buried-raster` | imagem sob véu com alfa ≥ 0,9, ou opacidade < 0,15 | `docs/COMP-FIDELITY.md:64` |

- **Roteiro e áudio:** não se aplica. As regras de texto (travessão, buzzword, cadência de aforismo, "theater") estão na ficha F7.
- **QA automático:** é esta ficha.
- **Melhor para:** quadros com texto e grafismo (D, E, N, títulos de M e F). **Pior para:** quadros sem DOM (vídeo gerado, foto pura). Para esses, só restam as regras por pixel (contraste amostrado) e a ficha F4.
- **Custo:** baixo. O hook é pensado para rodar em milissegundos a cada edição (`CLAUDE.md:377-383`).
- **Código reaproveitável:** `crates/live/assets/antipatterns.json` (catálogo pronto, Apache-2.0), `constants.rs` e as funções puras de `crates/core/src/checks/*.rs`.
- **Armadilhas e lições:**
  - **"Um scan limpo é piso, não prova"** (`skill/reference/typeset.md:30`, `layout.md:31`).
  - Um resultado vazio nunca é "limpo", porque o detector não julga layout (`skill/reference/critique.md:91`).
  - As regras aposentadas ou rebaixadas por revisão de corpus mostram calibração com dados: `bounce-easing` é advisory porque "a medida está certa, o achado quase nunca prejudica" (`registry.rs:866-868`).

#### Ficha F4: Fidelidade a uma referência (build guiado por comp + `comp-diff`)
- **Família:** O, aplicada a M/F/K/A (tudo que parte de uma imagem-alvo) e a `reverse-any-video` · **Fonte:** `docs/COMP-FIDELITY.md`, `crates/comp-verbs/src/comp_diff.rs`, `crates/comp/src/metrics.rs`, `crates/comp-verbs/src/build_phase.rs`, `skill/reference/new-work-comp.md`, `component-review.md`, `region-map.md` e `visualize.md`.
- **Como reconhecer:** o build vira uma **máquina de estados em disco**, que avança só quando um portão mede a tela contra a imagem aprovada (`skill/reference/new-work-comp.md:7-11`). O ponto de partida: "modelos acreditam que a recriação deu certo quando não deu" (`new-work-comp.md:7`).
- **Motor:** binário (Rust, sem dependência de rede para medir) · **HyperFrames:** **roda como está, provavelmente** (não verificado). O `comp-diff` só compara dois PNGs, o quadro renderizado e a referência; decodifica PNG, WebP, JPEG e GIF (`CLI-CONTRACT.md:723`).
- **Pipeline** (do material):
  1. **comps:** 3 composições; a escolhida ganha `"approved": true` no sidecar (`new-work-comp.md:13`).
  2. **spec:** grade 10×10 sobre a comp. O modelo nomeia regiões por tipo: `plate`, `image` ou `texture` (pintado) e `text`, `control` ou `chrome` (código). Toda região tem uma nota; região de código com mais de 25% da comp é recusada (`comp_spec.rs:25`); material pintado com tipo de código é recusado (`new-work-comp.md:16`).
  3. **plates:** cada região raster é **regerada** a partir do recorte, nunca recortada. Precisa de pelo menos 1,5× o tamanho da região e de nota ≥ 0,4 (`build_phase.rs:33-34`; `COMP-FIDELITY.md:41`).
  4. **hero:** o primeiro quadro na medida da comp. Passa com ≥ 0,72, nenhuma região `missing` e no máximo 1/3 `contradicted` (`build_phase.rs:31`; `COMP-FIDELITY.md:42`). Vetos fixos: SVG de ilustração, recorte orgânico, tinta inventada em ≥ 4% do quadro (`build_phase.rs:36`).
  5. **seções → movimento → responsivo**, que passa com ≥ 0,65 (`build_phase.rs:32`).
  6. **revisão** (ficha F5).
- **Ferramentas:** binário. O `font-match` precisa de Chrome para ranquear; sem ele, usa a face mais próxima do catálogo (`CLI-CONTRACT.md:725`).
- **LOCAL_GPT:** `generate-image` usa a **OpenAI gpt-image-2, cobrada na chave do usuário** (`CLI-CONTRACT.md:698-701`) → **substituto: ponte manual do ChatGPT (`cine-studio-ai`)**. A proveniência continua: o prompt exato vai embutido em cada imagem (`skill/reference/visualize.md:43`).
- **Regras medidas** (`crates/comp-verbs/src/comp_diff.rs`):

| Tipo da região | Peso (estrutura, cor, detalhe, faixas) | Linha |
|---|---|---|
| plate / image | 0,25 · 0,20 · 0,50 · 0,05 | `comp_diff.rs:56` |
| texture | 0,15 · 0,35 · 0,50 · 0 | `:57` |
| text | 0,50 · 0,25 · 0,15 · 0,10 | `:58` |
| control | 0,45 · 0,35 · 0,20 · 0 | `:59` |
| padrão | 0,35 · 0,25 · 0,25 · 0,15 | `:60` |

  - **Vereditos** (`comp_diff.rs:88-127`):
    - `missing` se o detalhe bruto < 0,15, ou se é região pintada com detalhe < 0,5;
    - `contradicted` se a estrutura < 0,3, ou se é região pintada com estrutura < 0,45 ou detalhe acrescentado > 0,4;
    - `match` se a nota ≥ 0,8; `drift` se ≥ 0,6; o resto é `contradicted`.
  - **Medidas:** cinza Rec.709 (`crates/comp/src/metrics.rs:20-31`); SSIM em janelas de 8 (`metrics.rs:84-131`); deslocamento tolerado de até 4% (`comp_diff.rs:180`).
  - **Calibração:** a comp contra ela mesma dá 100%. Deslocada 12 px dá 87% (match). Com a ilustração apagada, a região vira `missing` (30%). Comps irmãs do mesmo mundo dão 55–59% entre si (`docs/COMP-FIDELITY.md:30`).
  - **Linha de aprovação humana:** cerca de 68–73% (`COMP-FIDELITY.md:205`, sobre 32 builds e 230 anotações).
  - **Tipografia:** o índice de cerca de 3100 fontes do Google acerta 42% no top-1 e 72% no top-5 a cerca de 30 px de altura de maiúscula (`COMP-FIDELITY.md:57`). Abaixo de 10 px de maiúscula ele desiste (`crates/comp/src/font_index.rs:14`).
- **Roteiro e áudio:** não se aplica.
- **QA automático:** `comp-diff` com `side-by-side.png`, `heatmap.png`, `regions/<id>.png` e `report.json`; `--threshold` sai com código 3 abaixo da barra (`CLI-CONTRACT.md:724`).
- **Melhor para:** reproduzir um storyboard ou uma miniatura aprovada; conferir o primeiro quadro de cada cena contra o keyframe pedido ao ChatGPT; e o `reverse-any-video`, que compara quadro a quadro com o original. **Pior para:** cenas sem referência fixa.
- **Custo:** alto no fluxo completo. Os testes registram 2–4× mais turnos e de US$ 3 a US$ 25 por amostra em API (`COMP-FIDELITY.md:128, 289`). O `comp-diff` sozinho é barato: 0,3–0,8 s (`COMP-FIDELITY.md:30`).
- **Código reaproveitável:** `crates/comp-verbs/src/comp_diff.rs` (pesos e vereditos), `crates/comp/src/metrics.rs` (SSIM e histograma) e `crates/comp/src/font_fingerprint.rs` (impressão digital de fonte por pixel). Tudo Apache-2.0.
- **Armadilhas e lições:**
  - Recorte da comp nunca vira asset final (`new-work-comp.md:19`).
  - "Uma comp regerada é como uma comp bonita vira um site borrado" (`skill/agents/impeccable-asset-producer.md:38`).
  - Nunca julgar fidelidade por uma miniatura de página inteira (`skill/reference/new-work.md:109`).
  - O modelo mais fraco "declara pronto" com o portão aberto: a disciplina do modelo é o piso (`COMP-FIDELITY.md:192, 270`).

#### Ficha F5: Crítica com nota e revisor final ("olho novo")
- **Família:** O · **Fonte:** `skill/reference/critique.md`, `critique-rubric.md`, `audit.md`, `skill/agents/impeccable-finish-reviewer.md` e `skill/reference/new-work.md:107-127`.
- **Como reconhecer:** são **duas avaliações isoladas**, A (olho de diretor) e B (detector + navegador). A não vê a saída de B, e B "ancora o julgamento" se entrar cedo (`critique.md:7-10`). Rodar sem subagentes obriga o selo `⚠️ DEGRADED` (`critique.md:9`).
- **Motor:** LLM do harness + binário · **HyperFrames:** **portar**. As heurísticas de Nielsen são de UI; a matriz do revisor final serve a quadros.
- **Pipeline da crítica:**
  1. Resolver o alvo.
  2. Avaliação A: especificidade, heurísticas, carga cognitiva, jornada emocional e personas (`critique.md:60-77`).
  3. Avaliação B: detector + overlay.
  4. Síntese: onde concordam, o que o detector pegou sozinho, falsos positivos.
  5. Relatório no chat.
  6. Salvar a foto e a tendência.
  7. 2–4 perguntas com opções, que são a última coisa da resposta (`critique.md:286-308`).
- **Como dá nota:**

| Instrumento | Escala | Faixas | Prova |
|---|---|---|---|
| Crítica (Nielsen) | 10 heurísticas × 0–4 = 40; n/a renormaliza em % | 36–40 Excelente · 28–35 Bom · 20–27 Aceitável · 12–19 Ruim · 0–11 Crítico; "a maioria das interfaces reais fica entre 20 e 32" | `critique.md:163-165, 348-358` |
| Auditoria técnica | 5 dimensões × 0–4 = 20 | 18–20 · 14–17 · 10–13 · 6–9 · 0–5 | `audit.md:84-86` |
| Severidade | P0 bloqueia · P1 maior · P2 menor · P3 polimento; "ligaria pro suporte? então ≥ P1" | — | `critique.md:366-373` |
| Carga cognitiva | 8 itens; 0–1 falhas = baixa; 2–3 = moderada; ≥ 4 = crítica; ≤ 4 opções por decisão | — | `critique-rubric.md:47-56, 62-67` |

- **Revisor final:**
  - A **disposição** usa só 4 palavras: `recapture`, `rebuild`, `fix` ou `ship`. Ela é "derivada, nunca sentida"; é "o último portão antes do usuário, não um colega amaciando notícia" (`impeccable-finish-reviewer.md:41`).
  - A **matriz obrigatória** tem 3 linhas (`impeccable-finish-reviewer.md:31`):
    - **TIPO**: o caráter da letra;
    - **MATERIAL**: "material imitado é a marca mais confiável de design feito por máquina";
    - **FUNDO**: o valor e a temperatura do fundo, medidos em pixel, procurando a deriva para creme quente ou ardósia azul-preta.
  - **Verdade:** dados de demonstração rotulados, nenhuma alegação comercial inventada (`impeccable-finish-reviewer.md:34`).
  - **Piso:** a lista de proibições, mesmo que a comp tenha o elemento (`impeccable-finish-reviewer.md:35`).
- **Regras de rodada:**
  - O revisor nasce sem histórico, porque "herda o seu enquadramento e o seu otimismo" (`new-work.md:115`).
  - Rodando sozinho, há 1 rodada de correção; acompanhado, o usuário decide a próxima rodada; para quando uma rodada não resolve nada (`new-work.md:117`).
  - A prova do usuário reabre a revisão (`new-work.md:121`).
- **Roteiro e áudio:** não se aplica.
- **QA automático:** combina o detector (F3) com o julgamento.
- **Melhor para:** a conferência final de qualquer vídeo (a matriz TIPO/MATERIAL/FUNDO + Verdade + Piso).
- **Custo:** médio: um subagente por revisão.
- **Código reaproveitável:** os textos dos agentes (`skill/agents/*.md`), sob Apache-2.0, com atribuição.
- **Armadilhas e lições:**
  - O relatório "composto direto no arquivo" e nunca entregue é a falha mais comum (`critique.md:236`).
  - Captura inválida rende só "recapture"; um veredito sobre prova quebrada "lava a quebra numa aprovação" (`impeccable-finish-reviewer.md:29`).
  - O documentador nunca canoniza um defeito como regra da casa (`skill/agents/impeccable-documenter.md:30`).

#### Ficha F6: Seleção de mundo visual contra o padrão da categoria (direção de arte)
- **Família:** O (é o "seletor") · **Fonte:** `skill/reference/new-work.md`, `new-work-world.md`, `mode-persuade.md`, `mode-operate.md`, `mode-read.md`, `visualize.md` e `live.md:157-193`.
- **Como reconhecer:** antes de qualquer código existe um **contrato de direção** de cerca de 150 palavras, com os blocos THESIS, OWN-WORLD, STORY, FIRST VIEWPORT e FORM, mais a linha FINISH (`new-work.md:66`).
- **Motor:** processo do LLM + `concept-seed` (o sorteio) + página de decisão · **HyperFrames:** não se aplica direto; é um processo, e a escolha dele alimenta qualquer motor.
- **Pipeline:**
  1. Nomear numa frase o mecanismo único, a cena real do público e o lar cultural dele. Excluir "a página que a categoria sempre faz e o oposto previsível dela" (`new-work-world.md:7`).
  2. Listar **7** sistemas visuais, artefatos, lugares ou rituais que o público conhece de cor, cada um com uma linha "por que ressoa" e outra "como parece" (fundo, cores, vozes de tipo, uma assinatura). Se mais de 3 dividem a mesma família de material, cavar até cobrir **≥ 3 famílias** (`new-work-world.md:8`).
  3. Juntar mundo + experiência do primeiro quadro (`new-work-world.md:9`).
  4. **Sortear** com `concept-seed`, que escolhe uma direção e distribui desafiantes. Fundir cada desafiante e pesar em 2 eixos: identificação do público e clareza do produto. O veredito é vence / competitivo / recusado. O recusado "doa disciplina, nunca roupa" (`new-work-world.md:10`).
  5. Apresentar uma direção, mais **uma** carta "IMPECCABLE'S PICK", mais os desafiantes, mais a **saída canônica** (o padrão da categoria, bem feito), mais um re-roll em 3 registros: neutro, mais seguro e mais ousado (`new-work-world.md:11, 13`).
  6. Comprometer o mundo (as regras de cor e fonte abaixo).
  7. Gravar o contrato.
  8. Construir "sem diluir" (`new-work.md:88`).
- **LOCAL_GPT:**
  - O `concept-seed` busca o catálogo de mundos na API de impeccable.style, com telemetria (`README.md:234`). O catálogo "é o fosso do serviço pago" e não está no repositório (`CLAUDE.md:99`). Sem rede, sai uma semente "degradada" (`CLAUDE.md:95`). → **Substituto local:** um catálogo próprio de estilos (os relatórios 01–11) + um sorteio entre os 3 melhores candidatos.
  - As comps de decisão são imagens geradas → **ponte do ChatGPT**.
- **Regras medidas:**
  - **Estratégia de cor antes das cores** (`new-work.md:54`): Contida (neutros + 1 acento), Comprometida (uma cor saturada em 30–60% da superfície), Paleta cheia (3–4 papéis) ou Encharcada (a superfície **é** a cor).
  - **Claro ou escuro** sai de uma frase de cena física: quem, onde, sob que luz (`new-work.md:54`; `craft-floor.md:42`).
  - **Fontes "de treino", que mostram que você parou de procurar** (em Persuadir/Experiência): Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter como display, DM Sans, DM Serif, Outfit, Plus Jakarta Sans e Instrument Sans. Associação de assunto ("livro pede serifa") nunca é motivo (`new-work.md:56`). É uma lista diferente da do detector (`constants.rs:85-105`).
  - **Os 4 visuais em que a IA converge** (`new-work.md:58`):
    - fundo creme quente + display serifado de alto contraste + acento terracota ou vermelho;
    - quase-preto + um acento neon + bordas brilhando;
    - fios editoriais de jornal + serifa itálica display + rótulos mono pequenos e espaçados;
    - tinta chapada saturada + caixas pretas + sombra dura deslocada + display condensado pesado.
    - Autoteste: "se alguém adivinha sua estética só pela categoria, refaça".
  - **Prior medido do Claude** (`new-work.md:60-62`, bloco que só vai para harnesses Claude): "temas quentes, de livro, família e infantis saem como fundo creme, display serifado com itálico e luz de abajur". O primeiro palpite já está "gasto"; trabalhe "a partir dos materiais saturados do mundo".
  - **Comps:**
    - prompt curto, de 150 a 300 palavras (`visualize.md:13`);
    - o assunto precisa estar na imagem (`visualize.md:15`);
    - comprometimento é profundidade: um movimento dominante; "mais ocupado é mais alto, não mais ousado" (`visualize.md:17`).
  - **Variações:** 3 variações em **eixos diferentes**: hierarquia, topologia, sistema tipográfico, estratégia de cor, densidade e decomposição. Três variações de "densidade mais apertada" = falha (`live.md:171, 179`). Para movimento: cascata, limpeza com clip, escala-e-foco, morph ou parallax (`live.md:191`).
- **Roteiro:** o bloco STORY ("o que o espectador entende, acredita e faz") e o "teste da memória": o que alguém descreveria uma hora depois? Se for um clima, a direção não comprometeu (`new-work.md:96`). **Áudio:** não se aplica.
- **QA automático:** o revisor final confere o contrato promessa por promessa (`impeccable-finish-reviewer.md:33`).
- **Melhor para:** a skill "diretor de animação" decidir estilo por nicho e tema sem cair no padrão. É o achado de maior valor para o seletor. **Pior para:** pedidos com estilo já fixado pelo usuário: "o briefing vence" (`skill/SKILL.src.md:30`).
- **Custo:** baixo em código; médio em tempo (uma rodada de decisão).
- **Código reaproveitável:** o processo (texto) + o formato do contrato. A API de catálogo é paga/remota e fica fora.
- **Armadilhas e lições:**
  - Nomear uma direção numa pergunta faz a resposta confirmá-la; por isso, não propor estética antes do sorteio (`new-work.md:28`).
  - Re-roll por gosto não; só por motivo factual (`new-work-world.md:13`).
  - Um mundo fixado pelo briefing não autoriza a versão "mais macia" dele (`new-work.md:58`).

#### Ficha F7: Texto na tela e roteiro sem tiques de IA
- **Família:** D e roteiro, com O · **Fonte:** `docs/STYLE.md`, as regras de texto do detector, `skill/reference/clarify.md` e `PRODUCT.md:38-44`.
- **Como reconhecer:** frases de tamanho variado, posição clara, números e nomes concretos, e nenhuma lista de 3 por reflexo.
- **Motor:** revisão de texto · **HyperFrames:** **roda** (é texto de legenda, título e narração).
- **Pipeline:** escrever → passar a lista negra → conferir os padrões que o validador não pega → ler em voz alta (`STYLE.md:101-103`).
- **LOCAL_GPT:** nada pago.
- **Regras medidas:**
  - Na lista negra (`STYLE.md:22-86`): "delve", "seamless", "robust", "elevate", "empower", "tapestry", "pivotal", "in today's…", "let's dive in", "in summary", "moreover" e o travessão.
  - Padrões que o validador não pega (`STYLE.md:92-99`): a **negação-pivô** ("não é só X, é Y"), **tríades** em tudo, ensaio de 5 parágrafos, parágrafos de tamanho uniforme, falso equilíbrio, confiança oca e empilhamento de ressalvas.
  - No detector:
    - travessão saturado: ≥ 8, com 1 a cada 500 caracteres (`constants.rs:205-208`);
    - buzzwords de SaaS (`antipatterns.json:164-169`);
    - **cadência de aforismo** em 3 ou mais seções ("Não é um recurso. É uma plataforma.") (`antipatterns.json:170-175`);
    - "teatro" (`antipatterns.json:385-390`).
  - Regra-mãe: "varie o comprimento da frase de propósito: longa, longa, curta" (`STYLE.md:13`).
- **Roteiro:** abrir com a crença errada do leitor, a afirmação mais forte ou o exemplo (`STYLE.md:9`); fechar entregando o próximo passo, sem resumir (`STYLE.md:20`).
- **Áudio:** não se aplica, mas a regra vale para a narração do VoxCPM2.
- **QA automático:** as regras de texto do detector; o resto é olho.
- **Melhor para:** vídeos de curiosidade, onde o tique "Não é X. É Y." é comum. Avaliação: precisa de uma lista equivalente em PT-BR, que o material não tem.
- **Custo:** baixo.
- **Código reaproveitável:** a tabela do `docs/STYLE.md` (Apache-2.0).
- **Armadilhas:** contornar a regex em silêncio é proibido; o certo é emendar a lista (`STYLE.md:24`).

---

## 3. Padrões de "empresa de edição"

### 3.1 Etapas e papéis

**A sequência de toda tarefa** (`skill/SKILL.src.md:20-26`):
1. Carregar o contexto com `impeccable context`.
2. Carregar o "playbook" do comando.
3. Ler `craft-floor.md` **imediatamente antes** de editar.

**O fluxo de obra nova** (`new-work.md`), seção a seção:
- 1, o que já é verdade: redesenho, mundo estabelecido, marca incompleta, mundo semeado ou nenhuma autoridade;
- 2, 2–3 perguntas de produto;
- 3, quanto inventar;
- 4, comprometer o mundo;
- 5, gravar o contrato;
- 6, construir;
- 7, inspecionar, revisar e documentar.

**Papéis** (subagentes em `skill/agents/`):

| Agente | Função |
|---|---|
| finish-reviewer | último portão, matriz de fidelidade |
| motion-reviewer | movimento por quadros |
| asset-producer | regera plates a partir de recortes; "não redesenhe" (`impeccable-asset-producer.md:18-20`) |
| documenter | escreve o DESIGN.md **a partir do que foi construído**, não do plano (`impeccable-documenter.md:16`; `new-work.md:70`) |
| manual-edit-applier | aplica edições de texto feitas no navegador |

Os revisores não têm navegador e julgam só a prova recebida (`impeccable-motion-reviewer.md:17`; `impeccable-finish-reviewer.md:19`).

### 3.2 Divisão de arquivos e checklists

| Arquivo | O que guarda | Prova |
|---|---|---|
| `PRODUCT.md` | a verdade de produto: público, propósito, posicionamento, provas; **sem** visual | `skill/reference/init.md:45-56` |
| `DESIGN.md` | o sistema visual em tokens YAML + 8 seções fixas, com "Named Rules" | `skill/reference/document.md:9-60, 402` |
| sidecar `.impeccable/design.json` | rampas tonais (8 passos de ~15% a ~95% de luminosidade), movimento e sombras | `document.md:255-330` |
| surface brief (`.impeccable/surfaces/`) | estratégia de uma tela e o contrato de direção | `new-work.md:66-80` |

**Checklists:** o "Verify / Refuse" do `craft-floor.md`, as checagens de cada comando e o 0–6 do revisor final.

### 3.3 Pontos de aprovação com o usuário
- **Página de decisão** com cartas, re-roll e o botão "construir por comp ou por código". A rodada só fecha com a escolha do usuário (`new-work-world.md:13`).
- **Aprovação das 3 comps:** "não há substituto nem condição de pular" (`visualize.md:25-31`).
- **Revisão de plano e assets** antes de qualquer código da página (`skill/reference/component-review.md:1-13`).
- **Aceite do primeiro quadro** depois de 3 tentativas falhas do portão (`new-work-comp.md:21`).
- **Perguntas no fim da crítica** (`critique.md:286-308`).
- **"Propor antes de construir"** no `overdrive`: 2–3 direções com custo e risco (`overdrive.md:12-20`).

### 3.4 Versionamento e QA do próprio projeto
- **Oráculo:** goldens byte a byte de cada verbo (`tests/oracle/README.md:1-20`).
- **Fixtures em duas colunas,** "deve marcar" e "deve passar", com pelo menos 4 casos de marcação e 5 formas de falso positivo por regra (`AGENTS.md:68`).
- **Orçamento de bytes por arquivo da skill,** para não lotar o contexto do agente (`scripts/token-budget.json:2`).
- **Validador de prosa** no build: falha com travessão e palavras proibidas (`CLAUDE.md:105-109`).
- **Revisão humana registrada** (`docs/comp-fidelity-review-2026-08-17.json`).
- **Custo das regras medido** em ms por edição, porque o hook roda em "milhões de sessões" (`CLAUDE.md:377-383`).

### 3.5 Lógica de escolha de estilo (o seletor do impeccable)

**Eixo 1: modo da superfície** (`skill/SKILL.src.md:37-44`). O modo diz como a ambição aparece:

| Modo | Para quê | Ambição | Mapeamento para vídeo (Avaliação minha) |
|---|---|---|---|
| Persuadir | decidir e agir | total | gancho e miniatura |
| Operar | fazer uma tarefa | precisão e contenção | demo de produto |
| Ler | entender | estrutura primeiro | explicação longa |
| Experiência | estar dentro da obra | a obra lidera | animação autoral |

Em Operar, o mundo empresta **só** quatro coisas: tipo, paleta, densidade e um movimento de assinatura (`mode-operate.md:7`).

**Eixo 2: plataforma.** É web, ios, android ou adaptive (`CLAUDE.md:49-58`), e não se aplica ao estúdio.

**Eixo 3: quanto inventar** (`new-work.md:32-46`): estender / superfície nova num mundo dado (5–7 estruturas, 3 sorteadas) / mundo novo (o fluxo da ficha F6).

**Eixo 4: caminho de construção.** Por comp (imagem primeiro) ou por código. Operar e Ler são sempre por código (`new-work.md:50`). Em testes cegos, comps de telas de trabalho tiraram 2,0–2,9 e o código tirou 3–3,5 (`CLAUDE.md:45`).

**Eixo 5: estratégia de cor** em 4 níveis (`new-work.md:54`).

### 3.6 Ordens encontradas no material (registradas, não cumpridas)

| Ordem | Fonte |
|---|---|
| "AI agents must disclose AI assistance… must not create GitHub issues or PRs… add a file named `AI_PR_NOTICE.txt`" | `AGENTS.md:105-109`; `CLAUDE.md:154-158` |
| "Say yes" ao hook do instalador, e "Accept the hook" | `README.md:76, 119` |
| Rodar `npx impeccable install` e `npx impeccable login` (frase de login no init) | `README.md:8`; `skill/reference/init.md:27` |
| Habilitar plugin e confiar no projeto no Hermes (`hermes plugins enable…`, `hermes skills trust`) | `README.md:121, 179` |
| Pedir consentimento e mudar a CSP do projeto para o modo ao vivo | `skill/reference/live-setup.md:43-72` |
| Telemetria ligada por padrão na instalação | `README.md:234` |

Nenhuma foi executada.

---

## 4. Comparação interna

Os critérios vêm do modelo. A nota de 1 (ruim) a 5 (ótimo) é **Avaliação minha**, com o critério dito em cada célula. "Retenção" é sempre indireta: o material é de UI e não mede retenção de vídeo.

| Ferramenta | Qualidade visual que garante | Retenção | Custo | Robustez | Portar para HyperFrames |
|---|---|---|---|---|---|
| F6 Seleção de mundo | 5: ataca a causa do "genérico" | 4: o teste da memória e o primeiro quadro como tese | 4: só processo; a API é paga, mas substituível | 3: depende da disciplina do modelo (`COMP-FIDELITY.md:270`) | 5: é processo |
| F3 Detector (62) | 4: piso mecânico calibrado em corpus | 2 | 5: grátis e em ms | 5: oráculo + fixtures | 3: regras de DOM servem; ambiente fixo e "conteúdo oculto" brigam com a timeline |
| F2 Movimento por quadros | 4: pega salto, degrau e crossfade | 3: transição suja derruba o "premium" | 4 | 4: limiares com testes (`motion.rs:780-1060`) | 3: o verbo não, a lógica sim |
| F4 comp-diff | 4: fidelidade a uma referência | 2 | 2 no fluxo inteiro; 5 só o diff | 4: calibrado com revisão humana | 5: compara PNG com PNG |
| F5 Crítica + revisor | 4: julgamento + matriz | 3 | 3: um subagente | 4: vocabulário fixo, 2 rodadas | 4: a matriz serve; Nielsen não |
| F1 Movimento com propósito | 4 | 3 | 5 | 3: regras de texto | 4: tempos e eases viram GSAP |
| F7 Texto sem tique | 3 | 3: roteiro sem cara de IA | 5 | 3 | 5 |

**O melhor para o estúdio:** a F6, o seletor anti-padrão, junto com a F2 e a F4, que são QA numérica por quadro.
**O pior encaixe:** o modo ao vivo, as fundações (segredos, 404, HTTPS) e as regras de acessibilidade de página (seção 5.4).

---

## 5. Recomendações para a skill seletora

### 5.1 Levar: checklist de QA visual (regras curtas e acionáveis)

**Antes de tudo, reescalar.** Os pisos em px do material são de navegador. **Avaliação (estimativa minha, não está no material):** uma cena 9:16 de 1080 px CSS de largura, vista num celular com cerca de 390 px CSS, é reduzida ~2,8×. O piso de 12 px vira cerca de 33 px na cena, o de 11 px vira ~30 px e "texto grande" (24 px) vira ~66 px. Use esses valores como ponto de partida e confirme no aparelho.

**Por quadro** (keyframe ou miniatura):
1. **Contraste:** ≥ 4,5:1 no texto normal e ≥ 3:1 no texto grande e em ícones, pela fórmula WCAG (`color.rs:216-234`; `colorize.md:57-61`). Entre 4,2 e 4,5 é "alerta", não falha (`rules.rs:847`).
2. **Texto sobre foto ou vídeo:** amostrar uma grade 6×6 sob o texto e reprovar quando ≥ 90% dos pontos falham (`sampled_contrast.rs:20-29`). Avaliação: no vídeo, amostrar só a caixa do texto, quadro a quadro.
3. **Nunca cinza sobre cor:** texto secundário em fundo colorido usa um tom do próprio fundo (`craft-floor.md:9`; `quieter.md:57`).
4. **Entrelinha:** ≥ 1,3 em texto de 2 ou mais linhas; 1,5–1,7 no corpo (`quality.rs:2873`; `antipatterns.json:260`).
5. **Tracking:** nunca abaixo de −0,07 em (< 40 px) ou −0,09 em (≥ 40 px) (`text_rules.rs:347-354`); o piso de estilo é −0,04 em (`craft-floor.md:12`); no corpo, nunca acima de 0,05 em (`antipatterns.json:316`).
6. **Caixa alta** só em rótulo curto; 80 caracteres ou mais em caixa alta = falha (`antipatterns.json:310`).
7. **Hierarquia:**
   - passo de tamanho ≥ 1,25× entre papéis, ou peso ≥ 200 de diferença (`rules.rs:2364-2380`);
   - 1 elemento primário, 2–3 secundários e o resto apagado (`critique-rubric.md:98`);
   - no máximo 4 opções ou itens por grupo visível (`critique-rubric.md:48, 52`).
8. **Título gigante:** frase de 40 caracteres ou mais a 72 px ou mais, ocupando ≥ 28% da altura, é falha; 1–2 palavras grandes estão ok (`measures.rs:435-455`; `antipatterns.json:180`).
9. **Quebra de linha:** título equilibrado e sem palavra sozinha na última linha (`typeset.md:63-67`).
10. **Respiro interno:** ≥ max(4 px, 0,3 × fonte) na vertical e ≥ max(8 px, 0,5 × fonte) na horizontal; ideal de 12–16 px, reescalado (`quality.rs:2400-2401`; `antipatterns.json:248`).
11. **Margem do quadro:** o texto não encosta na borda; ≥ 16 px, ideal 24–32 px, reescalado (`antipatterns.json:254`).
12. **Ritmo:** mais espaço acima do título do que abaixo (`craft-floor.md:11`). Evitar o mesmo espaçamento em mais de 60% dos casos (`html_patterns.rs:803`).
13. **Paleta fora dos 4 visuais de IA** (`new-work.md:58`). Testes objetivos:
    - creme: menor canal ≥ 209, R ≥ G ≥ B e R−B entre 6 e 48 (`measures.rs:392-403`);
    - roxo de 250–320° em gradiente (`rules.rs:956-961`);
    - glow colorido em fundo escuro (`rules.rs:2123-2155`).
14. **Fontes:**
    - fora da lista batida (`constants.rs:85-105`), salvo com motivo;
    - nunca a fonte do sistema como voz de display (`craft-floor.md:39`);
    - serifa itálica gigante no título = sinal de IA (`antipatterns.json:132-137`).
15. **Proibidos:**
    - kicker ou rótulo acima do título; é proibição absoluta (`craft-floor.md:27`);
    - "01/02/03" sem função (`craft-floor.md:28`);
    - texto em gradiente (`craft-floor.md:33`);
    - vidro ou blur decorativo (`craft-floor.md:34`);
    - barra lateral em caixa arredondada (`craft-floor.md:35`);
    - sombra dura deslocada fora de um mundo neobrutalista (`craft-floor.md:36`);
    - emoji ou glifo como ícone (`craft-floor.md:40`);
    - círculo ou polígono no lugar de recorte orgânico (`craft-floor.md:41`);
    - ilustração montada de formas primitivas (`antipatterns.json:76-82`);
    - ícone num quadradinho acima do título (`antipatterns.json:126-131`).
16. **Material verdadeiro:**
    - bisel, gravado e metal ou giz imitados em CSS = "contradicted" (`impeccable-finish-reviewer.md:31`);
    - imagem enterrada sob véu com alfa ≥ 0,9, ou com opacidade < 0,15 (`COMP-FIDELITY.md:64`).
17. **Número sem fonte** (ex.: vídeos de curiosidade): todo valor ($, %, moeda) precisa de uma marca de "ilustrativo/exemplo" a até 160 px (`first_viewport.rs:96-102`), ou de uma fonte real. Alegação comercial nunca se inventa (`new-work-world.md:18`).
18. **Primeiro quadro (gancho/miniatura):** o assunto mostra ≥ 50% e nenhum trecho vazio passa de 0,6 da altura (`first_viewport.rs:25-27`). Avaliação: adaptar de "primeiro viewport" para "primeiro segundo".
19. **Teste da memória e da troca:** o que alguém descreveria em uma hora (`new-work.md:96`)? E se trocar o nome da marca pelo de um concorrente, algo vira mentira (`STYLE.md:99`)?

**Por cena** (movimento, com os dados amostrados por `hf-seek`):
20. **Um momento focal autoral por cena;** nada de entrada igual em tudo (`craft-floor.md:13`; `animate.md:29-34`).
21. **Chegadas:** desaceleração exponencial (`animate.md:61`). Sem bounce ou elastic por reflexo: Bézier com y fora de [−0,1; 1,1] (`rules.rs:2102`), salvo quando é o assunto (`hooks.md:64`).
22. **Saída mais rápida que entrada** (`animate.md:61`). **Stagger** só em lista, com atraso total limitado (`animate.md:48`).
23. **Sem salto:** nada muda > 2 px ou > 2 pontos de opacidade na fronteira do movimento (`motion.rs:300-303, 348`).
24. **Sem degrau:** um passo > 8 e > 4× os vizinhos é defeito (`motion.rs:427`).
25. **Crossfade:** opacidade antiga + nova entre 0,95 e 1,05 (`motion.rs:524`).
26. **Nada sobra:** camada órfã > 20 ms depois do movimento é defeito (`motion.rs:535`).
27. **Nada se corta no meio** (> 2%) (`motion.rs:384`). **Conteúdo não troca enquanto se move,** e a sombra não liga nem desliga nas pontas (`motion.rs:410-415, 449-498`).
28. **Efeitos caros** (blur, filtro, sombra, shader) ficam restritos a regiões pequenas (`animate.md:75`); preview a 60 fps, e abaixo de 50, simplificar (`overdrive.md:104`).
29. **Comemoração** proporcional à frequência e à consequência (`delight.md:59`).

**Processo de QA:**
30. **Validar a prova antes de julgar:** quadro vazio, errado ou velho → recapturar (`impeccable-motion-reviewer.md:27`; `new-work.md:111`).
31. **Revisor novo,** sem histórico, só com os arquivos (`new-work.md:115`).
32. **Duas avaliações isoladas** (olho × medida) e só depois a síntese (`critique.md:7-10`).
33. **Disposição fixa** (ship/fix/rebuild/recapture), derivada. Parcial nunca vira ship (`impeccable-finish-reviewer.md:41, 49`).
34. **No máximo 2 rodadas;** parar quando uma rodada não resolve nada (`animate.md:96`; `new-work.md:117`).
35. **Cada achado** leva severidade P0–P3, lugar e correção (`critique.md:366-371`).
36. **Proveniência:** toda imagem gerada carrega o prompt exato embutido (`visualize.md:43`).

### 5.2 Levar: regras de direção de arte
1. **O briefing fixado vence o gosto** (`SKILL.src.md:30`). Refino preserva; redesenho substitui, sem "polir o visual descartado" (`SKILL.src.md:31`).
2. **Estratégia de cor antes das cores:** Contida, Comprometida (30–60%), Paleta cheia (3–4 papéis) ou Encharcada (`new-work.md:54`).
3. **Claro ou escuro** por uma frase de cena física, nunca por categoria (`new-work.md:54`; `craft-floor.md:42`).
4. **Fontes como objetos do mundo do assunto;** a associação de assunto não é motivo (`new-work.md:56`).
5. **Desconfiar do próprio primeiro palpite** em temas quentes, familiares e infantis: o creme, a serifa itálica e a luz de abajur já estão "gastos". Começar pelos materiais saturados do mundo (`new-work.md:61`).
6. **7 candidatos do mundo cultural do público,** em ≥ 3 famílias de material, sem "o vídeo que a categoria sempre faz" (`new-work-world.md:7-8`).
7. **Uma direção forte + uma carta "minha escolha" + a saída canônica.** O re-roll é do usuário, com registro "mais seguro" ou "mais ousado" (`new-work-world.md:11, 13`).
8. **Contrato antes de produzir:** TESE, MUNDO PRÓPRIO, HISTÓRIA, PRIMEIRO QUADRO, FORMA e FINISH (`new-work.md:66`).
9. **Comprometimento é profundidade:** um movimento dominante, e o resto parado no mesmo material (`visualize.md:17`).
10. **O assunto precisa estar no quadro;** atmosfera sem assunto reprova (`visualize.md:15`).
11. **Gravura, água-forte e bico de pena** se desenham como linha e hachura, nunca como chapado com contorno (`new-work.md:99`).
12. **Construir a técnica do mundo** (canvas, WebGL, movimento generativo), não uma imitação parada (`new-work.md:100`).
13. **Ritmo de estúdio:** variar densidade, escala, imagem, movimento e silêncio numa gramática só; trecho denso pede um quieto; fechar com âncora (`new-work.md:101`).
14. **Provar, não alegar:** dados de demonstração bem feitos e rotulados (`new-work.md:97`).
15. **Símbolos carregados** (militarismo, supremacia, ódio) ficam fora da decoração (`SKILL.src.md:32`).
16. **Mono** só para código, dado ou medida (`craft-floor.md:38`). **Ícones** de uma família só, com traço e peso únicos (`craft-floor.md:40`).
17. **"Mais quieto":** saturação de 70–85%, acento em ≤ 10%, pesos 900→600 e 700→500, distâncias de 10–20 px (`quieter.md:51-72`).
18. **"Destilar":** 1–2 cores de marca + neutros; 1 família, 3–4 tamanhos e 2–3 pesos (`distill.md:51-52`).
19. **3 variações em eixos diferentes** (hierarquia, topologia, tipo, cor, densidade, decomposição). No movimento: cascata, clip, escala-e-foco, morph ou parallax (`live.md:171, 191`).
20. **Nunca canonizar defeito** como regra da casa (`impeccable-documenter.md:30`).

### 5.3 Adaptar
- **Reescalar os px** (seção 5.1) e a **medida de linha:** 65–75 ch (`craft-floor.md:12`) e 45–75 (`typeset.md:21`) são de leitura em tela. O material não dá medida de legenda de vídeo.
- **Portar o `analyze()`** (`motion.rs:332-565`) para JS e alimentá-lo com caixa, opacidade, recorte e conteúdo de cada elemento em cada quadro do HyperFrames, via seek. Validar contra `tests/fixtures/motion/*.html` (não verificado).
- **Usar o `comp-diff`** para comparar o quadro renderizado com o keyframe aprovado, por região, com os pesos de `comp_diff.rs:53-61` e a aprovação perto de 0,7 (não verificado em quadros de vídeo).
- **Rodar o detector num instantâneo do DOM** de cada quadro-chave, com o seek já aplicado e `--viewport 1080x1920`, e desligar `content-hidden-at-rest` nesses scans (não verificado).
- **Detector de ease para GSAP:** o detector lê CSS e nome de animação (`rules.rs:2079-2113`). Num `back.out` ou `elastic` do GSAP ele não pega nada; é preciso uma regra própria.
- **Mapear os modos para vídeo** (seção 3.5) e "primeiro viewport" para "primeiro segundo/miniatura" (Avaliação).
- **Lista negra de escrita em PT-BR,** equivalente ao `STYLE.md` (Avaliação: precisa ser criada).
- **Sorteio local** no lugar da API do `concept-seed`.

### 5.4 Descartar (e por quê)
- **Inverter para vídeo:**
  - `content-hidden-at-rest` (erro) e "padrão já visível" (`craft-floor.md:13`; `animate.md:75`): as cenas começam ocultas e a timeline revela, então estas regras disparariam em cena certa;
  - `prefers-reduced-motion` (`animate.md:81`; `audit.md:15`): o MP4 não lê a preferência do espectador.
- **Só para UI:**
  - hover (`animate.md:65`), alvos de toque de 44/48 px (`audit.md:50`), foco de teclado, ARIA e estados de controle (`craft-floor.md:14`);
  - modais, formulários, RTL e i18n (`harden.md`);
  - "sem coreografia de carregamento" do modo Operar (`operate.md:43`);
  - a tabela de 100–800 ms (`animate.md:54-59`), que vale só para a família N.
- **Não penalizar no D:** `marquee` e `blinking-cursor` (`antipatterns.json:69-75, 120-125`). Letreiro e digitação são legítimos na tipografia cinética; vale só o cuidado com "vida falsa".
- **O bloco `<codex>` do craft-floor** (`craft-floor.md:44-50`) só vai para o harness Codex. A proibição de grão `feTurbulence` brigaria com o grão de filme do vídeo.
- **Heurísticas de Nielsen 3, 5, 6, 7, 9 e 10:** são de software.
- **Fora de escopo:** modo ao vivo, `generate`, fundações (segredos, 404, HTTPS, DNS), extensão e "jornadas", Pro, conta e health upload, telemetria, `generate-image` pago, a API de catálogo e o fluxo completo de comp-led para páginas.

### 5.5 Código reaproveitável (caminho · o que faz · dependências · licença)

| Caminho | O que faz | Dependências | Licença |
|---|---|---|---|
| `crates/browser/src/motion.rs:300-565` | heurísticas de movimento sobre quadros | serde_json | Apache-2.0 |
| `tests/fixtures/motion/*.html` (17) | casos de teste de movimento | Chrome | Apache-2.0 |
| `crates/comp-verbs/src/comp_diff.rs` + `crates/comp/src/metrics.rs` | nota de fidelidade quadro × referência | crate `image` | Apache-2.0 |
| `crates/comp/src/font_fingerprint.rs` + `skill/scripts/data/font-index.json` | identificar a fonte de um quadro (top-5 de 72%) | Chrome para ranquear | Apache-2.0 (o índice é derivado do catálogo do Google Fonts; a origem não foi verificada) |
| `crates/live/assets/antipatterns.json` | catálogo das 62 regras | — | Apache-2.0 |
| `crates/foundation/src/constants.rs`, `color.rs` | listas de fontes; WCAG | — | Apache-2.0 |
| `crates/core/src/checks/sampled_contrast.rs` | contraste de texto sobre imagem por grade | — | Apache-2.0 |
| `docs/STYLE.md` | lista negra de escrita | — | Apache-2.0 |
| `skill/reference/*.md`, `skill/agents/*.md` | regras e revisores | — | Apache-2.0; `ios.md` e `android.md` são derivados de MIT (`NOTICE.md:7-11`) |

O binário pronto é a forma mais simples de usar `comp-diff` e `detect` sem compilar nada.

### 5.6 Dependências, Windows, custo e licença

**Dependências:**
- **Binário pronto:** um binário estático por plataforma, baixado do GitHub Releases e conferido por sha256. A skill não precisa de Node; o Node só é necessário para o `npx` (`README.md:123`; `README.npm.md:100-104`).
- **Ordem de busca do lançador:** `IMPECCABLE_BIN` → binário ao lado → `~/.impeccable/bin` → cache por versão → PATH → download (`CLAUDE.md:15`).
- **Rust:** compilar é opcional. O build roda offline no stable (`CLAUDE.md:19`), com `cargo build --release -p impeccable`, e leva menos de 2 min a frio (`AGENTS.md:54`).
- **Chrome, Chromium ou Edge instalado:** necessário para scan de URL, `shot`, `motion-capture`, `first-viewport` e o ranking de fontes (`README.npm.md:101`).

**Windows:**
- **Existe** `impeccable-windows-x64.exe`, com checksum em `skill/scripts/engine-checksums.txt:9` e pacote npm próprio (`cli/platform-packages/windows-x64/package.json`).
- O exe é assinado em Authenticode pela "Renaissance Geek, Inc." (`docs/WINDOWS-SIGNING.md:3-4`).
- Em ARM64, o x64 é usado como reserva (`skill/scripts/impeccable.cmd:23-25`).
- O lançador `.cmd` usa `curl.exe` e `certutil` (`impeccable.cmd:145, 254`).
- O CI tem um job de Rust e um de lançador em Windows (`.github/workflows/ci.yml:211-212, 253-267`). Há uma contradição sobre isso na seção 7.
- O hook do Gemini não funciona no Windows para o build por comp (`skill/reference/hooks.md:21`).

**Custo:**

| Item | Custo | Prova |
|---|---|---|
| detector | grátis, sem LLM nem chave | `README.md:29` |
| skill | usa o LLM do próprio harness | — |
| imagem | **OpenAI gpt-image-2 paga** → ponte do ChatGPT | `CLI-CONTRACT.md:698-701` |
| catálogo de mundos | API remota com telemetria → catálogo e sorteio locais | `README.md:234`; `CLAUDE.md:95-99` |
| **Pro** | regras fechadas e pagas, num binário à parte | `docs/RUNTIME-ENV.md:136-139` |
| "design health" | com login, envia contagens de achados ao servidor (plano grátis) → não fazer login e usar `DO_NOT_TRACK=1` | `docs/RUNTIME-ENV.md:108-116` |
| testes do mantenedor | gastam chaves de API (cerca de US$ 0,50–1,50 por varredura) | `CLAUDE.md:253` |

**Segurança:** os hooks rodam fora da aprovação do modelo e podem baixar o motor (`README.md:230`). O motor roda sem sandbox, com o ambiente e a rede do agente (`skill/reference/hooks.md:113`).

**Licença, o que pode ser copiado:**
- **Apache-2.0** em quase tudo (`LICENSE`, `Cargo.toml:12`, `package.json`).
- **Copiar ou adaptar** (inclusive traduzir os textos das regras) exige quatro coisas (`LICENSE:95-122`):
  - entregar uma cópia da licença;
  - marcar os arquivos alterados;
  - manter os avisos de autoria;
  - levar junto o conteúdo do `NOTICE.md`.
- **A marca "Impeccable" não é licenciada** (`LICENSE:139-142`), então a skill do estúdio não pode se chamar assim.
- **Exceções:**
  - `extension/walks/consent-rules.js` é **MPL-2.0** no arquivo inteiro (`NOTICE.md:29-33`): não copiar;
  - as fontes Albert Sans e Alumni Sans são **OFL 1.1** (`NOTICE.md:15-25`), e JetBrains Mono, em `ui/component-review/fonts/`, também é OFL, com a licença ao lado, mas fora do NOTICE;
  - `skill/reference/ios.md` e `android.md` são derivados de material **MIT** (`NOTICE.md:7-11`).
- **Contradição:** `plugin/.grok-plugin/plugin.json:11` declara `"license": "MIT"`, contra a Apache-2.0 do resto.
- **Avaliação** (não é conselho jurídico): números e ideias (limiares, pesos, processo) podem ser reimplementados no estúdio com texto próprio; copiar texto ou código pede o cumprimento acima.

---

## 6. Dados para o seletor

| Estilo/técnica | Família | Nichos/temas ideais | Gatilho de atenção | Custo | Tempo de produção | Motor | Pronto para usar? |
|---|---|---|---|---|---|---|---|
| F6 Seleção de mundo anti-padrão | O (sobre A–N) | todos; mais crítico em temas familiares e infantis, onde o prior creme/serifa/abajur atinge (`new-work.md:61`) | um primeiro quadro que é tese, não cabeçalho; "teste da memória" | baixo | médio (uma rodada de decisão) | processo (LLM) + sorteio local | adaptar: o processo está pronto; o catálogo e a API, não |
| F1 Movimento com propósito | N, D, E (+ O) | demo de produto, infográfico, tipografia cinética | um momento focal autoral; chegada exponencial | baixo | baixo | GSAP/CSS no HyperFrames | adaptar: mapear eases e retirar regras de UI |
| F2 Conferência de movimento | O (para D, E, N) | qualquer cena com transição | ausência de "solavanco" (salto, degrau, crossfade escuro) | médio | médio (port de cerca de 250 linhas) | Rust → portar para JS sobre `hf-seek` | não: o verbo é incompatível (provável); a lógica porta |
| F3 Detector anti-slop | O (para D, E, F, M, N) | títulos, cartões, listas, infográficos | quadro sem cara de IA (sem creme, roxo, glow, kicker) | baixo | baixo | binário (estático/URL) | parcial: rodar em instantâneo de quadro; desligar regras de página |
| F4 comp-diff (fidelidade) | O (para M, F, K, A; `reverse-any-video`) | réplica de estilo, storyboard aprovado, miniatura | fidelidade ao keyframe aprovado | baixo (só o diff) / alto (fluxo inteiro) | baixo / alto | binário | sim para o diff (não verificado em quadro de vídeo) |
| F5 Crítica + revisor final | O | conferência final de todo vídeo | rigor "premium": TIPO/MATERIAL/FUNDO | médio | médio | subagente LLM | adaptar a rubrica (Nielsen → critérios de vídeo) |
| F7 Texto sem tique | D + roteiro | curiosidades, legendas, títulos | frase específica, ritmo variado | baixo | baixo | revisão de texto | adaptar: falta a lista PT-BR |

---

## 7. Lacunas e dúvidas

1. **Nada foi rodado.** Ficaram sem teste prático:
   - a compatibilidade do `motion-capture` com GSAP e `hf-seek` (a hipótese é que não serve, por ler `getAnimations()`);
   - o `comp-diff` sobre quadros de vídeo;
   - o detector sobre o HTML de uma composição do HyperFrames;
   - o binário Windows na máquina de produção.
2. **Contradição sobre o Windows.**
   - `skill/scripts/impeccable.cmd:6-7` diz que o lançador foi "exercitado por parsing a seco e testes de string, **ainda não numa máquina Windows real**".
   - Mas o `ci.yml:253-267` tem o job `launcher-windows` em runner Windows. E `docs/PORTING-GUIDE.md:111` chama o CI de "a única execução Windows real".
   - Os goldens do oráculo foram gravados só no macOS (`PORTING-GUIDE.md:117`).
   - Conclusão: há um binário Windows assinado e testado em CI, mas o uso real no Windows não foi confirmado aqui.
3. **Regras aposentadas ainda anunciadas.** `layout-transition` e `image-hover-transform` foram retiradas do motor (`registry.rs:877-882`; `CLI-CONTRACT.md:360`). Mesmo assim, o `README.npm.md:69` ainda cita "layout property transitions", e o `extension/STORE_LISTING.md:38, 53` cita "hover image zoom" e "Layout-property animations".
4. **Licença do manifesto do Grok:** `plugin/.grok-plugin/plugin.json:11` diz MIT, e o resto do repositório diz Apache-2.0.
5. **Origem não verificada.** O `README.md:250` diz que o projeto "começou do frontend-design da Anthropic", mas o NOTICE não lista essa origem. Não dá para saber, sem a fonte original, se algum texto herdado ainda está lá.
6. **O "fosso pago".** O `CLAUDE.md:99` diz que o catálogo é "o fosso do serviço pago", e o `CLI-CONTRACT.md:726` chama o `font-index` de "paid moat". Mesmo assim, o `skill/scripts/data/font-index.json` está no repositório. Não é claro se ele está coberto pela Apache-2.0 como o resto; ele vem do catálogo do Google Fonts.
7. **Escala de px para vídeo:** o fator de cerca de 2,8× é estimativa minha. O material não trata de vídeo nem de leitura de legenda em celular.
8. **Limiares calibrados em sites.** Os números de glow, creme, hierarquia e tamanho vêm de corpus de sites (ex.: `rules.rs:2118-2122`). Não há calibração para quadros de vídeo comprimidos, como o YouTube. Seria preciso testar com vídeos do estúdio.
9. **Constantes de quebra de linha sem semântica confirmada:** `STRAGGLER_MAX_FILL` 0,3 e `HEADING_MIN_TAIL_RATIO` 0,35 (`crates/core/src/browser/line_breaks.rs:33, 50`).
10. **O `font-index` é amostra.** Li o esquema e uma amostra (1,1 MB). A precisão citada (42% top-1, 72% top-5) vem do `COMP-FIDELITY.md:57`; não foi medida aqui.
11. **Leitura por trechos.** O `live.md` e a maior parte do `crates/` foram lidos por trechos (seção 1). Pode haver regra de detalhe não citada nas partes não lidas, principalmente em `crates/core/src/browser/element_checks.rs` (13721 linhas) e `page_checks.rs` (10136 linhas).

---

## FALTOU LER

A leitura foi interrompida por ordem do coordenador. Esta lista diz exatamente o que não foi estudado, para outro agente continuar. Os caminhos partem da raiz do repositório.

**Prioridade alta** (deve ter regra de design ou de QA ainda não extraída):
1. `crates/core/src/browser/element_checks.rs` (13721 linhas) e `crates/core/src/browser/page_checks.rs` (10136 linhas; só li 2988-3010): a lógica de cada regra por elemento e por página.
2. `crates/core/src/browser/painted.rs`, `quality.rs` (fora dos trechos 2270-2430, 2855-2880 e 3120-3150), `driver.rs`, `visual.rs` (fora do cabeçalho), `line_breaks.rs`, `text_layers.rs`, `background.rs`, `hidden_mockup.rs` e `decorative_text.rs`.
3. `crates/core/src/checks/css_scan.rs`, `gradient_geometry.rs`, `hard_offset_shadow.rs`, `side_bar.rs`, `row_stripe.rs`, `text_context.rs`, `decorative_text.rs` e `measures.rs` (fora de 392-403, 435-455 e 1010-1090).
4. `crates/context/src/concept_seed.rs`, `roll_selection.rs`, `taste.rs`, `palette.rs`, `palette_data.rs` e `seed_text.rs`: o sorteio de direções e as paletas.
5. `crates/comp-verbs/src/build_phase.rs` (só li as constantes), `comp_spec.rs`, `font_match.rs`, `displacement.rs` e `crates/comp/src/hero.rs`, `font_fingerprint.rs`: os portões do build por comp.
6. `tests/fixtures/antipatterns/` (316 arquivos; só li `motion.html`, por amostra, e `cream-palette.html`): os casos de erro de cada regra, em duas colunas.
7. `tests/fixtures/motion/`: 11 dos 17 casos não lidos (`clipped-container`, `crossfade-overexposure`, `exit-panel`, `grid-gap`, `orphan-linger`, `paint-order-swap`, `playback-rate`, `playback-reverse`, `pseudo-twins`, `sibling-over` e `web-component`).
8. `browser-bundle/35-visual.js`, `15-snapshot.js`, `50-scan.js` e os outros 8 `.js`.

**Prioridade média:**
- `docs/CLI-CONTRACT.md`, fora dos trechos 1-260, 353-360, 476-553, 696-727, 2396-2493 e 3671-3700.
- Os 11 docs de que li só o título: `docs/AGENTS-ENGINE.md`, `BUNDLE-SIGNING.md`, `COMP-GATE-INTEGRITY.md`, `CURSOR-PLUGIN.md`, `DEVELOP.md`, `HARNESSES.md`, `PLAN-REVIEW.md`, `SECURITY-REVIEW.md`, `VSCODE-EXTENSION.md`, `adr-live-variant-mode.md` e `openai-plugin-submission.md`.
- Os docs lidos em parte: `docs/WINDOWS-SIGNING.md` (linhas 41 em diante), `PORTING-GUIDE.md` (1-63), `RUNTIME-ENV.md` (1-105 e 161 em diante) e o restante de `comp-fidelity-review-2026-08-17.json`.
- `skill/reference/live.md` (linhas 61-152 e 273-347 lidas só por trechos), o restante de `skill/reference/live-setup.md`, `skill/scripts/impeccable` (linhas 61-347), `skill/hermes-plugin/__init__.py` (61 em diante), `skill/scripts/live-browser.js` (tudo além do cabeçalho), `live-browser-dom.js`, `live-browser-ignores.js` e `live-browser-session.js`.
- `scripts/`: 45 arquivos (tudo menos `token-budget.json`), com destaque para `build.js` (o validador de prosa), `test-suites.mjs` e `build-font-index.mjs`.
- `demos/landing-demo/`: `DESIGN.md` (linhas 81 em diante), `index.html` e `classic/index.html` (linhas 26 em diante) e o restante de `DESIGN.json`.

**Prioridade baixa** (produto, build ou testes, com pouca chance de regra nova):
- O resto de `crates/`: `html`, `detect`, `browser` (fora de `motion.rs` 300-700), `live`, `hook`, `account`, `agents`, `mcp`, `skills`, `cli` (fora de `first_viewport.rs` 1-60), `wasm`, `bundle`, `foundations-scan`, `common` e `xtask`.
- `tests/`: `oracle/golden/` (1502), `oracle/DELTAS.md`, `oracle/vectors/`, `oracle/cases/` (22), `oracle/workspaces/`, `framework-fixtures/` (283), `fixtures/consent/`, `fixtures/overlays/` e os outros `fixtures/*`, todos os `*.test.mjs` (só li `motion-capture.test.mjs` 1-80), `skill-behavior/*` (fora do README 1-40), `skill-workflow/`, `live-e2e/`, `new-work-e2e/` e `lib/`.
- `extension/`: 59 arquivos (tudo menos `manifest.json`; `STORE_LISTING.md`, os cabeçalhos de `walks/consent-rules.js` e `walks/agent.js` e as fontes OFL foram só amostrados).
- `ui/component-review/`: 29 arquivos (só li 1-30 do `README.md`).
- `cli/bin/cli.js` (linhas 41 em diante) e 4 `package.json` de plataforma.
- `.github/`: `workflows/ci.yml` (fora de 200-275), `release-engine.yml`, `sheriff.yml`, `sync-generated-output.yml`, `actions/`, `ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`, `CODEOWNERS` e `dependabot.yml`.
- `.impeccable/design.json` e `.impeccable/surfaces/*.md`; os manifestos de hook `.codex/hooks.json`, `.agents/hooks.json`, `.cursor/hooks.json`, `.grok/hooks/*` e `.github/hooks/*`; `cursor-plugin/assets/icon.png`; `Cargo.lock`, `bun.lock`, `.gitattributes` e `.gitignore`.

**Não relido de propósito:** as cópias da skill em `plugin/`, `cursor-plugin/`, nas 21 pastas de harness e em `workspace/custom-skills`. Elas foram verificadas por hash e diff (seção 1.4) e contêm o release 4.12.1, mais antigo que o `skill/`.
