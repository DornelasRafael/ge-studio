// Placar de plaquinhas (split-flap de estádio antigo) e peças comuns de mo01/mo05.
import React from 'react';
import {Img, staticFile} from 'remotion';
import {COR, FONTE, clamp, ease} from '../lib/tema';

export type Evento = {t: number; txt: string; dur?: number};

/** estado de uma plaquinha i no quadro f: de qual letra para qual, e o progresso da virada (0..1) */
export function estadoTile(f: number, eventos: Evento[], i: number, durPadrao = 8, stagger = 1.5) {
  let atual = ' ';
  for (let k = 0; k < eventos.length; k++) {
    const ev = eventos[k];
    const c = ev.txt[i] ?? ' ';
    const t0 = ev.t + i * stagger;
    const prox = eventos[k + 1];
    const gap = prox ? prox.t - ev.t : 99;
    const dur = Math.max(3, Math.min(ev.dur ?? durPadrao, gap * 0.85));
    if (f < t0) return {de: atual, para: atual, p: 1};
    if (c === atual) continue;
    if (f < t0 + dur) return {de: atual, para: c, p: (f - t0) / dur};
    atual = c;
  }
  return {de: atual, para: atual, p: 1};
}

const fundoTile = `linear-gradient(180deg, #24336e 0%, ${COR.marinho} 48%, #16224d 52%, ${COR.marinhoEsc} 100%)`;

const Metade: React.FC<{c: string; w: number; h: number; fs: number; cima: boolean; style?: React.CSSProperties}> = ({
  c,
  w,
  h,
  fs,
  cima,
  style,
}) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      top: cima ? 0 : h / 2,
      width: w,
      height: h / 2,
      overflow: 'hidden',
      background: fundoTile,
      backgroundSize: `${w}px ${h}px`,
      backgroundPosition: cima ? '0 0' : `0 ${-h / 2}px`,
      borderRadius: cima ? `${w * 0.09}px ${w * 0.09}px 0 0` : `0 0 ${w * 0.09}px ${w * 0.09}px`,
      backfaceVisibility: 'hidden',
      ...style,
    }}
  >
    <div
      style={{
        position: 'absolute',
        left: 0,
        top: cima ? 0 : -h / 2,
        width: w,
        height: h,
        lineHeight: `${h}px`,
        textAlign: 'center',
        fontFamily: FONTE.letreiro,
        fontSize: fs,
        color: COR.branco,
        letterSpacing: 0,
        paddingTop: fs * 0.04,
      }}
    >
      {c}
    </div>
  </div>
);

/** uma plaquinha com a virada em 3D: a metade de cima da letra velha cai, a metade de baixo da nova assenta */
export const Tile: React.FC<{de: string; para: string; p: number; w: number; h: number; fs?: number}> = ({
  de,
  para,
  p,
  w,
  h,
  fs,
}) => {
  const fz = fs ?? h * 0.82;
  const p1 = ease.power2InOut(clamp(p / 0.5)); // metade de cima caindo (0..-90)
  const p2 = clamp((p - 0.5) / 0.5);
  const a2 = 90 * (1 - ease.backOut(2.2)(p2)); // metade de baixo assentando com um quiquezinho
  const virando = p < 1 && de !== para;
  return (
    <div style={{position: 'relative', width: w, height: h, perspective: h * 4}}>
      {/* fundo: cima já mostra a nova, baixo ainda a velha */}
      <Metade c={virando ? para : para} w={w} h={h} fs={fz} cima />
      <Metade c={virando && p < 1 ? (p2 > 0 ? de : de) : para} w={w} h={h} fs={fz} cima={false} />
      {virando && p < 0.5 && (
        <Metade
          c={de}
          w={w}
          h={h}
          fs={fz}
          cima
          style={{transformOrigin: '50% 100%', transform: `rotateX(${-90 * p1}deg)`, filter: `brightness(${1 - 0.35 * p1})`}}
        />
      )}
      {virando && p >= 0.5 && (
        <Metade
          c={para}
          w={w}
          h={h}
          fs={fz}
          cima={false}
          style={{transformOrigin: '50% 0%', transform: `rotateX(${a2}deg)`, filter: `brightness(${0.75 + 0.25 * p2})`}}
        />
      )}
      {/* frestinha do meio e eixos */}
      <div style={{position: 'absolute', left: 0, top: h / 2 - 1.5, width: w, height: 3, background: 'rgba(5,10,30,0.85)'}} />
      <div
        style={{
          position: 'absolute',
          left: -2,
          top: h / 2 - h * 0.07,
          width: 4,
          height: h * 0.14,
          borderRadius: 2,
          background: '#0a1029',
        }}
      />
      <div
        style={{
          position: 'absolute',
          right: -2,
          top: h / 2 - h * 0.07,
          width: 4,
          height: h * 0.14,
          borderRadius: 2,
          background: '#0a1029',
        }}
      />
    </div>
  );
};

