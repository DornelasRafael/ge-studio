"""Cena 7 (narração PT): "isso muda tudo". A personalidade (Higgsfield) ANIMADA (sério -> sorriso leve, Kling), subindo de baixo pela
curva da réplica (WARP suave); "tudo" digitado suave com o sublinhado crescendo (isso 12,3 · muda 12,73 · tudo 13,14)."""
import os, sys
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


Y7 = [(234, 1000), (235, 920), (236, 830), (237, 740), (238, 650), (239, 560), (240, 475), (241, 410), (242, 365), (243, 335), (244, 305),
      (245, 275), (246, 244.5), (247, 217), (248, 193), (249, 171), (250, 151), (251, 133), (252, 117), (253, 103), (254, 89), (255, 77),
      (256, 66), (257, 56), (258, 47), (259, 39), (260, 31), (261, 24), (262, 18), (263, 13), (264, 8), (265, 4), (266, 0), (267, -4), (268, -8),
      (269, -12)]
# escala: o original anda aos degraus de 1% (medida); aqui desce lisa e segue num afastamento lento até o fim
S7 = [(234, 1.03), (240, 1.0285), (245, 1.021), (250, 1.0125), (255, 1.0055), (260, 0.9995), (265, 0.9935), (269, 0.9885)]
C = cena(7)
TL = C.get('linha1', 'isso muda'); EW = C.get('palavra', 'tudo')
E_FS = cabe('NeueHaasDisplayMediu.ttf', EW, 150, 560); E_W = larg('NeueHaasDisplayMediu.ttf', EW, E_FS) * 0.974     # -0,026 em de espaçamento
T_FS = cabe('NeueHaasDisplayMediu.ttf', TL, 81.31, 520); T_W = larg('NeueHaasDisplayMediu.ttf', TL, T_FS)
ex = 360 - E_W / 2; tx = ex + E_W - T_W - 10
C1, C2 = (C.get('legenda') or ['Toda ideia que mudou o mundo', 'começou como uma primeira versão.'])[:2]
L_FS = min(cabe('NeueHaasDisplayRoman.ttf', C1, 25.8, 600), cabe('NeueHaasDisplayRoman.ttf', C2, 26.3, 600))
x1 = 346 - larg('NeueHaasDisplayRoman.ttf', C1, L_FS) / 2; x2 = 350 - larg('NeueHaasDisplayRoman.ttf', C2, L_FS * 26.3 / 25.8) / 2
JW, JH = (1744 + 600) * 0.5073, (2336 + 500) * 0.5073
ini, dur = janela(234, 269)
css = f"""
#s07-w{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:{375 * K:.1f}px {760 * K:.1f}px}}
.s07-jq{{position:absolute;left:-81px;top:705.2px;width:1189px;height:1439px;opacity:0}}
#s07-take{{{texto('NHM', T_FS, tx, 280)};color:#0b0b0b}}
#s07-ser{{{texto('NHM', E_FS, ex, 401.5)};color:rgb(16,166,146);letter-spacing:-0.026em}}
#s07-sub{{position:absolute;left:{(ex + 10) * K:.1f}px;top:{407 * K:.1f}px;width:{E_W * 0.85 * K:.1f}px;height:{10 * K:.1f}px;background:rgb(16,166,146);transform-origin:0 50%}}
#s07-bar{{position:absolute;left:{22 * K:.1f}px;top:{910 * K:.1f}px;width:{108 * K:.1f}px;height:{42 * K:.1f}px;filter:blur(2.5px);opacity:0.55;
  background:repeating-linear-gradient(to right,#bdbdbd 0 5px,transparent 5px 9px,#bdbdbd 9px 11px,transparent 11px 17px)}}
#s07-l1{{{texto('NHR', L_FS, x1, 1151.0)};color:#cfcfcf}}
#s07-l2{{{texto('NHR', L_FS * 26.3 / 25.8, x2, 1185.2)};color:#cfcfcf}}
"""
html = f"""
<div id="s07-w">
  {''.join(f'<img class="s07-jq" src="assets/img/jobs/j_{q}.webp">' for q in range(363, 419))}
  <div id="s07-bar"></div>
  <div id="s07-take" class="t">{TL}</div>
  <div id="s07-ser" class="t">{{{{ch:{EW}}}}}</div>
  <div id="s07-sub"></div>
  <div id="s07-l1" class="t">{C1}</div>
  <div id="s07-l2" class="t">{C2}</div>
</div>
"""
js = f"""
{warp_js()}
{tw_js()}
const Y7f={Qs(liso(Y7, 2.0), 1)}, S7f={Qs(S7, 4)};
const subW={Qs([(390, 0), (392, 0.25), (395, 0.6), (398, 0.88), (401, 1)], 3)};
const lgO={Qs([(397, 0), (399, 0.35), (402, 0.8), (405, 1)], 3)}, lgB={Qs([(397, 6), (400, 3), (405, 0)], 2)}, lgY={Qs([(397, 14), (401, 5), (405, 0)], 2)};
const CH=$$('#s07-ser .ch'), JQ=$$('.s07-jq');
dirigir('s07',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), q=tw*30, tr=TR(t), s=S7f(tr);
  P($('#s07-w'),{{y:Y7f(tr)*1.5,s:s}}); mblur($('#s07-w'),0,0.28*Math.abs(vel(x=>Y7f(TR(x)),t))*1.5/s,0);
  CH.forEach((c,i)=>{{const u=rampa(q,390+i*1.8,390+i*1.8+3.5); c.style.opacity=u.toFixed(3); c.style.filter=u<0.98?`blur(${{(3*(1-u)).toFixed(2)}}px)`:'none';}});
  const ji=Math.min(JQ.length-1,Math.max(0,Math.floor(q+0.5)-363)); JQ.forEach((el,i)=>{{el.style.opacity=i===ji?1:0;}});
  P($('#s07-sub'),{{sx:Math.max(0.0001,subW(tw))}});
  P($('#s07-l1'),{{o:lgO(tw),b:lgB(tw),y:lgY(tw)*1.5}}); P($('#s07-l2'),{{o:lgO(tw),b:lgB(tw),y:lgY(tw)*1.5}});
}});
"""
escreve('s07', f'META s07 {ini:.4f} {dur:.4f} 11', css, html, js)
