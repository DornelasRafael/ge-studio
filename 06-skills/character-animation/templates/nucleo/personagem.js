// Núcleo de animação de personagens 3D (three.js puro, sem React, sem Remotion, sem HyperFrames).
// Regra de ouro: a pose é FUNÇÃO PURA do tempo t (segundos). Nada de relógio, rAF, crossFadeTo/fadeIn/warp
// nem mixer.update(delta) acumulado: a cada quadro setamos tempo e peso de cada ação e chamamos mixer.update(0).
// Assim qualquer quadro pode ser renderizado em qualquer ordem (Remotion paralelo, HyperFrames hf-seek).
import * as THREE from "three";
import { clone as clonarComEsqueleto } from "three/examples/jsm/utils/SkeletonUtils.js";

const EPS = 1e-4;
const suave = (x) => { const k = Math.min(1, Math.max(0, x)); return k * k * (3 - 2 * k); };
const grau = (v) => (v || 0) * Math.PI / 180;
const lerp = (a, b, k) => a + (b - a) * k;
const lerp3 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
// o GLTFLoader limpa nomes de nós (tira . : / [ ]): "Shoulder.R" vira "ShoulderR". Aceitamos os dois.
export const nomeOsso = (n) => THREE.PropertyBinding.sanitizeNodeName(String(n));
const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

/** Tira o deslocamento horizontal (X/Z) do osso raiz/quadril: o clipe passa a andar "no lugar". */
export function clipeNoLugar(clipe, ossoRaiz = "Hips") {
  const c = clipe.clone();
  for (const tr of c.tracks) {
    const [no, prop] = [tr.name.slice(0, tr.name.lastIndexOf(".")), tr.name.slice(tr.name.lastIndexOf(".") + 1)];
    if (prop !== "position" || !no.toLowerCase().endsWith(nomeOsso(ossoRaiz).toLowerCase())) continue;
    const v = tr.values, x0 = v[0], z0 = v[2];
    for (let i = 0; i < v.length; i += 3) { v[i] = x0; v[i + 2] = z0; }
  }
  return c;
}

/** Tira o giro em torno do eixo vertical (Y do pai) do osso raiz/quadril e põe o da pose de repouso: o corpo fica
 *  de frente para a câmera. Os presets do Meshy viram o quadril (até 80° no Idle) e o personagem acabava de costas. */
export function clipeSemGiro(clipe, ossoRaiz = "Hips", qRepouso = null, eixo = new THREE.Vector3(0, 1, 0)) {
  const c = clipe.clone();
  // eixo = vertical do mundo escrito no espaço do pai do quadril (no Meshy o pai tem rotação: não é o Y)
  const tw = (q) => {
    const d = q.x * eixo.x + q.y * eixo.y + q.z * eixo.z;
    const t = new THREE.Quaternion(eixo.x * d, eixo.y * d, eixo.z * d, q.w);
    return t.lengthSq() < 1e-12 ? new THREE.Quaternion() : t.normalize();
  };
  const alvo = qRepouso ? tw(qRepouso) : new THREE.Quaternion();
  const q = new THREE.Quaternion();
  for (const tr of c.tracks) {
    const p = tr.name.lastIndexOf("."); const no = tr.name.slice(0, p), prop = tr.name.slice(p + 1);
    if (prop !== "quaternion" || !no.toLowerCase().endsWith(nomeOsso(ossoRaiz).toLowerCase())) continue;
    const v = tr.values;
    for (let i = 0; i < v.length; i += 4) {
      q.set(v[i], v[i + 1], v[i + 2], v[i + 3]);
      // q = giro_vertical (no espaço do pai, à esquerda) * resto  ->  giro_vertical_do_repouso * resto
      const sw = tw(q).invert().multiply(q);
      sw.premultiply(alvo).normalize(); v[i] = sw.x; v[i + 1] = sw.y; v[i + 2] = sw.z; v[i + 3] = sw.w;
    }
  }
  return c;
}

/** Clipe só com as faixas dos ossos pedidos (para camadas: ex. só braço direito acenando). */
export function clipeMascarado(clipe, ossos) {
  const s = new Set(ossos.map(nomeOsso));
  const c = clipe.clone();
  c.tracks = c.tracks.filter((tr) => s.has(tr.name.slice(0, tr.name.lastIndexOf("."))));
  return c;
}

