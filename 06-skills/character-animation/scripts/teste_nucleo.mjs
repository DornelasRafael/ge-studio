// Teste do núcleo sem navegador: carrega um GLB, aplica um roteiro e confere determinismo
// (o quadro N tem a mesma pose vindo do quadro 10, do 200 ou "a frio"), transição e expressões.
// Uso (empacotado com esbuild do molde, ver SKILL.md): node teste_nucleo.js <arquivo.glb> <personagem.json>
import { readFileSync } from "node:fs";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { criarPersonagem, normalizarRoteiro } from "../templates/nucleo/personagem.js";

const [, , glbPath, manPath] = process.argv;
const manifesto = JSON.parse(readFileSync(manPath, "utf8"));
const buf = readFileSync(glbPath);
const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);

const carregar = () => new Promise((ok, erro) => new GLTFLoader().parse(ab, "", ok, erro));
const roteiro = normalizarRoteiro({
  sequencia: [
    { animation: "idle", start: 0, duration: 1.5, loop: true },
    { animation: "wave", start: 1.5, duration: 2, transition: 0.4 },
    { animation: "walk", start: 3.5, duration: 2, loop: true, transition: 0.3, position: [0, 0, 0], to: [2, 0, 0], face_direction: true },
    { animation: "pausa", start: 5.5, duration: 0.5 },
    { animation: "thumbs_up", start: 6, duration: 1.5, transition: 0.3 },
  ],
  expressoes: [{ nome: "surprise", start: 1.6, duration: 1.2, transition: 0.2 }],
  articulacoes: [{ osso: "Head", rot: [0, 25, 0], start: 6, duration: 1.5 }],
});

const assinatura = (p) => {
  const v = [];
  p.raiz.traverse((o) => { if (o.isBone) v.push(...o.quaternion.toArray().map((x) => x.toFixed(5))); });
  p.raiz.traverse((o) => { if (o.morphTargetInfluences) v.push(...o.morphTargetInfluences.map((x) => x.toFixed(4))); });
  v.push(...p.raiz.position.toArray().map((x) => x.toFixed(4)), p.raiz.rotation.y.toFixed(4));
  return v.join(",");
};

const fps = 30;
const quadros = [0, 30, 50, 56, 60, 75, 110, 120, 160, 170, 185, 200, 210];
const gltfA = await carregar(); const A = criarPersonagem(gltfA, manifesto);
const gltfB = await carregar(); const B = criarPersonagem(gltfB, manifesto);
let falhas = 0;
for (const q of quadros) {
  // A: vem do quadro 10 para q ; B: vem do 200 para q ; C: personagem novo, direto em q
  A.poseEm(10 / fps, roteiro); A.poseEm(q / fps, roteiro);
  B.poseEm(200 / fps, roteiro); B.poseEm(q / fps, roteiro);
  const C = criarPersonagem(await carregar(), manifesto); C.poseEm(q / fps, roteiro);
  const a = assinatura(A), b = assinatura(B), c = assinatura(C);
  if (a !== b || a !== c) { falhas++; console.log(`quadro ${q}: DIFERENTE`); }
}
// transição: no meio da troca idle->wave a pose deve ser diferente das duas pontas
A.poseEm(1.49, roteiro); const p0 = assinatura(A);
A.poseEm(1.7, roteiro); const pm = assinatura(A);
A.poseEm(1.95, roteiro); const p1 = assinatura(A);
const transOk = p0 !== pm && pm !== p1;
// deslocamento: no meio do walk o x deve estar ~1
A.poseEm(4.5, roteiro); const x = A.raiz.position.x, rotY = A.raiz.rotation.y;
// expressão: surpresa ligada em 2.2 s e desligada em 0.5 s
A.poseEm(2.2, roteiro); const sOn = A.raiz.getObjectByProperty("isMesh", true) && maxMorph(A, "Surprised");
A.poseEm(0.5, roteiro); const sOff = maxMorph(A, "Surprised");
function maxMorph(p, n) { let m = 0; p.raiz.traverse((o) => { if (o.morphTargetDictionary && o.morphTargetDictionary[n] !== undefined) m = Math.max(m, o.morphTargetInfluences[o.morphTargetDictionary[n]]); }); return m; }

// fala: sem visema no robô, usamos o morph "Surprised" como boca (só para provar o caminho)
const Rf = normalizarRoteiro({ sequencia: [{ animation: "idle", start: 0, duration: 3, loop: true }],
  fala: { morph: "Surprised", palavras: [{ ini: 1.0, fim: 1.4 }, { ini: 1.6, fim: 2.0 }] } });
const boca = [0.5, 1.08, 1.2, 1.5, 1.75].map((t) => { A.poseEm(t, Rf); return +maxMorph(A, "Surprised").toFixed(2); });
console.log(JSON.stringify({ fala_boca_0_5_1_08_1_2_1_5_1_75: boca }));
console.log(JSON.stringify({
  clipes: A.clipes().length, morphs: A.morphs(),
  determinismo: falhas === 0 ? `ok (${quadros.length} quadros x 3 ordens)` : `FALHOU em ${falhas}`,
  transicao_suave: transOk, x_meio_caminhada: +x.toFixed(3), virou_para_direcao_graus: +(rotY * 180 / Math.PI).toFixed(1),
  expressao_surpresa: { ligada: +sOn.toFixed(3), desligada: +sOff.toFixed(3) },
}));
process.exit(falhas === 0 && transOk ? 0 : 1);
