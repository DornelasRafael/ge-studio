// Hospedeiro NEON do molde A (estilo cgi-produto-neon): objetos 3D PBR sob luz de estúdio, fundo em degradê,
// linhas neon por emissão + bloom, profundidade de campo rasa. Arquivo NOVO: o host.ts (nanquim, cartões, céu, sol
// com sombra) fica intacto para o café. Empacotado pelo build-neon.mjs.
// Cadeia: RenderPass (fundo em degradê desenhado primeiro) -> lente pre -> lente main (nucleo/lensblur, MIT)
//   -> [bloom (só HDR) + tone map Neutral + acabamento (vinheta + piso de preto arroxeado)], MSAA 4, HalfFloat.
// O HyperFrames manda `hf-seek` com o tempo t (s); desenhamos renderFrame(round(t·30)), função PURA do quadro.
// Contrato com o projeto:
//   video/historia.json  {fps, duracao, planos:[{cena, ini, fim, luz, kicks}]} (o mesmo arquivo que o SOM lê)
//   video/mundo.ts       construirMundo(cena) -> MundoNeon (abaixo). Cada beat devolve a SUA câmera por quadro.
import * as THREE from "three";
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode, BlendFunction, Effect } from "postprocessing";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { LensBlur } from "./nucleo/lensblur";
import { FPS, Cam, kickAt, comKick } from "./camera";
import HISTORIA_JSON from "@video/historia.json";
import { construirMundo } from "@video/mundo";

// ---------------- contrato ----------------
export type { Cam } from "./camera";
export type LuzNome = "dia" | "dourado" | "noite";
export interface PlanoNeon { cena: string; ini: number; fim: number; luz: LuzNome; kicks?: number[] }
export interface HistoriaNeon { fps: number; duracao: number; planos: PlanoNeon[] }
/** o que cada beat devolve a cada quadro */
export interface QuadroNeon {
  cam: Cam;
  /** raio do desfoque no infinito (px a 1080×1920); padrão 10 */
  desfoque?: number;
  /** distância de foco (m) ao longo do eixo; padrão = distância até cam.look */
  foco?: number;
  /** fundo: 0 = degradê normal, 1 = escuro (pergunta); calor 0..1 puxa o degradê para laranja */
  escuro?: number;
  calor?: number;
}
export interface MundoNeon {
  raiz: THREE.Object3D;
  /** anima a cena do plano e devolve câmera e fundo. u = 0..1 no plano, t = tempo absoluto (s). Função pura. */
  quadro(p: PlanoNeon, u: number, t: number): QuadroNeon;
}

export const LARGURA = 1080, ALTURA = 1920;
/** fonte local (Montserrat 700/900, OFL) carregada antes de construir o mundo */
export const FONTE = '"Montserrat Studio"';
/** paleta do estilo (DIRECAO.md) */
export const PALETA = { roxo: "#3A1768", lima: "#9BCB3B", ciano: "#3DF2E0" };

// ---------------- acabamento: vinheta leve + piso de preto arroxeado (nada de preto puro) ----------------
class AcabamentoEffect extends Effect {
  constructor(piso: [number, number, number] = [30, 16, 46]) {
    super("AcabamentoNeon", /* glsl */ `
uniform vec3 piso;
vec3 enc(vec3 c) { c = clamp(c, 0.0, 1.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(vec3(0.0031308), c)); }
vec3 dec(vec3 c) { return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(vec3(0.04045), c)); }
void mainImage(const in vec4 inputColor, const in vec2 uv, out vec4 outputColor) {
  vec3 s = enc(inputColor.rgb);
  vec2 q = (uv - 0.5) * vec2(0.5625, 1.0) * 1.6;
  s *= 1.0 - 0.22 * smoothstep(0.35, 1.05, dot(q, q));
  vec3 k = vec3(1.0) - smoothstep(vec3(0.0), 3.0 * piso, s);
  outputColor = vec4(dec(s + piso * k), inputColor.a);
}`, { blendFunction: BlendFunction.NORMAL, uniforms: new Map<string, THREE.Uniform>([["piso", new THREE.Uniform(new THREE.Vector3(piso[0] / 255, piso[1] / 255, piso[2] / 255))]]) });
  }
}

const makeBloom = () => {
  const b = new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.9, luminanceThreshold: 1.0, luminanceSmoothing: 0.25, mipmapBlur: true, levels: 7, radius: 0.72 });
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
renderer.toneMapping = THREE.NoToneMapping;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = false; // sem mapa de sombra: sombra de contato é desenhada pelo mundo (VRAM dividida)
const scene = new THREE.Scene();
// near/far FIXOS: a lente (nucleo/lensblur) decodifica a profundidade com os valores da câmera do momento da montagem
const camera = new THREE.PerspectiveCamera(35, 9 / 16, 0.05, 120);

