// Teste dos recursos avançados do núcleo (sem navegador):
//  - clipesExtras vindos de OUTRO arquivo (ex.: FBX convertido em GLB) com o mesmo esqueleto
//  - camadas (movimento só em alguns ossos), loop: N, no_lugar, dois clones do mesmo modelo
// Uso: node teste_extras.js <personagem.glb> <personagem.json> <movimentos.glb> <nomeDoClipeWaveNoArquivoExtra>
import { readFileSync } from "node:fs";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { criarPersonagem, normalizarRoteiro, ossosAbaixo } from "../templates/nucleo/personagem.js";

const [, , glb, man, extraGlb, nomeWaveExtra] = process.argv;
const manifesto = JSON.parse(readFileSync(man, "utf8"));
const ler = (p) => { const b = readFileSync(p); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };
const carregar = (p) => new Promise((ok, erro) => new GLTFLoader().parse(ler(p), "", ok, erro));
const ossos = (p) => { const v = {}; p.raiz.traverse((o) => { if (o.isBone) v[o.name] = o.quaternion.toArray(); }); return v; };
const mundo = (p) => { p.raiz.updateMatrixWorld(true); const v = {}; p.raiz.traverse((o) => { if (o.isBone) { const w = o.getWorldPosition(o.position.clone()); v[o.name] = w.toArray(); } }); return v; };
const difPos = (a, b) => Math.max(...Object.keys(a).filter((k) => b[k]).map((k) => Math.hypot(a[k][0] - b[k][0], a[k][1] - b[k][1], a[k][2] - b[k][2])));
const dif = (a, b) => Math.max(...Object.keys(a).filter((k) => b[k]).map((k) => Math.max(...a[k].map((x, i) => Math.abs(Math.abs(x) - Math.abs(b[k][i]))))));
const r = {};

// 1) clipe extra (outro arquivo) x clipe nativo, mesmo instante
const extra = await carregar(extraGlb);
const man2 = { ...manifesto, movimentos: { ...manifesto.movimentos, wave_extra: { clipe: nomeWaveExtra } } };
const A = criarPersonagem(await carregar(glb), man2, { clipesExtras: extra.animations });
const B = criarPersonagem(await carregar(glb), manifesto);
let maior = 0;
for (const t of [0.2, 0.6, 1.0, 1.4]) {
  A.poseEm(t, [{ animation: "wave_extra", start: 0, duration: 2 }]);
  B.poseEm(t, [{ animation: "wave", start: 0, duration: 2 }]);
  maior = Math.max(maior, difPos(mundo(A), mundo(B)));
}
// distância máxima entre as juntas (em unidades do modelo) dividida pela altura: < 1% = igual na tela
r.clipe_extra_vs_nativo_dif_pct_altura = +(100 * maior / 4.6).toFixed(3);

// 2) camada: acenar só com o braço direito enquanto anda
const braco = ossosAbaixo(B.raiz, "Shoulder.R");
const Rc = normalizarRoteiro({ sequencia: [{ animation: "walk", start: 0, duration: 3, loop: true }],
  camadas: [{ animation: "wave", start: 0.5, duration: 2, ossos: braco, transition: 0.2 }] });
B.poseEm(1.2, Rc); const comCamada = ossos(B);
B.poseEm(1.2, [{ animation: "walk", start: 0, duration: 3, loop: true }]); const soAndar = ossos(B);
const mudou = Object.keys(comCamada).filter((k) => Math.max(...comCamada[k].map((x, i) => Math.abs(x - soAndar[k][i]))) > 1e-4);
r.camada_ossos_alterados = mudou.length; r.camada_so_no_braco = mudou.every((k) => braco.includes(k));

// 3) loop: 2 -> depois de 2 voltas segura o último quadro
const dur = B.clipes().includes("Yes") ? 1.667 : 1;
const Rl = [{ animation: "nod_yes", start: 0, duration: 10, loop: 2 }];
B.poseEm(dur * 2 + 0.5, Rl); const p1 = JSON.stringify(ossos(B));
B.poseEm(dur * 2 + 2.0, Rl); const p2 = JSON.stringify(ossos(B));
B.poseEm(dur * 0.5, Rl); const p3 = JSON.stringify(ossos(B));
r.loop2_segura_no_fim = p1 === p2 && p1 !== p3;

// 4) no_lugar: quadril sem deslocar em X/Z
const manNL = { ...manifesto, movimentos: { ...manifesto.movimentos, run: { clipe: "Running", no_lugar: true } } };
const C = criarPersonagem(await carregar(glb), manNL);
const xs = [0, 0.3, 0.6, 0.9].map((t) => { C.poseEm(t, [{ animation: "run", start: 0, duration: 2, loop: true }]); const h = C.raiz.getObjectByName("Hips"); return [h.position.x, h.position.z]; });
r.no_lugar_variacao_xz = +Math.max(...xs.map((p) => Math.hypot(p[0] - xs[0][0], p[1] - xs[0][1]))).toFixed(5);

// 5) dois clones do mesmo gltf, com roteiros diferentes, não interferem
const g = await carregar(glb);
const D1 = criarPersonagem(g, manifesto, { clonar: true }), D2 = criarPersonagem(g, manifesto, { clonar: true });
D1.poseEm(1.0, [{ animation: "wave", start: 0, duration: 2 }]);
D2.poseEm(1.0, [{ animation: "dance", start: 0, duration: 2, loop: true }]);
const d1a = JSON.stringify(ossos(D1));
D2.poseEm(0.3, [{ animation: "jump", start: 0, duration: 2 }]);
r.clones_independentes = d1a === JSON.stringify(ossos(D1)) && D1.raiz !== D2.raiz;

console.log(JSON.stringify(r));
const ok = r.clipe_extra_vs_nativo_dif_pct_altura < 1 && r.camada_so_no_braco && r.camada_ossos_alterados > 0 && r.loop2_segura_no_fim && r.no_lugar_variacao_xz < 1e-4 && r.clones_independentes;
process.exit(ok ? 0 : 1);
