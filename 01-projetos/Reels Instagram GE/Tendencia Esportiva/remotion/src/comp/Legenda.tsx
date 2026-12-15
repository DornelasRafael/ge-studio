// lg01: legenda do vídeo todo, a ~62% da altura. Páginas e tempos vêm do render_base_v01.json
// (já com "Vocês" e "leveza" corrigidos). A palavra falada acende em vermelho.
import React, {useMemo} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BASE, COR, FONTE, clamp, ease, prog} from '../lib/tema';

type Pal = {p: string; i: number; f: number};
type Pag = {ini: number; fim: number; palavras: Pal[]};

const FS = 104; // tamanho base (League Gothic, caixa alta)
const LARG = BASE.legenda.largura_max as number; // 820
const CY = BASE.legenda.centro_y as number; // 1190
const SEGURA = 15; // se a próxima página começa em até 15 quadros, a atual fica até ela

let ctx: CanvasRenderingContext2D | null = null;
const larguraTexto = (t: string, fs: number) => {
  if (typeof document === 'undefined') return t.length * fs * 0.42;
  if (!ctx) ctx = document.createElement('canvas').getContext('2d');
  ctx!.font = `400 ${fs}px 'League Gothic'`;
  return ctx!.measureText(t).width + t.length * fs * 0.01;
};

export const Legenda: React.FC = () => {
  const f = useCurrentFrame();
  const pags = BASE.legenda.paginas as Pag[];
  const k = pags.findIndex((pg, j) => {
    const prox = pags[j + 1];
    const fim = prox && prox.ini - pg.fim <= SEGURA ? prox.ini : pg.fim + 6;
    return f >= pg.ini && f < fim;
  });
  const pg = k >= 0 ? pags[k] : null;
  const texto = pg ? pg.palavras.map((w) => w.p.toUpperCase()).join(' ') : '';
  const fs = useMemo(() => {
    if (!texto) return FS;
    const lw = larguraTexto(texto, FS) + (pg ? (pg.palavras.length - 1) * FS * 0.2 : 0);
    return lw > LARG ? Math.floor((FS * LARG) / lw) : FS;
  }, [texto]);
  if (!pg) return <AbsoluteFill />;

  // entrada da página: sobe 14 px e cresce de 0,9 em 5 quadros (expo.out); a opacidade em 3
  // (a 1ª página já está inteira no quadro 0: é a capa do gancho)
  const u = pg.ini === 0 ? 1 : prog(f, pg.ini, pg.ini + 5);
  const y = (1 - ease.expoOut(u)) * 14;
  const s = 0.9 + 0.1 * ease.expoOut(u);
  const op = pg.ini === 0 ? 1 : clamp((f - pg.ini + 1) / 3);
  const fala = pg.palavras.findIndex((w, j) => f >= w.i && f < (pg.palavras[j + 1]?.i ?? w.f + 4));

  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          left: 0,
          width: 1080,
          top: CY - fs * 0.6,
          height: fs * 1.2,
          display: 'flex',
          justifyContent: 'center',
          alignItems: 'center',
          gap: fs * 0.2,
          transform: `translateY(${y}px) scale(${s})`,
          opacity: op,
        }}
      >
        {pg.palavras.map((w, j) => {
          const ativa = j === fala;
          const a = ativa ? ease.expoOut(prog(f, w.i, w.i + 4)) : 0;
          return (
            <span
              key={j}
              style={{
                fontFamily: FONTE.letreiro,
                fontSize: fs,
                lineHeight: 1,
                letterSpacing: fs * 0.01,
                color: ativa ? COR.vermelhoVivo : COR.branco,
                WebkitTextStroke: `${Math.round(fs * 0.11)}px ${COR.marinhoProf}`,
                paintOrder: 'stroke fill',
                textShadow: `0 ${fs * 0.06}px ${fs * 0.16}px rgba(0,0,0,0.55)`,
                transform: `scale(${1 + 0.07 * a})`,
                display: 'inline-block',
                whiteSpace: 'nowrap',
              }}
            >
              {w.p.toUpperCase()}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
