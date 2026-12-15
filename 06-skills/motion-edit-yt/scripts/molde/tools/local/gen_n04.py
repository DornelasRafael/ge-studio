"""Cena 4 (narração PT): "Faça a primeira versão". Preto linear, disco + silhueta (pessoa nova da Higgsfield) e saída da réplica pelo
WARP suave; palavras presas à fala: faça 6,54 · a 6,80 · primeira 6,86 · versão 7,19."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *

XG = [(112, 691.5), (113, 685.5), (114, 675), (115, 659), (116, 637), (117, 607), (118, 556), (119, 499.5), (120, 437.5), (121, 376.5),
      (122, 326.5), (123, 286.5), (124, 250.5), (125, 221.5), (126, 196.5), (127, 173.5), (128, 153.5), (129, 135.5), (130, 119.5),
      (131, 105.5), (132, 93), (133, 81.5), (134, 71.5), (135, 62.5), (136, 54.5), (137, 47), (138, 40.5), (139, 34.5), (140, 28.5),
      (141, 23.5), (142, 19.5), (143, 16), (144, 12.5), (145, 9.5), (146, 6.5), (147, 4.5), (148, 2.5), (149, 1.5), (150, 0), (151, -1),
      (152, -1), (153, 5), (154, 13), (155, 30), (156, 58), (157, 96), (158, 140), (159, 190), (160, 245), (161, 300), (162, 360),
      (163, 420), (164, 480), (165, 540)]
GS = [(118, 0.982), (130, 0.982), (135, 0.99), (140, 0.995), (145, 0.998), (150, 1.0), (152, 1.0), (154, 1.008), (156, 1.02), (158, 1.05),
      (160, 1.1), (162, 1.15), (165, 1.22)]
DC = (347.5, 684.5); DR = 250.5
_F4 = foto('silhueta', 'assets/img/silhueta.png', -9.3, 493.5, 1520 * 0.531, 2688 * 0.531)
SIL = dict(src=_F4[0], left=_F4[1], top=_F4[2], w=_F4[3], h=_F4[4])
C = cena(4)
L1 = C.get('linha1', 'faça a'); L2 = C.get('linha2', 'primeira versão')
A_FS = cabe('SF-Pro-Display-Light.otf', L1, 52.49, 470); B_FS = cabe('NeueHaasDisplayMediu.ttf', L2, 82.8, 570)
PW_T = TEMPO.get('c4_palavras') or [6.55, 6.81, 6.87, 7.19]   # cada palavra entra com a fala (tempo aprovado)
ini, dur = janela(112, 165)
css = f"""
#s04-preto{{position:absolute;inset:0;background:#010101}}
#s04-g{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:{DC[0] * K:.2f}px {DC[1] * K:.2f}px}}
#s04-disco{{position:absolute;left:{(DC[0] - DR) * K:.2f}px;top:{(DC[1] - DR) * K:.2f}px;width:{2 * DR * K:.2f}px;height:{2 * DR * K:.2f}px;
  border-radius:50%;background:rgb(13,185,161);box-shadow:0 0 22px 4px rgba(13,185,161,0.45)}}
#s04-fig{{position:absolute;left:{SIL['left']:.1f}px;top:{SIL['top']:.1f}px;width:{SIL['w']:.1f}px;height:{SIL['h']:.1f}px}}
#s04-a{{{texto('SFL', A_FS, 121.8, 285.9)};color:#ededed}}
#s04-b{{{texto('NHM', B_FS, 91.2, 362)};color:rgb(22,196,171);text-shadow:0 0 14px rgba(22,196,171,0.35)}}
#s04-g span.w{{display:inline-block}}
"""
html = """
<div id="s04-preto"></div>
<div id="s04-g">
  <div id="s04-disco"></div>
  <img id="s04-fig" src="__SIL__">
  <div id="s04-a" class="t">__L1__</div>
  <div id="s04-b" class="t">__L2__</div>
</div>
"""
html = html.replace('__SIL__', SIL['src']).replace('__L1__', ' '.join(f'<span class="w">{w}</span>' for w in L1.split())).replace('__L2__', ' '.join(f'<span class="w">{w}</span>' for w in L2.split()))
def _w(i, t):
    if i == 0: return f"[{Qs([(150, 1), (200, 1)], 2)},{Qs([(150, 0), (200, 0)], 1)}]"
    s = t * 30 - 5.3
    return f"[{Qs([(s, 0), (s + 2, 0.32), (s + 4, 0.72), (s + 7, 1)], 3)},{Qs([(s, 8), (s + 2, 5.5), (s + 4, 2.5), (s + 7, 0)], 2)}]"
NW = len(L1.split()) + len(L2.split())
W_JS = ',\n'.join(_w(i, PW_T[min(i, len(PW_T) - 1)]) for i in range(NW))
js = f"""
{warp_js()}
{tw_js()}
const XGf={Qs(XG, 1)}, GSf={Qs(GS, 4)}, PO=L([[117,0],[125,1]]);
// palavras no tempo novo (quadros do áudio)
const W=[{W_JS}];
const PW=$$('#s04-g span.w');
dirigir('s04',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), tr=TR(t), s=GSf(tr);
  $('#s04-preto').style.opacity=PO(tr).toFixed(3);
  P($('#s04-g'),{{x:XGf(tr)*1.5,s:s}}); mblur($('#s04-g'),0.32*Math.abs(vel(x=>XGf(TR(x)),t))*1.5/s,0,30*Math.abs(vel(x=>GSf(TR(x)),t))/s/s);
  PW.forEach((el,i)=>{{P(el,{{o:W[i][0](tw),b:W[i][1](tw)}});}});
}});
"""
escreve('s04', f'META s04 {ini:.4f} {dur:.4f} 8', css, html, js)
