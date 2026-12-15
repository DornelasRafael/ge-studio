// Boca desenhada NA PELE (opção 2 de references/facial-animation.md). O modelo passa antes pelo scripts/rosto_limpo.py:
// boca do modelo fechada (sem buraco), 2º UV (TEXCOORD_1) = janela de frente do rosto e rosto_pele.png = pele limpa
// dessa janela (sem a boca pintada) com alfa = área da boca. No material: a pele limpa cobre a boca antiga, o relevo
// (normal map) fica liso ali, e a boca nova é desenhada num canvas (formas A, E, O, U, M, F, X) por cima.
// Tudo dentro do material da pele: vira, recebe luz e deforma junto com o rosto. Determinístico (só depende de t).
//
//   const rosto = criarRosto2D(ator.raiz, cfg)   // logo depois de criarPersonagem
//   rosto.aplicar(t)                              // a cada quadro, depois de ator.poseEm(t, R)
//
// cfg: { pele: THREE.Texture (rosto_pele.png carregada; colorSpace sRGB),
//        boca: { na_janela: [x0, y0, largura, altura] e tamanho_m: [l, a] (os dois do rosto_pele.json), cores?, escala_forma? },
//        visemas: [{ t: 0.5, f: "A", a: 0.8 }, ...] (scripts/visemas_texto.py), transicao: 0.05 }
import * as THREE from "three";

export const FORMAS = {
  X: { w: 0.52, h: 0.0, s: 0.45, d: 0.0, l: 0.0 },   // repouso: sorriso fechado
  M: { w: 0.44, h: 0.0, s: 0.15, d: 0.0, l: 0.0 },   // m, b, p: lábios apertados
  A: { w: 0.66, h: 0.62, s: 0.30, d: 0.20, l: 0.45 },
  E: { w: 0.74, h: 0.32, s: 0.40, d: 0.30, l: 0.25 },
  O: { w: 0.36, h: 0.52, s: 0.00, d: 0.10, l: 0.30 },
  U: { w: 0.26, h: 0.30, s: 0.00, d: 0.00, l: 0.20 },
  F: { w: 0.58, h: 0.12, s: 0.25, d: 0.60, l: 0.00 },
};
const CHAVES = ["w", "h", "s", "d", "l"];

function suave(x) { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); }

export function formaEm(t, visemas, transicao = 0.06) {
  if (!visemas || !visemas.length) return { ...FORMAS.X };
  let i = -1; for (let k = 0; k < visemas.length; k++) if (visemas[k].t <= t + 1e-6) i = k;
  const alvo = (v) => {
    const b = FORMAS[v?.f] || FORMAS.X, a = v ? (v.a ?? 1) : 1, r = {};
    for (const c of CHAVES) r[c] = c === "h" ? b.h * a : b[c];
    return r;
  };
  if (i < 0) return alvo(null);
  const atual = alvo(visemas[i]);
  if (i === 0) return atual;
  const k = suave((t - visemas[i].t) / transicao);
  if (k >= 1) return atual;
  const ant = alvo(visemas[i - 1]), r = {};
  for (const c of CHAVES) r[c] = ant[c] + (atual[c] - ant[c]) * k;
  return r;
}

function desenharBoca(cx, W, H, f, cores) {
  // estilo do desenho original: borda de cima quase reta (sorriso), fundo em U, dentes de cima, língua embaixo
  cx.clearRect(0, 0, W, H);
  const cxm = W / 2, cym = H * 0.40, larg = f.w * W, alt = f.h * H * 0.9;
  const xe = cxm - larg / 2, xd = cxm + larg / 2, yc = cym - f.s * H * 0.12;   // cantos sobem com o sorriso
  const ytopo = cym + f.s * H * 0.05;                                             // meio da borda de cima
  const yfundo = ytopo + alt * 1.33;                                              // fundo do U (a curva chega a ~75%)
  const lw = Math.max(5, H * 0.04);
  cx.lineCap = "round"; cx.lineJoin = "round";
  if (alt < H * 0.03) {                                                           // fechada: linha do sorriso
    cx.strokeStyle = cores.contorno; cx.lineWidth = lw * 1.2;
    cx.beginPath(); cx.moveTo(xe, yc);
    cx.bezierCurveTo(xe + larg * 0.3, ytopo + f.s * H * 0.12, xd - larg * 0.3, ytopo + f.s * H * 0.12, xd, yc); cx.stroke();
    return;
  }
  const caminho = () => {
    cx.beginPath(); cx.moveTo(xe, yc);
    cx.bezierCurveTo(xe + larg * 0.25, ytopo, xd - larg * 0.25, ytopo, xd, yc);
    cx.bezierCurveTo(xd - larg * 0.04, yfundo, xe + larg * 0.04, yfundo, xe, yc); cx.closePath();
  };
  caminho(); cx.fillStyle = cores.interior; cx.fill();
  cx.save(); caminho(); cx.clip();
  if (f.d > 0) { cx.fillStyle = cores.dentes; cx.fillRect(0, 0, W, ytopo + alt * f.d * 0.75); }
  if (f.l > 0) {
    cx.fillStyle = cores.lingua;
    cx.beginPath(); cx.ellipse(cxm, ytopo + alt * 1.05, larg * 0.3, alt * (0.18 + f.l * 0.45), 0, 0, Math.PI * 2); cx.fill();
  }
  cx.restore();
  caminho(); cx.strokeStyle = cores.contorno; cx.lineWidth = lw; cx.stroke();
}

