// Derivado de claude-animated-shorts (MIT, (c) 2026 Mr omi). Ver LICENSE-claude-animated-shorts-MIT.txt
// Sistema genérico de personagens-cartão (tirado de referencia-ponte/cast.ts + world.ts, sem os papéis da ponte).
// Cada quadro, cada personagem pede um DESENHO (uma chave + uma função de desenho no espaço 600 × 1000 do toon.ts);
// o Pool guarda um canvas por desenho distinto. Os personagens são cartões que só giram no eixo vertical para a câmera,
// iluminados pelo cardShade (tinta da luz, piso claro na sombra, gradiente lateral para o sol, aro dourado no
// dourado). Quem fica de pé ganha sombra de contato multiplicativa (e de dia uma "cauda" para longe do sol).
// Cartões, efeitos e sombras ficam na camada NOINK: o nanquim do mundo nunca contorna os quadriláteros deles.
//
// Uso típico no video/elenco.ts (o MUNDO):
//   const palco = new Palco(cena);
//   atualizar(cenaId, u, t, cam) {
//     const st = novoStage(), ci = camInfo(cam);
//     st.places.push(pessoa(ci, { i: 1, o: AGRICULTOR, okey: "agri" }, x, y, z, { side: false, mirror: false },
//                           { mode: "stand", expr: "neutral", blink: lidAt(t, 1) }, {}));
//     sombraContato(st, x, y, z);
//     palco.montar(st, cam);          // posiciona, recorta pelo enquadramento, desenha os canvases e liga as texturas
//   }
// O hospedeiro chama definirLuzDoQuadro(sol, luz) antes de elenco.atualizar: o sol é o do plano (congelado por plano).
import * as THREE from "three";
import { Pen, bodyFront, bodySide, fxShadow, fxContact, Outfit, FrontOpts, SideOpts } from "./nucleo/toon";
import { NOINK } from "./nucleo/ink";
import { cardShade, blobMaterial, CARD_K } from "./nucleo/cardshade";
import { FPS, LuzNome } from "./camera";

// ---------------- pool de canvases ----------------
type Entry = { cv: HTMLCanvasElement; tex: THREE.CanvasTexture; w: number; h: number };
export type Req = { key: string; w: number; h: number; k: number; draw: (p: Pen) => void; tex?: THREE.CanvasTexture };
const makeEntry = (w: number, h: number): Entry => {
  const cv = document.createElement("canvas");
  cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return { cv, tex, w, h };
};
/** um canvas por desenho distinto; o conteúdo depende só da chave (determinístico em qualquer ordem de quadros) */
export class Pool {
  private live = new Map<string, Entry>();
  private free: Entry[] = [];
  private reqs: Req[] = [];
  req(key: string, w: number, h: number, k: number, draw: (p: Pen) => void) {
    const r: Req = { key: `${w}x${h}|${key}`, w, h, k, draw };
    this.reqs.push(r);
    return r;
  }
  flush() {
    const want = new Map<string, Req[]>();
    for (const r of this.reqs) { const l = want.get(r.key); if (l) l.push(r); else want.set(r.key, [r]); }
    for (const [key, e] of this.live) if (!want.has(key)) { this.live.delete(key); this.free.push(e); }
    for (const [key, rs] of want) {
      let e = this.live.get(key);
      if (!e) {
        const r = rs[0], i = this.free.findIndex((x) => x.w === r.w && x.h === r.h);
        e = i >= 0 ? this.free.splice(i, 1)[0] : makeEntry(r.w, r.h);
        const g = e.cv.getContext("2d")!;
        g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, e.w, e.h); g.setTransform(r.k, 0, 0, r.k, 0, 0);
        r.draw(new Pen(g));
        e.tex.needsUpdate = true;
        this.live.set(key, e);
      }
      for (const r of rs) r.tex = e.tex;
    }
    this.reqs = [];
  }
}

// ---------------- malhas dos cartões ----------------
const blank = (() => { const c = document.createElement("canvas"); c.width = c.height = 2; return new THREE.CanvasTexture(c); })();
/** metros por unidade de desenho: 1000 unidades = 2,16 m */
export const SU = 0.00216;
/** cartão do corpo: 600 × 1000 unidades, sola (y = 975) na origem */
export const BODY = (() => { const g = new THREE.PlaneGeometry(600 * SU, 1000 * SU); g.translate(0, (975 - 500) * SU, 0); return g; })();
const CARD = new THREE.PlaneGeometry(1, 1);

