# Molde A: cartoon 3D com nanquim (HyperFrames + three.js)

Este molde faz o motor do claude-animated-shorts (MIT, © 2026 Mr omi) rodar dentro do HyperFrames. O HyperFrames renderiza o HTML quadro a quadro.
Quem divide os arquivos entre os donos é o `CONTRATO.md`.

## Peças
| Arquivo | O que faz |
|---|---|
| `package.json` | Versões travadas: three 0.180.0, postprocessing 6.37.8 (o grade.ts pede 6.37, que aceita three abaixo de 0.181), esbuild 0.28.2 e @fontsource/montserrat 5.2.8 (OFL) |
| `build.mjs` | Junta `src/` com `<projeto>/video/*.ts` em `<projeto>/assets/motor.js` (IIFE, sem rede). Também prepara o projeto (veja abaixo) |
| `src/host.ts` | Hospedeiro: renderer de 1080×1920, cadeia de pós, luz, `hf-seek` e `buildReady`. Também exporta os **tipos do contrato** |
| `src/camera.ts` | Gramática de câmera e o que cada tipo de plano faz |
| `src/elenco-base.ts` | Cartões: `Pool`, `Actor`, `Fx`, `Palco`, `pessoa()`, `cartao()`, `sombraContato()`, `lidAt()`, `viewOf()`, `LEAD` |
| `src/legenda.ts` | Gera `compositions/legenda.html` a partir de `palavras.json` |
| `src/nucleo/*.ts` | Cópias MIT. A única mudança de porte foi o `D0` local no build.ts (6 m): passe o `y` em `house()` |
| `exemplo/` | Projeto de teste de 3 s com as 4 luzes, mais stills em `exemplo/stills/` |

