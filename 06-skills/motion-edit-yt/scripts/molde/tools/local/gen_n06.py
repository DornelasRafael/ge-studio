"""Cena 6 (narração PT): "Alguém pode olhar para ela e pensar". Zoom de entrada (escala medida pela faixa) e chicote para cima da réplica
pelo WARP; o cérebro (Higgsfield: imagem -> Kling girando) troca de imagem a cada quadro novo, no ângulo casado com o original.
Palavras: alguém 10,02 · pode 10,36 · olhar 10,56 · para 10,79 · ela 10,99 · e 11,15 · pensar 11,23."""
import os, sys, json
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


_F = {int(k): v for k, v in json.load(open(f'{R}/work/faixa6.json')).items()}
_H = _F[222][1] - _F[222][0]; _C = 1275.6; _M = (_F[222][0] + _F[222][1]) / 2
S6 = [(192.5, 0.495)] + [(q, (_F[q][1] - _F[q][0]) / _H) for q in range(193, 236)] + [(243, 1.05)]
Y6 = [(q, (((_F[q][0] + _F[q][1]) / 2) - (_C + (_F[q][1] - _F[q][0]) / _H * (_M - _C))) / 2) for q in range(226, 236)]
Y6 += [(236, -260.8), (237, -358.8), (238, -455.3), (239, -550), (240, -645), (241, -740), (242, -835), (243, -930)]
CER = json.load(open(f'{R}/work/cerebro_novo.json')); CF = sorted(int(f) for f in CER)
CIMG = ''.join(f'<img class="s06-cer" src="assets/img/cer/n_{f}.png">' for f in CF)
C = cena(6)
A = C.get('palavras', 'alguém pode olhar para ela e').split(); BW = C.get('palavra', 'pensar')
A_FS = min(60.74 * 540 / larg('SF-Pro-Display-Light.otf', ' '.join(A), 60.74), 1.25 * 60.74 * 540 / larg('SF-Pro-Display-Light.otf', 'alguém pode olhar para ela e', 60.74))
xa = 379 - larg('SF-Pro-Display-Light.otf', ' '.join(A), A_FS) / 2
B_FS = min(149.75 * 400 / larg('NeueHaasDisplayMediu.ttf', BW, 149.75), 1.25 * 149.75 * 400 / larg('NeueHaasDisplayMediu.ttf', 'pensar', 149.75))
xb = 349 - larg('NeueHaasDisplayMediu.ttf', BW, B_FS) / 2
C1, C2 = (C.get('legenda') or ['Basta um olhar para acender', 'uma forma totalmente nova de pensar.'])[:2]
L1_FS = cabe('HelveticaNeueLight.ttf', C1, 26.0, 600); L2_FS = cabe('HelveticaNeueLight.ttf', C2, 26.1, 600)
x1 = 350 - larg('HelveticaNeueLight.ttf', C1, L1_FS) / 2; x2 = 353 - larg('HelveticaNeueLight.ttf', C2, L2_FS) / 2
ini, dur = janela(192.5, 243)
css = f"""
#s06-r{{position:absolute;inset:0;background:#fdfdfd}}
#s06-w{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px {637 * K:.1f}px}}
#s06-faixa{{position:absolute;left:-2600px;width:6280px;top:{560 * K:.1f}px;height:{192 * K:.1f}px;
  background:linear-gradient(to bottom,rgb(12,146,128) 0%,rgb(14,170,147) 47%,rgb(15,193,167) 100%)}}
.s06-cer{{position:absolute;left:225px;top:720px;width:570px;height:570px;opacity:0}}
#s06-a{{{texto('SFL', A_FS, xa, 487.5)};color:#0a0a0a}}
#s06-b{{{texto('NHM', B_FS, xb, 896.5)};color:rgb(13,160,139)}}
#s06-l1{{{texto('HNL', L1_FS, x1, 936.3)};color:#262626}}
#s06-l2{{{texto('HNL', L2_FS, x2, 966.4)};color:#262626}}
#s06-a span.w{{display:inline-block}}
"""
html = """
<div id="s06-r">
<div id="s06-w">
  <div id="s06-faixa"></div>
  __CER__
  <div id="s06-a" class="t">__PAL__</div>
  <div id="s06-b" class="t">{{ch:__BW__}}</div>
  <div id="s06-l1" class="t">__C1__</div>
  <div id="s06-l2" class="t">__C2__</div>
</div>
</div>
""".replace('__CER__', CIMG).replace('__PAL__', ' '.join(f'<span class="w">{w}</span>' for w in A)).replace('__C1__', C1).replace('__C2__', C2).replace('__BW__', BW)
# "think" pisca letra a letra (padrão do "idea" da referência), terminando na palavra (11,21 s = quadro 336)
TH = {0: [(328.5, 329.5, 0.15), (331.5, 332.5, 0.6), (333.5, 999, 1)], 1: [(332.5, 333.5, 1), (334.5, 335.5, 0.3), (335.5, 999, 1)],
      2: [(329.5, 330.5, 0.5), (330.5, 332.5, 1), (333.5, 335.5, 1), (335.5, 336.5, 0.6), (336.5, 999, 1)], 3: [(331.5, 999, 1)],
      4: [(330.5, 331.5, 0.6), (334.5, 999, 1)], 5: [(332, 333, 0.5), (335, 999, 1)]}
