// mo06 · "Pergunta e comentário" (47,833 a 52,933 s; 153 quadros; sobreposição transparente na faixa de cima)
// 0 camisa bate no topo com um "?" vermelho ao lado · 62 "comentários": a camisa encolhe e vira o avatar de uma caixa de
// comentário genérica, que se digita sozinha "qual o próximo tema?" · coração pulsa · 145-152 sai para cima.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, lerp, molaF, prog, pulso, tw} from '../lib/tema';

// ---- tempos (quadros relativos ao início do item)
export const MO06 = {
  qEntra: 4, // "?" entra
  comentarios: 62, // "comentários": camisa vira avatar
  tipo: 80, // começa a digitar
  texto: 'qual o próximo tema?',
  cps: 23, // caracteres por segundo
  sai: 145,
  fim: 152,
};
const T_TIPO_FIM = MO06.tipo + Math.ceil((MO06.texto.length / MO06.cps) * 30);
export const T_CORACAO = T_TIPO_FIM + 3;

// ---- diagramação (px do quadro 1080x1920)
const CAM_W = 360; // camisa grande
const CAM_H = (CAM_W * 956) / 1000;
const Q_W = 170; // largura reservada ao "?"
const GAP = 34;
const GRUPO_W = CAM_W + GAP + Q_W;
const CAM_X0 = 540 - GRUPO_W / 2; // canto esquerdo da camisa (grupo centralizado)
const CAM_Y0 = 236;
const Q_X = CAM_X0 + CAM_W + GAP;

const CARD_W = 820;
const CARD_H = 196;
const CARD_X = 540 - CARD_W / 2;
const CARD_Y = 316;
const AV_D = 118; // diâmetro do avatar
const AV_CX = CARD_X + 36 + AV_D / 2;
const AV_CY = CARD_Y + CARD_H / 2;
const AV_CAM_W = 92; // camisa dentro do avatar

const CORACAO =
  'M240 102c0 70-103.79 126.66-108.21 129a8 8 0 0 1-7.58 0C119.79 228.66 16 172 16 102a62.07 62.07 0 0 1 62-62c20.65 0 38.73 8.88 50 23.89C139.27 48.88 157.35 40 178 40a62.07 62.07 0 0 1 62 62';