/** personagem chapado iluminado (cardShade): recebe sombra (escurece só até o piso claro), projeta silhueta no dourado */
export class Actor {
  mesh: THREE.Mesh; mat: THREE.MeshLambertMaterial; dmat: THREE.MeshDepthMaterial; r: Req | null = null;
  constructor(parent: THREE.Object3D, geo: THREE.BufferGeometry = BODY) {
    this.mat = cardShade(new THREE.MeshLambertMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide }));
    this.mat.alphaToCoverage = false; // A2C + MSAA deixava costuras de 1 px de céu em cartões desfocados
    this.dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.customDepthMaterial = this.dmat;
    // largura do aro em pixels de saída: o shader do cartão recebe a altura do render (1920 = quadro 1080 × 1920)
    this.mesh.onBeforeRender = (r) => { const rt = r.getRenderTarget(); CARD_K.uPx.value = (rt ? rt.height : r.domElement.height) / 1920; };
    this.mesh.castShadow = false; this.mesh.receiveShadow = true; this.mesh.visible = false;
    this.mesh.rotation.order = "YXZ"; this.mesh.renderOrder = 1; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
  }
  bind() { const t = this.r?.tex; if (t) { this.mat.map = t; this.dmat.map = t; } }
}
/** cartão de efeito sem luz: recorte duro (desenhos a nanquim), macio transparente (poeira, fumaça) ou sombra multiplicativa no chão */
export class Fx {
  mesh: THREE.Mesh; mat: THREE.MeshBasicMaterial; soft: THREE.MeshBasicMaterial; blob: THREE.MeshBasicMaterial; r: Req | null = null;
  constructor(parent: THREE.Object3D) {
    this.mat = new THREE.MeshBasicMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mat.alphaToCoverage = false;
    this.soft = new THREE.MeshBasicMaterial({ map: blank, transparent: true, depthWrite: false, side: THREE.DoubleSide });
    this.blob = blobMaterial(blank);
    this.mesh = new THREE.Mesh(CARD, this.mat);
    this.mesh.visible = false; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
  }
  use(soft: boolean) { this.mesh.material = soft ? this.soft : this.mat; }
  bind() {
    const t = this.r?.tex;
    if (!t) return;
    if (this.r!.key.includes("|blob|")) {
      // sem mipmaps: vista de raspão, o mip misturava a sombra com o branco em volta e ela sumia
      if (t.generateMipmaps) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.needsUpdate = true; }
      this.blob.map = t; this.mesh.material = this.blob; this.mesh.renderOrder = 0.5;
    } else { this.mat.map = t; this.soft.map = t; this.mesh.renderOrder = 0; }
  }
}

// ---------------- posicionamentos ----------------
export type Place = {
  key: string; draw: (p: Pen) => void; x: number; y: number; z: number;
  scale?: number; mirror?: boolean; yaw?: number; geo?: THREE.BufferGeometry; roll?: number; size?: [number, number, number];
};
export type FxPlace = { key: string; cw: number; ch: number; draw: (p: Pen) => void; x: number; y: number; z: number; w: number; h: number; flat?: boolean; rot?: number; soft?: boolean };
/** sun = direção no mundo PARA o sol (o hospedeiro preenche via definirLuzDoQuadro) */
export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun?: THREE.Vector3 };
export type Stage = { places: Place[]; fx: FxPlace[] };
export const novoStage = (): Stage => ({ places: [], fx: [] });

/** aleatório determinístico [0, 1) por índice e semente */
export const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
/** quantiza (cache de texturas pequeno) */
export const q = (v: number, n = 120) => Math.round(v * n) / n;
/** resolução do desenho pela distância: [w, h, escala do desenho 600 × 1000] */
export const tier = (d: number): [number, number, number] =>
  d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];