const composer = new EffectComposer(renderer, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
const lens = new LensBlur({ maxCoC: 22, nearScale: 1.1 });
composer.addPass(new RenderPass(scene, camera));
composer.addPass(new EffectPass(camera, lens.pre));
composer.addPass(new EffectPass(camera, lens.main));
composer.addPass(new EffectPass(camera, makeBloom(), new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }), new AcabamentoEffect()));
composer.setSize(LARGURA, ALTURA);

// ---------------- fundo em degradê (desenhado primeiro, em tela cheia, sem profundidade) ----------------
const fundoMat = new THREE.ShaderMaterial({
  uniforms: {
    cA: { value: new THREE.Color(PALETA.roxo) }, cB: { value: new THREE.Color(PALETA.lima) },
    t: { value: 0 }, escuro: { value: 0 }, calor: { value: 0 }, giro: { value: 0 },
  },
  vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.9999, 1.0); }",
  fragmentShader: /* glsl */ `
    uniform vec3 cA, cB; uniform float t, escuro, calor, giro; varying vec2 vUv;
    void main(){
      vec2 p = vUv - 0.5; p.x *= 0.5625;
      float a = 0.55 + giro;                       // direção do degradê (gira devagar com a câmera)
      vec2 dir = vec2(sin(a), -cos(a));
      float k = clamp(dot(p, dir) * 1.25 + 0.5, 0.0, 1.0);
      k = smoothstep(0.0, 1.0, k);
      vec3 A = cA, B = cB;
      B = mix(B, vec3(1.0, 0.42, 0.08), calor);    // calor: o verde-limão vira laranja
      A = mix(A, vec3(0.30, 0.06, 0.10), calor * 0.6);
      vec3 c = mix(A, B, k);
      // brilho de estúdio atrás do assunto (centro levemente mais claro) e manchas suaves que derivam
      float halo = exp(-dot(p - vec2(0.0, 0.05), p - vec2(0.0, 0.05)) * 6.0);
      c *= 0.82 + 0.38 * halo;
      for (int i = 0; i < 5; i++) {
        float fi = float(i);
        vec2 o = vec2(sin(fi * 2.1 + t * 0.21) * 0.32, cos(fi * 1.7 + t * 0.17) * 0.55);
        c += vec3(0.05, 0.035, 0.07) * exp(-dot(p - o, p - o) * 38.0);
      }
      c = mix(c, c * vec3(0.32, 0.26, 0.5), escuro);
      gl_FragColor = vec4(c, 1.0);
    }`,
  depthTest: false, depthWrite: false, fog: false,
});
fundoMat.toneMapped = false;
const fundo = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), fundoMat);
fundo.frustumCulled = false; fundo.renderOrder = -1000;
scene.add(fundo);

// ---------------- luz de estúdio: ambiente procedural (RoomEnvironment) + chave + recortes roxo e lima ----------------
const chave = new THREE.DirectionalLight("#fff4ea", 2.2);
const recorteRoxo = new THREE.DirectionalLight("#b48cff", 2.4);
const recorteLima = new THREE.DirectionalLight("#c8ff7a", 1.6);
const preenche = new THREE.HemisphereLight("#d6c8ff", "#5b4a2a", 0.35);
const rig = new THREE.Group(); rig.name = "__rig_luz";
rig.add(chave, chave.target, recorteRoxo, recorteRoxo.target, recorteLima, recorteLima.target, preenche);
scene.add(rig);
/** luzes presas à câmera (a "caixa de luz" acompanha o enquadramento, como em estúdio de produto) */
const fwd = new THREE.Vector3(), dir = new THREE.Vector3(), up = new THREE.Vector3(), dirR = new THREE.Vector3();
const posicionarLuzes = (alvo: THREE.Vector3) => {
  camera.getWorldDirection(fwd); dirR.crossVectors(fwd, camera.up).normalize(); up.crossVectors(dirR, fwd).normalize();
  const coloca = (L: THREE.DirectionalLight, r: number, u: number, f: number) => {
    dir.copy(dirR).multiplyScalar(r).addScaledVector(up, u).addScaledVector(fwd, f);
    L.position.copy(alvo).addScaledVector(dir, 10); L.target.position.copy(alvo); L.target.updateMatrixWorld();
  };
  coloca(chave, 0.7, 0.8, -0.6);       // chave: alto, 3/4 pela direita, do lado da câmera
  coloca(recorteRoxo, -1.0, 0.3, 0.9); // recorte roxo por trás à esquerda
  coloca(recorteLima, 1.0, -0.2, 0.9); // recorte lima por trás à direita, baixo
};