export function criarRosto2D(raiz, cfg) {
  let malha = null;
  raiz.traverse((o) => { if (!malha && o.isMesh && o.geometry.attributes.uv1) malha = o; });
  if (!malha) throw new Error("rosto2d: o modelo não tem o 2º UV da pele (rode scripts/rosto_limpo.py)");
  if (!cfg.pele) throw new Error("rosto2d: falta cfg.pele (textura rosto_pele.png)");
  const b = cfg.boca || {}, [bw, bh] = b.tamanho_m || [0.17, 0.09], ret = b.na_janela;
  const cores = { contorno: "#4a2418", interior: "#3a1014", dentes: "#f6f3ec", lingua: "#e8837f", ...(b.cores || {}) };
  // atributo próprio (não briga com o uv1 do three); fora da frente da cabeça (marcado -1) vira 5: nunca cai na janela
  const g = malha.geometry;
  if (!g.attributes.uvPele) {
    const u1 = g.attributes.uv1, arr = new Float32Array(u1.count * 2);
    for (let k = 0; k < u1.count; k++) {
      // o glTF guarda v invertido em relação ao Blender (v_gltf = 1 - v_blender): desinverte; o "-1" do Blender fica em u
      const u = u1.getX(k), v = 1 - u1.getY(k), fora = u < -0.5;
      arr[k * 2] = fora ? 5 : u; arr[k * 2 + 1] = fora ? 5 : v;
    }
    g.setAttribute("uvPele", new THREE.BufferAttribute(arr, 2));
  }
  cfg.pele.colorSpace = THREE.SRGBColorSpace;
  const W = 512, H = Math.round(512 * (bh / bw));
  const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
  const cx = cv.getContext("2d");
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const original = malha.material, mat = original.clone();   // material próprio desta instância (clones dividem material)
  const dentro = "(vUvPele.x >= 0.0 && vUvPele.x <= 1.0 && vUvPele.y >= 0.0 && vUvPele.y <= 1.0)";
  mat.onBeforeCompile = (sh) => {
    sh.uniforms.peleLimpa = { value: cfg.pele };
    sh.uniforms.mapaBoca = { value: tex };
    sh.uniforms.bocaRet = { value: new THREE.Vector4(...ret) };
    sh.vertexShader = `attribute vec2 uvPele;
varying vec2 vUvPele;
` + sh.vertexShader.replace("#include <uv_vertex>", `#include <uv_vertex>
  vUvPele = uvPele;`);
    sh.fragmentShader = `uniform sampler2D peleLimpa;
uniform sampler2D mapaBoca;
uniform vec4 bocaRet;
varying vec2 vUvPele;
` + sh.fragmentShader.replace("#include <map_fragment>", `#include <map_fragment>
  if ${dentro} {
    vec4 pl = texture2D(peleLimpa, vUvPele);
    diffuseColor.rgb = mix(diffuseColor.rgb, pl.rgb, pl.a);
    vec2 ub = (vUvPele - bocaRet.xy) / bocaRet.zw;
    if (ub.x >= 0.0 && ub.x <= 1.0 && ub.y >= 0.0 && ub.y <= 1.0) {
      vec4 bc = texture2D(mapaBoca, ub);
      diffuseColor.rgb = mix(diffuseColor.rgb, bc.rgb, bc.a);
    }
  }`).replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>
  if ${dentro} {
    float aPele = texture2D(peleLimpa, vUvPele).a;
    vec3 nLisa = nonPerturbedNormal;
    // faces das paredes da boca, achatadas, ficam de costas: a luz delas vem invertida; vira para quem olha
    if (dot(nLisa, vViewPosition) < 0.0) nLisa = -nLisa;
    normal = normalize(mix(normal, nLisa, aPele));
  }`);
  };
  mat.customProgramCacheKey = () => "boca_na_pele";
  malha.material = mat;
  let ultima = "";
  return {
    aplicar(t) {
      const f = formaEm(t, cfg.visemas, cfg.transicao ?? 0.05);
      f.w *= b.escala_forma ?? 1;
      const chave = CHAVES.map((k) => f[k].toFixed(3)).join(",");
      if (chave === ultima) return;
      ultima = chave; desenharBoca(cx, W, H, f, cores); tex.needsUpdate = true;
    },
    liberar() { malha.material = original; mat.dispose(); tex.dispose(); },
  };
}
