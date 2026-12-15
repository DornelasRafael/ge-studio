"""texto_css.py <fonte> "TEXTO" <x0,y0,x1,y1 da tinta em 720> [--ls em] [--wght N] [--wdth N] [--por largura|altura]
Devolve o CSS (palco 1080) para um bloco de texto com line-height:1 cuja tinta cai na caixa medida.
fonte: nome do arquivo em assets/fonts (ex.: Inter-VF.ttf) ou caminho completo"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from fontTools.ttLib import TTFont
AF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts')
def caminho(n):
    """nome do arquivo em assets/fonts (com ou sem .ttf/.otf) ou caminho completo"""
    if os.path.exists(n): return n
    for c in (n, n + '.ttf', n + '.otf'):
        if os.path.exists(f'{AF}/{c}'): return f'{AF}/{c}'
    raise SystemExit(f'fonte não encontrada em assets/fonts: {n}')
TRACO = {}
def tinta_fonte(fonte, texto, ls=0.0, wght=None, wdth=None, fs=400, traco=None):
    if traco is None: traco = TRACO.get(fonte, 0.0)
    p = caminho(fonte); ft = ImageFont.truetype(p, fs)
    try:
        ax = ft.get_variation_axes()
        vals = []
        for a in ax:
            nm = a['name'] if isinstance(a['name'], str) else a['name'].decode()
            if 'idth' in nm: vals.append(wdth if wdth is not None else 100)
            elif 'eight' in nm: vals.append(wght if wght is not None else 400)
            else: vals.append(a['default'])
        ft.set_variation_by_axes(vals)
    except Exception: pass
    x = 200.0; pos = []
    for ch in texto:
        pos.append(x); x += ft.getlength(ch) + ls * fs
    avanco = x - 200 - ls * fs
    im = Image.new('L', (int(x) + 400, fs * 3), 0); d = ImageDraw.Draw(im)
    base = fs * 2
    for ch, px in zip(texto, pos): d.text((px, base), ch, font=ft, fill=255, anchor='ls')
    m = np.asarray(im) > 100; ys, xs = np.nonzero(m)
    # tinta relativa à origem (x=200) e à linha de base (y=base), em unidades de em
    t = TTFont(p); upm = t['head'].unitsPerEm; asc = t['hhea'].ascent / upm; desc = -t['hhea'].descent / upm; gap = t['hhea'].lineGap / upm
    return dict(x0=(xs.min() - 200) / fs - traco, x1=(xs.max() + 1 - 200) / fs + traco, y0=(ys.min() - base) / fs - traco, y1=(ys.max() + 1 - base) / fs + traco, avanco=avanco / fs, asc=asc, desc=desc)
def css(fonte, texto, cx, ls=0.0, wght=None, wdth=None, por='largura', traco=None):
    if ls == 'auto':
        # procura o espaçamento que faz a tinta ter a mesma proporção largura/altura da caixa medida
        alvo = (cx[2] - cx[0]) / (cx[3] - cx[1]); a, b = -0.08, 0.20
        for _ in range(22):
            mid = (a + b) / 2; mm = tinta_fonte(fonte, texto, mid, wght, wdth, traco=traco)
            if (mm['x1'] - mm['x0']) / (mm['y1'] - mm['y0']) < alvo: a = mid
            else: b = mid
        ls = round((a + b) / 2, 4)
    m = tinta_fonte(fonte, texto, ls, wght, wdth, traco=traco)
    x0, y0, x1, y1 = (v * 1.5 for v in cx)
    fs = (x1 - x0) / (m['x1'] - m['x0']) if por == 'largura' else (y1 - y0) / (m['y1'] - m['y0'])
    # com line-height:1, a linha de base fica em topo + (1 - (asc+desc))/2*fs + asc*fs
    base_rel = (1 - (m['asc'] + m['desc'])) / 2 + m['asc']
    if por == 'largura':
        left = x0 - m['x0'] * fs; base = (y0 - m['y0'] * fs + y1 - m['y1'] * fs) / 2
    else:
        left = (x0 + x1) / 2 - (m['x0'] + m['x1']) / 2 * fs; base = y1 - m['y1'] * fs
    top = base - base_rel * fs
    alt_prev = (m['y1'] - m['y0']) * fs; larg_prev = (m['x1'] - m['x0']) * fs
    return dict(ls=ls, left=round(left, 1), top=round(top, 1), fs=round(fs, 1), larg=round(larg_prev, 1), alt=round(alt_prev, 1), alvo=(round(x1 - x0, 1), round(y1 - y0, 1)), avanco=round(m['avanco'] * fs, 1), base=round(base, 1))
if __name__ == '__main__':
    a = sys.argv[1:]
    def op(n, d=None, f=float):
        if n in a: i = a.index(n); v = f(a[i + 1]); del a[i:i + 2]; return v
        return d
    ls = op('--ls', 0.0, lambda v: 'auto' if v == 'auto' else float(v)); traco = op('--traco'); wght = op('--wght'); wdth = op('--wdth'); por = op('--por', 'largura', str)
    r = css(a[0], a[1], tuple(float(v) for v in a[2].split(',')), ls, wght, wdth, por, traco)
    print(f"left:{r['left']}px;top:{r['top']}px;font-size:{r['fs']}px;line-height:1" + (f";letter-spacing:{r['ls']}em" if r['ls'] else '') + f"   /* tinta {r['larg']}x{r['alt']} alvo {r['alvo'][0]}x{r['alvo'][1]} avanço {r['avanco']} base {r['base']} */")