// ---------------- história e mundo ----------------
const H = HISTORIA_JSON as unknown as HistoriaNeon;
if (!H || !H.planos?.length) throw new Error("motor neon: video/historia.json sem planos");
const TOTAL = Math.max(1, Math.round(H.duracao * FPS));
const trancos: [number, number][] = H.planos.flatMap((p) => (p.kicks ?? []).map((t) => [t, 1.6] as [number, number]));
const cenas = new Set(H.planos.map((p) => p.cena));
const planoEm = (t: number) => {
  const ps = H.planos;
  for (let i = 0; i < ps.length; i++) if (t >= ps[i].ini && t < ps[i].fim) return i;
  return t < ps[0].ini ? 0 : ps.length - 1;
};
let mundo: MundoNeon;
const alvo = new THREE.Vector3();

export function renderFrame(fIn: number) {
  const f = Math.max(0, Math.min(TOTAL - 1, Math.round(fIn)));
  const t = f / FPS;
  const i = planoEm(t), p = H.planos[i];
  for (const ch of mundo.raiz.children) if (cenas.has(ch.name)) ch.visible = ch.name === p.cena;
  const u = THREE.MathUtils.clamp((t - p.ini) / Math.max(1e-6, p.fim - p.ini), 0, 1);
  const q = mundo.quadro(p, u, t);
  const c = comKick(q.cam, kickAt(trancos, t));
  camera.position.set(...c.pos); camera.up.set(0, 1, 0); camera.lookAt(...c.look); camera.rotateZ(c.roll);
  camera.fov = c.fov; camera.aspect = 9 / 16;
  camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  posicionarLuzes(alvo.set(...c.look));
  const noite = p.luz === "noite";
  fundoMat.uniforms.t.value = t;
  fundoMat.uniforms.escuro.value = q.escuro ?? (noite ? 1 : 0);
  fundoMat.uniforms.calor.value = q.calor ?? 0;
  fundoMat.uniforms.giro.value = Math.atan2(c.look[0] - c.pos[0], c.look[2] - c.pos[2]) * 0.15;
  scene.environmentIntensity = noite ? 0.35 : 0.85;
  chave.intensity = noite ? 0.9 : 2.2;
  camera.getWorldDirection(fwd);
  lens.focus = Math.max(0.05, q.foco ?? alvo.clone().sub(camera.position).dot(fwd));
  lens.cInf = q.desfoque ?? 10;
  composer.render();
  return { f, t, plano: i, cena: p.cena };
}

// ---------------- preparação e protocolo hf-seek ----------------
type HfWin = Window & { __hf?: { buildReady?: Record<string, Promise<unknown>> }; __motor?: unknown };
const w = window as HfWin;
w.__hf = w.__hf || {};
w.__hf.buildReady = w.__hf.buildReady || {};
let pronto = false;
const preparar = (async () => {
  try { await Promise.all([document.fonts.load(`900 80px ${FONTE}`), document.fonts.load(`700 80px ${FONTE}`)]); } catch { /* segue */ }
  const pm = new THREE.PMREMGenerator(renderer);
  // sala de estúdio procedural + softboxes em faixa (v2 do carregador): reflexos longos e nítidos nas peças
  // brilhantes, a "cara de produto". Só o ambiente de reflexo muda; as luzes diretas continuam as mesmas.
  const sala = new RoomEnvironment();
  const faixa = (w: number, h: number, d: number, x: number, y: number, z: number, k: number) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 0.98, 0.96).multiplyScalar(k) }));
    m.position.set(x, y, z); sala.add(m);
  };
  faixa(0.5, 11, 0.5, -11, 4, 5, 9);    // faixa vertical à esquerda
  faixa(0.5, 11, 0.5, 11, 4, -3, 8);    // faixa vertical à direita
  faixa(8, 0.3, 2, 0, 13, 2, 6);        // softbox de cima
  scene.environment = pm.fromScene(sala, 0.04).texture;
  pm.dispose();
  mundo = construirMundo(scene);
  if (!mundo.raiz.parent) scene.add(mundo.raiz);
  // aquecimento em ordem fixa: o 1º quadro de cada plano (cria texturas sempre na mesma ordem e compila shaders)
  for (const p of H.planos) renderFrame(Math.round(p.ini * FPS));
  renderFrame(0);
  const gl = renderer.getContext(), px = new Uint8Array(4);
  gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
  pronto = true;
})();
w.__hf.buildReady["motor"] = preparar;
preparar.catch((e) => console.error("motor neon: falha na preparação", e));

let ultimoT = 0;
const desenhar = (t: number) => renderFrame(Math.round(t * FPS));
window.addEventListener("hf-seek", ((e: CustomEvent<{ time: number; waitUntil?: (p: Promise<unknown>) => void }>) => {
  ultimoT = Math.max(0, Number(e.detail?.time) || 0);
  if (pronto) { desenhar(ultimoT); return; }
  const espera = preparar.then(() => desenhar(ultimoT));
  e.detail?.waitUntil?.(espera);
}) as EventListener);
preparar.then(() => { if (ultimoT === 0) desenhar(0); }).catch(() => undefined);
w.__motor = { renderFrame, total: TOTAL, historia: H, pronto: () => pronto, LARGURA, ALTURA };