// ---------------- luz do quadro (o hospedeiro define) ----------------
const SUN = new THREE.Vector3(0.5, 0.75, -0.4).normalize();
let LNAME: LuzNome = "dia";
/** chamado pelo hospedeiro antes de elenco.atualizar: direção PARA o sol (mundo) e a luz do plano */
export const definirLuzDoQuadro = (sol: THREE.Vector3, luz: LuzNome) => { SUN.copy(sol).normalize(); LNAME = luz; };
export const luzAtual = () => LNAME;
export const solAtual = () => SUN.clone();
const _r = new THREE.Vector3();
/** posição e vetor "direita" da câmera, e o sol do quadro */
export const camInfo = (cam: THREE.Camera): CamInfo => {
  cam.updateMatrixWorld();
  return { pos: cam.position.clone(), right: _r.setFromMatrixColumn(cam.matrixWorld, 0).clone(), sun: SUN.clone() };
};
/** ângulo (no canvas) de onde vem o sol num cartão de pé virado para a câmera, em passos de 45° (cache pequeno) */
export const light2D = (cam: CamInfo, mirror: boolean) => {
  const s = cam.sun ?? SUN;
  const sx = s.dot(cam.right) * (mirror ? -1 : 1), sy = -s.y;
  return Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4);
};
/** vista de frente / de lado e espelhamento para quem está em (x, z) andando em (dx, dz); fs = escorço do passo */
export const viewOf = (cam: CamInfo, x: number, z: number, dx: number, dz: number) => {
  const tx = cam.pos.x - x, tz = cam.pos.z - z, tl = Math.hypot(tx, tz) || 1;
  const c = (tx * dx + tz * dz) / tl;
  return { side: c < 0.57, mirror: dx * cam.right.x + dz * cam.right.z < 0, fs: Math.round(Math.sqrt(Math.max(0, 1 - c * c)) * 20) / 20 };
};

// ---------------- vida: piscadas e antecipação ----------------
/** expressões e ações mudam 2 quadros ANTES da palavra (referência: 0–3 q) */
export const LEAD = 2 / FPS;
const LID = [0.5, 1, 1, 0.5];
/** pálpebra 0 aberta .. 1 fechada. Piscada de 4 q (meia, fechada, fechada, meia) a cada 0,5–2,3 s por personagem,
 *  mais uma piscada em cada troca de expressão (`trocas` em segundos: os quadros fechados escondem a troca) */
export const lidAt = (t: number, i: number, trocas: number[] = []) => {
  const f = Math.round(t * FPS);
  for (const ts of trocas) { const k = f - Math.round((ts - LEAD) * FPS) + 1; if (k >= 0 && k < 4) return LID[k]; }
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 4000; n++) {
    const k = f - s;
    if (k >= 0 && k < 4) return LID[k];
    s += Math.round(15 + 54 * hh(i * 31 + n, 13));
  }
  return 0;
};
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));

/** quem é: índice (semente da cabeça e das piscadas), figurino e uma chave curta do figurino */
export type Who = { i: number; o: Outfit; okey: string };
/** semente do formato da cabeça: 7 formatos */
export const seedOf = (i: number) => ((i * 5 + 3) % 7) + 1;
/** um personagem do toon.ts como Place: desenho dimensionado pela distância e iluminado pelo sol do quadro */
export const pessoa = (cam: CamInfo, who: Who, x: number, y: number, z: number, view: { side: boolean; mirror: boolean }, fo: FrontOpts, so: SideOpts, scale = 1): Place => {
  const d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const mirror = view.side && view.mirror, light = light2D(cam, mirror), seed = seedOf(who.i);
  const f2: FrontOpts = { ...fo, light, seed }, s2: SideOpts = { ...so, light, seed };
  const key = view.side ? `S|${who.okey}|${fkey(s2)}` : `F|${who.okey}|${fkey(f2)}`;
  return { key, x, y, z, scale, mirror, draw: (p) => (view.side ? bodySide(p, who.o, s2) : bodyFront(p, who.o, f2)), size: [w, h, k] };
};
/** um desenho qualquer (bicho, objeto) no espaço 600 × 1000 como cartão iluminado, dimensionado pela distância */
export const cartao = (cam: CamInfo, key: string, draw: (p: Pen, light: number) => void, x: number, y: number, z: number, scale = 1, mirror = false): Place => {
  const d = cam.pos.distanceTo(new THREE.Vector3(x, y + 1.2 * scale, z)) / scale;
  const [w, h, k] = tier(d);
  const light = light2D(cam, mirror);
  return { key: `C|${key}|${q(light)}`, x, y, z, scale, mirror, draw: (p) => draw(p, light), size: [w, h, k] };
};

// ---------------- sombras de contato ----------------
const CONTACT: Record<LuzNome, [number, number, number]> = { dia: [0.2, 0.21, 0.33], dourado: [0.24, 0.2, 0.33], noite: [0.3, 0.32, 0.52] };
const TAIL: [number, number, number] = [0.42, 0.44, 0.62];
const toSrgb = (v: number) => { const c = Math.max(0, Math.min(1, v)); return c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; };
export const hexOf = (c: [number, number, number], k: number) => "#" + c.map((v) => Math.round(255 * toSrgb(1 - (1 - v) * k)).toString(16).padStart(2, "0")).join("");
/** sombra no chão sob quem está de pé ou sentado: poça apertada (ninguém flutua) + de dia a cauda longe do sol.
 *  No dourado os cartões projetam sombra de verdade. sc = escala, k = força (0..1) */
