// Derivado de claude-animated-shorts (MIT, (c) 2026 Mr omi). Ver LICENSE-claude-animated-shorts-MIT.txt
// Gramática de câmera genérica do estilo A (tirada de referencia-ponte/story.ts, sem o conteúdo da ponte).
// Regras (story.ts:89-94 e relatório 02, ficha 8):
//  - todo movimento é um deslize smootherstep simétrico de 18–40 quadros (24 por padrão);
//  - reenquadre maior que ½ largura de tela ou que 40 % de zoom vira CORTE SECO;
//  - plano parado nunca congela: avança 0,15–0,35 %/quadro (padrão 0,25 %/quadro);
//  - impacto = tranco de 7 quadros que troca de lado a cada quadro e decai (1 − n/7)^1,5.
// Tudo é função PURA do quadro f (30 qps fixos): nada depende do quadro anterior.

export const FPS = 30;
export type V3 = [number, number, number];
export type Cam = { pos: V3; look: V3; fov: number; roll: number };

// ---------------- contrato com a história (video/historia.ts) ----------------
export type LuzNome = "dia" | "dourado" | "noite";
/** uma chave de câmera: âncora do mundo + deslocamento da POSIÇÃO da câmera (metros, eixos do mundo) */
export interface Chave {
  ancora: string;
  deslocamento?: [number, number, number];
  fov?: number;
  /** opcional: inclinação lateral em radianos (máx. ±0,07 mantida) */
  roll?: number;
  /** opcional: desloca também o ALVO (metros, eixos do mundo) */
  alvoDesloc?: [number, number, number];
}
export interface CamPlano {
  de: Chave; para: Chave; tipo: "glide" | "push" | "dolly" | "corte";
  /** opcional: instante (s, absoluto) do centro do deslize ou do corte; padrão = meio do plano */
  em?: number;
  /** opcional: duração do deslize em quadros (18–40); padrão 24 */
  dur?: number;
  /** opcional: avanço por quadro (0,0025 = 0,25 %/q) nos trechos parados */
  ritmo?: number;
  /** opcional: raio do desfoque no infinito (px a 1080×1920); padrão automático pelo enquadramento */
  desfoque?: number;
}
export interface Plano {
  cena: string; ini: number; fim: number; luz: LuzNome;
  cam: CamPlano;
  /** tempos ABSOLUTOS (s) de impacto: tranco de 7 quadros */
  kicks?: number[];
  /** opcional: rampa (s) do começo do plano em que a luz vem da luz do plano anterior */
  transicaoLuz?: number;
}
export interface Historia { fps: 30; duracao: number; planos: Plano[] }
export type Ancoras = Record<string, { pos: [number, number, number]; alvo: [number, number, number] }>;

// ---------------- curvas ----------------
export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
/** deslize de referência: smootherstep simétrico */
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
export const mixCam = (a: Cam, b: Cam, k: number): Cam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * k) as V3, look: a.look.map((v, i) => v + (b.look[i] - v) * k) as V3,
  fov: a.fov + (b.fov - a.fov) * k, roll: a.roll + (b.roll - a.roll) * k,
});
export type Shot = Partial<Cam> & { pos: V3; look: V3 };
export const full = (c: Shot): Cam => ({ fov: 40, roll: 0, ...c });

/** fator de avanço desde f0: o assunto cresce ~rate por quadro; `punch` sobe o ritmo (bordas suaves de 8 q) nos primeiros n quadros */
export const pushK = (f: number, f0: number, rate: number, punch = 0, n = 35) => {
  const x = Math.max(0, f - f0);
  let s = rate * x;
  if (punch > rate) for (let i = 0; i < Math.min(x, n); i++) s += (punch - rate) * Math.max(0, Math.min(1, (i + 0.5) / 8, (n - i - 0.5) / 8));
  return Math.exp(-s);
};
/** dolly: a câmera desliza em direção ao alvo pelo fator k */
export const dolly = (pos: V3, look: V3, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos: [look[0] + (pos[0] - look[0]) * k, look[1] + (pos[1] - look[1]) * k, look[2] + (pos[2] - look[2]) * k], look, ...rest });
/** zoom: a câmera fica parada e tan(fov/2) encolhe por k (lente encostada em parede) */
export const zoom = (pos: V3, look: V3, fov: number, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos, look, fov: (360 / Math.PI) * Math.atan(Math.tan((fov * Math.PI) / 360) * k), ...rest });
export const rolled = (s: (f: number) => Shot, roll: number) => (f: number): Shot => ({ ...s(f), roll });