/** uma fileira de plaquinhas lendo uma lista de eventos */
export const Fileira: React.FC<{
  f: number;
  eventos: Evento[];
  n: number;
  w: number;
  h: number;
  gap?: number;
  fs?: number;
  durPadrao?: number;
  stagger?: number;
  aparece?: (i: number) => number; // 0..1, escala de entrada de cada plaquinha
}> = ({f, eventos, n, w, h, gap = 8, fs, durPadrao = 8, stagger = 1.5, aparece}) => (
  <div style={{display: 'flex', gap}}>
    {Array.from({length: n}, (_, i) => {
      const e = estadoTile(f, eventos, i, durPadrao, stagger);
      const a = aparece ? aparece(i) : 1;
      return (
        <div key={i} style={{transform: `scale(${a})`, opacity: clamp(a * 2)}}>
          <Tile de={e.de} para={e.para} p={e.p} w={w} h={h} fs={fs} />
        </div>
      );
    })}
  </div>
);

/** moldura do placar (caixa escura com parafusos), em volta das fileiras */
export const Moldura: React.FC<{children: React.ReactNode; pad?: number; style?: React.CSSProperties}> = ({
  children,
  pad = 16,
  style,
}) => (
  <div
    style={{
      position: 'relative',
      padding: pad,
      borderRadius: 18,
      background: 'linear-gradient(180deg, #0f1638 0%, #080d24 100%)',
      border: `4px solid ${COR.branco}`,
      boxShadow: '0 14px 36px rgba(0,0,0,0.45), inset 0 0 0 2px rgba(255,255,255,0.08)',
      ...style,
    }}
  >
    {[
      [8, 8],
      [8, -1],
      [-1, 8],
      [-1, -1],
    ].map(([x, y], k) => (
      <div
        key={k}
        style={{
          position: 'absolute',
          width: 7,
          height: 7,
          borderRadius: 4,
          background: '#3a4680',
          left: x >= 0 ? x : undefined,
          right: x < 0 ? 8 : undefined,
          top: y >= 0 ? y : undefined,
          bottom: y < 0 ? 8 : undefined,
        }}
      />
    ))}
    {children}
  </div>
);

/** a camisa recortada com contorno branco (1000x956) */
export const Camisa: React.FC<{w: number; style?: React.CSSProperties}> = ({w, style}) => (
  <Img
    src={staticFile('camisa_contorno.png')}
    style={{width: w, height: (w * 956) / 1000, display: 'block', filter: 'drop-shadow(0 12px 22px rgba(0,0,0,0.45))', ...style}}
  />
);

/** selo vermelho carimbado ("NUNCA SAI DE MODA" / "SEMPRE NA MODA") */
export const Selo: React.FC<{linhas: string[]; fs?: number; style?: React.CSSProperties}> = ({linhas, fs = 58, style}) => (
  <div
    style={{
      padding: `${fs * 0.16}px ${fs * 0.36}px ${fs * 0.1}px`,
      borderRadius: fs * 0.22,
      background: COR.vermelho,
      border: `${Math.round(fs * 0.08)}px solid ${COR.branco}`,
      boxShadow: `0 0 0 ${Math.round(fs * 0.05)}px ${COR.vermelho}, 0 10px 24px rgba(0,0,0,0.45)`,
      textAlign: 'center',
      ...style,
    }}
  >
    {linhas.map((l, k) => (
      <div
        key={k}
        style={{fontFamily: FONTE.letreiro, fontSize: fs, lineHeight: 0.98, color: COR.branco, letterSpacing: fs * 0.02, whiteSpace: 'nowrap'}}
      >
        {l}
      </div>
    ))}
  </div>
);
