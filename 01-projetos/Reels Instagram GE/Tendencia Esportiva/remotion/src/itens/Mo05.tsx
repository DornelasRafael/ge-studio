// mo05 · o fecho espelha a abertura (34,70–43,433 s, 262 quadros, sobreposição no topo; atravessa o corte de 36,33 no quadro 49)
// "peça esportiva como essa" (0): a camisa volta com o placar mostrando HOJE. "tendências podem mudar" (101): o placar volta a virar anos.
// Em "mas o estilo" o placar vira um painel de 3 fileiras; cada fileira trava numa palavra: ESTILO 155 · CONFORTO 174 · PERSONALIDADE 195.
// "sempre na moda" (233): o selo "SEMPRE NA MODA" carimba. Sai para cima no corte.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, hash, lerp, molaF, prog, pulso, tw} from '../lib/tema';
import {Camisa, Evento, Fileira, Moldura, Selo} from '../comp/Placar';

const DUR = 262;
const G = {tendencias: 101, estilo: 155, conforto: 174, personalidade: 195, sempre: 233};

// placar grande (4 plaquinhas), como no mo01
const EV_GRANDE: Evento[] = [
  {t: -100, txt: '    '},
  {t: 8, txt: 'HOJE', dur: 9},
  ...[101, 106, 110, 114, 118, 122].map((t, k) => ({t, txt: ['1970', '1994', '2002', '1982', '2014', '1958'][k]})),
];

// painel de 3 fileiras x 13 plaquinhas
const N = 13;
const PALAVRAS = ['   ESTILO    ', '  CONFORTO   ', 'PERSONALIDADE'];
const TRAVA = [G.estilo, G.conforto, G.personalidade];
const LETRAS = 'ABCDEFGHIJLMNOPRSTUVZ0123456789';
const evFileira = (r: number): Evento[] => {
  const ev: Evento[] = [{t: -100, txt: ' '.repeat(N)}];
  const alvo = PALAVRAS[r];
  for (let t = 136 + r * 2, k = 0; t < TRAVA[r] - 3; t += 4, k++) {
    ev.push({
      t,
      txt: alvo
        .split('')
        .map((c, i) => (c === ' ' ? ' ' : LETRAS[Math.floor(hash(r * 1000 + k * 37 + i) * LETRAS.length)]))
        .join(''),
      dur: 4,
    });
  }
  ev.push({t: TRAVA[r], txt: alvo, dur: 9});
  return ev;
};
const EV_FILEIRAS = [0, 1, 2].map(evFileira);

const CY = 418;
// fase A (como o mo01)
const A = {camW: 380, gap: 36, tw: 86, th: 128, tg: 8};
const A_PL_W = 4 * A.tw + 3 * A.tg + 40;
const A_X0 = (1080 - (A.camW + A.gap + A_PL_W)) / 2;
// fase B (camisa menor + painel)
const B = {camW: 250, gap: 28, tw: 42, th: 62, tg: 4, rg: 6};
const B_PL_W = N * B.tw + (N - 1) * B.tg + 40;
const B_PL_H = 3 * B.th + 2 * B.rg + 40;
const B_X0 = (1080 - (B.camW + B.gap + B_PL_W)) / 2;