/** chaves de câmera dentro de um plano (como story.ts): cada chave corta ou desliza a partir da anterior */
export type Key = { f: number; dur?: number; cut?: boolean; s: (f: number) => Shot };
export const run = (keys: Key[], f: number) => {
  let cur = full(keys[0].s(f));
  for (let i = 1; i < keys.length; i++) {
    const k = keys[i];
    if (f < k.f) break;
    cur = k.cut ? full(k.s(f)) : mixCam(cur, full(k.s(f)), glide((f - k.f) / (k.dur ?? 24)));
  }
  return cur;
};
/** quadro em que o movimento da chave atual termina (vista do cartão escolhida por chave, não por quadro) */
export const keyEnd = (keys: Key[], f: number) => {
  let e = 0;
  for (const k of keys) if (f >= k.f) e = k.f + (k.cut ? 0 : k.dur ?? 24);
  return Math.max(f, e);
};

// ---------------- tranco de impacto ----------------
/** soma dos trancos: troca de sinal a cada quadro, decai a zero em 7 q (começa no 1º quadro no/depois do evento) */
export const kickAt = (kicks: [number, number][], t: number) => {
  let a = 0;
  for (const [t0, g] of kicks) {
    const n = Math.floor((t - t0) * FPS + 1e-6);
    if (n >= 0 && n < 7) a += g * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5;
  }
  return a;
};
/** aplica o tranco: desloca o ponto de olhar ~3 px a 720p por unidade e soma 0,004 rad de roll */
export const comKick = (c: Cam, a: number): Cam => {
  if (!a) return c;
  const d: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const L = Math.hypot(...d), h = Math.hypot(d[0], d[2]) || 1;
  const m = (3 / 640) * Math.tan((c.fov * Math.PI) / 360) * L * a;
  return { ...c, look: [c.look[0] - (d[2] / h) * m, c.look[1] + 0.6 * m, c.look[2] + (d[0] / h) * m], roll: c.roll + a * 0.004 };
};

// ---------------- desfoque (profundidade) ----------------
/** cInf automático: fundo desfocado só em close e plano médio. h = altura visível no alvo (m).
 *  close (h ≤ 1,2 m) 14 px · médio (~2,5 m) 11 px · aberto (≥ 5 m) nítido. Valores da tabela DOF da ponte. */
export const desfoqueAuto = (c: Cam) => {
  const d = Math.hypot(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]);
  const h = 2 * d * Math.tan((c.fov * Math.PI) / 360);
  if (h <= 1.2) return 14;
  if (h <= 2.5) return 14 - 3 * (h - 1.2) / 1.3;
  return 11 * (1 - smooth((h - 2.5) / 2.5));
};

// ---------------- planos da história -> câmera ----------------
const add = (a: V3, b?: [number, number, number]): V3 => (b ? [a[0] + b[0], a[1] + b[1], a[2] + b[2]] : [a[0], a[1], a[2]]);
export const resolverChave = (k: Chave, ancoras: Ancoras): Cam => {
  const a = ancoras[k.ancora];
  if (!a) throw new Error(`câmera: âncora "${k.ancora}" não existe no mundo (veja video/ANCORAS.md)`);
  return { pos: add(a.pos, k.deslocamento), look: add(a.alvo, k.alvoDesloc), fov: k.fov ?? 40, roll: k.roll ?? 0 };
};
const mesma = (a: Cam, b: Cam) => a.pos.every((v, i) => Math.abs(v - b.pos[i]) < 1e-6) && a.look.every((v, i) => Math.abs(v - b.look[i]) < 1e-6) && Math.abs(a.fov - b.fov) < 1e-6;
const pushed = (c: Cam, k: number): Cam => ({ ...c, ...dolly(c.pos, c.look, k) });

/** quanto o reenquadre de -> para é grande: deslocamento do alvo na tela (em larguras) e razão de zoom */
export const reenquadre = (a: Cam, b: Cam) => {
  const fw = [a.look[0] - a.pos[0], a.look[1] - a.pos[1], a.look[2] - a.pos[2]], L = Math.hypot(...fw);
  const f = fw.map((v) => v / L), r0 = [f[2], 0, -f[0]], rl = Math.hypot(r0[0], r0[2]) || 1, r = [r0[0] / rl, 0, r0[2] / rl];
  const up = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]];
  const v = [b.look[0] - a.pos[0], b.look[1] - a.pos[1], b.look[2] - a.pos[2]];
  const z = v[0] * f[0] + v[1] * f[1] + v[2] * f[2];
  const ty = Math.tan((a.fov * Math.PI) / 360), tx = ty * (9 / 16);
  const x = z > 0.01 ? Math.abs((v[0] * r[0] + v[1] * r[1] + v[2] * r[2]) / (z * tx)) / 2 : 9;
  const y = z > 0.01 ? Math.abs((v[0] * up[0] + v[1] * up[1] + v[2] * up[2]) / (z * ty)) / 2 : 9;
  const hA = Math.hypot(...fw) * ty, hB = Math.hypot(b.look[0] - b.pos[0], b.look[1] - b.pos[1], b.look[2] - b.pos[2]) * Math.tan((b.fov * Math.PI) / 360);
  return { deslocTela: Math.max(x, y), zoom: Math.max(hA / hB, hB / hA) };
};

