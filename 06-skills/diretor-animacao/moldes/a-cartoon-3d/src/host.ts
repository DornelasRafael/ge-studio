// Derivado de claude-animated-shorts (MIT, (c) 2026 Mr omi). Ver LICENSE-claude-animated-shorts-MIT.txt
// Hospedeiro HyperFrames do estilo A: substitui o Bridge.tsx (Remotion/R3F) por um WebGLRenderer + EffectComposer
// montados à mão, na MESMA ordem de passes do original:
//   RenderPass -> InkPass (nanquim do mundo, passe próprio) -> lente pre -> lente main (convolução = passes próprios)
//   -> [bloom (só HDR) + tone map Neutral + grade + piso de preto] (um EffectPass mesclado), MSAA 4, buffers HalfFloat.
// O HyperFrames manda `hf-seek` com o tempo t (s); desenhamos renderFrame(round(t·30)), função PURA do quadro.
// Três armadilhas do porte (relatório 02, §5.2) tratadas aqui: o mundo é posto na cena (scene.add), a câmera é fixa
// em 9:16 e o composer recebe o tamanho final (1080×1920) — é no setSize que o nanquim calcula a espessura.
// O hospedeiro é dono de TODA a luz: um sol com sombra (único DirectionalLight), hemisfério, céu, névoa e disco do
// sol no dourado, presets dia / dourado / noite (a noite é nova: azul-noite do "Sabe por quê?").
import * as THREE from "three";
import {
  EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode, BlendFunction, Effect,
} from "postprocessing";
import { InkPass, noInkFallback, NOINK } from "./nucleo/ink";
import { LensBlur } from "./nucleo/lensblur";
import { GradeEffect, GradeParams, GRADE_DAY2, GRADE_GOLDEN2 } from "./nucleo/grade";
import { TONE, CHAR, untone } from "./nucleo/shade";
import { LIGHTS, LOOK, LightPreset, WorldLook } from "./nucleo/lights";
import { ctex } from "./nucleo/paint";
import {
  FPS, Cam, Historia, Plano, Chave, LuzNome, Ancoras, cameraDoPlano, CameraDoPlano, planoEm, trancosDe, kickAt, comKick, desfoqueAuto,
} from "./camera";
import { definirLuzDoQuadro } from "./elenco-base";
import { HISTORIA } from "@video/historia";
import { construirMundo } from "@video/mundo";
import { criarElenco } from "@video/elenco";

// ---------------- contrato (use `import type { ... } from "@molde/host"`) ----------------
export type { Historia, Plano, Chave, LuzNome, CamPlano } from "./camera";
export interface Mundo {
  raiz: THREE.Object3D;
  ancoras: Ancoras;
  /** t em segundos; função PURA do tempo */
  atualizar(t: number): void;
  luzDe?(cenaId: string): LuzNome;
}
export interface Elenco {
  /** u = progresso 0..1 dentro do plano; t = tempo absoluto (s) */
  atualizar(cenaId: string, u: number, t: number, cam: THREE.Camera): void;
}

export const LARGURA = 1080, ALTURA = 1920;
/** nome da fonte local (Montserrat 700/900, OFL) carregada antes de construir o mundo: use em texto de canvas */
export const FONTE = '"Montserrat Studio"';

// ---------------- presets de luz ----------------
/** NOITE (nova): lua fria de lado, sombra azul-violeta profunda ~0,5× a luz, céu índigo, névoa azul-marinho.
 *  Sem preto puro: o piso de preto do fim da cadeia segura (35,19,20). Valores de partida: chave da noite
 *  #a9c2ff ~1,5 contra 3,3 de dia (relatório 04, só números). */
