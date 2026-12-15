import React from 'react';
import {Composition} from 'remotion';
import {BASE, FPS, W, H} from './lib/tema';
import {Mo01} from './itens/Mo01';
import {Mo02} from './itens/Mo02';
import {Mo03} from './itens/Mo03';
import {Mo04} from './itens/Mo04';
import {Mo05} from './itens/Mo05';
import {Mo06} from './itens/Mo06';
import {Mo07} from './itens/Mo07';
import {Legenda} from './comp/Legenda';
import {Previa} from './comp/Previa';

// Só o agente principal mexe neste arquivo. Uma composição por item do plano; a duração vem do render_base_v01.json.
const it = BASE.itens;
const ITENS: [string, React.FC][] = [
  ['mo01', Mo01], ['mo02', Mo02], ['mo03', Mo03], ['mo04', Mo04], ['mo05', Mo05], ['mo06', Mo06], ['mo07', Mo07],
];

export const Root: React.FC = () => (
  <>
    {ITENS.map(([id, C]) => (
      <Composition key={id} id={id} component={C} durationInFrames={it[id].dur} fps={FPS} width={W} height={H} />
    ))}
    <Composition id="previa" component={Previa} durationInFrames={BASE.total_com_mo07} fps={FPS} width={W} height={H} />
    <Composition id="lg01" component={Legenda} durationInFrames={BASE.total_fala} fps={FPS} width={W} height={H} />
  </>
);
