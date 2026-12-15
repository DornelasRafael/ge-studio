// Adaptador HyperFrames: three.js puro (sem React). Carrega GLBs, monta a cena e desenha a pose do instante pedido
// pelo evento oficial `hf-seek` (e.detail.time). O carregamento entra em window.__hf.buildReady (o 1º seek espera).
// Nada de rAF, setAnimationLoop ou relógio. Empacotar com: node scripts/empacotar.mjs <este arquivo ou cena.js> <saida.js> iife
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { criarPersonagem, normalizarRoteiro } from "../nucleo/personagem.js";

/**
 * cfg = {
 *   canvas: "#id" | HTMLCanvasElement, largura, altura, fundo: "#rrggbb" | null (null = transparente),
 *   camera: { fov, pos:[x,y,z], alvo:[x,y,z], chaves?: [{t, pos, alvo}] },
 *   luz?: { ambiente, sol:[x,y,z], intensidade },
 *   personagens: [{ modelo: "assets/x.glb", manifesto: {...}, roteiro: {...contrato...}, inicio?: s, clonar?: bool, clipesExtras?: ["assets/mov.glb"] }]
 * }
 */
export function montarPersonagensHF(cfg) {
  const canvas = typeof cfg.canvas === "string" ? document.querySelector(cfg.canvas) : cfg.canvas;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: cfg.fundo == null, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(cfg.largura, cfg.altura, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  const cena = new THREE.Scene();
  if (cfg.fundo != null) cena.background = new THREE.Color(cfg.fundo);
  const L = cfg.luz || {};
  cena.add(new THREE.HemisphereLight(0xffffff, 0x444444, L.ambiente ?? 1.2));
  const sol = new THREE.DirectionalLight(0xffffff, L.intensidade ?? 2.2);
  sol.position.set(...(L.sol || [3, 6, 4])); cena.add(sol);
  const C = cfg.camera || {};
  const cam = new THREE.PerspectiveCamera(C.fov ?? 35, cfg.largura / cfg.altura, 0.05, 200);
  const alvo = new THREE.Vector3();

  const loader = new GLTFLoader();
  const atores = [];
  let pronto = false, fila = Promise.resolve();
  const w = window; w.__hf = w.__hf || {}; w.__hf.buildReady = w.__hf.buildReady || {};
  const preparar = (async () => {
    const cache = new Map();
    const carregar = (url) => { if (!cache.has(url)) cache.set(url, loader.loadAsync(url)); return cache.get(url); };
    for (const p of cfg.personagens) {
      const gltf = await carregar(p.modelo);
      const extras = [];
      for (const u of p.clipesExtras || []) extras.push(...(await carregar(u)).animations);
      const ator = criarPersonagem(gltf, p.manifesto || {}, { clonar: p.clonar || atores.some((a) => a.modelo === p.modelo), clipesExtras: extras });
      cena.add(ator.raiz);
      atores.push({ ...ator, modelo: p.modelo, roteiro: normalizarRoteiro(p.roteiro), inicio: p.inicio || 0 });
    }
    desenhar(0, false);
    await renderer.compileAsync(cena, cam);
    pronto = true;
  })();
  w.__hf.buildReady["personagens"] = preparar;

  function cameraEm(t) {
    const ch = C.chaves;
    let pos = C.pos || [0, 1.4, 6], alv = C.alvo || [0, 1, 0];
    if (ch && ch.length) {
      let a = ch[0], b = ch[ch.length - 1];
      for (let i = 0; i < ch.length - 1; i++) if (t >= ch[i].t && t <= ch[i + 1].t) { a = ch[i]; b = ch[i + 1]; }
      const k = b.t > a.t ? Math.min(1, Math.max(0, (t - a.t) / (b.t - a.t))) : 1, s = k * k * (3 - 2 * k);
      const mix = (u, v) => u.map((x, i) => x + (v[i] - x) * s);
      pos = t <= ch[0].t ? ch[0].pos : mix(a.pos, b.pos); alv = t <= ch[0].t ? ch[0].alvo : mix(a.alvo, b.alvo);
    }
    cam.position.set(...pos); cam.lookAt(alvo.set(...alv)); cam.updateMatrixWorld();
  }
  function desenhar(t, render = true) {
    for (const a of atores) a.poseEm(Math.max(0, t - a.inicio), a.roteiro);
    cameraEm(t);
    if (render) renderer.render(cena, cam);
  }
  window.addEventListener("hf-seek", (e) => {
    const t = Math.max(0, Number(e.detail?.time) || 0);
    if (pronto) { desenhar(t); return; }
    fila = fila.then(() => preparar).then(() => desenhar(t));
    e.detail?.waitUntil?.(fila);
  });
  preparar.then(() => desenhar(0)).catch((err) => console.error("[personagens]", err));
  return { cena, camera: cam, renderer, atores: () => atores, desenhar, pronto: () => preparar };
}