export const sombraContato = (out: Stage, x: number, y: number, z: number, sc = 1, k = 1) => {
  const hl = Math.hypot(SUN.x, SUN.z) || 1, ox = -SUN.x / hl, oz = -SUN.z / hl, rot = Math.atan2(-ox, -oz);
  if (LNAME === "dia") {
    const el = Math.asin(Math.min(0.99, Math.max(0.1, SUN.y)));
    const len = Math.min(2.4, Math.max(0.5, 1.6 / Math.tan(el))) * sc, h = len + 0.55 * sc, c = 0.3 * h;
    const tc = hexOf(TAIL, k);
    out.fx.push({ key: `blob|shadow|${tc}`, cw: 128, ch: 256, draw: (p) => fxShadow(p, tc), x: x + ox * c, y: y + 0.018, z: z + oz * c, w: 0.72 * sc, h, flat: true, rot });
  }
  const cc = hexOf(CONTACT[LNAME], k);
  out.fx.push({ key: `blob|contact|${cc}`, cw: 128, ch: 128, draw: (p) => fxContact(p, cc), x: x + ox * 0.03 * sc, y: y + 0.022, z: z + oz * 0.03 * sc,
    w: 0.52 * sc, h: 0.4 * sc, flat: true, rot });
};

// ---------------- palco: põe um Stage na cena ----------------
/** gerencia os cartões e efeitos de uma cena. Pré-aloca malhas (ordem de criação fixa = render determinístico). */
export class Palco {
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private frustum = new THREE.Frustum();
  private m4 = new THREE.Matrix4(); private v = new THREE.Vector3(); private sph = new THREE.Sphere();
  constructor(private parent: THREE.Object3D, prealoc: { atores?: number; efeitos?: number } = {}) {
    for (let i = 0; i < (prealoc.atores ?? 16); i++) this.actor(i);
    for (let i = 0; i < (prealoc.efeitos ?? 32); i++) this.fx(i);
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.parent)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.parent)); return this.fxs[i]; }
  /** esconde tudo (cena sem personagens neste quadro) */
  esconder() { for (const a of this.actors) a.mesh.visible = false; for (const e of this.fxs) e.mesh.visible = false; }
  /** posiciona o Stage do quadro: recorte pelo enquadramento, cartões virados para a câmera, desenhos e texturas */
  montar(st: Stage, cam: THREE.Camera) {
    cam.updateMatrixWorld();
    const pcam = cam as THREE.PerspectiveCamera;
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(pcam.projectionMatrix, pcam.matrixWorldInverse));
    const cp = cam.position, golden = LNAME === "dourado";
    let ai = 0;
    const used: Actor[] = [];
    for (const p of st.places) {
      const sc = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc, p.z), 3.5 * sc))) continue;
      const a = this.actor(ai++);
      if (p.geo && a.mesh.geometry !== p.geo) a.mesh.geometry = p.geo;
      if (!p.geo && a.mesh.geometry !== BODY) a.mesh.geometry = BODY;
      const [w, h, k] = p.size ?? [300, 500, 0.5];
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true;
      a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, p.yaw ?? Math.atan2(cp.x - p.x, cp.z - p.z), p.roll ?? 0);
      a.mesh.scale.set(p.mirror ? -sc : sc, sc, sc);
      a.mesh.castShadow = golden; // dia/noite: sombras de contato no lugar de sombra projetada
      used.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0;
    const fused: Fx[] = [];
    for (const p of st.fx) {
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y, p.z), Math.max(p.w, p.h)))) continue;
      const e = this.fx(fi++);
      e.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw);
      e.use(!!p.soft);
      e.mesh.visible = true;
      e.mesh.position.set(p.x, p.y, p.z);
      if (p.flat) e.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0);
      else { e.mesh.quaternion.copy(cam.quaternion); e.mesh.rotateZ(p.rot ?? 0); }
      e.mesh.scale.set(p.w, p.h, 1);
      fused.push(e);
    }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush();
    for (const a of used) a.bind();
    for (const e of fused) e.bind();
  }
}
