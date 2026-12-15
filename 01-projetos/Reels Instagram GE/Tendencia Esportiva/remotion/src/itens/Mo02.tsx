// mo02 · "Da quadra para a rua, da rua para a moda" (tela cheia, 153 quadros; quadro 0 = 10,967 s)
// Uma faixa ilustrada contínua (quadra -> rua com faixa de pedestre -> vitrine com holofote). A camiseta desenhada anda
// pulando pela faixa; a câmera a segue em velocidade constante e, em "virou moda", freia (sem parar) com a camiseta
// pendurada no cabide sob o holofote. Sai com speed ramp para a esquerda.
// Camadas: chegada (escala, expo.out) > deriva (escala linear) > mundo (translação pela câmera) e piso em perspectiva.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {COR, FONTE, clamp, ease, hash, lerp, prog, pulso} from '../lib/tema';

// gatilhos (quadros relativos)
const T_QUADRA = 73;
const T_RUA = 103;
const T_VIROU = 123;
const T_MODA = 134;
const DUR = 153;

// ---- câmera: velocidade por quadro (px), integrada. Constante; freia em "virou"; speed ramp de saída no fim.
const V = 18;
const V_DRIFT = 2.5;
const SAIDA_INI = 130;
const SAIDA_FIM = 152;
const SAIDA_D = 420; // a camiseta ainda está no quadro no corte
const velBase = (t: number) => {
  const chegada = 26 * (1 - ease.expoOut(prog(t, 0, 16))); // chega já em movimento (o take anterior vinha acelerando)
  const freio = ease.sineInOut(prog(t, 112, 136));
  return lerp(V, V_DRIFT, freio) + chegada;
};
const CAM: number[] = [0];
for (let i = 0; i < DUR + 2; i++) {
  let soma = 0;
  for (let k = 0; k < 4; k++) soma += velBase(i + (k + 0.5) / 4) / 4;
  CAM.push(CAM[i] + soma);
}
const saida = (f: number) => SAIDA_D * Math.pow(prog(f, SAIDA_INI, SAIDA_FIM), 5); // power4.in
const camBase = (f: number) => {
  const i = clamp(Math.floor(f), 0, DUR);
  return lerp(CAM[i], CAM[i + 1], f - Math.floor(f));
};
const cam = (f: number) => camBase(f) + saida(f);
const vel = (f: number) => cam(f + 0.5) - cam(Math.max(0, f - 0.5));

// ---- posições no mundo (derivadas dos tempos, para cada coisa estar no lugar certo na palavra)
const SX_CAMISA = 470; // a camiseta anda um pouco à esquerda do centro (espaço à frente)
const HX = Math.round(CAM[T_MODA] + 540); // cabide: no centro do quadro em "moda"
const X_QUADRA = Math.round(CAM[T_QUADRA] + 470);
const COURT_END = 2120;
const RUA_END = 2530;
const X_RUA = 2390;
const MUNDO_INI = -700;
const MUNDO_FIM = HX + 1700;

const CHAO = 980; // linha onde a parede encontra o piso
const esc = (y: number) => 1 + 0.75 * ((y - CHAO) / 940); // piso em perspectiva: mais perto, anda mais rápido

const C = {
  ...COR,
  piso: '#2346a3',
  asfalto: '#141a30',
  calcada: '#202a55',
  fachada: '#18224c',
  predio: '#121a40',
  meioFio: '#8f9bc2',
  vidro1: '#0f1838',
  vidro2: '#1d2c63',
};

// ---- camiseta desenhada (polo, nas cores da camisa), centrada na origem, ~424 x 400
const SHIRT =
  'M -55 -192 L -125 -172 Q -160 -150 -212 -98 L -168 -18 L -132 -48 L -134 196 Q -134 205 -125 205 L 125 205 Q 134 205 134 196 L 132 -48 L 168 -18 L 212 -98 Q 160 -150 125 -172 L 55 -192 Q 0 -150 -55 -192 Z';
