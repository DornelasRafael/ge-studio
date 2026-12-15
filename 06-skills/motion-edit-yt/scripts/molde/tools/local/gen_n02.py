"""Cena 2 (narração PT): "foi a que alguém precisa ver". Empurrão/deriva/saída da réplica pelo WARP suave; textos presos às
palavras: foi 2,85 · a 3,01 · que 3,07 · alguém 3,19 · precisa 3,65 · ver 4,08. Letras com entrada suave (nada seco)."""
import os, sys
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


def rel(fam, fs, dx, db):
    fsc = fs * K
    return f"font-family:'{fam}';font-size:{fsc:.2f}px;left:{dx * K:.2f}px;top:{db * K - FONTES[fam][1] * fsc:.2f}px"


BC = (494.6, 397.6); PC = (506.6, 557.7)
C = cena(2)
T1 = C.get('linha1', 'foi a que'); CX1 = C.get('caixa', 'Alguém'); T3 = C.get('linha3', 'precisa'); CX2 = C.get('caixa2', 'ver.')
T1_FS = cabe('NeueHaasDisplayLight.ttf', T1, 95, 400); T3_FS = cabe('NeueHaasDisplayLight.ttf', T3, 100, 400)
B_FS = cabe('NeueHaasDisplayMediu.ttf', CX1, 89.67, 330)
B_W = larg('NeueHaasDisplayMediu.ttf', CX1, B_FS); BOXW = B_W + 61
V_FS = cabe('NeueHaasDisplayMediu.ttf', CX2, 80, 300); V_W = larg('NeueHaasDisplayMediu.ttf', CX2, V_FS); PBW = V_W + 60
fw, fh = (1744 + 60) * 0.5057, (2336 + 600) * 0.5057
F2 = foto('terno', 'assets/img/terno_ext.png', -34.6, 703.5, fw, fh)
ini, dur = janela(54, 96)
css = f"""
#s02-w{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}}
#s02-circ{{position:absolute;left:{270.75 - 560.7:.2f}px;top:{1777.2 - 560.7:.2f}px;width:{2 * 560.7:.1f}px;height:{2 * 560.7:.1f}px;border-radius:50%;background:#0eac95}}
#s02-foto{{position:absolute;left:{F2[1]:.2f}px;top:{F2[2]:.2f}px;width:{F2[3]:.2f}px;height:{F2[4]:.2f}px}}
#s02-faixa{{position:absolute;left:{371.25 - 138.375:.2f}px;top:{890.6 - 24:.2f}px;width:276.75px;height:48px;background:rgba(14,172,149,0.35);
  transform:rotate(9.4deg);filter:blur(0.8px)}}
#s02-aneis{{position:absolute;left:-10.2px;top:170.85px;width:0;height:0;filter:blur(2.5px)}}
#s02-theyre{{{texto('NHL', T1_FS, 510 - larg('NeueHaasDisplayLight.ttf', T1, T1_FS) / 2, 329.3)};color:#090909}}
#s02-with{{{texto('NHL', T3_FS, 505 - larg('NeueHaasDisplayLight.ttf', T3, T3_FS) / 2, 507)};color:#090909}}
#s02-born{{position:absolute;left:{BC[0] * K:.2f}px;top:{BC[1] * K:.2f}px;width:0;height:0;transform:rotate(-5.57deg)}}
#s02-bornc{{position:absolute;left:{-BOXW * K / 2:.2f}px;top:{-89.0 * K / 2:.2f}px;width:{BOXW * K:.2f}px;height:{89.0 * K:.2f}px;border:3.4px solid #0a0a0a;background:transparent}}
#s02-bornt{{{rel('NHM', B_FS, -B_W / 2, 26.5)};color:#090909}}
#s02-pot{{position:absolute;left:{PC[0] * K:.2f}px;top:{PC[1] * K:.2f}px;width:0;height:0;transform:rotate(2.74deg)}}
#s02-potc{{position:absolute;left:{-PBW * K / 2 - 2:.2f}px;top:{-80.2 * K / 2 - 2:.2f}px;width:{PBW * K + 4:.2f}px;height:{80.2 * K + 4:.2f}px;background:#17ae97;border:2.5px solid #0d3b33}}
#s02-pott{{{rel('NHM', V_FS, -V_W / 2, 22)};color:#0a0f0e}}
"""
html = f"""
<div id="s02-w">
  <div id="s02-aneis"><svg width="1" height="1" style="left:0;top:0"><g fill="none" stroke="#f1f1f1" stroke-width="63">
    <circle cx="0" cy="0" r="132"/><circle cx="0" cy="0" r="274.5"/><circle cx="0" cy="0" r="420"/></g></svg></div>
  <div id="s02-circ"></div>
  <img id="s02-foto" src="{F2[0]}">
  <div id="s02-faixa"></div>
  <div id="s02-theyre" class="t">{{{{ch:{T1}}}}}</div>
  <div id="s02-born"><div id="s02-bornc"></div><div id="s02-bornt" class="t">{{{{ch:{CX1}}}}}</div></div>
  <div id="s02-with" class="t">{T3}</div>
  <div id="s02-pot"><div id="s02-potc"></div><div id="s02-pott" class="t">{CX2}</div></div>
</div>
"""
# "Alguém" aparece letra a letra fora de ordem (como o "Born" da referência), terminando na palavra (3,19 s = quadro 95,7)
ALG = {0: [(90, 91, 0.3), (92, 93, 1), (94, 95, 1), (95, 96, 0.5), (96, 999, 1)], 1: [(91, 92, 1), (93, 999, 1)],
       2: [(92, 94, 1), (95, 999, 1)], 3: [(93, 999, 1)], 4: [(90.5, 91.5, 1), (94, 999, 1)], 5: [(91.5, 92.5, 0.6), (95.5, 999, 1)]}