export const Mo06: React.FC = () => {
  const f = useCurrentFrame();
  const {qEntra, comentarios: T_COM, tipo: T_TIPO, texto: TEXTO, cps, sai: T_SAI, fim: FIM} = MO06;

  // câmera interna: deriva lenta para cima a cena toda (camada separada das entradas)
  const deriva = lerp(0, -14, f / FIM);
  // saída: grupo sobe e some, um movimento só
  const us = ease.power3In(prog(f, T_SAI, FIM));
  const saiY = -170 * us;
  const saiO = 1 - us;
  const saiBlur = 6 * us;

  // ---- camisa: bate no topo já no 1º quadro (mola), balança de leve; em "comentários" encolhe até o avatar
  const mEnt = molaF(f, -2, 0.42, 2.4); // começa já em movimento
  const camO = clamp(prog(f, -1, 2));
  const uAv = ease.power3Out(prog(f, T_COM, T_COM + 18));
  const camWGrande = CAM_W * lerp(0.72, 1, mEnt);
  const camW = lerp(camWGrande, AV_CAM_W, uAv);
  const camH = (camW * 956) / 1000;
  const cxGrande = CAM_X0 + CAM_W / 2;
  const cyGrande = CAM_Y0 + CAM_H / 2 + lerp(-150, 0, mEnt);
  const cx = lerp(cxGrande, AV_CX, uAv);
  const cy = lerp(cyGrande, AV_CY + 2, uAv);
  const balanco = (1 - uAv) * (1.6 * Math.sin((2 * Math.PI * f) / 52) + lerp(-6, 0, mEnt));

  // ---- "?" vermelho: entra com mola e leve giro, respira; sai rápido quando a camisa vai para o avatar
  const mQ = molaF(f, qEntra, 0.4, 2.6);
  const qSai = ease.power3In(prog(f, T_COM - 2, T_COM + 6));
  const qEsc = mQ * (1 - 0.5 * qSai) * (1 + 0.025 * Math.sin((2 * Math.PI * (f - qEntra)) / 40));
  const qRot = lerp(-18, 0, mQ) + 3 * Math.sin((2 * Math.PI * (f - qEntra)) / 60);
  const qO = clamp(prog(f, qEntra, qEntra + 5)) * (1 - qSai);

  // ---- avatar (círculo) e caixa de comentário
  const avEsc = ease.backOut(1.6)(prog(f, T_COM + 4, T_COM + 18));
  const uCard = ease.power3Out(prog(f, T_COM + 6, T_COM + 22));
  const cardO = clamp(prog(f, T_COM + 6, T_COM + 13));
  const cardRevela = lerp(AV_D + 50, CARD_W, uCard); // a caixa abre a partir do avatar
  const nomeO = clamp(prog(f, T_COM + 14, T_COM + 22));
  const nomeY = tw(f, T_COM + 14, T_COM + 26, 12, 0);

  // digitação: cada letra entra com borda suave; o cursor segue a última letra
  const nLetras = clamp(((f - T_TIPO) / 30) * cps, 0, TEXTO.length);
  const visiveis = Math.ceil(nLetras);
  const cursorO = f < T_TIPO - 6 ? 0 : f < T_TIPO_FIM ? 1 : Math.floor((f - T_TIPO_FIM) / 8) % 2 === 0 ? 1 : 0;

  // coração: aparece no fim da digitação e pulsa
  const coEsc =
    ease.backOut(2.4)(prog(f, T_CORACAO, T_CORACAO + 9)) * (1 + Math.abs(pulso(f, T_CORACAO + 9, 0.22, 2.2, 3.2)));
  const coCheio = clamp(prog(f, T_CORACAO + 2, T_CORACAO + 6));

  const sombra = 'drop-shadow(0 14px 26px rgba(8,14,40,0.45))';

  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          transform: `translateY(${deriva + saiY}px)`,
          opacity: saiO,
          filter: saiBlur > 0.05 ? `blur(${saiBlur}px)` : undefined,
        }}
      >
        {/* caixa de comentário (atrás da camisa) */}
        <div
          style={{
            position: 'absolute',
            left: CARD_X,
            top: CARD_Y,
            width: CARD_W,
            height: CARD_H,
            opacity: cardO,
            clipPath: `inset(-40px ${CARD_W - cardRevela}px -40px -40px round 40px)`,
            transform: `scale(${lerp(0.94, 1, uCard)})`,
            transformOrigin: `${AV_CX - CARD_X}px 50%`,
          }}
        >
          <div
            style={{
              position: 'absolute',
              inset: 0,
              borderRadius: 40,
              background: COR.branco,
              boxShadow: '0 16px 34px rgba(8,14,40,0.40)',
            }}
          />
          {/* nome e texto */}
          <div style={{position: 'absolute', left: 36 + AV_D + 28, top: 38, right: 110}}>
            <div
              style={{
                fontFamily: FONTE.texto,
                fontWeight: 900,
                fontSize: 30,
                color: COR.marinho,
                letterSpacing: 0.3,
                opacity: nomeO,
                transform: `translateY(${nomeY}px)`,
              }}
            >
              você <span style={{fontWeight: 700, color: '#8a93ad', fontSize: 24}}>· agora</span>
            </div>
            <div
              style={{
                marginTop: 12,
                fontFamily: FONTE.texto,
                fontWeight: 700,
                fontSize: 42,
                color: '#1a1f33',
                whiteSpace: 'nowrap',
                lineHeight: 1.15,
                height: 52,
              }}
            >
              {TEXTO.slice(0, visiveis)
                .split('')
                .map((c, i) => {
                  const a = clamp(nLetras - i, 0, 1);
                  return (
                    <span key={i} style={{opacity: a, filter: a < 1 ? `blur(${(1 - a) * 3}px)` : undefined}}>
                      {c}
                    </span>
                  );
                })}
              <span
                style={{
                  display: 'inline-block',
                  width: 4,
                  height: 46,
                  marginLeft: 3,
                  verticalAlign: '-8px',
                  background: COR.vermelho,
                  opacity: cursorO * cardO,
                }}
              />
            </div>
          </div>
          {/* coração */}
          <svg
            viewBox="0 0 256 256"
            width={64}
            height={64}
            style={{
              position: 'absolute',
              right: 38,
              top: CARD_H / 2 - 32,
              transform: `scale(${coEsc})`,
              overflow: 'visible',
            }}
          >
            <path
              d={CORACAO}
              fill={COR.vermelhoVivo}
              fillOpacity={coCheio}
              stroke={COR.vermelhoVivo}
              strokeWidth={22}
              strokeLinejoin="round"
            />
          </svg>
        </div>

        {/* círculo do avatar */}
        <div
          style={{
            position: 'absolute',
            left: AV_CX - AV_D / 2,
            top: AV_CY - AV_D / 2,
            width: AV_D,
            height: AV_D,
            borderRadius: '50%',
            background: `radial-gradient(circle at 40% 35%, ${COR.royal}, ${COR.marinho})`,
            border: `5px solid ${COR.branco}`,
            boxShadow: `0 0 0 4px ${COR.vermelho}`,
            transform: `scale(${avEsc})`,
            boxSizing: 'border-box',
          }}
        />

        {/* camisa (vira o avatar) */}
        <Img
          src={staticFile('camisa_contorno.png')}
          style={{
            position: 'absolute',
            left: cx - camW / 2,
            top: cy - camH / 2,
            width: camW,
            height: camH,
            opacity: camO,
            transform: `rotate(${balanco}deg)`,
            transformOrigin: '50% 8%',
            filter: uAv < 0.99 ? sombra : undefined,
          }}
        />

        {/* "?" */}
        <div
          style={{
            position: 'absolute',
            left: Q_X,
            top: CAM_Y0 - 22,
            width: Q_W,
            height: CAM_H + 40,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontFamily: FONTE.letreiro,
            fontSize: 400,
            lineHeight: 1,
            color: COR.vermelhoVivo,
            WebkitTextStroke: `12px ${COR.branco}`,
            paintOrder: 'stroke fill',
            opacity: qO,
            transform: `scale(${qEsc}) rotate(${qRot}deg)`,
            transformOrigin: '50% 80%',
            filter: sombra,
          }}
        >
          ?
        </div>
      </div>
    </AbsoluteFill>
  );
};
