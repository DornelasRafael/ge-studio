"""gc.py: comum dos geradores de cena desta réplica (medidas em 720x1280; palco = x1,5)."""
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
K = 1.5
# família CSS -> (arquivo, razão da linha de base numa caixa line-height:1, a partir de hhea)
# Fontes LIVRES (SIL OFL, podem ir junto com a skill): a Inter no lugar das pagas do estilo original (SF Pro Display, Neue Haas
# Display, Helvetica Neue). As chaves (SFH, NHM...) e os nomes antigos dos arquivos continuam valendo nos geradores: arq_fonte() troca.
FONTES = {
    'SFH': ('Inter-ExtraBold.ttf', 0.8638),
    'SFL': ('Inter_18pt-Light.ttf', 0.8638),
    'NHM': ('Inter-Medium.ttf', 0.8638),
    'NHL': ('Inter_18pt-Light.ttf', 0.8638),
    'NHR': ('Inter-Regular.ttf', 0.8638),
    'HNL': ('Inter_18pt-Light.ttf', 0.8638),
    'ALU': ('Allura-Regular.ttf', 0.6750),
}
ARQ_FONTE = {'SF-Pro-Display-Heavy.otf': 'Inter-ExtraBold.ttf', 'SF-Pro-Display-Light.otf': 'Inter_18pt-Light.ttf',
             'NeueHaasDisplayMediu.ttf': 'Inter-Medium.ttf', 'NeueHaasDisplayLight.ttf': 'Inter_18pt-Light.ttf',
             'NeueHaasDisplayRoman.ttf': 'Inter-Regular.ttf', 'HelveticaNeueLight.ttf': 'Inter_18pt-Light.ttf'}


def arq_fonte(nome):
    """arquivo de fonte que existe em assets/fonts (nome antigo do estilo -> fonte livre)"""
    return nome if os.path.exists(f'{R}/assets/fonts/{nome}') else ARQ_FONTE.get(nome, nome)


def fontes_css():
    return '\n'.join(f"@font-face{{font-family:'{k}';src:url('assets/fonts/{f}')}}" for k, (f, _) in FONTES.items())


def texto(fam, fs, x, base):
    """CSS de um .t: fonte, tamanho e posição a partir da medida (fs, caneta x e linha de base em px de medida)"""
    fsc = fs * K
    top = base * K - FONTES[fam][1] * fsc
    return f"font-family:'{fam}';font-size:{fsc:.2f}px;left:{x * K:.2f}px;top:{top:.2f}px"


def Qs(pares, nd=2):
    """[(q, v), ...] -> 'Q([[q,v],...])'"""
    return 'Q([' + ','.join(f'[{q:g},{round(v, nd):g}]' for q, v in pares) + '])'


def Ls(pares, nd=2):
    return 'L([' + ','.join(f'[{q:g},{round(v, nd):g}]' for q, v in pares) + '])'


def liso(pares, tol, log=False):
    """curva MEDIDA -> curva lisa: o ruído de medida (±1 px) vira tranco de velocidade quando a cúbica passa por todos os pontos.
    Spline cúbica de suavização com erro RMS ~tol (em log quando log=True: tol 0,003 = 0,3%), pontas presas, reamostrada a cada
    quadro inteiro (mais as pontas fracionárias)."""
    import numpy as np
    from scipy.interpolate import UnivariateSpline
    q = np.array([p[0] for p in pares], float); v = np.array([p[1] for p in pares], float)
    y = np.log(v) if log else v
    w = np.ones_like(y); w[0] = w[-1] = 30.0
    sp = UnivariateSpline(q, y, w=w, k=3, s=len(y) * tol ** 2)
    grade = sorted(set(float(x) for x in np.arange(np.ceil(q[0]), np.floor(q[-1]) + 1)) | {float(q[0]), float(q[-1])})
    return [(round(x, 3), float(np.exp(sp(x))) if log else float(sp(x))) for x in grade]


import re as _re
import numpy as _np
# As cores foram medidas em quadros JPG decodificados como BT.601 (a referência é BT.709). Esta matriz (ajustada pixel a pixel
# entre as duas decodificações, erro médio ~1) leva cada cor medida para a cor real que o player mostra.
_M = _np.load(f'{R}/work/cor_m.npy') if os.path.exists(f'{R}/work/cor_m.npy') else None


