"""Cena 1 (narração PT): "Essa ideia que você quase descartou". Câmera da réplica pelo WARP suave; o zoom começa numa área SÓ
verde-água do retângulo (como o original) e a pessoa entra pela lateral com borrão na direção do movimento. Retângulo desce até
sumir atrás da poltrona. Palavras: Essa 0,28 · ideia 0,52 · você 1,02 · quase 1,45 · descartou 1,85."""
import os, sys
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *

cam = [tuple(float(v) for v in l.split()) for l in open(f'{R}/work/cam_s01.txt')]
cam = {int(q): s for q, s, x, y in cam}
# zoom de saída MEDIDO no original: bordas do retângulo (topo e lado direito) quadro a quadro -> escala, com o centro do zoom no
# centro da tela (360, 640). A cabeça entra pela esquerda porque fica fora do centro (o borrão lateral vem do próprio zoom).
# Curva suave (spline no log da escala): sai do repouso, pico de velocidade perto do quadro 6, desacelera até a câmera medida.
import numpy as np
from scipy.interpolate import UnivariateSpline
_MED = {6: 5.657, 7: 4.125, 8: 3.24, 9: 2.646, 10: 2.255, 11: 2.007, 12: 1.835, 13: 1.695, 14: 1.597, 15: 1.514, 16: 1.446,
        17: 1.389, 18: 1.342, 19: 1.299}
_P = {1: 13, 2: 11.5, 3: 10, 4: 8.6, 5: 7.2}; _P.update({q: v * 1.0097 for q, v in _MED.items()}); _P.update({q: cam[q] for q in range(20, 54)})
_q = np.array(sorted(_P)); _w = np.where(_q <= 5, 0.3, 1.0)
_sp = UnivariateSpline(_q, np.log([_P[q] for q in _q]), w=_w, k=3, s=len(_q) * 0.00004)
S = [(int(q), float(np.exp(_sp(q)))) for q in range(1, 54)] + [(64, cam[53])]


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


