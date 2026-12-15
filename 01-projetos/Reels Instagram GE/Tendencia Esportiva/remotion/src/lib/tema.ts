// Base comum das animações do Reels "Tendência Esportiva" (GE).
// Tudo é função do quadro (useCurrentFrame): sem relógio, sem Math.random. Cada render sai idêntico.
import {continueRender, delayRender, staticFile} from 'remotion';
import base from '../base.json';

export const BASE = base as any;
export const FPS = 30;
export const W = 1080;
export const H = 1920;

// ---- cores tiradas da camisa XV de Setembro
export const COR = {
  marinho: '#1c2a5c',
  marinhoEsc: '#111a3d',
  marinhoProf: '#0b1230',
  royal: '#2a50b8',
  royalClaro: '#3d66d6',
  vermelho: '#c62a34',
  vermelhoVivo: '#e3343f',
  branco: '#ffffff',
  gelo: '#eef2fb',
};

// ---- áreas da tela (Reels 9:16)
export const AREA = {
  topoLivreY: 200, // acima disso fica a interface do Reels
  faixaTopo: [220, 600] as const, // letreiros de sobreposição
  legendaY: 1190, // centro da legenda (~62%)
  legendaFaixa: [1056, 1344] as const, // telas cheias deixam essa faixa sem nada importante
  botoesX: 900, // à direita disso, de y 1100 a 1750, ficam os botões
};

// ---- fontes (as mesmas da assinatura da GE Fishing)
export const FONTE = {
  letreiro: "'League Gothic', 'Arial Narrow', sans-serif",
  texto: "'Montserrat', Arial, sans-serif",
};
if (typeof window !== 'undefined' && typeof document !== 'undefined' && !(window as any).__fontesTE) {
  (window as any).__fontesTE = true;
  const h = delayRender('fontes');
  const lista: [string, string, string][] = [
    ['League Gothic', 'league-gothic-latin-400-normal.woff2', '400'],
    ['Montserrat', 'montserrat-latin-700-normal.woff2', '700'],
    ['Montserrat', 'montserrat-latin-900-normal.woff2', '900'],
  ];
  Promise.all(
    lista.map(([fam, arq, peso]) => {
      const ff = new FontFace(fam, `url(${staticFile('fontes/' + arq)}) format('woff2')`, {weight: peso});
      return ff.load().then((x) => (document.fonts as any).add(x));
    })
  )
    .then(() => continueRender(h))
    .catch((e) => {
      console.error('fonte não carregou', e);
      continueRender(h);
    });
}

// ---- tempo e curvas (nomes do GSAP, valores do oficio-motion.md)
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
/** progresso 0..1 de f entre a e b (quadros) */
export const prog = (f: number, a: number, b: number) => (b === a ? (f >= b ? 1 : 0) : clamp((f - a) / (b - a)));
export const ease = {
  linear: (u: number) => u,
  expoOut: (u: number) => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * u)),
  expoIn: (u: number) => (u <= 0 ? 0 : Math.pow(2, 10 * u - 10)),
  power2Out: (u: number) => 1 - Math.pow(1 - u, 3),
  power3Out: (u: number) => 1 - Math.pow(1 - u, 4),
  power3In: (u: number) => u * u * u * u,
  power4In: (u: number) => u * u * u * u * u,
  power2InOut: (u: number) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2),
  power4InOut: (u: number) => (u < 0.5 ? 16 * u * u * u * u * u : 1 - Math.pow(-2 * u + 2, 5) / 2),
  expoInOut: (u: number) =>
    u <= 0 ? 0 : u >= 1 ? 1 : u < 0.5 ? Math.pow(2, 20 * u - 10) / 2 : (2 - Math.pow(2, -20 * u + 10)) / 2,
  power1InOut: (u: number) => (u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2),
  sineOut: (u: number) => Math.sin((u * Math.PI) / 2),
  sineInOut: (u: number) => -(Math.cos(Math.PI * u) - 1) / 2,
  backOut: (s = 1.7) => (u: number) => 1 + (s + 1) * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2),
};
/** valor animado: de 'de' para 'para' entre os quadros a e b, com a curva dada */
export const tw = (f: number, a: number, b: number, de: number, para: number, curva: (u: number) => number = ease.power3Out) =>
  lerp(de, para, curva(prog(f, a, b)));
/** mola subamortecida: 0 -> 1 com overshoot. s em segundos, z amortecimento (0..1), hz frequência */
export const mola = (s: number, z = 0.45, hz = 2.2) => {
  if (s <= 0) return 0;
  const w = 2 * Math.PI * hz;
  const wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * s) * (Math.cos(wd * s) + ((z * w) / wd) * Math.sin(wd * s));
};
/** mola a partir do quadro f0 */
export const molaF = (f: number, f0: number, z = 0.45, hz = 2.2) => mola((f - f0) / FPS, z, hz);
/** pulso que decai (para "estalos" e tremores) */
export const pulso = (f: number, f0: number, amp = 0.06, hz = 3, dec = 7) => {
  const s = (f - f0) / FPS;
  return s <= 0 ? 0 : amp * Math.exp(-dec * s) * Math.sin(2 * Math.PI * hz * s);
};
/** número pseudoaleatório fixo por índice */
export const hash = (i: number) => {
  const s = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};
/** segundos da sequência -> quadro */
export const q = (seg: number) => Math.round(seg * FPS);
