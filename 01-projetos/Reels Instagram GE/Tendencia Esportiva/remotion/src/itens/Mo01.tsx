// mo01 · "O ano muda, a camisa fica" (0,00–7,133 s, 214 quadros, sobreposição no topo)
// A camisa bate e assenta; o placar vira anos de Copa cada vez mais rápido ("ano" 70, "tendência" 91),
// trava em 2026 em "nunca" (168) e o selo "NUNCA SAI DE MODA" carimba em "moda" (197). Sai para cima no corte.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, molaF, prog, pulso, tw} from '../lib/tema';
import {Camisa, Evento, Fileira, Moldura, Selo} from '../comp/Placar';

const DUR = 214;
const G = {ano: 70, tendencia: 91, nunca: 168, moda: 197};

// anos de Copa, 1950 a 2026 (19 viradas), cada vez mais rápido; a última trava em "nunca"
const TEMPOS = [26, 46, 62, 72, 81, 89, 95, 101, 106, 111, 116, 121, 126, 131, 136, 141, 146, 151, 157];
export const EVENTOS_MO01: Evento[] = [
  {t: -100, txt: '1950'},
  ...TEMPOS.map((t, k) => ({t, txt: String(1954 + 4 * k), dur: k === TEMPOS.length - 1 ? 10 : 8})),
];

const CAM_W = 380;
const CAM_H = (CAM_W * 956) / 1000;
const TW = 86,
  TH = 128,
  TG = 8;
const PLACAR_W = 4 * TW + 3 * TG + 2 * 16 + 8;
const GAP = 36;
const GRUPO_W = CAM_W + GAP + PLACAR_W;
const X0 = (1080 - GRUPO_W) / 2;
const CY = 418; // centro vertical do grupo na faixa de cima

export const Mo01: React.FC = () => {
  const f = useCurrentFrame();

  // câmera interna: deriva lenta para cima a cena inteira (camada própria)
  const deriva = tw(f, 0, DUR, 0, -22, ease.linear);
  const escalaDeriva = tw(f, 0, DUR, 1, 1.025, ease.linear);

  // saída: sobe e some, terminando no corte (207 -> 213)
  const ySai = tw(f, 206, 213, 0, -320, ease.power3In);
  const opSai = 1 - prog(f, 209, 213);

  // tremor curto do grupo no carimbo
  const bate = G.moda + 5;
  const tremor = pulso(f, bate, 7, 9, 10);
  const trava = 1 + pulso(f, G.nunca + 3, 0.045, 4, 8);

  // camisa: já no 1º quadro, batendo e assentando com mola; depois balança de leve, como pendurada
  const m = molaF(f, 0, 0.42, 2.3);
  const sCam = 1.32 - 0.32 * m;
  const rCam = -7 * (1 - m) + 1.3 * Math.sin((2 * Math.PI * f) / 70) * clamp((f - 12) / 20);

  // placar: entra da direita em 15 quadros a partir do 3 (power3.out), plaquinhas em cascata
  const xPl = tw(f, 3, 18, 70, 0, ease.power3Out);
  const opPl = ease.expoOut(prog(f, 3, 10));
  const aparece = (i: number) => ease.backOut(1.8)(prog(f, 5 + i * 2.5, 5 + i * 2.5 + 11));

  // etiqueta "ANO" acima do placar
  const opAno = ease.expoOut(prog(f, 12, 20));

  // selo: cai acelerando sobre a camisa e bate em 'bate'
  const uS = prog(f, G.moda, bate);
  const sSelo = f < bate ? 2.1 - 1.1 * ease.power3In(uS) : 1 + pulso(f, bate, 0.08, 3.2, 9);
  const opSelo = ease.expoOut(prog(f, G.moda, G.moda + 3));

  return (
    <AbsoluteFill style={{opacity: opSai}}>
      <AbsoluteFill
        style={{
          transform: `translate(${tremor * 0.6}px, ${deriva + ySai + tremor}px) scale(${escalaDeriva})`,
          transformOrigin: `540px ${CY}px`,
        }}
      >
        {/* camisa */}
        <div
          style={{
            position: 'absolute',
            left: X0,
            top: CY - CAM_H / 2,
            width: CAM_W,
            height: CAM_H,
            transform: `scale(${sCam}) rotate(${rCam}deg)`,
            transformOrigin: '50% 10%',
          }}
        >
          <Camisa w={CAM_W} />
        </div>

        {/* placar */}
        <div
          style={{
            position: 'absolute',
            left: X0 + CAM_W + GAP,
            top: CY - (TH + 40) / 2,
            transform: `translateX(${xPl}px) scale(${trava})`,
            opacity: opPl,
          }}
        >
          <div
            style={{
              position: 'absolute',
              left: 0,
              width: PLACAR_W,
              top: -58,
              textAlign: 'center',
              fontFamily: FONTE.texto,
              fontWeight: 900,
              fontSize: 30,
              letterSpacing: 8,
              color: COR.branco,
              textShadow: '0 2px 10px rgba(0,0,0,0.6)',
              opacity: opAno,
            }}
          >
            ANO
          </div>
          <Moldura>
            <Fileira f={f} eventos={EVENTOS_MO01} n={4} w={TW} h={TH} gap={TG} aparece={aparece} />
          </Moldura>
          {/* faixa vermelha embaixo do placar acende quando trava em 2026 */}
          <div
            style={{
              margin: '10px auto 0',
              height: 8,
              borderRadius: 4,
              background: COR.vermelho,
              width: `${100 * ease.power3Out(prog(f, G.nunca + 2, G.nunca + 14))}%`,
              boxShadow: '0 0 0 2px #fff',
              opacity: f > G.nunca + 2 ? 1 : 0,
            }}
          />
        </div>

        {/* selo carimbado no canto da camisa */}
        <div
          style={{
            position: 'absolute',
            left: X0 + CAM_W * 0.58,
            top: CY + CAM_H * 0.12,
            transform: `translate(-50%, 0) rotate(-9deg) scale(${sSelo})`,
            opacity: opSelo,
          }}
        >
          <Selo linhas={['NUNCA SAI', 'DE MODA']} fs={54} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
