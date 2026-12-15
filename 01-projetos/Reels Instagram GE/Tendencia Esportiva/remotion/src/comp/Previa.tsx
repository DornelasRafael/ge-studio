import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, staticFile} from 'remotion';
import {BASE, COR} from '../lib/tema';
import {Mo01} from '../itens/Mo01';
import {Mo02} from '../itens/Mo02';
import {Mo03} from '../itens/Mo03';
import {Mo04} from '../itens/Mo04';
import {Mo05} from '../itens/Mo05';
import {Mo06} from '../itens/Mo06';
import {Mo07} from '../itens/Mo07';
import {Legenda} from './Legenda';

// Só para conferir quadros no contexto (gravação + animações + legenda). A entrega é montada pelo ffmpeg a partir dos renders.
const it = BASE.itens;
const tela: [string, React.FC][] = [['mo02', Mo02], ['mo03', Mo03], ['mo07', Mo07]];
const sobre: [string, React.FC][] = [['mo01', Mo01], ['mo04', Mo04], ['mo05', Mo05], ['mo06', Mo06]];

export const Previa: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Sequence durationInFrames={BASE.total_fala} layout="none">
      <OffthreadVideo src={staticFile('base_cortes_v02.mp4')} style={{width: 1080, height: 1920, position: 'absolute'}} />
    </Sequence>
    {tela.map(([id, C]) => (
      <Sequence key={id} from={it[id].ini} durationInFrames={it[id].dur}>
        <C />
      </Sequence>
    ))}
    {sobre.map(([id, C]) => (
      <Sequence key={id} from={it[id].ini} durationInFrames={it[id].dur}>
        <C />
      </Sequence>
    ))}
    <Sequence durationInFrames={BASE.total_fala}>
      <Legenda />
    </Sequence>
  </AbsoluteFill>
);
