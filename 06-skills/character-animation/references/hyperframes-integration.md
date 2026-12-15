# HyperFrames (three.js puro, sem React)

O HyperFrames 0.10.6 instalado manda o evento `hf-seek` com `e.detail.time` (o adaptador oficial `packages/core/src/runtime/adapters/three.ts` só despacha esse evento; não mexe no mixer). Carregamento pesado entra em `window.__hf.buildReady[...]`. Não instale R3F/Drei em projeto HyperFrames. O molde A do diretor-animacao já usa o mesmo protocolo: personagens podem entrar no motor dele importando o núcleo.

## Montar
1. Copie o GLB para `assets/` do projeto e o `personagem.json` (ou importe o JSON no `cena.js`).
2. `cena.js`:
```js
import { montarPersonagensHF } from "C:/GE_Studio/06-skills/character-animation/templates/hyperframes/personagem-hf.js";
montarPersonagensHF({ canvas: "#personagens", largura: 1080, altura: 1920, fundo: null,
  camera: { fov: 32, chaves: [{ t: 0, pos: [0, 1.3, 6.5], alvo: [0, 0.85, 0] }] },
  personagens: [{ modelo: "assets/personagem.glb", manifesto, roteiro: contrato, inicio: 0 }] });
```
3. Empacote (three embutido, nada da rede no render): `node scripts/empacotar.mjs cena.js <projeto>/assets/personagens.js iife`
4. `index.html`: `<canvas id="personagens" ... data-layout-ignore>` dentro do root com `data-duration`, e `<script src="assets/personagens.js">`. `fundo: null` = transparente para pôr sobre outras camadas.
- Exemplo completo (testado): `node scripts/montar_exemplo.mjs hyperframes <pasta vazia fora da skill>` → `snapshot`.

## Conferir
```
set HYPERFRAMES_NO_TELEMETRY=1 & set DO_NOT_TRACK=1
node "C:\GE_Studio\06-skills\hyperframes\scripts\plugin-cli.mjs" --cli-version 0.10.6 snapshot --at 2.2,0,2.2 --no-end
```
Os dois PNGs de 2,2 s devem ter o mesmo sha256 (testado em 03/12/2026: iguais).
