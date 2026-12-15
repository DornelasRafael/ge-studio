// mo03 · "Dentro do tecido" (18,733 s a 24,000 s, 158 quadros). Sobre a gravação: abre em íris, sai abrindo para o rosto.
// Camisa entra em "tecidos"; em "dry fit" a câmera mergulha na malha (speed ramp de zoom, sem corte) até a trama em colmeia;
// em "absorção de suor" gotas caem, são puxadas para dentro dos furinhos e saem como vapor por cima.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, hash, lerp, molaF, prog, pulso, tw} from '../lib/tema';

// ---- tempos (quadros relativos ao início do mo03)
const T_DRY = 19; // "dry": começa o mergulho
const T_RAMP = 28; // fim da aceleração (power4.in) / começo da frenagem (expo.out)
const T_CHEGA = 64; // zoom assentado na trama
const T_TAG_IN = 40;
const T_TAG_OUT = 104;
const QUEDAS = [111, 114, 117, 120, 123]; // gotas começam a cair ("absorção" 113, "suor" ~130)
const QUEDA_DUR = 9;
const T_SAI = 146; // saída: encolhe e abre para o rosto
const DUR = 158;

// ---- câmera: aproximação (fora) e deriva (dentro), ancoradas no ponto A
const A = {x: 540, y: 700};
// zoom em escala logarítmica: acelera de 1 até e^ZA (power4.in) e freia até 12x (expo.out), velocidades casadas no ponto de troca
const ZF = Math.log(12);
const ZA = 0.64;
const zoomS = (f: number) => {
  if (f <= T_DRY) return 1;
  if (f <= T_RAMP) return Math.exp(ZA * ease.power4In(prog(f, T_DRY, T_RAMP)));
  return Math.exp(lerp(ZA, ZF, ease.expoOut(prog(f, T_RAMP, T_CHEGA))));
};
const deriva = (f: number) => 1 + 0.0006 * f; // linear, a cena inteira
const derivaY = (f: number) => -0.18 * f;

// ---- trama (colmeia): unidade do padrão
const R0 = 10;
const WT = Math.sqrt(3) * R0; // largura do ladrilho
const K = 0.615; // px de tela por unidade do padrão, por unidade de zoom (≈ 80 px de raio no fim)
const hexPts = (cx: number, cy: number, r: number) =>
  Array.from({length: 6}, (_, k) => {
    const a = ((-90 + 60 * k) * Math.PI) / 180;
    return `${(cx + r * Math.cos(a)).toFixed(3)},${(cy + r * Math.sin(a)).toFixed(3)}`;
  }).join(' ');

// furinhos onde caem as gotas (coluna i, linha j da colmeia)
const BURACOS: [number, number][] = [
  [0, 0],
  [-2, 0],
  [0, -1],
  [-1, 1],
  [1, 0],
];

const Gota: React.FC<{x: number; y: number; s: number; sy: number; op: number}> = ({x, y, s, sy, op}) => (
  <g transform={`translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${s.toFixed(4)} ${(s * sy).toFixed(4)})`} opacity={op}>
    <path
      d="M0,-1.45 C0.5,-0.7 0.92,-0.15 0.92,0.36 A0.92,0.92 0 1 1 -0.92,0.36 C-0.92,-0.15 -0.5,-0.7 0,-1.45Z"
      fill="#d6eeff"
      stroke="#ffffff"
      strokeWidth={0.08}
    />
    <ellipse cx={-0.32} cy={0.2} rx={0.16} ry={0.3} fill="#ffffff" opacity={0.9} />
  </g>
);