/** Renomeia faixas de um clipe de outro personagem (mapa origem->destino). Só vale com esqueletos compatíveis
 *  (mesma pose de repouso). Para poses de repouso diferentes use SkeletonUtils.retargetClip (ver references/animation.md). */
export function renomearClipe(clipe, mapa) {
  const c = clipe.clone();
  for (const tr of c.tracks) {
    const p = tr.name.lastIndexOf("."); const no = tr.name.slice(0, p);
    const m = mapa[no] ?? Object.entries(mapa).find(([k]) => nomeOsso(k) === no)?.[1];
    if (m) tr.name = nomeOsso(m) + tr.name.slice(p);
  }
  return c;
}

/** Ossos descendentes de um osso (inclusive), para máscaras do tipo "metade de cima". */
export function ossosAbaixo(raiz, nome) {
  const o = raiz.getObjectByName(nomeOsso(nome)); const out = [];
  if (o) o.traverse((x) => { if (x.isBone) out.push(x.name); });
  return out;
}

/** Converte o contrato (references/contrato.md) em blocos com tempos absolutos. */
export function normalizarRoteiro(contrato) {
  const lista = Array.isArray(contrato) ? contrato : (contrato.sequencia || [contrato]);
  let cursor = 0;
  const blocos = lista.map((b) => {
    const start = b.start ?? cursor;
    const duration = b.duration ?? 2;
    cursor = start + duration;
    return { animation: b.animation, start, duration, speed: b.speed ?? 1, loop: b.loop ?? false,
      transition: b.transition ?? 0.3, offset: b.offset ?? 0,
      position: b.position, to: b.to, rotation: b.rotation, scale: b.scale, face_direction: b.face_direction ?? false };
  }).sort((a, b) => a.start - b.start);
  const base = Array.isArray(contrato) ? {} : contrato;
  return { blocos, camadas: base.camadas || [], articulacoes: base.articulacoes || [], expressoes: base.expressoes || [],
    fala: base.fala || null, piscar: base.piscar ?? false, vida: base.vida || null, maos: base.maos || [],
    position: base.position || [0, 0, 0], rotation: base.rotation || [0, 0, 0], scale: base.scale ?? 1 };
}

/**
 * Cria um personagem a partir de um gltf carregado (GLTFLoader/useGLTF) e do manifesto (personagem.json).
 * opcoes.clonar: true quando o mesmo modelo aparece mais de uma vez na cena (SkeletonUtils.clone).
 * opcoes.clipesExtras: AnimationClip[] vindos da biblioteca local de movimentos.
 */