if BW != 'pensar': TH = pisca(len(BW), 336.5, 11)
th_js = 'const TH=' + str({k: [list(v) for v in vs] for k, vs in TH.items()}).replace("'", '') + ';'
pal = [round(x * 30 - 1, 2) for x in (TEMPO.get('c6_palavras') or [10.03, 10.38, 10.57, 10.80, 11.00, 11.16])]   # cada palavra entra com a fala
js = f"""
{warp_js()}
{tw_js()}
const S6f={Qs(liso(S6, 0.004, log=True), 4)}, Y6f={Qs(Y6, 1)};
{th_js}
const PI={pal}, CF0={CF[0]}, CFN={len(CF)};
const lgO={Qs([(333, 0), (335, 0.2), (337, 0.55), (339, 0.85), (342, 1)], 3)}, lgB={Qs([(333, 6), (337, 3), (342, 0)], 2)};
const W=$$('#s06-a span.w'), I=$$('#s06-b .ch'), CE=$$('.s06-cer');
dirigir('s06',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), q=tw*30, tr=TR(t), s=S6f(tr);
  P($('#s06-w'),{{y:Y6f(tr)*1.5,s:s}}); mblur($('#s06-w'),0,0.28*Math.abs(vel(x=>Y6f(TR(x)),t))*1.5/s,30*Math.abs(vel(x=>S6f(TR(x)),t))/s/s);
  W.forEach((el,i)=>{{const o=rampa(q,PI[i]-1.5,PI[i]+2), u=rampa(q,PI[i],PI[i]+5); el.style.opacity=o.toFixed(3); el.style.filter=o<0.98?`blur(${{(3*(1-o)).toFixed(2)}}px)`:'none'; const g=Math.round(150*(1-u)+10*u); el.style.color=`rgb(${{g}},${{g}},${{g}})`;}});
  I.forEach((c,i)=>{{const o=suave(TH[i],q,2.5); c.style.opacity=o.toFixed(3); c.style.filter=o<0.98?`blur(${{(2.5*(1-o)).toFixed(2)}}px)`:'none';}});
  P($('#s06-l1'),{{o:lgO(tw),b:lgB(tw)}}); P($('#s06-l2'),{{o:lgO(tw),b:lgB(tw)}});
  const ci=Math.min(CFN-1,Math.max(0,Math.floor(q+0.5)-CF0));
  CE.forEach((el,i)=>{{el.style.opacity=(i===ci)?1:0;}});
}});
"""
escreve('s06', f'META s06 {ini:.4f} {dur:.4f} 10', css, html, js)
