# Contrato do molde A (cartoon 3D com nanquim) — construção em 01/12/2026

Este é o combinado entre os 3 agentes que constroem o molde e o coordenador (Claude principal). **Cada arquivo tem um dono
só.** Ninguém edita arquivo de outro dono. Para mudar uma interface, mande mensagem ao coordenador (SendMessage para `main`)
e espere a resposta.

## O que é o estilo A
Shorts verticais 1080×1920 a 30 qps, com estas marcas:
- **Personagens:** 2D chapados ("cartões" desenhados em Canvas2D, contorno ameixa), iluminados pela cena.
- **Mundo:** 3D com **linha de nanquim** nas bordas.
- **Cor e luz:**
  - saturadas, par laranja × azul;
  - sombra azul fria (~0,5× a luz), violeta no pôr do sol;
  - **nenhum preto puro**: ponto de preto quente ≈ (35,19,20).
- **Profundidade:** fundo desfocado só em close e plano médio.
- **Câmera sempre se movendo:**
  - deslize suave de 18–40 quadros; corte seco se o reenquadre passa de ½ largura ou de 40 % de zoom;
  - avanço lento de 0,15–0,35 %/quadro nos planos parados;
  - tranco de 7 quadros nos impactos.
- **Legenda:** branca, grossa, contorno preto, **uma palavra por vez**, ~74 % da altura.
- **Roteiro:** paradoxo no quadro 0 → escalada → **"Sabe por quê?"** (a luz vira azul-noite) → explicação com comparação do
  dia a dia → fecho irônico.