if CX1 != 'Alguém': ALG = pisca(len(CX1), 96, 3)          # palavra nova: letras piscando no mesmo jeito, acendendo na palavra
alg_js = 'const ALG=' + str({k: [list(v) for v in vs] for k, vs in ALG.items()}).replace("'", '') + ';'
X2 = [(q, x - PUSH_SEP) for q, x in PUSH if q >= 54]
js = f"""
{warp_js()}
{tw_js()}
const WX={Qs(X2, 1)}, WS={Qs([(90, 1), (91, 0.986), (92, 0.971), (93, 0.94), (94, 0.894), (95, 0.836)], 4)};
const WB={Qs([(91, 0), (92, 0.8), (93, 2), (94, 5), (95, 8)], 1)};
const wiO={Qs([(103, 0), (105, 0.3), (107, 0.7), (110, 1)], 3)}, wiB={Qs([(103, 6), (106, 3.5), (110, 0)], 2)};
const poO={Qs([(113, 0), (114, 0.3), (116, 0.55), (118, 0.8), (120, 0.95), (123, 1)], 3)}, poB={Qs([(113, 40), (114, 37), (116, 27), (118, 15), (120, 6), (123, 0)], 2)};
const bcL={Qs([(89.5, 100), (90.5, 86), (91.5, 52), (92.5, 18), (93.5, 0)], 2)};
{alg_js}
const W=$('#s02-w'), TY=$$('#s02-theyre .ch'), BN=$$('#s02-bornt .ch');
dirigir('s02',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), q=tw*30, tr=TR(t), s=WS(tr);
  P(W,{{x:WX(tr)*1.5,s:s,o:1-rampa(tr*30,93.6,95.6)}}); mblur(W,0.32*Math.abs(vel(x=>WX(TR(x)),t))*1.5/s,0,WB(tr)/s);
  TY.forEach((c,i)=>{{const u=rampa(q,81+i*1.2,81+i*1.2+3); c.style.opacity=u.toFixed(3); c.style.filter=u<0.98?`blur(${{(3*(1-u)).toFixed(2)}}px)`:'none';}});
  BN.forEach((c,i)=>{{const o=suave(ALG[i],q,2.5); c.style.opacity=o.toFixed(3); c.style.filter=o<0.98?`blur(${{(2.5*(1-o)).toFixed(2)}}px)`:'none';}});
  $('#s02-bornc').style.clipPath=`inset(-6px -6px -6px ${{bcL(tw).toFixed(1)}}%)`;
  $('#s02-bornc').style.opacity=rampa(q,89.5,90.5).toFixed(3);
  P($('#s02-with'),{{o:wiO(tw),b:wiB(tw)}});
  P($('#s02-pot'),{{o:poO(tw),b:poB(tw)}});
  $('#s02-pot').style.transform='rotate(2.74deg)';
}});
"""
escreve('s02', f'META s02 {ini:.4f} {dur:.4f} 6', css, html, js)