const NOITE: LightPreset = {
  az: 55, el: 32,
  lit: [0.62, 0.8, 1.32], shade: [0.2, 0.25, 0.52], lift: [0.05, 0.06, 0.16], lambert: 0.35, sideK: 0.8, term: 0.15,
  charTint: [0.74, 0.84, 1.0], charShade: 0.86, charGrad: 0.1, bodyGrad: 0.25, sideTint: [0.8, 0.82, 0.98],
  blob: [0.6, 0.62, 0.8], actorShadow: false,
  top: "#152455", hor: "#3d5aa8", skyCurve: [0, 0.5, 0.6], fog: "#2e4683", fogNear: 18, fogFar: 230, sunDisc: "#000000",
  sunCol: "#a9c2ff", sunI: 1.5, sky: "#8ea6e6", ground: "#2a2440", hemiI: 0.5,
  bias: -0.00025, normalBias: 0.015,
};
const LOOK_NOITE: WorldLook = {
  sky: { c: ["#41609f", "#344f92", "#283f82", "#1f3270", "#17265a"], e: [0, 4, 10, 20, 40] },
  water: { near: "#1d3a6e", mid: "#243f78", far: "#3a5590", crest: "#6f8fd0", trough: "#121f45", glint: "#cfe0ff", shade: [0.45, 0.5, 0.75] },
  cloud: { lit: "#9fb2e0", mid: "#6f80b8", shade: "#45507f" },
  bounce: [0, 0, 0.02],
  sat: 1.05,
};
const GRADE_NOITE: GradeParams = {
  ky: [0, 0.105, 0.27, 0.55, 0.8, 0.93, 1],
  sat: [1.0, 1.1, 1.05],
  tintS: [0.03, -0.004], tintM: [0.012, 0], tintH: [0.004, 0],
  vig: [0.24, 0.4],
};
/** DOURADO do GE Studio (pedido do coordenador, 01/12/2026): o original da ponte era contraluz baixa (az 6°, el 7°)
 *  e deixava os cenários escuros e violeta. Aqui: sol de fim de tarde a ~25° vindo de 3/4 pela lateral, chave quente e
 *  clara, sombra azul-violeta ~0,5× a luz, névoa dourada clara. (nucleo/lights.ts fica intacto.) */
const DOURADO: LightPreset = {
  ...LIGHTS.golden,
  az: 68, el: 25,
  lit: [1.62, 1.14, 0.74], shade: [0.5, 0.47, 0.78], lift: [0.05, 0.05, 0.14], term: 0.12,
  charTint: [1.0, 0.86, 0.68],
  fog: "#f3d3a4", fogNear: 45, fogFar: 400,
  sunCol: "#ffc27a", sunI: 3.2, sky: "#ffe0b8", ground: "#9a7a5c", hemiI: 0.6,
};
/** dia: o verde saía limão chapado -> saturação do mundo menor (e o filtro de verde no acabamento) */
const LOOK_DIA: WorldLook = { ...LOOK.day, sat: 0.96 };
/** força do filtro de verde (desatura e esquenta verdes-limão rumo a verde-oliva claro) por luz */
const VERDE: Record<LuzNome, number> = { dia: 1, dourado: 0.6, noite: 0 };
export const PRESETS: Record<LuzNome, { luz: LightPreset; look: WorldLook; grade: GradeParams }> = {
  dia: { luz: LIGHTS.day, look: LOOK_DIA, grade: GRADE_DAY2 },
  dourado: { luz: DOURADO, look: LOOK.golden, grade: GRADE_GOLDEN2 },
  noite: { luz: NOITE, look: LOOK_NOITE, grade: GRADE_NOITE },
};
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lerp3 = (a: number[], b: number[], k: number) => a.map((v, i) => lerp(v, b[i], k)) as [number, number, number];
const lerpHex = (a: string, b: string, k: number) => "#" + new THREE.Color(a).lerp(new THREE.Color(b), k).getHexString();
/** mistura de dois presets (transição de luz em rampa) */
const misturar = (A: LuzNome, B: LuzNome, k: number) => {
  const a = PRESETS[A], b = PRESETS[B];
  if (k <= 0 || A === B) return a;
  if (k >= 1) return b;
  const L = a.luz, M = b.luz;
  const luz: LightPreset = {
    ...M, az: lerp(L.az, M.az, k), el: lerp(L.el, M.el, k), lit: lerp3(L.lit, M.lit, k), shade: lerp3(L.shade, M.shade, k), lift: lerp3(L.lift, M.lift, k),
    lambert: lerp(L.lambert, M.lambert, k), sideK: lerp(L.sideK, M.sideK, k), term: lerp(L.term, M.term, k), charTint: lerp3(L.charTint, M.charTint, k),
    charShade: lerp(L.charShade, M.charShade, k), charGrad: lerp(L.charGrad, M.charGrad, k), bodyGrad: lerp(L.bodyGrad, M.bodyGrad, k),
    sideTint: lerp3(L.sideTint, M.sideTint, k), fog: lerpHex(L.fog, M.fog, k), fogNear: lerp(L.fogNear, M.fogNear, k), fogFar: lerp(L.fogFar, M.fogFar, k),
    sunCol: lerpHex(L.sunCol, M.sunCol, k), sunI: lerp(L.sunI, M.sunI, k), sky: lerpHex(L.sky, M.sky, k), ground: lerpHex(L.ground, M.ground, k), hemiI: lerp(L.hemiI, M.hemiI, k),
  };
  const look: WorldLook = { ...b.look, sky: { c: a.look.sky.c.map((c, i) => lerpHex(c, b.look.sky.c[i], k)), e: a.look.sky.e.map((e, i) => lerp(e, b.look.sky.e[i], k)) },
    bounce: lerp3(a.look.bounce, b.look.bounce, k), sat: lerp(a.look.sat, b.look.sat, k) };
  return { luz, look, grade: b.grade, gradeA: a.grade, k };
};