def cor709(r, g, b):
    if _M is None: return r, g, b
    v = _np.array([r, g, b, 1.0]) @ _M
    return tuple(int(round(min(255, max(0, x)))) for x in v)


def corrige_cores(txt):
    def hx(m):
        h = m.group(1)
        if len(h) == 3: h = ''.join(c * 2 for c in h)
        r, g, b = cor709(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))
        return '#%02x%02x%02x' % (r, g, b)
    txt = _re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', hx, txt)
    def rg(m):
        r, g, b = cor709(*(float(v) for v in (m.group(2), m.group(3), m.group(4))))
        return f'{m.group(1)}({r},{g},{b}{m.group(5) or ""})'
    return _re.sub(r'\b(rgba?)\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(,\s*[\d.]+\s*)?\)', rg, txt)


def escreve(nome, meta, css, html, js):
    p = f'{R}/src/{nome}.html'
    css, html, js = corrige_cores(css), corrige_cores(html), corrige_cores(js)
    open(p, 'w').write(f'{meta}\n===CSS===\n{css.strip()}\n===HTML===\n{html.strip()}\n===JS===\n{js.strip()}\n')
    print('escrito', p)


# empurrão horizontal cena 1 -> cena 2 (px de medida na tela; cena 2 = PUSH - PUSH_SEP)
PUSH_MEDIDO = [(44, 0), (45, 3), (46, 8), (47, 16), (48, 29), (49, 46), (50, 72), (51, 106), (52, 154), (53, 215), (54, 282), (55, 347),
        (56, 404), (57, 453), (58, 497), (59, 534), (60, 567), (61, 589.5), (62, 614.5), (63, 635.5), (64, 655.5), (65, 673.5),
        (66, 689.5), (67, 704), (68, 717.5), (69, 729.5), (70, 741), (71, 750.5), (72, 760), (73, 768.5), (74, 777), (75, 784.5),
        (76, 791), (77, 797.5), (78, 803.5), (79, 808.5), (80, 813), (81, 817.5), (82, 821.5), (83, 825), (84, 828), (85, 831),
        (86, 833), (87, 835.5), (88, 837), (89, 838.5), (90, 840)]
PUSH = liso(PUSH_MEDIDO, 0.8)          # sem o tranco de velocidade do ruído de medida
PUSH_SEP = 828


def sol_svg(ident, r, op, cor='#5fcdbd', blur=5):
    """ícone de sol/vírus verde-água (círculo + 8 raios), desenhado em volta de (0,0)"""
    import math
    raios = ''.join(f'<line x1="{(r + 12) * math.cos(a * math.pi / 4):.1f}" y1="{(r + 12) * math.sin(a * math.pi / 4):.1f}" '
                    f'x2="{(r + 38) * math.cos(a * math.pi / 4):.1f}" y2="{(r + 38) * math.sin(a * math.pi / 4):.1f}"/>' for a in range(8))
    return (f'<svg id="{ident}" width="1" height="1" style="left:0;top:0;opacity:{op};filter:blur({blur}px)">'
            f'<g fill="{cor}" stroke="{cor}" stroke-width="14" stroke-linecap="round"><circle cx="0" cy="0" r="{r}"/>{raios}</g></svg>')


# ===== versão narração (ideias-narracao): o tempo do áudio novo -> tempo da referência (transições 1:1, trechos parados esticados)
# (t_novo em s, quadro da referência). As trocas de cena caem nas pausas entre as frases da narração.
WARP = [(0.0, 0), (0.4667, 14), (2.35, 44), (2.9833, 63), (4.9667, 92), (5.2333, 100), (6.3167, 117), (6.5833, 125), (7.0833, 140),
        (7.6833, 155), (8.1167, 168), (9.7333, 186), (9.95, 192.5), (11.9333, 229), (12.4967, 246), (13.92, 269)]


