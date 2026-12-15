// Teste do sem_giro (manifesto): mede o ângulo da linha do quadril, dos ombros e da cabeça no Idle, com e sem a correção.
// Uso: node scripts/teste_giro.mjs <glb com esqueleto> <glb com clipes> <personagem.json>  (esperado com sem_giro: quadril 0, ombros até ±10, cabeça até ~±20)
import { readFileSync } from "node:fs";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { criarPersonagem, normalizarRoteiro } from "../templates/nucleo/personagem.js";
const ld = (p) => { const b = readFileSync(p); return new Promise((ok, e) => new GLTFLoader().parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength), "", ok, e)); };
const [g, x1] = await Promise.all([ld(process.argv[2]), ld(process.argv[3])]);
const man = JSON.parse(readFileSync(process.argv[4], "utf8"));
const yaw = (o, raiz) => { const r = raiz || o; const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), d = new THREE.Vector3();
  r.getObjectByName("LeftUpLeg").getWorldPosition(a); r.getObjectByName("RightUpLeg").getWorldPosition(b);
  r.getObjectByName("LeftShoulder").getWorldPosition(c); r.getObjectByName("RightShoulder").getWorldPosition(d);
  const q = Math.round(Math.atan2(a.z - b.z, a.x - b.x) * 180 / Math.PI), o2 = Math.round(Math.atan2(c.z - d.z, c.x - d.x) * 180 / Math.PI); const h = new THREE.Vector3(), f = new THREE.Vector3(); r.getObjectByName("Head").getWorldPosition(h); r.getObjectByName("headfront").getWorldPosition(f);
  return [q, o2, Math.round(Math.atan2(f.x - h.x, f.z - h.z) * 180 / Math.PI)]; };
for (const sg of [false, true]) {
  const a = criarPersonagem(g, { ...man, sem_giro: sg }, { clonar: true, clipesExtras: x1.animations });
  const hips = a.raiz.getObjectByName("Hips"), pai = hips.parent;
  a.poseEm(0, normalizarRoteiro({ sequencia: [{ animation: "repouso", start: 0, duration: 9 }] }));
  const rep = yaw(hips, a.raiz);
  const out = [];
  for (const t of [0, 1, 2, 3]) { a.poseEm(t, normalizarRoteiro({ sequencia: [{ animation: "idle", start: 0, duration: 9, loop: true }] })); out.push(yaw(hips, a.raiz)); }
  const qp = new THREE.Quaternion(); pai.getWorldQuaternion(qp);
  console.log(JSON.stringify({ sem_giro: sg, pai: pai.name, pai_q: qp.toArray().map((v) => +v.toFixed(3)), repouso_yaw: rep, idle_yaw: out }));
}