export function criarPersonagem(gltf, manifesto = {}, opcoes = {}) {
  const raiz = opcoes.clonar ? clonarComEsqueleto(gltf.scene) : gltf.scene;
  const ossoRaiz = manifesto.osso_raiz || "Hips";
  const malhasMorph = [];
  const repouso = []; // pose de repouso de todos os ossos: cada quadro parte dela (nada acumula entre quadros)
  raiz.traverse((o) => {
    if (o.isBone) repouso.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]);
    if (o.isSkinnedMesh || o.isMesh) o.frustumCulled = false; // caixa do skin é estática: personagem andando some
    if (o.morphTargetDictionary) malhasMorph.push(o);
  });
  const todos = [...(gltf.animations || []), ...(opcoes.clipesExtras || [])];
  const porNome = new Map(todos.map((c) => [c.name, c]));
  const movs = manifesto.movimentos || {}; // id padronizado -> { clipe, no_lugar }
  const mixer = new THREE.AnimationMixer(raiz);
  const acoes = new Map(); // id -> { acao, clipe }

  function resolver(id) {
    if (acoes.has(id)) return acoes.get(id);
    const m = movs[id]; const nomeClipe = typeof m === "string" ? m : m?.clipe || id;
    let clipe = porNome.get(nomeClipe);
    if (!clipe) throw new Error(`movimento "${id}" sem clipe (procurado "${nomeClipe}"); disponíveis: ${[...porNome.keys()].join(", ")}`);
    if (m && m.no_lugar) clipe = clipeNoLugar(clipe, ossoRaiz);
    if (m && (m.sem_giro ?? manifesto.sem_giro)) {
      const r = repouso.find(([o]) => o.name === nomeOsso(ossoRaiz));
      let eixo = new THREE.Vector3(0, 1, 0);
      if (r && r[0].parent) {
        raiz.updateMatrixWorld(true);
        const qp = new THREE.Quaternion(); r[0].parent.getWorldQuaternion(qp);
        eixo = new THREE.Vector3(0, 1, 0).applyQuaternion(qp.invert()).normalize();
      }
      clipe = clipeSemGiro(clipe, ossoRaiz, r ? r[2] : null, eixo);
    }
    const acao = mixer.clipAction(clipe);
    acao.setLoop(THREE.LoopRepeat, Infinity); // o tempo é nosso: nunca deixa o three desligar a ação
    acao.play(); acao.setEffectiveWeight(0);
    const r = { acao, clipe }; acoes.set(id, r); return r;
  }

  function tempoLocal(b, t, dur) {
    let lt = (Math.max(0, t - b.start)) * b.speed + b.offset;
    if (b.loop) { lt = ((lt % dur) + dur) % dur; if (b.loop !== true && lt + 0 >= 0) { const n = b.loop; if ((t - b.start) * b.speed >= n * dur) lt = dur - EPS; } }
    return Math.min(Math.max(lt, 0), dur - EPS);
  }

  const morphNome = (id) => (manifesto.expressoes && manifesto.expressoes[id]) || id;
  function setMorph(nome, valor) {
    for (const m of malhasMorph) { const i = m.morphTargetDictionary[nome]; if (i !== undefined) m.morphTargetInfluences[i] = valor; }
  }
  const _q = new THREE.Quaternion(), _e = new THREE.Euler();
  const ossos = new Map();
  const osso = (n) => { if (!ossos.has(n)) ossos.set(n, raiz.getObjectByName(nomeOsso(n)) || null); return ossos.get(n); };
  function girar(nome, r, k = 1) {
    const o = osso(nome); if (!o || !k) return;
    _q.setFromEuler(_e.set(grau(r[0]) * k, grau(r[1]) * k, grau(r[2]) * k)); o.quaternion.multiply(_q);
  }
  // ruído suave determinístico (soma de senos com fases do hash): balanço natural sem relógio
  const ruido = (t, semente, periodo) => {
    let v = 0; for (let j = 1; j <= 3; j++) v += Math.sin(2 * Math.PI * t * j / periodo * (1 + 0.37 * hash(semente + j)) + 6.283 * hash(semente * 7 + j)) / j;
    return v / 1.83;
  };
  // limita a torção do tronco (linha dos ombros vs. linha do quadril) a ±max graus, girando a base da coluna em
  // torno do vertical do mundo: os clipes do Meshy torcem até ~35° e o personagem parecia virar de lado
  const _a = new THREE.Vector3(), _b = new THREE.Vector3(), _c = new THREE.Vector3(), _d = new THREE.Vector3(), _qp = new THREE.Quaternion();
  function endireitarTronco(max) {
    const n = { quadril_e: "LeftUpLeg", quadril_d: "RightUpLeg", ombro_e: "LeftShoulder", ombro_d: "RightShoulder", base: "Spine02", ...(manifesto.ossos_vida || {}) };
    const qe = osso(n.quadril_e), qd = osso(n.quadril_d), oe = osso(n.ombro_e), od = osso(n.ombro_d), base = osso(n.base);
    if (!qe || !qd || !oe || !od || !base) return;
    raiz.updateMatrixWorld(true);
    qe.getWorldPosition(_a); qd.getWorldPosition(_b); oe.getWorldPosition(_c); od.getWorldPosition(_d);
    let tor = Math.atan2(_c.z - _d.z, _c.x - _d.x) - Math.atan2(_a.z - _b.z, _a.x - _b.x);
    tor = Math.atan2(Math.sin(tor), Math.cos(tor));
    const lim = grau(max), exc = tor - Math.max(-lim, Math.min(lim, tor));
    if (Math.abs(exc) < 1e-4) return;
    base.parent.getWorldQuaternion(_qp);
    const eixo = new THREE.Vector3(0, 1, 0).applyQuaternion(_qp.invert()).normalize();
    base.quaternion.premultiply(_q.setFromAxisAngle(eixo, exc));
  }
  // limita o giro da cabeça em relação ao peito (o Idle do Meshy olha em volta até ~60°): o olhar fica com a camada "vida"
  let calibCabeca = null;
  const _e1 = new THREE.Vector3(), _e2 = new THREE.Vector3();
  function anguloCabeca(n) {
    const oe = osso(n.ombro_e), od = osso(n.ombro_d), h = osso(n.cabeca), f = osso(n.frente_cabeca), pe = osso(n.pescoco);
    if (!oe || !od || !h || !f || !pe) return null;
    raiz.updateMatrixWorld(true);
    oe.getWorldPosition(_c); od.getWorldPosition(_d); h.getWorldPosition(_e1); f.getWorldPosition(_e2);
    const v = Math.atan2(_e2.x - _e1.x, _e2.z - _e1.z) + Math.atan2(_c.z - _d.z, _c.x - _d.x);
    return Math.atan2(Math.sin(v), Math.cos(v));
  }
  function endireitarCabeca(max) {
    const n = { ombro_e: "LeftShoulder", ombro_d: "RightShoulder", cabeca: "Head", frente_cabeca: "headfront", pescoco: "neck", ...(manifesto.ossos_vida || {}) };
    if (calibCabeca === null) return;
    const a = anguloCabeca(n); if (a === null) return;
    let rel = a - calibCabeca; rel = Math.atan2(Math.sin(rel), Math.cos(rel));
    const lim = grau(max), exc = rel - Math.max(-lim, Math.min(lim, rel));
    if (Math.abs(exc) < 1e-4) return;
    const pe = osso(n.pescoco); pe.parent.getWorldQuaternion(_qp);
    const eixo = new THREE.Vector3(0, 1, 0).applyQuaternion(_qp.invert()).normalize();
    pe.quaternion.premultiply(_q.setFromAxisAngle(eixo, -exc));
  }
  // poses de mão (ossos de dedo do scripts/dedos.py): manifesto.poses_mao = { nome: { Dedo: [grau1, grau2] } }
  // giro em X local (negativo = fecha). Base = pose "relaxada" (se existir); cada pedido em R.maos cruza por envelope.
  function aplicarMaos(t, pedidos) {
    const P = manifesto.poses_mao; if (!P) return;
    for (const lado of ["Right", "Left"]) {
      const alvo = {}; const base = P.relaxada || {};
      for (const [d, v] of Object.entries(base)) alvo[d] = [v[0], v[1]];
      for (const m of pedidos) {
        if ((m.lado || "Right") !== lado) continue;
        const env = envelope(t, m.start ?? 0, m.duration ?? 1e9, m.transition ?? 0.2); if (env <= 0) continue;
        const pose = P[m.pose] || {};
        for (const [d, v] of Object.entries(pose)) { const a = alvo[d] || [0, 0]; alvo[d] = [a[0] + (v[0] - a[0]) * env, a[1] + (v[1] - a[1]) * env]; }
      }
      const ei = manifesto.eixo_dedos ?? 0, rot = (g) => { const r = [0, 0, 0]; r[ei] = g; return r; };   // eixo da dobra (conferir em prévia)
      for (const [d, v] of Object.entries(alvo)) { girar(`${lado}Hand${d}1`, rot(v[0])); girar(`${lado}Hand${d}2`, rot(v[1])); }
    }
  }
  /** Camada de vida (Narration-Driven Gestures): respiração, balanço da cabeça e olhar. Tudo função de t. */
  function aplicarVida(t, V) {
    const nomes = { tronco: "Spine01", peito: "Spine", pescoco: "neck", cabeca: "Head", ombro_e: "LeftShoulder", ombro_d: "RightShoulder", ...(manifesto.ossos_vida || {}), ...(V.ossos || {}) };
    const sem = V.semente ?? 1;
    if (V.respirar !== false) {                       // respiração: peito sobe e ombros acompanham
      const r = V.respirar || {}, amp = r.amplitude ?? 1.2, per = r.periodo ?? 3.8;
      const b = 0.5 - 0.5 * Math.cos(2 * Math.PI * t / per);
      girar(nomes.peito, [-amp * b, 0, 0]); girar(nomes.tronco, [-amp * 0.4 * b, 0, 0]);
      girar(nomes.ombro_e, [0, 0, amp * 0.8 * b]); girar(nomes.ombro_d, [0, 0, -amp * 0.8 * b]);
    }
    if (V.cabeca !== false) {                         // balanço leve da cabeça (nunca parada)
      const c = V.cabeca || {}, amp = c.amplitude ?? 2.5, per = c.periodo ?? 6;
      girar(nomes.cabeca, [amp * 0.6 * ruido(t, sem, per), amp * ruido(t, sem + 11, per * 1.3), amp * 0.5 * ruido(t, sem + 23, per * 0.9)]);
    }
    // olhar: [{start, duration, transition, yaw, pitch}] em graus (+yaw = esquerda do personagem, +pitch = para cima)
    let yaw = 0, pitch = 0;
    for (const o of V.olhar || []) {
      const env = envelope(t, o.start ?? 0, o.duration ?? 1e9, o.transition ?? 0.35);
      yaw += (o.yaw || 0) * env; pitch += (o.pitch || 0) * env;
    }
    if (yaw || pitch) {                               // divide entre pescoço e cabeça (mais natural que só a cabeça)
      const sinal = V.sinal_olhar || manifesto.sinal_olhar || [-1, 1];   // eixos do rig: conferir 1 quadro
      girar(nomes.pescoco, [sinal[0] * pitch * 0.4, sinal[1] * yaw * 0.4, 0]);
      girar(nomes.cabeca, [sinal[0] * pitch * 0.6, sinal[1] * yaw * 0.6, 0]);
    }
  }

  /** Aplica a pose do instante t (segundos, relativo ao início do personagem). */
  function poseEm(t, roteiro) {
    const R = roteiro.blocos ? roteiro : normalizarRoteiro(roteiro);
    for (const { acao } of acoes.values()) acao.setEffectiveWeight(0);
    for (const [o, p, q, e] of repouso) { o.position.copy(p); o.quaternion.copy(q); o.scale.copy(e); }
    for (const m of malhasMorph) m.morphTargetInfluences.fill(0);
    if (calibCabeca === null && manifesto.sem_giro) {   // referência: cabeça x peito na pose de repouso (uma vez)
      calibCabeca = anguloCabeca({ ombro_e: "LeftShoulder", ombro_d: "RightShoulder", cabeca: "Head", frente_cabeca: "headfront", pescoco: "neck", ...(manifesto.ossos_vida || {}) }) ?? 0;
    }

    // bloco atual = último que já começou; anterior cruza dentro de "transition"
    let i = -1; for (let k = 0; k < R.blocos.length; k++) if (R.blocos[k].start <= t + EPS) i = k;
    if (i < 0) i = 0;
    const atual = R.blocos[i] || { animation: null, start: 0, transition: 0 }, anterior = i > 0 ? R.blocos[i - 1] : null; // sem blocos: pose de repouso
    const kTrans = anterior && atual.transition > 0 ? suave((t - atual.start) / atual.transition) : 1;
    let pesoClipes = 0;
    const usar = (b, peso, tFixo) => {
      if (!b || peso <= 0) return;
      if (b.animation === "pausa" || b.animation === "repouso" || !b.animation) return;   // "repouso": sem clipe (pose_repouso)
      pesoClipes += peso;
      const { acao, clipe } = resolver(b.animation);
      acao.time = tempoLocal(b, tFixo ?? t, clipe.duration);
      acao.setEffectiveWeight(acao.getEffectiveWeight() + peso);
    };
    // "pausa" congela o bloco anterior no ponto em que a pausa começou
    let blocoEfetivo = atual, tEfetivo = t;
    if (atual.animation === "pausa" && anterior) { blocoEfetivo = anterior; tEfetivo = atual.start; }
    usar(blocoEfetivo, kTrans, tEfetivo);
    if (anterior && kTrans < 1) {
      let ba = anterior, ta = t;
      if (anterior.animation === "pausa" && i > 1) { ba = R.blocos[i - 2]; ta = anterior.start; }
      usar(ba, 1 - kTrans, ta);
    }
    mixer.update(0);
    forcarGravacao(mixer);
    // pose de repouso procedural (ex.: braços do T abaixados) na medida em que nenhum clipe segura o corpo;
    // vem antes das camadas: um gesto em camada parte dela
    const poseRep = (R.vida && R.vida.pose_repouso) || manifesto.pose_repouso;
    const kRep = Math.max(0, 1 - pesoClipes);
    if (poseRep && kRep > 0) for (const a of poseRep) girar(a.osso, a.rot, kRep);

    // camadas mascaradas (ex.: acenar só com o braço enquanto anda), aplicadas por cima com peso
    for (const c of R.camadas) {
      const env = envelope(t, c.start, c.duration, c.transition ?? 0.2) * (c.peso ?? 1);
      if (env <= 0) continue;
      const { clipe } = resolver(c.animation);
      const lt = tempoLocal({ start: c.start, speed: c.speed ?? 1, offset: c.offset ?? 0, loop: c.loop ?? true }, t, clipe.duration);
      const ossos = new Set((c.ossos || (c.a_partir_de ? ossosAbaixo(raiz, c.a_partir_de) : [])).map(nomeOsso));
      for (const tr of clipe.tracks) {
        const p = tr.name.lastIndexOf("."); const no = tr.name.slice(0, p), prop = tr.name.slice(p + 1);
        if (!ossos.has(no) || prop !== "quaternion") continue;
        const o = raiz.getObjectByName(no); if (!o) continue;
        const v = tr.createInterpolant().evaluate(lt);
        _q.set(v[0], v[1], v[2], v[3]); o.quaternion.slerp(_q, env);
      }
    }
    aplicarMaos(t, R.maos);
    if (manifesto.sem_giro) { endireitarTronco(manifesto.giro_tronco_max ?? 10); endireitarCabeca(manifesto.giro_cabeca_max ?? 20); }
    // articulações individuais: rotação extra em graus, com entrada/saída suave
    for (const a of R.articulacoes) {
      const env = envelope(t, a.start ?? 0, a.duration ?? 1e9, a.transition ?? 0.2);
      if (env <= 0) continue;
      const o = raiz.getObjectByName(nomeOsso(a.osso)); if (!o) continue;
      const r = a.rot || [0, 0, 0];
      // osc (Hz): vai e volta (acenar com a cabeça, negar); sem osc: segura o giro
      const k = env * (a.osc ? Math.sin(2 * Math.PI * a.osc * (t - (a.start ?? 0))) : 1);
      _q.setFromEuler(_e.set(grau(r[0]) * k, grau(r[1]) * k, grau(r[2]) * k));
      o.quaternion.multiply(_q);
    }
    if (R.vida) aplicarVida(t, R.vida);
    // expressões (morph targets) com envelope
    const valores = new Map();
    for (const x of R.expressoes) {
      const env = envelope(t, x.start ?? 0, x.duration ?? 1e9, x.transition ?? 0.2) * (x.peso ?? 1);
      const n = morphNome(x.nome); valores.set(n, Math.max(valores.get(n) || 0, env));
    }
    for (const x of R.expressoes) setMorph(morphNome(x.nome), valores.get(morphNome(x.nome)) || 0);
    // piscar determinístico (só se existir morph de piscar)
    if (R.piscar) {
      const nomeP = morphNome("blink"); let v = 0;
      for (let k = 0, tt = 1.2; tt < t + 1; k++) { tt += 2.6 + hash(k) * 2.4; const d = Math.abs(t - tt); if (d < 0.09) v = Math.max(v, 1 - d / 0.09); }
      setMorph(nomeP, Math.max(v, valores.get(nomeP) || 0)); // não apaga piscada pedida em "expressoes"
    }
    // fala: boca abre durante as palavras (visema "aa" ou osso da mandíbula)
    if (R.fala) {
      const ab = aberturaBoca(t, R.fala);
      const alvo = R.fala.morph || (manifesto.fala && manifesto.fala.morph);
      const osso = R.fala.osso || (manifesto.fala && manifesto.fala.osso);
      if (alvo) setMorph(alvo, ab);
      if (osso) { const o = raiz.getObjectByName(nomeOsso(osso)); if (o) { _q.setFromEuler(_e.set(grau(R.fala.angulo ?? 18) * ab, 0, 0)); o.quaternion.multiply(_q); } }
    }
    // transformação do personagem no cenário (posição, deslocamento, rotação, escala)
    const tr = transformacaoEm(t, R);
    raiz.position.set(...tr.position);
    raiz.rotation.set(grau(tr.rotation[0]), grau(tr.rotation[1]), grau(tr.rotation[2]));
    raiz.scale.setScalar(tr.scale);
    raiz.updateMatrixWorld(true);
  }

  return {
    raiz, mixer, poseEm, normalizarRoteiro,
    clipes: () => [...porNome.keys()],
    morphs: () => [...new Set(malhasMorph.flatMap((m) => Object.keys(m.morphTargetDictionary)))],
    liberar() { mixer.stopAllAction(); mixer.uncacheRoot(raiz); },
  };
}