def warp_js():
    # pontos fantasmas antes do início e depois do fim, na mesma inclinação do primeiro/último trecho: sem eles a cúbica começa e
    # termina PARADA (inclinação zero nas pontas) e o zoom de abertura atrasava 1-2 quadros e depois corria (a "travadinha")
    (t0, q0), (t1, q1) = WARP[0], WARP[1]; (ta, qa), (tb, qb) = WARP[-2], WARP[-1]
    pts = [(2 * t0 - t1, 2 * q0 - q1)] + WARP + [(2 * tb - ta, 2 * qb - qa)]
    return 'const WQ=Q([' + ','.join(f'[{t * 30:.3f},{q:g}]' for t, q in pts) + ']); const TR=t=>WQ(t)/30;   // cúbica monotônica: sem tranco de velocidade nas emendas'


def t_novo(q):
    """quadro da referência -> tempo novo (s)"""
    for (t0, q0), (t1, q1) in zip(WARP, WARP[1:]):
        if q0 <= q <= q1:
            return t0 + (q - q0) / (q1 - q0) * (t1 - t0)
    return WARP[-1][0] if q > WARP[-1][1] else 0.0


def janela(q0, q1):
    a, b = t_novo(q0), t_novo(q1)
    return a, b - a


# ===== Motion Edit YT: roteiro e mapas de tempo do vídeo novo (tools/local/tempo.py -> work/tempo.json)
ROT = json.load(open(f'{R}/roteiro.json')) if os.path.exists(f'{R}/roteiro.json') else {}
_T = json.load(open(f'{R}/work/tempo.json')) if os.path.exists(f'{R}/work/tempo.json') else None
if _T:
    WARP = [tuple(p) for p in _T['warp']]
TWA = [tuple(p) for p in _T['tw']] if _T else [(0.0, 0.0), (WARP[-1][0], WARP[-1][0])]
TEMPO = _T or {}


def cena(n):
    """textos da cena n do roteiro"""
    return ROT.get('cenas', {}).get(f'c{n}', {})


def tw_js():
    """TW no JS: tempo novo (s) -> tempo da narração aprovada (s), onde valem os quadros de texto dos geradores"""
    return 'const TWq=L([' + ','.join(f'[{a * 30:.3f},{b * 30:.3f}]' for a, b in TWA) + ']); const TW=t=>TWq(t)/30;'


def tw_py(t):
    xs, ys = zip(*TWA); return float(_np.interp(t, xs, ys))


def tw_inv(t):
    xs, ys = zip(*TWA); return float(_np.interp(t, ys, xs))


def cabe(fonte_arquivo, txt, fs, maxw):
    """tamanho da fonte para o texto caber em maxw (px de medida); nunca aumenta"""
    from PIL import ImageFont
    f = ImageFont.truetype(f'{R}/assets/fonts/{arq_fonte(fonte_arquivo)}', int(fs * 4)); b = f.getbbox(txt, anchor='ls')
    w = (b[2] - b[0]) / 4
    return fs if w <= maxw else fs * maxw / w


def pisca(n, fim, semente=7):
    """letras que piscam antes de acender de vez (como as do estilo): {i: [(ini, fim, valor), ...]} em quadros, a última acende
    em `fim`; cada letra tem 0-2 lampejos de 1 quadro nos ~7 quadros anteriores"""
    import random
    out = {}
    for i in range(n):
        r = random.Random(semente * 101 + i * 17 + n)
        liga = fim - r.choice([0, 0.5, 1, 1.5, 2, 3, 4])
        segs = []
        for _ in range(r.choice([0, 1, 1, 2])):
            a = round((liga - r.uniform(2, 7)) * 2) / 2
            if a + 1 < liga - 0.5 and all(abs(a - s[0]) > 1.4 for s in segs): segs.append((a, a + 1, r.choice([0.3, 0.5, 0.6, 1])))
        segs.sort(); segs.append((liga, 999, 1))
        out[i] = segs
    if n: out[max(range(n), key=lambda k: out[k][-1][0])][-1] = (fim, 999, 1)
    return out


def pisca_js(nome, d):
    return f'const {nome}=' + str({k: [list(v) for v in vs] for k, vs in d.items()}).replace("'", '') + ';'


IMGS = json.load(open(f'{R}/work/imagens.json')) if os.path.exists(f'{R}/work/imagens.json') else {}


def foto(lugar, src, left, top, w, h):
    """posição da foto no palco: a de work/imagens.json (foto nova, tools/local/imagens.py) ou a aprovada"""
    d = IMGS.get(lugar)
    return (d['src'], d['left'], d['top'], d['w'], d['h']) if d else (src, left, top, w, h)
