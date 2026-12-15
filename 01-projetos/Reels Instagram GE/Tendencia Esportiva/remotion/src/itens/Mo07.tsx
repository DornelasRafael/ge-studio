// mo07 · Assinatura GE: "a costura desenha a mão" (depois da fala; 150 quadros; tela cheia opaca)
// Uniforme se faz costurando: as listras da camisa sobem, uma listra vermelha vira linha de costura que desenha o contorno
// da mão GE, a mão preenche de branco com mola, o "GE" e o ® entram, e a frase fecha com o "GE!" vermelho estalando.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, hash, lerp, molaF, prog, pulso, tw} from '../lib/tema';
import {LOGO_LETRAS, LOGO_MAO, LOGO_REGISTRO} from './mo07_logo';

// ---- tempos (quadros relativos ao início do item)
export const MO07 = {
  listras: 0, // listras sobem em cascata (0 a ~26)
  listraVermelha: 10, // a listra vermelha central dispara para cima
  costura: 22, // a costura começa a desenhar a mão
  costuraFim: 50,
  preenche: 50, // a mão preenche de branco (mola)
  letras: 56, // "GE" sobe
  registro: 64, // ® aparece
  linha1: 62, // VEM PRA MAIOR,
  linha2: 80, // VEM PRA MELHOR,
  linha3: 98, // VEM PRA GE!
  ge: 102, // "GE!" estala + pulso da logo
  dur: 150,
};

// ---- logo: viewBox 42,14 x 87,25 em escala K, centralizado
const K = 6.6;
const LOGO_W = 42.1411 * K;
const LX = 540 - LOGO_W / 2;
const LY = 400;
const MAO_C: [number, number] = [LX + 20 * K, LY + 32 * K]; // centro aproximado da mão (px)
const MAO_BASE: [number, number] = [LX + 19.5 * K, LY + 60.8 * K]; // ponto mais baixo da mão
const LOGO_C: [number, number] = [540, LY + 44 * K];
const TR_LOGO = 'matrix(1,0,0,-1,1,86.2508)';

// ---- listras finas (como as da camisa): x, cor, altura do topo, atraso
type Listra = {x: number; cor: string; topo: number; atraso: number; w: number};
const LISTRAS: Listra[] = (() => {
  const l: Listra[] = [];
  const xs = [70, 150, 228, 300, 372, 708, 780, 852, 930, 1010];
  xs.forEach((x, i) => {
    const borda = x < 330 || x > 750;
    const topo = borda ? 780 + 420 * hash(i + 3) : 1610 + 130 * hash(i + 9);
    const atraso = Math.abs(x - 540) < 300 ? 2 + 2 * (i % 3) : 0 + 3 * (i % 4);
    // par branco + vermelho, como na camisa
    l.push({x, cor: COR.branco, topo, atraso, w: 4});
    l.push({x: x + 12, cor: COR.vermelho, topo: topo + 46, atraso: atraso + 2, w: 4});
  });
  return l;
})();
// faixas largas (marinho e royal alternadas), bem discretas
const FAIXAS = Array.from({length: 12}, (_, i) => ({x: i * 90, royal: i % 2 === 1}));

const Linha: React.FC<{f: number; t0: number; top: number; children: React.ReactNode}> = ({f, t0, top, children}) => {
  const o = clamp(prog(f, t0, t0 + 7));
  const y = tw(f, t0, t0 + 14, 36, 0, ease.power3Out);
  const b = lerp(8, 0, ease.expoOut(prog(f, t0, t0 + 8)));
  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        width: 1080,
        top,
        textAlign: 'center',
        fontFamily: FONTE.letreiro,
        fontSize: 128,
        lineHeight: 1,
        letterSpacing: 2,
        color: COR.branco,
        textTransform: 'uppercase',
        opacity: o,
        transform: `translateY(${y}px)`,
        filter: b > 0.05 ? `blur(${b}px)` : undefined,
        textShadow: '0 6px 18px rgba(5,10,30,0.45)',
      }}
    >
      {children}
    </div>
  );
};