// ---------------- piso de preto (regra do estilo: nenhum preto puro) ----------------
/** Último efeito da cadeia: cada canal abaixo de ~3× o piso sobe suavemente até o ponto de preto quente (35,19,20);
 *  meios-tons e altas ficam intactos. Trabalha em sRGB como o grade. */
class PisoPretoEffect extends Effect {
  set verde(v: number) { this.uniforms.get("verde")!.value = v; }
  constructor(piso: [number, number, number] = [35, 19, 20]) {
    super("PisoPretoEffect", /* glsl */ `
uniform vec3 piso;
uniform float verde;
vec3 enc(vec3 c) { c = clamp(c, 0.0, 1.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), c)); }
vec3 dec(vec3 c) { return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), c)); }
void mainImage(const in vec4 inputColor, const in vec2 uv, out vec4 outputColor) {
  vec3 s = enc(inputColor.rgb);
  // filtro de verde: matizes amarelo-verde (~70°-160°) saturados perdem saturação e esquentam (verde-oliva claro)
  float mx = max(s.r, max(s.g, s.b)), mn = min(s.r, min(s.g, s.b)), sat = mx > 1e-4 ? (mx - mn) / mx : 0.0;
  float hue = 0.0;
  if (mx - mn > 1e-4) {
    if (mx == s.r) hue = mod((s.g - s.b) / (mx - mn), 6.0);
    else if (mx == s.g) hue = (s.b - s.r) / (mx - mn) + 2.0;
    else hue = (s.r - s.g) / (mx - mn) + 4.0;
  }
  hue *= 60.0;
  float wv = verde * smoothstep(60.0, 85.0, hue) * (1.0 - smoothstep(145.0, 170.0, hue)) * smoothstep(0.25, 0.6, sat);
  float yv = dot(s, vec3(0.2126, 0.7152, 0.0722));
  s = mix(s, vec3(yv), 0.3 * wv);
  s += vec3(0.045, 0.0, -0.03) * wv;
  vec3 k = vec3(1.0) - smoothstep(vec3(0.0), 3.0 * piso, s);
  outputColor = vec4(dec(s + piso * k), inputColor.a);
}`, { blendFunction: BlendFunction.NORMAL, uniforms: new Map<string, THREE.Uniform>([["piso", new THREE.Uniform(new THREE.Vector3(piso[0] / 255, piso[1] / 255, piso[2] / 255))], ["verde", new THREE.Uniform(1)]]) });
  }
}

/** bloom só do que é HDR; cadeia MIP presa em 1920 de altura (mesmo tamanho relativo em qualquer resolução); ADD */
const makeBloom = () => {
  const b = new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.5, luminanceThreshold: 1.0, luminanceSmoothing: 0.2, mipmapBlur: true, levels: 6, radius: 0.6 });
  const mip = (b as unknown as { mipmapBlurPass: { setSize: (w: number, h: number) => void } }).mipmapBlurPass;
  const setSize = mip.setSize.bind(mip);
  mip.setSize = (w: number, h: number) => setSize(Math.round((1920 * w) / Math.max(h, 1)), 1920);
  return b;
};