const Camiseta: React.FC<{id: string}> = ({id}) => {
  const listras = [];
  for (let i = -4; i <= 4; i++) {
    const x = i * 48;
    listras.push(<rect key={'r' + i} x={x - 14} y={-200} width={28} height={420} fill={C.royal} opacity={0.9} />);
    listras.push(<rect key={'b' + i} x={x + 18} y={-90} width={3} height={300} fill={C.branco} opacity={0.85} />);
    listras.push(<rect key={'v' + i} x={x + 24} y={-60} width={3} height={270} fill={C.vermelho} />);
  }
  return (
    <g>
      <defs>
        <clipPath id={id + '-clip'}>
          <path d={SHIRT} />
        </clipPath>
      </defs>
      {/* contorno branco de adesivo, como o recorte da camisa */}
      <path d={SHIRT} fill={C.branco} stroke={C.branco} strokeWidth={22} strokeLinejoin="round" />
      <g clipPath={`url(#${id}-clip)`}>
        <rect x={-230} y={-210} width={460} height={430} fill={C.marinho} />
        {listras}
        {/* faixas das mangas */}
        <path d="M -212 -98 L -168 -18 L -180 -9 L -224 -89 Z" fill={C.branco} />
        <path d="M -196 -72 L -158 -6 L -164 -2 L -203 -68 Z" fill={C.vermelho} />
        <path d="M 212 -98 L 168 -18 L 180 -9 L 224 -89 Z" fill={C.branco} />
        <path d="M 196 -72 L 158 -6 L 164 -2 L 203 -68 Z" fill={C.vermelho} />
        {/* sombra lateral para volume */}
        <rect x={-140} y={-200} width={40} height={420} fill="#000" opacity={0.18} />
        <rect x={100} y={-200} width={40} height={420} fill="#000" opacity={0.12} />
        <rect x={-230} y={150} width={460} height={60} fill="#000" opacity={0.1} />
      </g>
      {/* gola polo: aba branca com friso vermelho e o V */}
      <path d="M -55 -192 Q 0 -150 55 -192 L 34 -196 Q 0 -168 -34 -196 Z" fill={C.branco} />
      <path d="M -40 -178 L 0 -118 L 40 -178 L 26 -180 L 0 -140 L -26 -180 Z" fill={C.branco} />
      <path d="M -30 -176 L 0 -131 L 30 -176" fill="none" stroke={C.vermelho} strokeWidth={4} />
      {/* escudo pequeno e o traço da escrita no peito */}
      <path d="M -10 -96 L 10 -96 L 10 -80 Q 0 -70 -10 -80 Z" fill={C.branco} />
      <path d="M -60 -30 Q 0 -52 60 -30" fill="none" stroke={C.branco} strokeWidth={7} strokeLinecap="round" opacity={0.95} />
      <path d="M -40 -12 Q 10 -22 52 -4" fill="none" stroke={C.branco} strokeWidth={4} strokeLinecap="round" opacity={0.8} />
    </g>
  );
};

// ---- cabide (gancho no topo: 0,-254 em relação ao centro da camiseta pendurada)
const Cabide: React.FC = () => (
  <g fill="none" stroke="#dfe5f3" strokeLinecap="round" strokeLinejoin="round">
    <path d="M 0 -196 L 0 -226 C 0 -258 34 -258 34 -236" strokeWidth={8} />
    <path d="M -150 -160 L 0 -200 L 150 -160" strokeWidth={10} />
  </g>
);

// ---- texto pintado que "acende"
const Letreiro: React.FC<{x: number; y: number; txt: string; tam: number; luz: number; cor: string; brilho: string; id: string}> = ({
  x,
  y,
  txt,
  tam,
  luz,
  cor,
  brilho,
  id,
}) => {
  const k = luz > 0 ? 1 + 0.07 * (1 - luz) : 1;
  return (
    <g transform={`translate(${x} ${y - tam * 0.35}) scale(${k}) translate(${-x} ${-(y - tam * 0.35)})`}>
      {/* apagado: só o contorno */}
      <text x={x} y={y} textAnchor="middle" fontFamily={FONTE.letreiro} fontSize={tam} fill="none" stroke={cor} strokeWidth={3} opacity={0.28}>
        {txt}
      </text>
      {luz > 0 && (
        <>
          <text x={x} y={y} textAnchor="middle" fontFamily={FONTE.letreiro} fontSize={tam} fill={brilho} filter={`url(#${id})`} opacity={0.85 * luz}>
            {txt}
          </text>
          <text x={x} y={y} textAnchor="middle" fontFamily={FONTE.letreiro} fontSize={tam} fill={cor} opacity={luz}>
            {txt}
          </text>
        </>
      )}
    </g>
  );
};