export const Mo07: React.FC = () => {
  const f = useCurrentFrame();
  const T = MO07;

  // ---- câmera: aproximação ease-out por fora + deriva linear por dentro (camadas separadas, sem engasgo)
  const camFora = tw(f, 0, 110, 0.94, 1.0, ease.power2Out);
  const camDentro = lerp(1, 1.03, f / T.dur);
  const camY = lerp(0, -16, f / T.dur);
  // fundo com metade do movimento (paralaxe)
  const fundoEsc = 1.03 + 0.5 * (camFora * camDentro - 0.94); // nunca menor que 1 (sem borda)

  // ---- listras: sobem em cascata e continuam subindo devagar
  const deriva = lerp(0, -60, f / T.dur);

  // ---- listra vermelha central que vira costura
  const uLV = ease.power4InOut(prog(f, T.listraVermelha, T.costura + 2));
  const lvTopo = lerp(1960, MAO_BASE[1], uLV);
  const lvO = 1 - ease.power3In(prog(f, T.costura + 4, T.costura + 16));

  // ---- costura: desenha o contorno (máscara com o traço crescendo), depois some quando a mão preenche
  const uCost = ease.power2InOut(prog(f, T.costura, T.costuraFim));
  const costO = 1 - ease.power3In(prog(f, T.preenche + 4, T.preenche + 16));
  // a agulha (ponto de luz) acompanha a frente do traço: só um brilho discreto
  // ---- mão preenche com mola
  const mMao = molaF(f, T.preenche, 0.38, 2.4);
  const maoO = clamp(prog(f, T.preenche, T.preenche + 5));
  const maoEsc = f < T.preenche ? 0.94 : lerp(0.94, 1, mMao);
  // ---- letras "GE" e ®
  const uLet = ease.power3Out(prog(f, T.letras, T.letras + 14));
  const letO = clamp(prog(f, T.letras, T.letras + 6));
  const regEsc = ease.backOut(2.2)(prog(f, T.registro, T.registro + 9));
  // ---- "GE!" estala e a logo dá um pulso curto
  const geEsc = ease.backOut(2.6)(prog(f, T.ge - 1, T.ge + 7));
  const logoPulso = 1 + pulso(f, T.ge, 0.05, 1.8, 6);
  // luz suave atrás da logo
  const luz = tw(f, T.preenche - 6, T.preenche + 30, 0, 1, ease.power2Out);

  return (
    <AbsoluteFill style={{background: COR.marinhoProf, overflow: 'hidden'}}>
      {/* fundo: degradê + faixas largas da camisa + listras finas */}
      <AbsoluteFill style={{transform: `scale(${fundoEsc}) translateY(${camY * 0.5}px)`, transformOrigin: '540px 900px'}}>
        <AbsoluteFill
          style={{background: `radial-gradient(110% 70% at 50% 40%, #24387a 0%, ${COR.marinho} 45%, ${COR.marinhoProf} 100%)`}}
        />
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
          <defs>
            <linearGradient id="mo07-faixa" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor={COR.royal} stopOpacity="0" />
              <stop offset="0.55" stopColor={COR.royal} stopOpacity="0.18" />
              <stop offset="1" stopColor={COR.royal} stopOpacity="0.32" />
            </linearGradient>
            <linearGradient id="mo07-fade" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#fff" stopOpacity="0" />
              <stop offset="0.12" stopColor="#fff" stopOpacity="1" />
              <stop offset="1" stopColor="#fff" stopOpacity="1" />
            </linearGradient>
            <radialGradient id="mo07-luz" cx="0.5" cy="0.5" r="0.5">
              <stop offset="0" stopColor={COR.royalClaro} stopOpacity="0.55" />
              <stop offset="1" stopColor={COR.royalClaro} stopOpacity="0" />
            </radialGradient>
          </defs>
          {FAIXAS.filter((x) => x.royal).map((fx, i) => {
            const u = ease.expoOut(prog(f + 6, i * 1.5, i * 1.5 + 30)); // já chega em movimento
            return <rect key={i} x={fx.x} y={lerp(1920, 0, u)} width={90} height={1920} fill="url(#mo07-faixa)" />;
          })}
          {LISTRAS.map((l, i) => {
            const u = ease.expoOut(prog(f + 5, l.atraso, l.atraso + 24)); // já chega em movimento
            const topo = lerp(1960, l.topo, u) + deriva;
            return (
              <rect
                key={i}
                x={l.x}
                y={topo}
                width={l.w}
                height={1960 - topo + 40}
                rx={2}
                fill={l.cor}
                opacity={l.cor === COR.branco ? 0.6 : 0.85}
              />
            );
          })}
        </svg>
      </AbsoluteFill>

      {/* frente: logo + frase, com a câmera inteira */}
      <AbsoluteFill
        style={{
          transform: `scale(${camFora}) scale(${camDentro}) translateY(${camY}px)`,
          transformOrigin: '540px 940px',
        }}
      >
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
          <defs>
            <mask id="mo07-revela" maskUnits="userSpaceOnUse" x="-50" y="-50" width="200" height="200">
              <path
                d={LOGO_MAO}
                transform={TR_LOGO}
                fill="none"
                stroke="#fff"
                strokeWidth={3}
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1 - uCost}
              />
            </mask>
            <filter id="mo07-sombra" x="-30%" y="-30%" width="160%" height="160%">
              <feDropShadow dx="0" dy="1.6" stdDeviation="1.6" floodColor="#050a1e" floodOpacity="0.5" />
            </filter>
          </defs>
          {/* luz atrás da logo */}
          <ellipse cx={LOGO_C[0]} cy={LOGO_C[1]} rx={430 * luz} ry={430 * luz} fill="url(#mo07-luz)" opacity={0.9 * luz} />
          {/* listra vermelha que sobe e vira costura */}
          <rect
            x={MAO_BASE[0] - 3}
            y={lvTopo}
            width={6}
            height={Math.max(0, 1960 - lvTopo)}
            rx={3}
            fill={COR.vermelhoVivo}
            opacity={lvO * (f >= T.listraVermelha ? 1 : 0)}
          />
          <g
            transform={`translate(${LOGO_C[0]} ${LOGO_C[1]}) scale(${logoPulso}) translate(${-LOGO_C[0]} ${-LOGO_C[1]}) translate(${LX} ${LY}) scale(${K})`}
          >
            {/* mão (preenche com mola em volta do centro) */}
            <g
              transform={`translate(${(MAO_C[0] - LX) / K} ${(MAO_C[1] - LY) / K}) scale(${maoEsc}) translate(${-(MAO_C[0] - LX) / K} ${-(MAO_C[1] - LY) / K})`}
              opacity={maoO}
              filter="url(#mo07-sombra)"
            >
              <path d={LOGO_MAO} transform={TR_LOGO} fill={COR.branco} fillRule="evenodd" />
            </g>
            {/* costura: tracejado vermelho, revelado pela máscara */}
            <g mask="url(#mo07-revela)" opacity={costO}>
              <path
                d={LOGO_MAO}
                transform={TR_LOGO}
                fill="none"
                stroke={COR.vermelhoVivo}
                strokeWidth={0.95}
                strokeLinecap="round"
                pathLength={100}
                strokeDasharray="0.55 0.42"
              />
            </g>
            {/* ® */}
            <g
              transform={`translate(36 58) scale(${regEsc}) translate(-36 -58)`}
              opacity={clamp(prog(f, T.registro, T.registro + 4))}
            >
              <path d={LOGO_REGISTRO} transform={TR_LOGO} fill={COR.branco} fillRule="evenodd" />
            </g>
            {/* letras GE: sobem de trás de uma máscara */}
            <g opacity={letO} transform={`translate(0 ${lerp(6, 0, uLet)})`} filter="url(#mo07-sombra)">
              <path d={LOGO_LETRAS} transform={TR_LOGO} fill={COR.branco} fillRule="evenodd" />
            </g>
          </g>
        </svg>

        <Linha f={f} t0={T.linha1} top={1140}>
          Vem pra maior,
        </Linha>
        <Linha f={f} t0={T.linha2} top={1272}>
          Vem pra melhor,
        </Linha>
        <Linha f={f} t0={T.linha3} top={1404}>
          Vem pra{' '}
          <span
            style={{
              display: 'inline-block',
              color: COR.vermelhoVivo,
              transform: `scale(${geEsc})`,
              transformOrigin: '40% 70%',
              WebkitTextStroke: `3px ${COR.branco}`,
              paintOrder: 'stroke fill',
            }}
          >
            GE!
          </span>
        </Linha>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