// ---------------- renderer, cena, câmera, composer ----------------
const canvas = (document.getElementById("motor") as HTMLCanvasElement | null) ?? (() => {
  const c = document.createElement("canvas"); c.id = "motor"; document.body.appendChild(c); return c;
})();
canvas.width = LARGURA; canvas.height = ALTURA;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, stencil: false, powerPreference: "high-performance", preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(LARGURA, ALTURA, false);
renderer.toneMapping = THREE.NoToneMapping; // o único tone map é o ToneMappingEffect (untone() conta com isso)
renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap; // o padrão do `shadows` do R3F no original
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, 9 / 16, 0.2, 1500);
camera.layers.enable(NOINK);

const composer = new EffectComposer(renderer, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
const ink = new InkPass(scene, camera);
const lens = new LensBlur({ maxCoC: 24, nearScale: 1.2 });
const grade = new GradeEffect(GRADE_DAY2, 1);
const piso = new PisoPretoEffect();
composer.addPass(new RenderPass(scene, camera));
composer.addPass(ink);
composer.addPass(new EffectPass(camera, lens.pre));
composer.addPass(new EffectPass(camera, lens.main));
composer.addPass(new EffectPass(camera, makeBloom(), new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }), grade, piso));
composer.setSize(LARGURA, ALTURA); // tamanho FINAL (o nanquim recalcula pxScale aqui)

// ---------------- rig de luz (o mundo NÃO cria sol, céu nem névoa) ----------------
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const skyMat = new THREE.ShaderMaterial({
  uniforms: { c0: { value: new THREE.Color() }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() },
    c3: { value: new THREE.Color() }, c4: { value: new THREE.Color() }, e: { value: new THREE.Vector4() } },
  vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
  fragmentShader: `uniform vec3 c0, c1, c2, c3, c4; uniform vec4 e; varying vec3 vP;
    void main(){ float el = asin(clamp(normalize(vP).y, -1.0, 1.0));
      vec3 c = mix(c0, c1, smoothstep(0.0, e.x, el));
      c = mix(c, c2, smoothstep(e.x, e.y, el));
      c = mix(c, c3, smoothstep(e.y, e.z, el));
      c = mix(c, c4, smoothstep(e.z, e.w, el));
      gl_FragColor = vec4(c, 1.0); }`,
  side: THREE.BackSide, depthWrite: false, fog: false,
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(1100, 48, 24), skyMat);
sky.renderOrder = -1; sky.frustumCulled = false; sky.layers.set(NOINK);
const discTex = ctex("sunDisc", 128, 128, (g) => {
  const gr = g.createRadialGradient(64, 64, 58, 64, 64, 64); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
});
const haloTex = ctex("sunHalo", 256, 256, (g) => {
  const im = g.createImageData(256, 256);
  for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) {
    const u = Math.hypot(x - 127.5, y - 127.5) / 128;
    const a = (0.55 * Math.exp(-((u / 0.25) ** 2)) + 0.35 * Math.exp(-((u / 0.6) ** 2))) * (1 - Math.min(1, Math.max(0, (u - 0.8) / 0.2)));
    const i = (y * 256 + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = 255; im.data[i + 3] = Math.round(255 * Math.min(1, a));
  }
  g.putImageData(im, 0, 0);
});
const sunDisc = new THREE.Sprite(new THREE.SpriteMaterial({ map: discTex, color: new THREE.Color(6.0, 4.4, 2.4), fog: false, depthWrite: false }));
const sunHalo = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloTex, color: new THREE.Color(1, 1, 1), fog: false, depthWrite: false, depthTest: true,
  transparent: true, blending: THREE.AdditiveBlending }));
sunDisc.renderOrder = -0.5; sunHalo.renderOrder = 5;
const hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
const sun = new THREE.DirectionalLight("#fff0d6", 2.6);
sun.castShadow = true;
sun.shadow.mapSize.set(4096, 4096);
const fog = new THREE.Fog("#bccbec", 25, 420);
const rig = new THREE.Group();
rig.name = "__rig_luz";
for (const m of [sunDisc, sunHalo]) { m.frustumCulled = false; m.layers.set(NOINK); }
rig.add(sky, sunDisc, sunHalo, hemi, sun, sun.target);
scene.add(rig);
scene.fog = fog; scene.background = null;

