"""Cena 5 (narração PT): "mesmo que saia torta". Íris branca, empurrão e zoom de saída da réplica pelo WARP; pessoa de costas
nova (Higgsfield) com o fantasma na faixa; manuscrita (Allura) que se escreve com a fala; CROOKED vertical dos dois lados.
Palavras: mesmo 8,11 · que 8,41 · saia 8,76 · torta 9,00."""
import os, sys
from PIL import ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc import *


def larg(fonte, txt, fs):
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls'); return (b[2] - b[0]) / 4


X5 = [(156, -470), (158, -420), (160, -359), (161, -327), (162, -297), (163, -269), (164, -243), (165, -219), (166, -197), (167, -176),
      (168, -156.5), (169, -139), (170, -120), (171, -104), (172, -89), (173, -76), (174, -64), (175, -53.5), (176, -44), (177, -35.5),
      (178, -27.5), (179, -20.5), (180, -14.5), (181, -9), (182, -4), (183, 0), (184, 3.5), (185, 7), (186, 9.5), (187, 11.5), (188, 14),
      (189, 15.5), (190, 16.5), (191, 17.5), (192, 18.5), (195, 21)]
S5 = [(184, 1.0), (185, 1.004), (186, 1.008), (187, 1.0125), (188, 1.0195), (189, 1.0354), (190, 1.0557), (191, 1.0845), (192, 1.1295),
      (193, 1.2), (194, 1.32), (195, 1.48)]