// O PropertyMixer do three só grava no osso quando o valor mudou desde o update anterior. Como nós mexemos nos ossos
// fora do mixer (repouso, articulações, camadas), regravamos tudo o que o mixer calculou neste quadro.
function forcarGravacao(mixer) {
  const lig = mixer._bindings, n = mixer._nActiveBindings, k = mixer._accuIndex;
  if (!lig || n === undefined || k === undefined) throw new Error("versão do three sem _bindings/_accuIndex: rever forcarGravacao");
  for (let i = 0; i < n; i++) { const b = lig[i]; b.binding.setValue(b.buffer, k * b.valueSize + b.valueSize); }
}

function envelope(t, ini, dur, trans) {
  if (t < ini || t > ini + dur) return 0;
  if (!trans) return 1;
  return Math.min(suave((t - ini) / trans), suave((ini + dur - t) / trans));
}

/** Posição/rotação/escala no instante t: cada bloco pode ter position (início) e to (fim, anda pelo cenário). */
export function transformacaoEm(t, R) {
  let pos = R.position.slice(), rot = R.rotation.slice(), esc = R.scale;
  for (const b of R.blocos) {
    if (b.start > t + EPS) break;
    const k = b.duration > 0 ? Math.min(1, Math.max(0, (t - b.start) / b.duration)) : 1;
    const p0 = b.position || pos;
    if (b.to) {
      pos = lerp3(p0, b.to, k);
      if (b.face_direction) { const dx = b.to[0] - p0[0], dz = b.to[2] - p0[2]; if (dx || dz) rot = [rot[0], Math.atan2(dx, dz) * 180 / Math.PI, rot[2]]; }
    } else if (b.position) pos = b.position.slice();
    if (b.rotation) { const r0 = rot; const kt = b.transition ? suave((t - b.start) / b.transition) : 1; rot = lerp3(r0, b.rotation, kt); }
    if (b.scale !== undefined) esc = b.scale;
  }
  return { position: pos, rotation: rot, scale: esc };
}

/** Abertura da boca 0..1 a partir de palavras [{ini,fim}] (s) ou visemas [{t,v}] — determinística. */
export function aberturaBoca(t, fala) {
  if (fala.visemas) { // [{t, v}] com v 0..1, interpola linear
    const L = fala.visemas; if (!L.length) return 0;
    if (t <= L[0].t) return L[0].v; for (let i = 1; i < L.length; i++) if (t <= L[i].t) { const a = L[i - 1], b = L[i]; return lerp(a.v, b.v, (t - a.t) / (b.t - a.t || 1)); }
    return L[L.length - 1].v;
  }
  const ritmo = fala.silabas_por_s ?? 6;
  for (const p of fala.palavras || []) {
    const ini = p.ini ?? p.start, fim = p.fim ?? p.end;
    if (t >= ini && t <= fim) {
      const borda = Math.min(suave((t - ini) / 0.05), suave((fim - t) / 0.05));
      const silaba = 0.5 - 0.5 * Math.cos(2 * Math.PI * ritmo * (t - ini));
      return (fala.intensidade ?? 0.9) * borda * (0.25 + 0.75 * silaba);
    }
  }
  return 0;
}