## Projeto novo, passo a passo
1. Instale as dependências do molde uma vez por máquina: `cd "C:\GE_Studio\06-skills\diretor-animacao\moldes\a-cartoon-3d"`, depois `npm ci`. O `node_modules` não vai para o git.
2. Crie a pasta `C:\GE_Studio\01-projetos\<nome>\` e rode `node "<molde>\build.mjs" --projeto "<pasta>"`.
   - Na primeira vez ele cria `index.html`, `hyperframes.json`, `package.json` e `meta.json`.
   - Ele nunca sobrescreve um arquivo que já existe.
3. Escreva os três arquivos do vídeo:
   - `video/mundo.ts`: `construirMundo(cena)`;
   - `video/elenco.ts`: `criarElenco(cena, mundo)`;
   - `video/historia.ts`: `HISTORIA`.
   Para os tipos, use `import type { Mundo, Elenco, Historia } from "@molde/host"`. Os imports `three`, `three/examples/jsm/...` e `postprocessing` vêm do node_modules do molde.
4. Ponha as palavras em `pecas/palavras.json`. Os formatos aceitos são `[{palavra, ini, fim}]` ou o do Whisper, `{text|word, start, end}`.
5. A mixagem vai em `assets/mix.wav`. Se ela faltar, o build cria um silêncio PROVISÓRIO e avisa a cada build.
6. Rode o build de novo depois de qualquer mudança em `video/` ou em `palavras.json`.

**O que cada build faz:**
- gera `assets/motor.js`;
- grava `HISTORIA.duracao` no `data-duration` da raiz, da legenda e do áudio;
- gera `compositions/legenda.html`;
- copia a fonte para `assets/fonts/`.

## Regras do mundo e do elenco (o hospedeiro depende delas)
- **A luz é toda do hospedeiro:** sol único com sombra, hemisfério, céu, névoa e disco do sol no dourado.
  - O mundo **não** cria DirectionalLight, céu nem névoa.
  - Os materiais do mundo usam `lam()`/`twoTone()`.
  - Nuvens e outros elementos de cenário podem ficar no mundo.
- **Nanquim:** sprites, cartões, efeitos e o que não grava profundidade ficam na camada `NOINK`. O `noInkFallback` roda a cada quadro como rede de segurança.
- **Visibilidade por cena (opcional):** um filho de `mundo.raiz` cujo `name` é o id de uma cena só aparece nos planos dessa cena.
- **Determinismo:** use só `t`/`u` e `rng(seed)`. Os quadros podem sair fora de ordem.
- **Texto em canvas:** use a fonte `FONTE` de `@molde/host` (`"Montserrat Studio"`, pesos 700 e 900). Ela já está carregada antes de `construirMundo`.

## Câmera (`video/historia.ts`)
**Chave:**
- `{ ancora, deslocamento?, fov?, roll?, alvoDesloc? }`;
- `deslocamento` soma na **posição** da câmera, em metros e nos eixos do mundo; o alvo continua o da âncora.

**Tipos de plano (todo trecho parado avança 0,25 %/q; o ritmo muda com `cam.ritmo`):**

| tipo | o que faz |
|---|---|
| `push` | Segura `de` e avança. Se `para` for diferente, vai de `de` a `para` em ritmo constante |
| `dolly` | Viagem linear de `de` a `para` no plano inteiro, com bordas suaves de 6 q |
| `glide` | Segura `de`, faz um deslize smootherstep de `cam.dur` q (18–40, padrão 24) centrado em `cam.em` (s absolutos; padrão: o meio do plano) e segura `para` |
| `corte` | Mostra `de` até `cam.em` (padrão: o meio do plano), depois corte seco para `para` |

- **Deslize grande demais:** um glide que reenquadra mais de ½ largura ou mais de 40 % de zoom vira corte e gera `console.warn`.
- **Trancos:** `kicks: [s absolutos]` dá um tranco de 7 quadros.
- **Desfoque:** automático pelo enquadramento: close 14 px, médio 11 px, aberto nítido. Para forçar, use `cam.desfoque`.
- **Transição de luz:** o padrão é troca seca no corte. Com `transicaoLuz: s`, a luz vem em rampa a partir da luz do plano anterior.

## Onde ficam a luz e o grade
- **Dia e dourado:** `src/nucleo/lights.ts` (`LIGHTS`, `LOOK`) e `src/nucleo/grade.ts` (`GRADE_DAY2`, `GRADE_GOLDEN2`).
- **Noite (nova):** `NOITE`, `LOOK_NOITE` e `GRADE_NOITE` no topo de `src/host.ts`.
  - lua #a9c2ff a 1,5;
  - sombra azul-violeta ~0,5× a luz;
  - céu índigo.
- **Dourado do estúdio:** `DOURADO` em `src/host.ts` substitui a contraluz baixa da ponte. Sol de fim de tarde a 25° vindo de 3/4 pela lateral, chave quente e clara, sombra azul-violeta ~0,5× a luz, névoa dourada clara.
- **Verde do dia:** `LOOK_DIA` (saturação do mundo 0,96) e o filtro de verde no acabamento (`VERDE`: dia 1, dourado 0,6, noite 0). Ele desatura e esquenta os verdes-limão rumo a verde-oliva claro. Medido: saturação média ~0,43–0,48 nos quadros de dia.
- **Mapa luz → presets:** `PRESETS` em `src/host.ts`.
- **Piso de preto:** `PisoPretoEffect` em `host.ts` é o último passe. Ele leva o preto ao ponto quente (35,19,20) e nunca deixa preto puro. Medido nos stills: o pixel mais escuro é (35,19,20).
- **Legenda:** constantes `LEGENDA` em `src/legenda.ts`.
  - Centro a 74 %, 80 px, Montserrat 900.
  - Contorno #231314, pulinho de 1,12 → 1 em 0,08 s.
  - **Conflito:** a regra do HyperFrames pede a borda de baixo acima de y 1248. Para obedecer a ela, mude `y` para ~0,63.

## Comandos (dentro da pasta do projeto; sempre sem telemetria)
```bat
set HYPERFRAMES_NO_TELEMETRY=1
set DO_NOT_TRACK=1
set L="C:\GE_Studio\06-skills\hyperframes\scripts\plugin-cli.mjs"
node "<molde>\build.mjs" --projeto .
node %L% --cli-version 0.10.6 lint
node %L% --cli-version 0.10.6 snapshot --at 1,5,9 --no-end
node %L% --cli-version 0.10.6 render --quality draft --workers 2 -o out\<projeto>-rascunho-v1.mp4
node %L% --cli-version 0.10.6 render --quality delivery --workers 2 -o out\<projeto>-v1.mp4
```
- **Stills:** os PNGs saem em `.hyperframes\artifacts\snapshots\<id>\`, junto com uma folha de contato.
- **Prova de determinismo:** rode `snapshot --at 1.8,0,1.8`. Os dois PNGs de 1,8 s têm de ter o mesmo sha256, e o resultado também tem de bater com o de outra execução.
- **Rascunho e final:** sempre o rascunho primeiro, depois o OK da pessoa, depois o final (regra do `CLAUDE.md` do estúdio). Não rode `events`, `auth`, `publish`, `cloud` nem `lambda` (LOCAL_GPT).

**Tempo medido nesta máquina** (RTX 4050, 1 worker, captura por screenshot com GPU de hardware):
- 0,36 s por quadro;
- um vídeo de 60 s leva ~11 min com 1 worker.

**Limite de workers:** cada worker tem o seu mapa de sombra de 4096² e os seus buffers MSAA HalfFloat. Com 4 GB de VRAM, use no máximo 2–3 workers. Na máquina AMD, meça antes.

## Avisos
- O `lint` avisa `timeline_track_too_dense` na legenda (um clip por palavra). É esperado.
- Os erros de `Math.random`/`performance.now`/`requestAnimationFrame` das bibliotecas são neutralizados no `motor.js`: semente fixa, relógio em 0 e rAF inerte.
- O GSAP vem da URL `cdn.jsdelivr.net/npm/gsap@3.15.0`, que o HyperFrames serve do próprio pacote (sem rede no render). Não troque a versão.
- Rodar o HyperFrames no `exemplo/` cria `.hyperframes/` e `renders/`. Não suba essas pastas para o git.