export type CameraDoPlano = { cam: (f: number) => Cam; tipo: CamPlano["tipo"]; aviso?: string; f0: number; f1: number };

/** monta a função de câmera de um plano (validada uma vez). f = quadro absoluto. */
export const cameraDoPlano = (p: Plano, ancoras: Ancoras): CameraDoPlano => {
  const f0 = Math.round(p.ini * FPS), f1 = Math.max(f0 + 1, Math.round(p.fim * FPS));
  const A = resolverChave(p.cam.de, ancoras), B = resolverChave(p.cam.para, ancoras);
  const rate = p.cam.ritmo ?? 0.0025;
  let tipo = p.cam.tipo, aviso: string | undefined;
  const fm = p.cam.em !== undefined ? Math.round(p.cam.em * FPS) : Math.round((f0 + f1) / 2);
  if (tipo === "glide" && !mesma(A, B)) {
    const r = reenquadre(A, B);
    if (r.deslocTela > 0.5 || r.zoom > 1.4) {
      aviso = `plano ${p.cena} ${p.ini}s: deslize grande demais (tela ${r.deslocTela.toFixed(2)} larguras, zoom ${r.zoom.toFixed(2)}×) -> virou corte seco`;
      tipo = "corte";
    }
  }
  let cam: (f: number) => Cam;
  if (tipo === "push") {
    if (mesma(A, B)) cam = (f) => pushed(A, pushK(f, f0, rate));
    else cam = (f) => {
      // avanço em ritmo constante (razão de distância exponencial) de `de` até `para`
      const u = clamp01((f - f0) / Math.max(1, f1 - 1 - f0));
      const m = mixCam(A, B, u);
      const dA = Math.hypot(A.pos[0] - A.look[0], A.pos[1] - A.look[1], A.pos[2] - A.look[2]);
      const dB = Math.hypot(B.pos[0] - B.look[0], B.pos[1] - B.look[1], B.pos[2] - B.look[2]);
      const dM = Math.hypot(m.pos[0] - m.look[0], m.pos[1] - m.look[1], m.pos[2] - m.look[2]) || 1;
      const want = Math.exp(Math.log(dA) + (Math.log(dB) - Math.log(dA)) * u);
      return pushed(m, want / dM);
    };
  } else if (tipo === "dolly") {
    cam = (f) => {
      // viagem linear com bordas suaves de 6 q (sem tranco de velocidade no meio)
      const n = Math.max(1, f1 - 1 - f0), x = clamp01((f - f0) / n), e = Math.min(0.25, 6 / n);
      const u = x < e ? (x * x) / (2 * e * (1 - e)) : x > 1 - e ? 1 - ((1 - x) * (1 - x)) / (2 * e * (1 - e)) : (x - e / 2) / (1 - e);
      return mixCam(A, B, u);
    };
  } else if (tipo === "corte") {
    if (mesma(A, B)) cam = (f) => pushed(A, pushK(f, f0, rate));
    else cam = (f) => (f < fm ? pushed(A, pushK(f, f0, rate)) : pushed(B, pushK(f, fm, rate)));
  } else {
    // glide: segura `de` (avançando) -> desliza `dur` q centrado em fm -> segura `para` (avançando)
    const dur = Math.max(18, Math.min(40, p.cam.dur ?? 24, Math.max(18, f1 - f0)));
    const k0 = Math.max(f0, Math.min(f1 - dur, fm - Math.round(dur / 2)));
    const keys: Key[] = [
      { f: f0, s: (f) => pushed(A, pushK(f, f0, rate)) },
      { f: k0, dur, s: (f) => pushed(B, pushK(f, k0, rate)) },
    ];
    cam = mesma(A, B) ? (f) => pushed(A, pushK(f, f0, rate)) : (f) => run(keys, f);
  }
  return { cam, tipo, aviso, f0, f1 };
};

/** índice do plano que contém o tempo t (o último vale até o fim) */
export const planoEm = (H: Historia, t: number) => {
  const ps = H.planos;
  for (let i = 0; i < ps.length; i++) if (t >= ps[i].ini && t < ps[i].fim) return i;
  if (ps.length && t < ps[0].ini) return 0;
  return Math.max(0, ps.length - 1);
};
/** todos os trancos da história como [t, ganho] */
export const trancosDe = (H: Historia): [number, number][] => H.planos.flatMap((p) => (p.kicks ?? []).map((t) => [t, 1] as [number, number]));