export const Mo05: React.FC = () => {
  const f = useCurrentFrame();
  const deriva = tw(f, 0, DUR, 0, -20, ease.linear);
  const ySai = tw(f, 254, 261, 0, -320, ease.power3In);
  const opSai = 1 - prog(f, 257, 261);

  // reorganização A -> B (grupo, power2.out, ~21 quadros)
  const eB = ease.power2InOut(prog(f, 126, 148));

  // camisa
  const m = molaF(f, 0, 0.42, 2.3);
  const camW = lerp(A.camW, B.camW, eB);
  const camX = lerp(A_X0, B_X0, eB);
  const sCam = 1.3 - 0.3 * m;
  const rCam = -7 * (1 - m) + 1.2 * Math.sin((2 * Math.PI * f) / 70) * clamp((f - 12) / 20);

  // placar grande: entra da direita e, na reorganização, encolhe e some
  const xPl = tw(f, 3, 18, 70, 0, ease.power3Out);
  const opPlA = ease.expoOut(prog(f, 3, 10)) * (1 - ease.power3In(prog(f, 128, 138)));
  const sPlA = 1 - 0.25 * ease.power3In(prog(f, 128, 138));
  const apA = (i: number) => ease.backOut(1.8)(prog(f, 5 + i * 2.5, 16 + i * 2.5));
  const plAX = A_X0 + A.camW + A.gap + (B_X0 + B.camW + B.gap - (A_X0 + A.camW + A.gap)) * eB;

  // painel: plaquinhas surgem do centro para fora
  const apB = (r: number) => (i: number) => {
    const d = Math.abs(i - 6) + Math.abs(r - 1) * 1.5;
    const t0 = 132 + d * 1.2;
    return ease.backOut(1.6)(prog(f, t0, t0 + 10));
  };
  const opMold = ease.expoOut(prog(f, 130, 140));
  const pulsoFileira = (r: number) => 1 + pulso(f, TRAVA[r] + 6, 0.05, 4, 9);

  // selo
  const bate = G.sempre + 5;
  const uS = prog(f, G.sempre, bate);
  const sSelo = f < bate ? 2.1 - 1.1 * ease.power3In(uS) : 1 + pulso(f, bate, 0.08, 3.2, 9);
  const opSelo = ease.expoOut(prog(f, G.sempre, G.sempre + 3));
  const tremor = pulso(f, bate, 7, 9, 10);

  return (
    <AbsoluteFill style={{opacity: opSai}}>
      <AbsoluteFill style={{transform: `translate(${tremor * 0.6}px, ${deriva + ySai + tremor}px)`}}>
        {/* camisa */}
        <div
          style={{
            position: 'absolute',
            left: camX,
            top: CY - (camW * 0.956) / 2,
            width: camW,
            transform: `scale(${sCam}) rotate(${rCam}deg)`,
            transformOrigin: '50% 10%',
          }}
        >
          <Camisa w={camW} />
        </div>

        {/* placar grande (HOJE e os anos) */}
        {opPlA > 0.001 && (
          <div
            style={{
              position: 'absolute',
              left: plAX,
              top: CY - (A.th + 40) / 2,
              transform: `translateX(${xPl}px) scale(${sPlA})`,
              opacity: opPlA,
            }}
          >
            <Moldura>
              <Fileira f={f} eventos={EV_GRANDE} n={4} w={A.tw} h={A.th} gap={A.tg} aparece={apA} />
            </Moldura>
          </div>
        )}

        {/* painel de 3 fileiras */}
        {f >= 128 && (
          <div style={{position: 'absolute', left: B_X0 + B.camW + B.gap, top: CY - B_PL_H / 2}}>
            <Moldura style={{opacity: opMold, transform: `scale(${0.92 + 0.08 * ease.expoOut(prog(f, 130, 142))})`}}>
              <div style={{display: 'flex', flexDirection: 'column', gap: B.rg}}>
                {[0, 1, 2].map((r) => (
                  <div key={r} style={{transform: `scale(${pulsoFileira(r)})`}}>
                    <Fileira f={f} eventos={EV_FILEIRAS[r]} n={N} w={B.tw} h={B.th} gap={B.tg} durPadrao={4} stagger={0.6} aparece={apB(r)} />
                  </div>
                ))}
              </div>
            </Moldura>
            {/* marquinha vermelha à esquerda de cada fileira que travou */}
            {[0, 1, 2].map((r) => {
              const u = ease.backOut(2)(prog(f, TRAVA[r] + 6, TRAVA[r] + 14));
              return (
                <div
                  key={r}
                  style={{
                    position: 'absolute',
                    left: -14,
                    top: 24 + r * (B.th + B.rg) + B.th / 2 - 9,
                    width: 18,
                    height: 18,
                    borderRadius: 9,
                    background: COR.vermelho,
                    border: `3px solid ${COR.branco}`,
                    transform: `scale(${u})`,
                  }}
                />
              );
            })}
          </div>
        )}

        {/* selo SEMPRE NA MODA no canto da camisa */}
        <div
          style={{
            position: 'absolute',
            left: B_X0 + B.camW * 0.55,
            top: CY + B.camW * 0.18,
            transform: `translate(-50%, 0) rotate(-9deg) scale(${sSelo})`,
            opacity: opSelo,
          }}
        >
          <Selo linhas={['SEMPRE', 'NA MODA']} fs={50} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
