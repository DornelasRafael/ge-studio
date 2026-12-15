# Remotion

Use o projeto Remotion que já existe (não crie sistema novo). Só acrescente o personagem.

## Dependências: já instaladas na raiz (03/12/2026)
Ficam em `C:\GE_Studio\node_modules` (raiz `package.json`). O projeto do vídeo tem só `{ "private": true, "type": "module" }` e usa `npx --no-install remotion ...` — testado: renderiza igual, sem baixar nada. Não rode `npm install` no vídeo. Projeto fora do GE Studio: instale por projeto com as versões abaixo.

## Versões (fixas, sem --force)
Mesma versão do Remotion do projeto em `@remotion/three` (hoje 4.0.548). Validado em 03/12/2026:
```
@remotion/three 4.0.548 · three 0.180.0 · @react-three/fiber 9.8.2 · @react-three/drei 10.7.9 · @types/three 0.180.0 (dev)
react / react-dom 19.2.0
```
Antes de instalar num projeto com outras versões: `npm view @remotion/three@<versão do projeto> peerDependencies` e `npm view @react-three/fiber@9 peerDependencies` (React 19 → R3F 9 → drei 10). Peça o OK antes de instalar.

## Montar
1. Copie `templates/nucleo/personagem.js` para `src/nucleo/` e `templates/remotion/Character3D.tsx` para `src/`.
2. GLB em `public/` (cópia do modelo da biblioteca; não versionar no Git do projeto se for pesado).
3. Na composição:
```tsx
<ThreeCanvas width={W} height={H} camera={{ fov: 32, position: [0, 1.3, 6.5] }} onCreated={({ camera }) => camera.lookAt(0, 0.85, 0)}>
  <hemisphereLight args={[0xffffff, 0x444444, 1.2]} />
  <directionalLight position={[3, 6, 4]} intensity={2.2} />
  <Character3D modelo={staticFile("personagem.glb")} manifesto={manifesto} roteiro={contrato} inicio={0} />
</ThreeCanvas>
```
- A pose vem de `useCurrentFrame()/fps` (+ `inicio`); nada de `useFrame` com delta.
- `ThreeCanvas` segura o render até o `useGLTF` carregar (testado: nenhum quadro vazio).
- Exemplo completo (testado): `node scripts/montar_exemplo.mjs remotion <pasta vazia fora da skill>` → `npm install` → `remotion still`.

## Conferir (poucos quadros)
`npx remotion still src/index.ts <id> out/q66.png --frame=66 --gl=angle` — use **sempre `--gl=angle`** (sem ele também desenha, mas muda o resultado por GPU). Mesmo quadro duas vezes deu o mesmo sha256.