export const Mo03: React.FC = () => {
  const f = useCurrentFrame();

  // câmera
  const S = zoomS(f);
  const T = S * deriva(f);
  const dy = derivaY(f);
  const u = T * K; // escala do padrão na tela
  const buraco = (i: number, j: number) => ({
    x: A.x + u * WT * (i + (Math.abs(j) % 2 === 1 ? 0.5 : 0)),
    y: A.y + dy + u * 1.5 * R0 * j,
  });

  // ---- painel: entra em íris (centro-alto) e sai com um furo que abre a partir do rosto
  const rIn = tw(f, 0, 13, 40, 1500, ease.expoOut);
  const uSai = prog(f, T_SAI, DUR - 1);
  const rSai = 1250 * Math.pow(uSai, 2.6);
  const escSai = lerp(1, 0.9, ease.power3In(uSai));
  const opSai = 1 - prog(f, DUR - 4, DUR - 1);
  const mascara =
    f >= T_SAI
      ? `radial-gradient(circle at 540px 940px, transparent ${rSai.toFixed(1)}px, black ${(rSai + 3).toFixed(1)}px)`
      : undefined;
  const painelStyle: React.CSSProperties = {
    position: 'absolute',
    inset: 0,
    overflow: 'hidden',
    clipPath: f < 14 ? `circle(${rIn.toFixed(1)}px at 540px 680px)` : undefined,
    WebkitMaskImage: mascara,
    maskImage: mascara,
    transform: `scale(${escSai.toFixed(4)})`,
    transformOrigin: '540px 940px',
    opacity: opSai,
  };

  // ---- camisa: chega já em movimento (sobe, gira e assenta com mola), balança de leve
  const mc = molaF(f, 0, 0.5, 2.0);
  const camEsc = lerp(0.62, 1, mc);
  const camY = tw(f, 0, 16, 150, 0, ease.expoOut);
  const camRot = lerp(-7, 0, molaF(f, 0, 0.42, 1.8)) + 0.8 * Math.sin((2 * Math.PI * f) / 70) * (1 - prog(f, T_DRY, T_RAMP));
  const camOp = 1 - prog(T, 2.6, 5.2);
  const CAM_W = 760;
  const CAM_H = (CAM_W * 956) / 1000;
  const CAM_CX = 540;
  const CAM_CY = 640;

  // ---- fundo: azul-marinho + listras finas da camisa subindo de alturas diferentes
  const listras = Array.from({length: 12}, (_, i) => {
    const x = 70 + i * 86 + (hash(i) - 0.5) * 30;
    const topo = 260 + hash(i + 9) * 720;
    const cresce = ease.expoOut(prog(f, 2 + i * 1.5, 22 + i * 1.5));
    const sobe = -0.35 * f;
    return {x, y1: lerp(1960, topo, cresce) + sobe, cor: i % 3 === 1 ? COR.vermelho : COR.branco, larg: i % 3 === 1 ? 5 : 4};
  });
  const fundoEsc = 1 + (T - 1) * 0.08;
  const tramaOp = prog(T, 2.2, 4.6);

  // ---- etiqueta DRY FIT
  const tagIn = molaF(f, T_TAG_IN, 0.5, 2.4);
  const tagOutU = ease.power3In(prog(f, T_TAG_OUT, T_TAG_OUT + 8));
  const tagOp = clamp(prog(f, T_TAG_IN, T_TAG_IN + 6)) * (1 - tagOutU);
  const tagY = 300 - 60 * tagOutU;
  const tagEsc = lerp(0.6, 1, tagIn) * (1 - 0.2 * tagOutU);

  // ---- luz que passa devagar pela trama (ar circulando)
  const luzY = lerp(1700, 200, prog(f, T_CHEGA - 10, 112));

  // listras da camisa dentro da trama (fios branco e vermelho)
  const fioBx = A.x + u * (-2.5 * WT);
  const fioVx = fioBx + u * 0.75 * R0;
  const fioL = u * 0.38 * R0;

  return (
    <AbsoluteFill>
      <div style={painelStyle}>
        {/* fundo */}
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
          <defs>
            <radialGradient id="mo03-fundo" cx="50%" cy="36%" r="80%">
              <stop offset="0%" stopColor="#24357a" />
              <stop offset="45%" stopColor={COR.marinho} />
              <stop offset="100%" stopColor={COR.marinhoProf} />
            </radialGradient>
          </defs>
          <rect width={1080} height={1920} fill="url(#mo03-fundo)" />
          <g transform={`translate(540 700) scale(${fundoEsc.toFixed(4)}) translate(-540 -700)`} opacity={0.32 * (1 - tramaOp)}>
            {listras.map((l, i) => (
              <rect key={i} x={l.x} y={l.y1} width={l.larg} height={Math.max(0, 2000 - l.y1)} fill={l.cor} rx={2} />
            ))}
          </g>
        </svg>

        {/* camisa recortada */}
        {camOp > 0 && (
          <div
            style={{
              position: 'absolute',
              left: 0,
              top: 0,
              width: 1080,
              height: 1920,
              transformOrigin: `${A.x}px ${A.y}px`,
              transform: `translate(0px, ${dy.toFixed(2)}px) scale(${T.toFixed(5)})`,
              opacity: camOp,
            }}
          >
            <Img
              src={staticFile('camisa_contorno.png')}
              style={{
                position: 'absolute',
                width: CAM_W,
                height: CAM_H,
                left: CAM_CX - CAM_W / 2,
                top: CAM_CY - CAM_H / 2,
                transform: `translateY(${camY.toFixed(2)}px) rotate(${camRot.toFixed(3)}deg) scale(${camEsc.toFixed(4)})`,
                transformOrigin: '50% 12%',
                filter: 'drop-shadow(0px 26px 34px rgba(0,0,0,0.45))',
              }}
            />
          </div>
        )}

        {/* trama dry fit (colmeia), em coordenadas de tela, presa à mesma câmera */}
        {tramaOp > 0 && (
          <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: tramaOp}}>
            <defs>
              <linearGradient id="mo03-fio" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#3459c4" />
                <stop offset="100%" stopColor="#2346a6" />
              </linearGradient>
              <pattern
                id="mo03-colmeia"
                patternUnits="userSpaceOnUse"
                width={WT}
                height={3 * R0}
                patternTransform={`translate(${A.x.toFixed(2)} ${(A.y + dy).toFixed(2)}) scale(${u.toFixed(5)})`}
              >
                {[
                  [0, 0],
                  [WT, 0],
                  [WT / 2, 1.5 * R0],
                  [0, 3 * R0],
                  [WT, 3 * R0],
                ].map(([cx, cy], k) => (
                  <g key={k}>
                    <polygon points={hexPts(cx, cy, 0.9 * R0)} fill="none" stroke="rgba(255,255,255,0.10)" strokeWidth={0.45} />
                    <polygon points={hexPts(cx, cy, 0.72 * R0)} fill={COR.marinhoProf} />
                    <polygon points={hexPts(cx, cy + 0.9, 0.62 * R0)} fill="#060a1f" />
                    <polygon points={hexPts(cx, cy, 0.72 * R0)} fill="none" stroke="rgba(150,180,255,0.30)" strokeWidth={0.35} />
                  </g>
                ))}
              </pattern>
              <radialGradient id="mo03-vinheta" cx="50%" cy="38%" r="75%">
                <stop offset="55%" stopColor="#000" stopOpacity={0} />
                <stop offset="100%" stopColor="#000" stopOpacity={0.55} />
              </radialGradient>
              <linearGradient id="mo03-luz" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor="#ffffff" stopOpacity={0} />
                <stop offset="50%" stopColor="#ffffff" stopOpacity={0.13} />
                <stop offset="100%" stopColor="#ffffff" stopOpacity={0} />
              </linearGradient>
            </defs>
            <rect width={1080} height={1920} fill="url(#mo03-fio)" />
            {/* fios branco e vermelho da camisa, por baixo dos furinhos */}
            <rect x={fioBx - fioL / 2} y={0} width={fioL} height={1920} fill={COR.branco} opacity={0.9} />
            <rect x={fioVx - fioL / 2} y={0} width={fioL} height={1920} fill={COR.vermelho} opacity={0.95} />
            <rect x={-200} y={luzY - 260} width={1480} height={520} fill="url(#mo03-luz)" />
            <rect width={1080} height={1920} fill="url(#mo03-colmeia)" />
            <rect width={1080} height={1920} fill="url(#mo03-vinheta)" />

            {/* absorção: o furinho acende e uma onda sai dele */}
            {QUEDAS.map((q0, k) => {
              const [i, j] = BURACOS[k];
              const b = buraco(i, j);
              const L = q0 + QUEDA_DUR; // contato
              const rb = 0.72 * R0 * u;
              const brilho = f >= L ? 0.9 * Math.exp(-((f - L) / 30) * 2.2) : 0;
              const onda = prog(f, L, L + 14);
              return (
                <g key={k}>
                  {brilho > 0.01 && <polygon points={hexPts(b.x, b.y, rb)} fill={`rgba(140,205,255,${brilho.toFixed(3)})`} />}
                  {onda > 0 && onda < 1 && (
                    <polygon
                      points={hexPts(b.x, b.y, rb * lerp(1.05, 1.55, ease.power3Out(onda)))}
                      fill="none"
                      stroke="#cfe9ff"
                      strokeWidth={4}
                      opacity={0.8 * (1 - onda)}
                    />
                  )}
                </g>
              );
            })}
          </svg>
        )}

        {/* gotas e vapor (por cima da trama) */}
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
          {QUEDAS.map((q0, k) => {
            const [i, j] = BURACOS[k];
            const b = buraco(i, j);
            const L = q0 + QUEDA_DUR;
            if (f < q0) return null;
            // queda (gravidade: quadrática) e absorção (encolhe para dentro do furo)
            const yQ = lerp(250 + 30 * hash(k + 3), b.y, Math.pow(prog(f, q0, L), 2));
            const abs = ease.power3In(prog(f, L, L + 6));
            const esc = 52 * (1 - abs);
            const sy = f < L ? lerp(1, 1.18, prog(f, q0, L)) : lerp(0.75, 0.4, abs);
            const gy = f < L ? yQ : b.y + 10 * abs;
            const opG = clamp(prog(f, q0, q0 + 3)) * (1 - prog(f, L + 4, L + 6));
            // vapor: 3 setinhas por furo, subindo e se desfazendo
            const setas = [0, 1, 2].map((m) => {
              const t0 = L + 5 + m * 4;
              const v = prog(f, t0, t0 + 24);
              if (v <= 0 || v >= 1) return null;
              const y = b.y - 40 - 300 * ease.power2Out(v);
              const x = b.x + 18 * Math.sin(v * 5 + k + m * 1.7) + (m - 1) * 34;
              const op = clamp(v / 0.18) * (1 - prog(v, 0.55, 1)) * 0.9;
              const s = lerp(0.8, 1.15, v);
              return (
                <polyline
                  key={m}
                  points="-24,13 0,-11 24,13"
                  transform={`translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${s.toFixed(3)})`}
                  fill="none"
                  stroke="#eef7ff"
                  strokeWidth={9}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  opacity={op}
                />
              );
            });
            return (
              <g key={k}>
                {opG > 0 && esc > 0.5 && <Gota x={b.x} y={gy} s={esc} sy={sy} op={opG} />}
                {setas}
              </g>
            );
          })}
        </svg>

        {/* etiqueta DRY FIT */}
        {tagOp > 0.001 && (
          <div
            style={{
              position: 'absolute',
              left: 0,
              width: 1080,
              top: tagY - 62,
              height: 124,
              display: 'flex',
              justifyContent: 'center',
              alignItems: 'center',
              opacity: tagOp,
              transform: `scale(${tagEsc.toFixed(4)}) rotate(${(-2 + 2 * tagIn + pulso(f, T_TAG_IN, 0)).toFixed(3)}deg)`,
              transformOrigin: '540px 62px',
            }}
          >
            <div
              style={{
                fontFamily: FONTE.letreiro,
                fontSize: 124,
                lineHeight: 1,
                letterSpacing: 3,
                color: COR.branco,
                background: COR.vermelho,
                padding: '10px 38px 4px',
                borderRadius: 18,
                border: `5px solid ${COR.branco}`,
                boxShadow: '0 14px 30px rgba(0,0,0,0.45)',
                textTransform: 'uppercase',
              }}
            >
              Dry fit
            </div>
          </div>
        )}

        {/* anel fino na borda da íris de entrada */}
        {f < 14 && (
          <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
            <circle cx={540} cy={680} r={Math.max(0, rIn - 4)} fill="none" stroke={COR.branco} strokeWidth={8} opacity={1 - prog(f, 4, 13)} />
          </svg>
        )}
      </div>
    </AbsoluteFill>
  );
};
