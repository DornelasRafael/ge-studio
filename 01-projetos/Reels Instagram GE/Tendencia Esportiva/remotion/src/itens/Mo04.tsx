// mo04 · três benefícios (24,00–27,50 s, 105 quadros, sobreposição no topo)
// LEVEZA (pena) 6 · CONFORTO (nuvem) 21 · LIBERDADE (corpo) 57. O grupo fica sempre centralizado:
// quando uma etiqueta chega, as anteriores sobem juntas. Depois, a pena flutua e o boneco dá um passo. Sai para cima no corte.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, prog, tw} from '../lib/tema';

const DUR = 105;
const PENA =
  'M224.11 31.92a68 68 0 0 0-96.11-.05l-70.12 69.3A19.9 19.9 0 0 0 52 115.31V187l-28.48 28.51a12 12 0 0 0 17 17L69 204h71.7a19.87 19.87 0 0 0 14.15-5.86h.05l69.21-70a68.06 68.06 0 0 0 0-96.22m-79.21 17A44 44 0 0 1 210 108h-45l27.52-27.51a12 12 0 0 0-17-17L124 115V69.54ZM76 117l24-23.72V139l-24 24Zm63 63H93l48-48h45.5Z';
const NUVEM =
  'M160 36a92.09 92.09 0 0 0-81 48.36A68 68 0 1 0 72 220h88a92 92 0 0 0 0-184m0 160H72a44 44 0 0 1-1.82-88A92 92 0 0 0 68 128a12 12 0 0 0 24 0a68 68 0 1 1 68 68';
const CORPO =
  'M152 92a36 36 0 1 0-36-36a36 36 0 0 0 36 36m0-48a12 12 0 1 1-12 12a12 12 0 0 1 12-12m76 93.4a12 12 0 0 1-7 10.91a66 66 0 0 1-21.47 3.78c-14 0-34.25-3.82-59.77-19a177 177 0 0 1-10.27 21C153.12 162.83 188 183.8 188 232a12 12 0 0 1-24 0c0-18.69-6.95-33.06-21.26-43.94c-9.16-7-19.55-11-27.43-13.34c-.81 1-1.64 2-2.5 2.95c-20 22.87-44.82 34.76-72.25 34.76a97 97 0 0 1-9.75-.49a12 12 0 1 1 2.39-23.88c52.3 5.22 77.48-45.92 85.79-67.75c-34.19-17.85-55.25-1.53-55.48-1.31a12 12 0 0 1-15-18.72C50.08 99 88 69.44 142.75 106.62c43.1 29.31 68.1 19.92 68.5 19.76a12 12 0 0 1 16.75 11Z';

const ITENS = [
  {t: 6, txt: 'LEVEZA', d: PENA},
  {t: 21, txt: 'CONFORTO', d: NUVEM},
  {t: 57, txt: 'LIBERDADE', d: CORPO},
];
const PW = 520,
  PH = 104,
  PG = 18,
  CY = 410;

export const Mo04: React.FC = () => {
  const f = useCurrentFrame();
  // grupo sempre centralizado: cada etiqueta nova empurra as anteriores meia altura para cima (power3.out, 15 quadros)
  const desloc = -((PH + PG) / 2) * (ease.power3Out(prog(f, ITENS[1].t, ITENS[1].t + 15)) + ease.power3Out(prog(f, ITENS[2].t, ITENS[2].t + 15)));
  const ySai = tw(f, 97, 104, 0, -260, ease.power3In);
  const opSai = 1 - prog(f, 100, 104);
  const deriva = tw(f, 0, DUR, 6, -6, ease.linear);

  return (
    <AbsoluteFill style={{opacity: opSai}}>
      {ITENS.map((it, j) => {
        if (f < it.t) return null;
        const u = prog(f, it.t, it.t + 15);
        const s = 0.6 + 0.4 * ease.backOut(1.5)(u);
        const op = ease.expoOut(prog(f, it.t, it.t + 7));
        const yIn = (1 - ease.power3Out(u)) * 34;
        const y = CY + j * (PH + PG) + desloc + yIn + ySai + deriva - PH / 2;
        // ícone entra 3 quadros depois, girando
        const ui = prog(f, it.t + 3, it.t + 16);
        const sI = ease.backOut(2.4)(ui);
        const rI = (1 - ease.power3Out(ui)) * -40;
        // vida depois de entrar
        const vida = clamp((f - it.t - 16) / 10);
        let icoT = '';
        if (j === 0) icoT = `translateY(${-6 * Math.sin(((f - it.t) * 2 * Math.PI) / 40) * vida}px) rotate(${10 * Math.sin(((f - it.t) * 2 * Math.PI) / 52) * vida}deg)`;
        if (j === 1) icoT = `translateX(${4 * Math.sin(((f - it.t) * 2 * Math.PI) / 46) * vida}px)`;
        if (j === 2) {
          const passo = ease.power2InOut(prog(f, it.t + 18, it.t + 30)) - ease.power2InOut(prog(f, it.t + 32, it.t + 44));
          icoT = `translateX(${8 * passo}px) rotate(${-8 * passo}deg)`;
        }
        // palavra entra 2 quadros depois do ícone
        const up = prog(f, it.t + 4, it.t + 14);
        return (
          <div
            key={j}
            style={{
              position: 'absolute',
              left: (1080 - PW) / 2,
              top: y,
              width: PW,
              height: PH,
              borderRadius: PH / 2,
              background: `linear-gradient(180deg, ${COR.marinho} 0%, ${COR.marinhoEsc} 100%)`,
              border: `5px solid ${COR.branco}`,
              boxShadow: '0 12px 30px rgba(0,0,0,0.45)',
              transform: `scale(${s})`,
              opacity: op,
              display: 'flex',
              alignItems: 'center',
              overflow: 'hidden',
            }}
          >
            {/* listrinhas da camisa na ponta direita */}
            <div style={{position: 'absolute', right: 34, top: 0, bottom: 0, display: 'flex', gap: 7}}>
              {[COR.branco, COR.vermelho, COR.branco].map((c, k) => (
                <div key={k} style={{width: 4, height: '100%', background: c, opacity: 0.85}} />
              ))}
            </div>
            <div
              style={{
                marginLeft: 10,
                width: 80,
                height: 80,
                borderRadius: 40,
                background: COR.vermelho,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                transform: `scale(${sI}) rotate(${rI}deg)`,
                flex: 'none',
              }}
            >
              <svg viewBox="0 0 256 256" width={50} height={50} style={{transform: icoT}}>
                <path d={it.d} fill={COR.branco} />
              </svg>
            </div>
            <div
              style={{
                marginLeft: 26,
                fontFamily: FONTE.letreiro,
                fontSize: 82,
                lineHeight: 1,
                paddingTop: 6,
                color: COR.branco,
                letterSpacing: 2,
                opacity: ease.expoOut(up),
                transform: `translateX(${(1 - ease.power3Out(up)) * -24}px)`,
              }}
            >
              {it.txt}
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