// ---- prédios ao fundo da rua (paralaxe)
const PREDIOS = Array.from({length: 9}, (_, i) => {
  const w = 90 + 70 * hash(i + 3);
  const h = 280 + 380 * hash(i + 11);
  return {bx: -520 + i * 125 + 30 * hash(i + 5), w, h};
});

export const Mo02: React.FC = () => {
  const f = useCurrentFrame();
  const c = cam(f);
  const v = vel(f);
  const fx = (wx: number, y: number) => 540 + (wx - c - 540) * esc(y);
  const quad = (x0: number, x1: number, y0 = CHAO, y1 = 2150) =>
    `M ${fx(x0, y0)} ${y0} L ${fx(x1, y0)} ${y0} L ${fx(x1, y1)} ${y1} L ${fx(x0, y1)} ${y1} Z`;
  const linha = (x0: number, y0: number, x1: number, y1: number) => `M ${fx(x0, y0)} ${y0} L ${fx(x1, y1)} ${y1}`;

  // camadas da câmera
  const chegada = lerp(0.94, 1, ease.expoOut(prog(f, 0, 18)));
  const deriva = lerp(1, 1.035, f / DUR);
  const blur = clamp((Math.abs(v) - 22) * 0.32, 0, 28);

  // ---- camiseta: anda pulando; em "virou" sobe para o cabide e em "moda" fica pendurada balançando
  const a = ease.power2InOut(prog(f, 114, T_MODA));
  const w = 1 - a;
  const fase = Math.abs(Math.sin((Math.PI * f) / 15));
  const pulo = fase * 34 * w;
  const sq = w * 0.07 * Math.pow(1 - fase, 6);
  const wxCamisa = lerp(c + SX_CAMISA, HX, a);
  const yCamisa = lerp(700 - pulo, 730, a) - 70 * Math.sin(Math.PI * a);
  const sA = (f - T_MODA) / 30;
  const balanco = f >= T_MODA ? 7 * Math.exp(-3.2 * sA) * Math.sin(2 * Math.PI * 1.3 * sA) : 0;
  const rotAndando = 4 + 4 * Math.sin((2 * Math.PI * f) / 15);
  const rot = rotAndando * w + balanco;
  const sxCamisa = wxCamisa - c;
  const pousa = f >= T_MODA ? 1 + pulso(f, T_MODA, 0.04, 2.4, 8) : 1;
  const pivo = f >= T_MODA ? -254 : 205;

  // luzes
  const luzQ = ease.expoOut(prog(f, T_QUADRA, T_QUADRA + 7));
  const luzR = ease.expoOut(prog(f, T_RUA, T_RUA + 7));
  const luzM0 = ease.expoOut(prog(f, T_MODA + 2, T_MODA + 9));
  const luzM = f === T_MODA + 4 ? luzM0 * 0.45 : luzM0; // um piscar só, de neon
  const holofote = ease.expoOut(prog(f, T_VIROU - 2, T_VIROU + 8)) * (0.85 + 0.15 * luzM0);
  const placaGiro = pulso(f, T_RUA, 3.5, 1.6, 3.5);

  // poeirinha a cada pouso (discreta)
  const puffs = [];
  for (let k = 1; k * 15 <= 112; k++) {
    const age = f - k * 15;
    if (age < 0 || age > 10) continue;
    const px = fx(CAM[k * 15] + SX_CAMISA, 1008);
    const u = age / 10;
    puffs.push(
      <g key={k} opacity={0.22 * (1 - u)} filter="url(#mo02-sombra)">
        <ellipse cx={px - 80 - 50 * u} cy={995 - 10 * u} rx={26 + 22 * u} ry={12 + 8 * u} fill={C.branco} />
        <ellipse cx={px + 80 + 50 * u} cy={995 - 10 * u} rx={26 + 22 * u} ry={12 + 8 * u} fill={C.branco} />
      </g>
    );
  }

  // parede da quadra: painéis listrados como a camisa
  const paineis = [];
  for (let x = MUNDO_INI; x < COURT_END; x += 160) {
    paineis.push(<rect key={'p' + x} x={x} y={-200} width={80} height={1180} fill={C.royal} opacity={0.55} />);
    paineis.push(<rect key={'b' + x} x={x + 104} y={420} width={4} height={560} fill={C.branco} opacity={0.35} />);
    paineis.push(<rect key={'v' + x} x={x + 113} y={500} width={4} height={480} fill={C.vermelho} opacity={0.6} />);
  }
  const fachada = [];
  for (let x = RUA_END; x < MUNDO_FIM; x += 120) {
    fachada.push(<rect key={'f' + x} x={x + 50} y={-200} width={3} height={1180} fill={C.branco} opacity={0.07} />);
  }

  // círculo central da quadra no piso
  const circ = (cx: number, cy: number, R: number, r: number) => {
    let d = '';
    for (let i = 0; i <= 48; i++) {
      const t = (i / 48) * Math.PI * 2;
      const y = cy + r * Math.sin(t);
      d += `${i ? 'L' : 'M'} ${fx(cx + R * Math.cos(t), y).toFixed(1)} ${y.toFixed(1)} `;
    }
    return d + 'Z';
  };

  // prédios em paralaxe (0,5), recortados pela área da rua
  const ruaC = (COURT_END + RUA_END) / 2 - c;
  const predios = PREDIOS.map((p, i) => {
    const x = 540 + (ruaC - 540) * 0.5 + p.bx;
    const janelas = [];
    for (let jy = CHAO - p.h + 30; jy < CHAO - 40; jy += 46) {
      for (let jx = 16; jx < p.w - 20; jx += 30) {
        const hh = hash(i * 97 + jx * 3 + jy);
        if (hh < 0.45) continue;
        janelas.push(
          <rect key={jx + '-' + jy} x={x + jx} y={jy} width={12} height={18} fill={hh > 0.93 ? C.vermelho : C.branco} opacity={hh > 0.93 ? 0.8 : 0.5} />
        );
      }
    }
    return (
      <g key={i}>
        <rect x={x} y={CHAO - p.h} width={p.w} height={p.h} fill={i % 2 ? C.predio : '#16204a'} />
        {janelas}
      </g>
    );
  });

  // vitrine
  const VX0 = HX - 300;
  const VX1 = HX + 300;
  const VY0 = 420;
  const reflexo = -c * 0.1; // reflexos do vidro andam em outra velocidade

  return (
    <AbsoluteFill style={{background: C.marinhoProf}}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
        <defs>
          <filter id="mo02-mb" filterUnits="userSpaceOnUse" x={-200} y={-200} width={1480} height={2320}>
            <feGaussianBlur stdDeviation={`${blur.toFixed(2)} 0`} />
          </filter>
          <filter id="mo02-glowW" x="-30%" y="-60%" width="160%" height="220%">
            <feGaussianBlur stdDeviation={14} />
          </filter>
          <filter id="mo02-glowR" x="-30%" y="-60%" width="160%" height="220%">
            <feGaussianBlur stdDeviation={16} />
          </filter>
          <filter id="mo02-sombra" x="-30%" y="-30%" width="160%" height="160%">
            <feGaussianBlur stdDeviation={10} />
          </filter>
          <linearGradient id="mo02-ceu" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.marinhoProf} />
            <stop offset="0.7" stopColor="#1a2d78" />
            <stop offset="1" stopColor={C.royal} />
          </linearGradient>
          <linearGradient id="mo02-vidro" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.vidro1} />
            <stop offset="1" stopColor={C.vidro2} />
          </linearGradient>
          <linearGradient id="mo02-feixe" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#ffffff" stopOpacity={0.5} />
            <stop offset="1" stopColor="#ffffff" stopOpacity={0.04} />
          </linearGradient>
          <radialGradient id="mo02-poca">
            <stop offset="0" stopColor="#ffffff" stopOpacity={0.5} />
            <stop offset="1" stopColor="#ffffff" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="mo02-teto" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#000" stopOpacity={0.5} />
            <stop offset="0.55" stopColor="#000" stopOpacity={0} />
          </linearGradient>
          <linearGradient id="mo02-pisoSomb" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#000" stopOpacity={0.35} />
            <stop offset="0.25" stopColor="#000" stopOpacity={0} />
            <stop offset="1" stopColor="#000" stopOpacity={0.35} />
          </linearGradient>
          <clipPath id="mo02-ruaClip" clipPathUnits="userSpaceOnUse">
            <rect x={COURT_END - c} y={-200} width={RUA_END - COURT_END} height={CHAO + 200} />
          </clipPath>
          <clipPath id="mo02-vidroClipW" clipPathUnits="userSpaceOnUse">
            <rect x={VX0} y={VY0} width={VX1 - VX0} height={CHAO - VY0 + 40} />
          </clipPath>
          <clipPath id="mo02-vidroClipT" clipPathUnits="userSpaceOnUse">
            <rect x={VX0 - c} y={VY0} width={VX1 - VX0} height={CHAO - VY0} />
          </clipPath>
        </defs>

        <g filter={blur > 0.3 ? 'url(#mo02-mb)' : undefined}>
          <g transform={`translate(540 760) scale(${(chegada * deriva).toFixed(5)}) translate(-540 -760)`}>
            {/* ================= PISO (perspectiva, em coordenadas de tela) ================= */}
            <path d={quad(MUNDO_INI, COURT_END)} fill={C.piso} />
            <path d={quad(COURT_END, RUA_END)} fill={C.asfalto} />
            <path d={quad(RUA_END, MUNDO_FIM)} fill={C.calcada} />
            {/* linhas da quadra */}
            <g stroke={C.branco} strokeWidth={5} fill="none" opacity={0.75}>
              <path d={linha(MUNDO_INI, 1030, COURT_END - 40, 1030)} />
              <path d={linha(MUNDO_INI, 1820, COURT_END - 40, 1820)} />
              <path d={linha(COURT_END - 40, 1030, COURT_END - 40, 1820)} />
              <path d={linha(-300, 1030, -300, 1820)} />
              <path d={linha(1450, 1030, 1450, 1820)} />
            </g>
            <path
              d={`${linha(650, 1030, 870, 1030)} L ${fx(870, 1330)} 1330 L ${fx(650, 1330)} 1330 Z`}
              fill={C.marinho}
              fillOpacity={0.55}
              stroke={C.branco}
              strokeOpacity={0.75}
              strokeWidth={5}
            />
            <path d={circ(1450, 1425, 210, 125)} fill={C.vermelho} fillOpacity={0.35} stroke={C.branco} strokeOpacity={0.75} strokeWidth={5} />
            {/* meio-fio e faixa de pedestre */}
            <path d={quad(COURT_END, COURT_END + 16)} fill={C.meioFio} />
            <path d={quad(RUA_END - 16, RUA_END)} fill={C.meioFio} />
            {[0, 1, 2, 3, 4].map((i) => (
              <path key={i} d={quad(2160 + i * 68, 2200 + i * 68, 1010, 1760)} fill={C.branco} opacity={0.88} />
            ))}
            {/* poça de luz do holofote */}
            <ellipse cx={fx(HX, 1010)} cy={1010} rx={280} ry={46} fill="url(#mo02-poca)" opacity={holofote} />
            <rect x={-200} y={CHAO} width={1480} height={1200} fill="url(#mo02-pisoSomb)" />

            {/* ================= PAREDES (no plano da parede: só translação) ================= */}
            <g transform={`translate(${-c} 0)`}>
              {/* quadra */}
              <rect x={MUNDO_INI} y={-200} width={COURT_END - MUNDO_INI} height={CHAO + 200} fill={C.marinho} />
              {paineis}
              {/* tabela de basquete */}
              <g>
                <rect x={740} y={440} width={40} height={30} fill={C.marinhoEsc} />
                <rect x={640} y={300} width={240} height={160} rx={6} fill={C.marinhoEsc} stroke={C.branco} strokeWidth={8} />
                <rect x={715} y={370} width={90} height={70} fill="none" stroke={C.vermelho} strokeWidth={7} />
                <ellipse cx={760} cy={480} rx={62} ry={12} fill="none" stroke={C.vermelho} strokeWidth={8} />
                <path
                  d="M 700 484 L 722 560 L 798 560 L 820 484 M 722 486 L 742 560 M 760 492 L 760 560 M 798 486 L 778 560 M 708 512 L 812 512 M 716 538 L 804 538"
                  stroke={C.branco}
                  strokeWidth={3}
                  fill="none"
                  opacity={0.85}
                />
              </g>
              <Letreiro x={X_QUADRA} y={450} txt="QUADRA" tam={210} luz={luzQ} cor={C.branco} brilho={C.branco} id="mo02-glowW" />
              {/* saída da quadra: pilar */}
              <rect x={COURT_END - 26} y={-200} width={42} height={CHAO + 200} fill={C.royal} />
              <rect x={COURT_END - 26} y={-200} width={8} height={CHAO + 200} fill={C.branco} opacity={0.5} />
              {/* rua: céu (os prédios entram depois, em paralaxe) */}
              <rect x={COURT_END + 16} y={-200} width={RUA_END - COURT_END - 16} height={CHAO + 200} fill="url(#mo02-ceu)" />
            </g>
            <g clipPath="url(#mo02-ruaClip)">{predios}</g>
            <g transform={`translate(${-c} 0)`}>
              {/* poste de luz */}
              <rect x={2196} y={330} width={10} height={650} fill={C.marinhoProf} />
              <path d="M 2201 334 Q 2201 300 2240 300 L 2262 300" stroke={C.marinhoProf} strokeWidth={10} fill="none" />
              <ellipse cx={2262} cy={308} rx={26} ry={9} fill={C.branco} opacity={0.9} />
              <ellipse cx={2262} cy={318} rx={60} ry={18} fill={C.branco} opacity={0.12} />
              {/* placa de rua azul (como as do Brasil): acende em "rua" */}
              <rect x={X_RUA - 6} y={380} width={12} height={600} fill="#59648c" />
              <g transform={`rotate(${placaGiro.toFixed(3)} ${X_RUA} 386)`}>
                {luzR > 0 && (
                  <rect x={X_RUA - 130} y={250} width={260} height={136} rx={10} fill={C.royalClaro} opacity={0.7 * luzR} filter="url(#mo02-glowW)" />
                )}
                <rect
                  x={X_RUA - 130}
                  y={250}
                  width={260}
                  height={136}
                  rx={10}
                  fill={luzR > 0 ? C.royal : '#1a2450'}
                  stroke={C.branco}
                  strokeWidth={6}
                  strokeOpacity={0.35 + 0.65 * luzR}
                />
                <Letreiro x={X_RUA} y={358} txt="RUA" tam={118} luz={luzR} cor={C.branco} brilho={C.branco} id="mo02-glowW" />
              </g>

              {/* fachada da loja */}
              <rect x={RUA_END} y={-200} width={MUNDO_FIM - RUA_END} height={CHAO + 200} fill={C.fachada} />
              {fachada}
              <rect x={RUA_END} y={-200} width={30} height={CHAO + 200} fill={C.marinhoEsc} />
              {/* letreiro MODA (neon) */}
              <Letreiro x={HX} y={385} txt="MODA" tam={190} luz={luzM} cor={C.branco} brilho={C.vermelhoVivo} id="mo02-glowR" />
              {/* vitrine */}
              <rect x={VX0 - 18} y={VY0 - 18} width={VX1 - VX0 + 36} height={CHAO - VY0 + 18} fill={C.royal} />
              <rect x={VX0} y={VY0} width={VX1 - VX0} height={CHAO - VY0} fill="url(#mo02-vidro)" />
              {/* segunda vitrine: camisas dobradas */}
              <rect x={HX + 470} y={560} width={420} height={420} fill={C.royal} />
              <rect x={HX + 486} y={576} width={388} height={404} fill="url(#mo02-vidro)" />
              {[0, 1, 2].map((k) =>
                [0, 1, 2, 3].map((j) => (
                  <g key={k + '-' + j}>
                    <rect x={HX + 510 + k * 125} y={940 - (j + 1) * 34} width={100} height={30} rx={4} fill={[C.marinho, C.royal, C.branco, C.vermelho][(k + j) % 4]} />
                    <rect x={HX + 510 + k * 125} y={940 - (j + 1) * 34 + 12} width={100} height={3} fill={C.branco} opacity={0.5} />
                  </g>
                ))
              )}
              <rect x={HX + 486} y={940} width={388} height={10} fill={C.marinhoEsc} />

              {/* dentro da vitrine: feixe do holofote, luminária e varão */}
              <path
                d={`M ${HX - 34} ${VY0 + 28} L ${HX - 270} ${CHAO + 40} L ${HX + 270} ${CHAO + 40} L ${HX + 34} ${VY0 + 28} Z`}
                fill="url(#mo02-feixe)"
                opacity={holofote}
                clipPath="url(#mo02-vidroClipW)"
              />
              <rect x={HX - 30} y={VY0} width={60} height={30} rx={6} fill={C.marinhoProf} />
              <ellipse cx={HX} cy={VY0 + 30} rx={28} ry={6} fill={C.branco} opacity={0.25 + 0.75 * holofote} />
              <rect x={HX - 250} y={466} width={500} height={7} rx={3} fill="#c7cfe3" />
            </g>

            {/* sombra da camiseta no piso */}
            <ellipse
              cx={fx(wxCamisa, 1005)}
              cy={1005}
              rx={150 * (1 - pulo / 120) * (1 - 0.25 * a)}
              ry={18}
              fill="#000"
              opacity={0.35 * (1 - 0.6 * a)}
              filter="url(#mo02-sombra)"
            />
            {puffs}

            {/* cabide (atrás da camiseta), pendurado no varão */}
            <g transform={`translate(${(HX - c).toFixed(2)} 730) rotate(${(f >= T_MODA ? balanco : 1.2 * Math.sin(f / 9)).toFixed(3)} 0 -254)`}>
              <Cabide />
            </g>

            {/* camiseta (protagonista) */}
            <g
              transform={`translate(${sxCamisa.toFixed(2)} ${yCamisa.toFixed(2)}) rotate(${rot.toFixed(3)} 0 ${pivo}) translate(0 205) scale(${(
                (1 + sq * 0.6) *
                pousa
              ).toFixed(4)} ${((1 - sq) * pousa).toFixed(4)}) translate(0 -205)`}
            >
              <g filter="url(#mo02-sombra)" opacity={0.35} transform="translate(10 16)">
                <path d={SHIRT} fill="#000" />
              </g>
              <Camiseta id="mo02-cam" />
            </g>

            {/* reflexos do vidro por cima do que está na vitrine */}
            <g clipPath="url(#mo02-vidroClipT)">
              <path d={`M ${VX0 - c + 150 + reflexo} ${VY0} l 70 0 l -260 ${CHAO - VY0} l -70 0 Z`} fill={C.branco} opacity={0.06} />
              <path d={`M ${VX0 - c + 360 + reflexo} ${VY0} l 26 0 l -260 ${CHAO - VY0} l -26 0 Z`} fill={C.branco} opacity={0.07} />
            </g>

            {/* luz de teto */}
            <rect x={-200} y={-200} width={1480} height={CHAO + 200} fill="url(#mo02-teto)" />
          </g>
        </g>
      </svg>
    </AbsoluteFill>
  );
};