# íris: círculo ajustado ao arco limpo nos q157-158 (centro -164/-104, raio 208/283); depois a borda direita anda ~150 px/quadro
IX = [(156, -230), (157, -164), (158, -101), (159, -40), (160, 17), (161, 67), (162, 113), (163, 156), (164, 196), (165, 233), (167, 300)]
IR = [(156, 140), (157, 208), (158, 282), (159, 365), (160, 460), (161, 565), (162, 677), (163, 795), (164, 917), (165, 1043), (167, 1300)]
C = cena(5)
SCR = C.get('manuscrita', 'mesmo que saia'); PAL = C.get('palavra', 'torta')
LG = (C.get('legenda') or ['Feito é melhor que perfeito –', 'todo grande produto começou', 'como uma primeira versão torta'])[:3]
SFS = min(88 * 600 / larg('Allura-Regular.ttf', SCR, 88), 1.25 * 88 * 600 / larg('Allura-Regular.ttf', 'mesmo que saia', 88))
P_FS = cabe('NeueHaasDisplayMediu.ttf', PAL, 102.5, 480)
CRK_X = 356 - larg('NeueHaasDisplayMediu.ttf', PAL, P_FS) / 2
V = PAL.upper()
VFS = min(130, 130 * 900 / (larg('NeueHaasDisplayMediu.ttf', V, 130) + 0.2 * 130 * len(V))); TR_ = 0.2 * VFS / 2
LG_FS = min(cabe('HelveticaNeueLight.ttf', l, 22.4, 600) for l in LG)          # meio espaçamento final (o span inclui o último espaço)
leg_top = lambda base: base * K - 0.877 * 22.4 * K
F5 = foto('costas', 'assets/img/costas.png', 193.1, 450.0, 1744 * 0.375, 2336 * 0.375)
FG = (F5[0] if F5[0] != 'assets/img/costas.png' else 'assets/img/costas_fantasma.png', 616.8 + 1.3 * (F5[1] - 616.8), 1799.3 + 1.3 * (F5[2] - 1799.3), 1.3 * F5[3], 1.3 * F5[4])
ini, dur = janela(156, 192.5)                            # corte seco para a cena 6 (como o original: a 6 entra com o zoom)
css = f"""
#s05-r{{position:absolute;inset:0;background:#fdfdfd}}
#s05-w{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 960px}}
#s05-faixa{{position:absolute;left:{190 * K:.1f}px;top:-60px;width:{(465 - 190) * K:.1f}px;height:{858 * K + 60:.1f}px;overflow:hidden;
  background:linear-gradient(to bottom,rgb(4,62,52) 0%,rgb(8,96,83) 22%,rgb(16,160,140) 55%,rgb(18,184,160) 75%,rgb(18,188,165) 100%)}}
#s05-fant{{position:absolute;left:{FG[1] - 190 * K:.2f}px;top:{FG[2] + 60:.2f}px;width:{FG[3]:.1f}px;height:{FG[4]:.1f}px;opacity:0.18}}
#s05-foto{{position:absolute;left:{F5[1]:.2f}px;top:{F5[2]:.2f}px;width:{F5[3]:.1f}px;height:{F5[4]:.1f}px}}
.s05-fut{{position:absolute;font-family:'NHM';font-size:{VFS * K:.0f}px;line-height:1;color:#f4f4f4;letter-spacing:0.2em;white-space:nowrap;
  filter:blur(7px);width:0;height:0}}
.s05-fut span{{position:absolute;left:0;top:0;transform:translate(-50%,-50%)}}
#s05-fe{{left:{84 * K:.1f}px;top:{(474 - TR_) * K:.1f}px;transform:rotate(-90deg)}}
#s05-fd{{left:{566 * K:.1f}px;top:{(482 + TR_) * K:.1f}px;transform:rotate(90deg)}}
#s05-script{{{texto('ALU', SFS, 60, 932)};color:#121212;transform-origin:0 100%;transform:rotate(-4deg)}}
#s05-future{{{texto('NHM', P_FS, CRK_X, 975.5)};color:rgb(18,187,161)}}
.s05-leg{{position:absolute;font-family:'HNL';font-size:{LG_FS * K:.2f}px;line-height:1;white-space:nowrap;width:{600 * K:.0f}px;left:{(346 - 300) * K:.1f}px;
  text-align:center;color:#5a5a5a;letter-spacing:-0.02em}}
"""
html = f"""
<div id="s05-r">
<div id="s05-w">
  <div id="s05-fe" class="s05-fut"><span>{V}</span></div>
  <div id="s05-fd" class="s05-fut"><span>{V}</span></div>
  <div id="s05-faixa"><img id="s05-fant" src="{FG[0]}"></div>
  <img id="s05-foto" src="{F5[0]}">
  <div id="s05-script" class="t">{SCR}</div>
  <div id="s05-future" class="t">{PAL}</div>
  <div class="s05-leg" id="s05-l1" style="top:{leg_top(1022.5):.2f}px">{LG[0]}</div>
  <div class="s05-leg" id="s05-l2" style="top:{leg_top(1046.0):.2f}px">{LG[1]}</div>
  <div class="s05-leg" id="s05-l3" style="top:{leg_top(1068.0):.2f}px;color:rgb(28,182,158)">{LG[2]}</div>
</div>
</div>
"""
js = f"""
{warp_js()}
{tw_js()}
const X5f={Qs(liso(X5, 0.8), 1)}, S5f={Qs(S5, 4)}, IXf={Qs(IX, 1)}, IRf={Qs(IR, 1)};
// tempo novo: a manuscrita se escreve com a fala (even 8,15 ... out 9,0), "crooked" chega na palavra (9,02)
const scO={Qs([(240, 0), (242, 0.45), (245, 0.85), (248, 1)], 3)}, scB={Qs([(240, 7), (244, 3), (248, 0)], 2)}, scW={Qs([(240, 6), (246, 30), (253, 55), (259, 78), (265, 100)], 2)};
const fuO={Qs([(263, 0), (265, 0.3), (267, 0.7), (271, 1)], 3)}, fuB={Qs([(263, 10), (265, 7), (267, 3.5), (271, 0)], 2)};
const lgO={Qs([(266, 0), (268, 0.35), (271, 0.8), (274, 1)], 3)}, lgB={Qs([(266, 6), (269, 3.5), (274, 0)], 2)};
const ZB={Qs([(188, 0), (190, 1), (192, 3), (194, 7)], 1)};
const RR=$('#s05-r');
dirigir('s05',{ini:.4f},{dur:.4f},t=>{{
  const tw=TW(t), tr=TR(t), qr=tr*30, r=IRf(tr)*1.5, cx=IXf(tr)*1.5, cy=650*1.5, f=48*1.5, s=S5f(tr);
  const m=qr>=166?'none':`radial-gradient(circle at ${{cx.toFixed(1)}}px ${{cy.toFixed(1)}}px, #000 ${{Math.max(0,r-f).toFixed(1)}}px, transparent ${{(r+f).toFixed(1)}}px)`;
  RR.style.webkitMaskImage=m; RR.style.maskImage=m;
  P($('#s05-w'),{{x:X5f(tr)*1.5,s:s}}); mblur($('#s05-w'),0.32*Math.abs(vel(x=>X5f(TR(x)),t))*1.5/s,0,(ZB(tr)+40*Math.abs(vel(x=>S5f(TR(x)),t))/s)/s);
  const sc=$('#s05-script'); sc.style.opacity=scO(tw).toFixed(3); sc.style.filter=scB(tw)>0.2?`blur(${{scB(tw).toFixed(2)}}px)`:'none';
  sc.style.clipPath=`inset(-40% ${{(100-scW(tw)).toFixed(1)}}% -40% -5%)`;
  P($('#s05-future'),{{o:fuO(tw),b:fuB(tw)}});
  ['#s05-l1','#s05-l2','#s05-l3'].forEach(q=>P($(q),{{o:lgO(tw),b:lgB(tw)}}));
}});
"""
escreve('s05', f'META s05 {ini:.4f} {dur:.4f} 9', css, html, js)