C = cena(1)
TIT = C.get('titulo', 'Essa Ideia'); L2W = C.get('linha2', 'Você'); PAL = C.get('palavra', 'Descartou'); ETQ = C.get('etiqueta', 'quase')
L1, L2a, L2b = (C.get('legenda') or ['A ideia que você quase jogou fora', 'pode ser ', 'a que mais importa.'])[:3]
TIT_FS = cabe('SF-Pro-Display-Heavy.otf', TIT, 83.67, 560); L2_FS = cabe('SF-Pro-Display-Heavy.otf', L2W, 105.05, 400)
LEG_FS = min(cabe('HelveticaNeueLight.ttf', L1, 27.1, 640), cabe('HelveticaNeueLight.ttf', L2a + L2b, 27.1, 640))
ETQ_FS = cabe('NeueHaasDisplayMediu.ttf', ETQ, 49.3, 260)
x1 = 353 - larg('HelveticaNeueLight.ttf', L1, LEG_FS) / 2
x2 = 332 - larg('HelveticaNeueLight.ttf', L2a + L2b, LEG_FS) / 2
D_FS = min(130.99 * 560 / larg('SF-Pro-Display-Heavy.otf', PAL, 130.99), 1.25 * 130.99 * 560 / larg('SF-Pro-Display-Heavy.otf', 'Descartou', 130.99))
TXW = larg('NeueHaasDisplayMediu.ttf', ETQ, ETQ_FS); TAGW = (TXW + 70) * K
F1 = foto('poltrona', 'assets/img/poltrona.png', 209.9, 922.4, 737.3, 737.3)
ini, dur = janela(0.5, 64)
css = f"""
#s01-w{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#s01-ret{{position:absolute;left:189.75px;top:825px;width:489px;height:440px;border-radius:25px;
  background:linear-gradient(to top right,rgb(15,182,156),rgb(13,150,128) 45%,rgb(9,112,98))}}
#s01-foto{{position:absolute;left:{F1[1]:.2f}px;top:{F1[2]:.2f}px;width:{F1[3]:.2f}px;height:{F1[4]:.2f}px}}
#s01-ideas{{{texto('SFH', TIT_FS, 339.5 - larg('SF-Pro-Display-Heavy.otf', TIT, TIT_FS) / 2, 359.6)};background:linear-gradient(to bottom,#085a4b 0%,#085a4b 22%,#118673 45%,#17b99f 66%,#11bfa7 84%);
  -webkit-background-clip:text;background-clip:text;color:transparent;padding-right:12px}}
#s01-arent{{{texto('SFH', L2_FS, 430 - larg('SF-Pro-Display-Heavy.otf', L2W, L2_FS), 444.1)};color:#030303}}
#s01-created{{{texto('SFH', D_FS, 50, 534.1)};color:#030303}}
#s01-tag{{position:absolute;left:840px;top:672px;width:0;height:0}}
#s01-tagc{{position:absolute;left:{-TAGW / 2:.1f}px;top:-45.2px;width:{TAGW:.1f}px;height:90.5px;border-radius:16px;background:#f8f50a;
  box-shadow:0 0 0 1.5px rgba(120,110,0,0.55)}}
#s01-tagt{{font-family:'NHM';font-size:{74 * ETQ_FS / 49.3:.2f}px;left:{-TXW * K / 2:.1f}px;top:-58px;color:#0a0a02}}
#s01-leg1{{{texto('HNL', LEG_FS, x1, 1136.9)};color:#141414}}
#s01-leg2{{{texto('HNL', LEG_FS, x2, 1169.5)};color:#141414}}
#s01-leg2 b{{font-weight:normal;color:#1cb59f}}
.s01-barra{{position:absolute;background:#e6e6e6;filter:blur(3px)}}
#s01-sol{{position:absolute;left:1002px;top:1002px;width:0;height:0}}
#s01-sol2{{position:absolute;left:60px;top:1905px;width:0;height:0}}
#s01-created .ch{{will-change:opacity,filter}}
"""
html = f"""
<div id="s01-w">
  <div class="s01-barra" style="left:0;top:-20px;width:75px;height:260px"></div>
  <div class="s01-barra" style="left:99px;top:-20px;width:115px;height:173px"></div>
  <div class="s01-barra" style="left:248px;top:-20px;width:108px;height:65px"></div>
  <div class="s01-barra" style="left:750px;top:1725px;width:68px;height:260px"></div>
  <div class="s01-barra" style="left:848px;top:1643px;width:75px;height:340px"></div>
  <div id="s01-sol">{sol_svg('s01-solsvg', 62, 0.55)}</div>
  <div id="s01-sol2">{sol_svg('s01-sol2svg', 70, 0.5)}</div>
  <div id="s01-ret"></div>
  <img id="s01-foto" src="{F1[0]}">
  <div id="s01-ideas" class="t">{TIT}</div>
  <div id="s01-arent" class="t">{L2W}</div>
  <div id="s01-created" class="t">{{{{ch:{PAL}}}}}</div>
  <div id="s01-tag"><div id="s01-tagc"></div><div id="s01-tagt" class="t">{ETQ}</div></div>
  <div id="s01-leg1" class="t">{L1}</div>
  <div id="s01-leg2" class="t">{L2a}<b>{L2b}</b></div>
</div>
"""
js = f"""
{warp_js()}
{tw_js()}
const CS={Qs(S, 4)}, PU={Qs(PUSH, 1)}, ZB=__ZB__;
const iY={Qs([(12, -9), (14, -9), (16, -6.6), (18, -6.1), (20, -1.25), (24, -1), (30, 0)], 1)}, iS={Qs([(14, 1), (16, 1.02), (18, 1.022), (20, 1.008), (22, 1.003), (24, 1)], 3)};
// tempo novo (quadros do áudio): "você" 1,02 · "quase" 1,45 · "descartou" 1,85
const aO={Qs([(18, 0), (20, 0.12), (22, 0.38), (24, 0.7), (26, 0.9), (28, 1)], 3)}, aB={Qs([(18, 16), (21, 11), (24, 6), (27, 2), (30, 0)], 2)};
const aY={Qs([(18, 24), (23, 17), (26, 12), (29, 7), (32, 3.5), (36, 1), (40, 0)], 2)};
const tX={Qs([(33, 190), (34, 130), (35, 98), (36, 70), (37, 49), (38, 34), (39, 23), (40, 14), (41, 8), (42, 3.5), (43, 1.2), (45, 0)], 2)};
const tR={Qs([(33, 0), (35, -2.5), (36, -4.5), (38, -9.9), (39, -12.1), (40, -13.6), (41, -14.8), (42, -15.9), (43, -16.6), (45, -17.2), (48, -17)], 2)};
const gO={Qs([(34, 0), (36, 0.3), (38, 0.68), (41, 1)], 3)}, gB={Qs([(34, 10), (36, 7), (38, 3.5), (41, 0)], 2)};
const sO={Qs([(18, 0), (21, 0.4), (25, 1)], 3)}, sS={Qs([(18, 0.6), (25, 1)], 3)};
const W=$('#s01-w'), CH=$$('#s01-created .ch');
dirigir('s01',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), q=tw*30, tr=TR(t), s=CS(tr);
  W.style.transform=`translate(${{(360*(1-s)*1.5+PU(tr)*1.5).toFixed(2)}}px,${{(640*(1-s)*1.5).toFixed(2)}}px) scale(${{s.toFixed(5)}})`;
  // o borrão do zoom é radial e sai das amostras do render (obturador); aqui só um leve desfoque proporcional à velocidade do zoom
  const vp=Math.abs(vel(x=>PU(TR(x)),t)), vz=Math.abs(vel(x=>CS(TR(x)),t))/s;
  mblur(W,0.32*vp*1.5/s,0,ZB*vz/s);
  P($('#s01-ideas'),{{y:iY(tr)*1.5,s:iS(tr)}});
  P($('#s01-arent'),{{y:aY(tw)*1.5,o:aO(tw),b:aB(tw)}});
  P($('#s01-tag'),{{x:tX(tw)*1.5,r:tR(tw),o:rampa(q,32.5,34)}});
  P($('#s01-leg1'),{{o:gO(tw),b:gB(tw)}}); P($('#s01-leg2'),{{o:gO(tw),b:gB(tw)}});
  P($('#s01-sol'),{{o:sO(tw),s:sS(tw)}});
  CH.forEach((c,i)=>{{const u=rampa(q,52+i*1.6,52+i*1.6+3.5); c.style.opacity=u.toFixed(3); c.style.filter=u<0.98?`blur(${{(3*(1-u)).toFixed(2)}}px)`:'none';}});
}});
"""
ZB = float(os.environ.get('ZB', '12'))
js = js.replace('__ZB__', f'{ZB:g}')
escreve('s01', f'META s01 {ini:.4f} {dur:.4f} 5', css, html, js)