// ---------------- história, mundo, elenco ----------------
const H = HISTORIA as Historia;
if (!H || !H.planos?.length) throw new Error("motor: HISTORIA sem planos (video/historia.ts)");
const TOTAL = Math.max(1, Math.round(H.duracao * FPS));
const trancos = trancosDe(H);
const cenas = new Set(H.planos.map((p) => p.cena));
let mundo: Mundo;
let elenco: Elenco;
let cams: CameraDoPlano[] = [];
const solCache = new Map<number, THREE.Vector3>();

/** sol relativo à câmera e congelado por plano: média da direção de olhar do plano, girada az° para a direita da tela
 *  e elevada el° (world.ts shotSun). Função pura do plano. */
const solDoPlano = (i: number, L: LightPreset) => {
  const key = i * 1000 + Math.round(L.az * 10) + Math.round(L.el * 10) * 7919;
  let v = solCache.get(key);
  if (v) return v;
  const cd = cams[i];
  let fx = 0, fz = 0;
  for (let f = cd.f0; f < cd.f1; f += 3) {
    const c = cd.cam(f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1;
    fx += x / n; fz += z / n;
  }
  const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
  const az = THREE.MathUtils.degToRad(L.az), el = THREE.MathUtils.degToRad(L.el);
  const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
  v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
  solCache.set(key, v);
  return v;
};

const luzDoPlano = (p: Plano): LuzNome => p.luz ?? mundo.luzDe?.(p.cena) ?? "dia";
const fwd = new THREE.Vector3(), tmp = new THREE.Vector3();

/** aplica a luz do plano i no tempo t (preset, sol, sombra, céu, névoa, grade) e devolve a direção do sol */
const aplicarLuz = (i: number, t: number, c: Cam) => {
  const p = H.planos[i], nome = luzDoPlano(p);
  const ant = i > 0 ? luzDoPlano(H.planos[i - 1]) : nome;
  const k = p.transicaoLuz && ant !== nome ? THREE.MathUtils.clamp((t - p.ini) / p.transicaoLuz, 0, 1) : 1;
  const P = misturar(ant, nome, k) as ReturnType<typeof misturar> & { gradeA?: GradeParams; k?: number };
  const L = P.luz, K = P.look;
  const sunDir = solDoPlano(i, L);
  const focus = V(...c.look), dist = camera.position.distanceTo(focus);
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemiI;
  sun.color.set(L.sunCol); sun.intensity = L.sunI;
  let Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 12, 95);
  if (nome === "dourado") Rr = Math.max(Rr, 30);
  sun.position.copy(focus).addScaledVector(sunDir, 220); sun.target.position.copy(focus);
  sun.target.updateMatrixWorld();
  const sc = sun.shadow.camera;
  sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
  sun.shadow.bias = L.bias; sun.shadow.normalBias = L.normalBias * (Rr / 12);
  TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
  TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
  CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
  CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
  const su = skyMat.uniforms;
  K.sky.c.forEach((h, j) => untone(h, su["c" + j].value as THREE.Color));
  const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
  (su.e.value as THREE.Vector4).set(e[1], e[2], e[3], e[4]);
  sky.position.copy(camera.position);
  untone(L.fog, fog.color); fog.near = L.fogNear; fog.far = L.fogFar;
  renderer.setClearColor(fog.color, 1);
  const showSun = nome === "dourado" && k >= 1;
  sunDisc.visible = sunHalo.visible = showSun;
  if (showSun) {
    sunDisc.position.copy(camera.position).addScaledVector(sunDir, 900);
    sunDisc.scale.setScalar(2 * 900 * Math.tan(THREE.MathUtils.degToRad(1.7)));
    sunHalo.position.copy(sunDisc.position); sunHalo.scale.setScalar(2 * 900 * Math.tan(THREE.MathUtils.degToRad(24)));
    (sunHalo.material as THREE.SpriteMaterial).color.set(L.sunDisc).multiplyScalar(1.3);
  }
  if (P.gradeA && P.k !== undefined) grade.set(P.gradeA, P.grade, P.k); else grade.set(P.grade);
  grade.amount = 1;
  piso.verde = VERDE[ant] + (VERDE[nome] - VERDE[ant]) * k;
  return { sunDir, nome };
};