**Fontes dos números:** relatórios em `C:\GE_Studio\03-pesquisa\estudos-animacao\relatorios\` 01 (regras medidas), 02 (o
código MIT) e 04 (o kit do Fabiano: só números e ideias, sem copiar código, porque o kit não tem licença).

## Código-base e licença
- `src/nucleo/*.ts` são cópias do **claude-animated-shorts (MIT, © 2026 Mr omi)**: ink, lensblur, grade, shade, lights,
  cardshade, paint, build e toon. Manter `LICENSE-claude-animated-shorts-MIT.txt` junto e o aviso no topo dos arquivos
  derivados.
- `src/referencia-ponte/` (story, cast, world e Bridge.tsx) é o exemplo original da ponte, **só para consulta**. Copie dele as
  funções genéricas de câmera e de elenco para os seus arquivos.
- O código original de referência está em `%USERPROFILE%\Downloads\estudos\MC agente e dicas\claude-animated-shorts-main\`.
- **Proibido copiar código** do kit do Fabiano, do kit-video-3d (WillianIA), do cartoon-short-kit/ReachMora e do OpenMontage
  (AGPL). Deles, só números e ideias.

## Onde fica cada coisa
- **Molde (genérico, reaproveitável):** `C:\GE_Studio\06-skills\diretor-animacao\moldes\a-cartoon-3d\`
- **Projeto do teste:** o vídeo de teste sobre café (não vem nesta cópia; o exemplo mínimo do molde fica em `moldes/a-cartoon-3d/exemplo/`).
  É um projeto HyperFrames: `index.html`, `compositions/`, `assets/`.

| Arquivo | Dono | O que é |
|---|---|---|
| `moldes/a-cartoon-3d/package.json`, `build.mjs` | **MOTOR (Opus)** | Dependências fixadas (three, postprocessing, esbuild) e o empacotador: junta `src/` do molde + `video/` do projeto em `<projeto>/assets/motor.js` |
| `moldes/a-cartoon-3d/src/host.ts` | MOTOR | Hospedeiro HyperFrames: renderer, composer (RenderPass → InkPass → lente → bloom → tone map Neutral → grade), `hf-seek` → `renderFrame(f)` puro e determinístico, 1080×1920, `window.__hf.buildReady` |
| `moldes/a-cartoon-3d/src/camera.ts` | MOTOR | Gramática de câmera genérica (glide, push, dolly, zoom, kick, camAt, dofAt, focusAt), tirada de `referencia-ponte/story.ts` |
| `moldes/a-cartoon-3d/src/elenco-base.ts` | MOTOR | Sistema de cartões genérico (Pool, Actor, luz 2D, piscada, sombra de contato), tirado de `referencia-ponte/cast.ts` |
| `moldes/a-cartoon-3d/src/legenda.ts` | MOTOR | Legenda palavra a palavra lida de `palavras.json` |
| `moldes/a-cartoon-3d/src/nucleo/*.ts` | MOTOR | Só ajustes mínimos de porte (tirar Remotion/`staticFile`), sem mudar o visual |
| `<projeto>/index.html`, `compositions/`, `hyperframes.json`, `package.json` | MOTOR | Composição HyperFrames: canvas do motor + camada de legenda + `<audio id>` da mixagem |
| `moldes/a-cartoon-3d/LEIA.md` | MOTOR | Como usar o molde num projeto novo (passo a passo) |
| `<projeto>/video/mundo.ts` | **MUNDO (Sonnet)** | Os cenários do café (lista abaixo), com âncoras nomeadas |
| `<projeto>/video/elenco.ts` | MUNDO | Os personagens do café e o que cada um faz em cada cena (figurinos `Outfit` do `toon.ts`, jacu desenhado em Canvas2D) |
| `<projeto>/video/ANCORAS.md` | MUNDO | Lista das âncoras (nome → posição e alvo sugerido de câmera) para a história usar |
| `moldes/a-cartoon-3d/audio/*.py` | **SOM (Sonnet)** | Adaptar os scripts MIT: trilha e efeitos sintetizados e a mixagem |
| `moldes/a-cartoon-3d/qa/*.py` | SOM | QA do MP4: régua de publicação (Shorts/Reels) + metas do estilo A, com PASSA/FALHA |
| `<projeto>/audio/cues.json` | SOM | Cues do vídeo do café (gerados a partir de `historia.json` + `palavras.json`) |
| `<projeto>/video/historia.ts` e `historia.json` | **COORDENADOR** | Planos, tempos ancorados nas palavras, câmera, luz por plano |
| `<projeto>/pecas/narracao.wav`, `pecas/palavras.json`, `roteiro.txt` | COORDENADOR | Narração VoxCPM2 e o tempo de cada palavra (Whisper local) |

## Interfaces (os pontos de encaixe)

### 1. Mundo (`video/mundo.ts`)
```ts
export function construirMundo(cena: THREE.Scene): Mundo
export interface Mundo {
  raiz: THREE.Object3D;
  ancoras: Record<string, { pos: [number,number,number]; alvo: [number,number,number] }>;
  atualizar(t: number): void;   // t em segundos; função PURA do tempo (sem relógio, sem Math.random sem semente)
  luzDe?(cenaId: string): "dia" | "dourado" | "noite";
}
```

### 2. Elenco (`video/elenco.ts`)
```ts
export function criarElenco(cena: THREE.Scene, mundo: Mundo): Elenco
export interface Elenco {
  // u = progresso 0..1 dentro da cena; t = tempo absoluto. Posiciona e anima os atores visíveis nessa cena.
  atualizar(cenaId: string, u: number, t: number, cam: THREE.Camera): void;
}
```

### 3. História (`video/historia.ts`, do coordenador)
```ts
export const HISTORIA: { fps: 30; duracao: number; planos: Plano[] }
export interface Plano {
  cena: string; ini: number; fim: number; luz: "dia"|"dourado"|"noite";
  cam: { de: Chave; para: Chave; tipo: "glide"|"push"|"dolly"|"corte" };
  kicks?: number[];
}
export interface Chave { ancora: string; deslocamento?: [number,number,number]; fov?: number }
```

### Importações (o MOTOR configura no `build.mjs`)
- `import * as THREE from "three"` e `import { ... } from "postprocessing"`: empacotados no `motor.js`, sem rede.
- `@nucleo/<arquivo>` → `moldes/a-cartoon-3d/src/nucleo/<arquivo>.ts` (ex.: `import { rng, grassHD } from "@nucleo/paint"`).
- `@molde/<arquivo>` → `moldes/a-cartoon-3d/src/<arquivo>.ts` (ex.: `@molde/camera`, `@molde/elenco-base`).
- `@video/<arquivo>` → `<projeto>/video/<arquivo>.ts`.
- **Comando de build:** `node "C:\GE_Studio\06-skills\diretor-animacao\moldes\a-cartoon-3d\build.mjs" --projeto <pasta do projeto>`.
- **Stills para conferir:** o MOTOR documenta no `LEIA.md` como tirar quadros de um instante (ex.: `npx hyperframes snapshot`).

### 4. Hospedeiro
`renderFrame(f)` calcula `t = f/30`, acha o plano, chama `mundo.atualizar(t)`, `elenco.atualizar(cena, u, t, cam)`, posiciona
a câmera e roda o composer. Nada depende do quadro anterior.

## As cenas do café (o MUNDO constrói; o coordenador decide os tempos)

| id | O que aparece |
|---|---|
| `jacu-galho` | Close de um galho de café com cachos de cerejas **vermelhas** e algumas verdes. O jacu (ave grande, marrom-escura, papo vermelho, cauda longa) bica uma cereja madura. Perto, no chão, 3 ou 4 bolinhas marrons de "cocô com grãos" (cartunesco, nada nojento) |
| `fazenda` | Morro com fileiras de pés de café, casa de fazenda colonial (parede branca, telhado de barro), mata atlântica ao fundo, céu dourado. Um saquinho de café com etiqueta "R$ 1.500/kg" num caixote em primeiro plano |
| `cereja-corte` | Inserto: uma cereja de café grande cortada ao meio mostrando **2 sementes** claras dentro |
| `pe-cresce` | Muda que cresce até virar pé de café (escala animada pela cena) ao lado de um agricultor esperando de braços cruzados, mais um pacotinho de café de 500 g ao lado do pé adulto |
| `terreiro` | Pátio de secagem (cimento claro) coberto de cerejas espalhadas, que escurecem do vermelho ao marrom; um trabalhador com rodo; sol forte; ao fim, um punhado de grãos **verdes** |
| `torrador` | Torrador de tambor (metal, funil em cima, chama embaixo, chaminé com fumaça). Os grãos giram e mudam de cor verde → amarelo → marrom, com pipocos (partículas) no "estala igual pipoca" |
| `mata-noite` | Mata à noite, luz azul-noite, o jacu num galho, olho brilhando (para o "Sabe por quê?") |
| `jacu-escolhe` | O jacu ignorando cerejas verdes e pegando só as vermelhas |
| `bolo` | Mesa de cozinha com um bolo fatiado; um personagem pega a fatia mais bonita (a comparação do dia a dia) |
| `cata` | Trabalhador agachado catando grãos à mão no chão da mata, com um balde |
| `mapa` | Mapa do Brasil chapado sobre a mesa, com uma pilha de sacas de café que cresce e o número "40%" |
| `fecho` | O jacu de perfil, orgulhoso, mostrando a pena; atrás, na parede, um diploma emoldurado vazio |

## Regras para todos
- **Determinismo:** tudo é função de `t`/`f`. Sem `Date.now()`, sem `performance.now()`, sem `Math.random()` sem semente
  (use `rng(seed)` de `nucleo/paint.ts`). Os quadros podem ser renderizados fora de ordem.
- **Escala de pixel:** todo parâmetro em pixel vale a 1080×1920 e é multiplicado por altura/1920, como no original.
- **Sem rede durante o render:** tudo local em `assets/`.
- **Nada pago:**
  - voz VoxCPM2 local;
  - nada de ElevenLabs, nada de imagem gerada;
  - todo cenário e personagem é feito por código.
- Escreva em português do Brasil nos comentários e nos documentos.
- Não rode `git` (o coordenador faz o commit).
