"""Cena 3 (narração PT): "Tire do papel". Círculo verde-água, zoom de saída dos textos e empurrão para a esquerda da réplica
(pelo WARP suave); "do" e as letras de "papel" presos à fala (do 5,43 · papel 5,55), entradas suaves."""
import os, sys
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


CX = [(92, 700), (95, 698), (96, 714.6), (97, 720.6), (98, 732), (99, 742), (100, 783), (102, 820)]
CR = [(92, 0), (93, 25), (94, 110), (95, 438), (96, 623.5), (97, 736), (98, 828), (99, 895), (100, 972), (102, 1150), (104, 1400)]
GS = [(96, 3.3), (97, 2.8), (98, 2.35), (99, 2.0), (100, 1.765), (101, 1.551), (102, 1.436), (103, 1.329), (104, 1.24), (105, 1.19),
      (106, 1.145), (107, 1.105), (108, 1.07), (109, 1.045), (110, 1.022), (111, 1.0), (112, 0.986), (113, 0.975), (114, 0.958),
      (115, 0.952), (116, 0.943), (117, 0.94), (125, 0.93)]
GX = [(111, 0), (112, -2.5), (113, -8.5), (114, -19), (115, -35), (116, -57), (117, -87), (118, -137), (119, -194.5), (120, -256.5),
      (121, -317.5), (122, -367.5), (123, -407.5), (124, -443.5), (125, -472.5)]
C = cena(3)
A = C.get('linha1', 'tire do'); B = C.get('palavra', 'papel')
C1, C2 = (C.get('legenda') or ['Ideia no papel é só uma promessa –', 'é tirando do papel que ela vira real.'])[:2]
A_FS = cabe('SF-Pro-Display-Light.otf', A, 73.11, 560); B_FS = cabe('NeueHaasDisplayMediu.ttf', B, 114.75, 560)
L_FS = min(cabe('NeueHaasDisplayMediu.ttf', C1, 21.68, 600), cabe('NeueHaasDisplayMediu.ttf', C2, 21.68, 600))
IDX = len(A) - len(A.split()[-1])                   # letras da última palavra da linha 1: entram com a fala
xa = 366 - larg('SF-Pro-Display-Light.otf', A, A_FS) / 2
xb = 367.5 - larg('NeueHaasDisplayMediu.ttf', B, B_FS) / 2
x1 = 365.7 - larg('NeueHaasDisplayMediu.ttf', C1, L_FS) / 2
ini, dur = janela(92, 125)
css = f"""
#s03-branco{{position:absolute;inset:0;background:#fdfdfd}}
#s03-circ{{position:absolute;inset:0}}
#s03-g{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}}
#s03-a{{{texto('SFL', A_FS, xa, 613.6)};color:#f4fbf9}}
#s03-b{{{texto('NHM', B_FS, xb, 685.3)};color:#ffffff}}
#s03-l1{{{texto('NHM', L_FS, x1, 743.8)};color:#f2faf8}}
#s03-l2{{font-family:'NHM';font-size:{L_FS * K:.2f}px;left:{(363.5 - 300) * K:.2f}px;width:{600 * K:.1f}px;text-align:center;
  top:{764.1 * K - 0.818 * 21.68 * K:.2f}px;color:#f2faf8}}
"""
html = f"""
<div id="s03-branco"></div>
<div id="s03-circ"></div>
<div id="s03-g">
  <div id="s03-a" class="t">{{{{ch:{A}}}}}</div>
  <div id="s03-b" class="t">{{{{ch:{B}}}}}</div>
  <div id="s03-l1" class="t">{C1}</div>
  <div id="s03-l2" class="t">{C2}</div>
</div>
"""
# letras de "paper" piscam como as de "power" da referência, terminando na palavra nova (paper 5,54 s = quadro 166)
DS = 55.5
POW = {0: [(103.5, 104.5, 0.55), (105.5, 106.5, 1), (107.5, 999, 1)], 1: [(105.5, 107.5, 1), (108.5, 999, 1)],
       2: [(106.5, 107.5, 1), (107.5, 108.5, 1), (108.5, 109.5, 0.35), (109.5, 110.5, 0.75), (110.5, 999, 1)],
       3: [(104.5, 105.5, 1), (107.5, 999, 1)], 4: [(106.5, 999, 1)]}
POW = {k: [(a + DS, b + DS, v) for a, b, v in vs] for k, vs in POW.items()}
if B != 'papel': POW = pisca(len(B), 166, 5)
pow_js = 'const POW=' + str({k: [list(v) for v in vs] for k, vs in POW.items()}).replace("'", '') + ';'
js = f"""
{warp_js()}
{tw_js()}
const CXf={Qs(CX, 1)}, CRf={Qs(CR, 1)}, GSf={Qs(liso(GS, 0.002, log=True), 4)}, GXf={Qs(GX, 1)};
{pow_js}
const G=$('#s03-g'), C=$('#s03-circ'), AA=$$('#s03-a .ch'), BB=$$('#s03-b .ch');
dirigir('s03',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), q=tw*30, tr=TR(t), qr=tr*30, r=CRf(tr)*1.5, cx=CXf(tr)*1.5, cy=632*1.5, f=34*1.5, s=GSf(tr);
  C.style.background=r<1?'none':`radial-gradient(circle at ${{cx.toFixed(1)}}px ${{cy.toFixed(1)}}px, #0eac95 ${{Math.max(0,r-f).toFixed(1)}}px, rgba(14,172,149,0) ${{(r+f).toFixed(1)}}px)`;
  $('#s03-branco').style.opacity=qr>=95?1:0;
  G.style.opacity=rampa(qr,96,97.5).toFixed(3);
  P(G,{{x:GXf(tr)*1.5,s:s}}); mblur(G,0.32*Math.abs(vel(x=>GXf(TR(x)),t))*1.5/s,0,80*Math.abs(vel(x=>GSf(TR(x)),t))/s/s);
  AA.forEach((c,i)=>{{let o=1; if(i>={IDX}) o=rampa(q,160.5,164); c.style.opacity=o.toFixed(3); c.style.filter=o<0.98?`blur(${{(3*(1-o)).toFixed(2)}}px)`:'none';}});
  BB.forEach((c,i)=>{{const o=suave(POW[i],q,2.5); c.style.opacity=o.toFixed(3); c.style.filter=o<0.98?`blur(${{(2.5*(1-o)).toFixed(2)}}px)`:'none';}});
}});
"""
escreve('s03', f'META s03 {ini:.4f} {dur:.4f} 7', css, html, js)