/** desenha o quadro f (0 .. TOTAL-1). Nada depende do quadro anterior. */
export function renderFrame(fIn: number) {
  const f = Math.max(0, Math.min(TOTAL - 1, Math.round(fIn)));
  const t = f / FPS;
  const i = planoEm(H, t), p = H.planos[i];
  const c = comKick(cams[i].cam(f), kickAt(trancos, t));
  camera.position.set(...c.pos); camera.up.set(0, 1, 0); camera.lookAt(...c.look); camera.rotateZ(c.roll);
  camera.fov = c.fov; camera.near = 0.2; camera.far = 1500; camera.aspect = 9 / 16; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  camera.layers.enable(NOINK);
  // convenção opcional: filhos da raiz do mundo com name = id de cena aparecem só na sua cena
  for (const ch of mundo.raiz.children) if (cenas.has(ch.name)) ch.visible = ch.name === p.cena;
  mundo.atualizar(t);
  const { sunDir, nome } = aplicarLuz(i, t, c);
  definirLuzDoQuadro(sunDir, nome);
  const u = THREE.MathUtils.clamp((t - p.ini) / Math.max(1e-6, p.fim - p.ini), 0, 1);
  elenco.atualizar(p.cena, u, t, camera);
  noInkFallback(scene);
  // foco da lente fina: distância ao longo do eixo da câmera até o alvo
  camera.getWorldDirection(fwd);
  lens.focus = Math.max(0.3, tmp.set(...c.look).sub(camera.position).dot(fwd));
  lens.cInf = p.cam.desfoque ?? desfoqueAuto(c);
  composer.render();
  return { f, t, plano: i, cena: p.cena };
}

// ---------------- preparação (window.__hf.buildReady) e protocolo hf-seek ----------------
type HfWin = Window & { __hf?: { buildReady?: Record<string, Promise<unknown>> }; __motor?: unknown };
const w = window as HfWin;
w.__hf = w.__hf || {};
w.__hf.buildReady = w.__hf.buildReady || {};
let pronto = false;
const preparar = (async () => {
  // fontes locais antes de qualquer texto em canvas (o mundo pode escrever etiquetas)
  try { await Promise.all([document.fonts.load(`900 80px ${FONTE}`), document.fonts.load(`700 80px ${FONTE}`)]); } catch { /* sem fonte: segue */ }
  mundo = construirMundo(scene);
  if (!mundo.raiz.parent) scene.add(mundo.raiz); // obrigatório: sem pai, o mundo some e o sol dos cartões vira o de reserva
  elenco = criarElenco(scene, mundo);
  cams = H.planos.map((p) => cameraDoPlano(p, mundo.ancoras));
  for (const cd of cams) if (cd.aviso) console.warn("motor: " + cd.aviso);
  // aquecimento em ordem fixa: o 1º quadro de cada plano (cria materiais/texturas sempre na mesma ordem e compila shaders)
  for (const cd of cams) renderFrame(cd.f0);
  try { await renderer.compileAsync(scene, camera); } catch { /* opcional */ }
  renderFrame(0);
  const gl = renderer.getContext(), px = new Uint8Array(4);
  gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); // força a GPU a terminar o 1º quadro (o mais lento) dentro da preparação
  pronto = true;
})();
w.__hf.buildReady["motor"] = preparar;
preparar.catch((e) => console.error("motor: falha na preparação", e));

let ultimoT = 0;
const desenhar = (t: number) => renderFrame(Math.round(t * FPS));
window.addEventListener("hf-seek", ((e: CustomEvent<{ time: number; waitUntil?: (p: Promise<unknown>) => void }>) => {
  ultimoT = Math.max(0, Number(e.detail?.time) || 0);
  if (pronto) { desenhar(ultimoT); return; }
  const espera = preparar.then(() => desenhar(ultimoT));
  e.detail?.waitUntil?.(espera);
}) as EventListener);
// fora do HyperFrames (navegador comum): desenha o quadro 0 quando ficar pronto
preparar.then(() => { if (ultimoT === 0) desenhar(0); }).catch(() => undefined);
w.__motor = { renderFrame, total: TOTAL, historia: H, pronto: () => pronto, LARGURA, ALTURA };
