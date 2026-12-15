"""sobrepor.py <q> <x0,y0,x1,y1> <fonte> "TEXTO" <saida.png> [--ls em] [--wght N] [--wdth N] [--por largura|altura] [--zoom 4]
Desenha o texto na fonte, encaixado na caixa de tinta medida, em VERMELHO por cima do recorte da referência (para conferir a fonte)."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import texto_css as T
a = sys.argv[1:]
def op(n, d=None, f=float):
    if n in a: i = a.index(n); v = f(a[i + 1]); del a[i:i + 2]; return v
    return d
ls = op('--ls', 0.0, lambda v: 'auto' if v == 'auto' else float(v)); wght = op('--wght'); wdth = op('--wdth'); por = op('--por', 'largura', str); Z = int(op('--zoom', 4))
q = int(a[0]); cx = tuple(float(v) for v in a[1].split(',')); fonte, texto, out = a[2], a[3], a[4]
r = T.css(fonte, texto, cx, ls, wght, wdth, por)
ls = r['ls']; fs = r['fs'] / 1.5 * Z; left = r['left'] / 1.5; base = r['base'] / 1.5
mg = 30; bx = (int(cx[0]) - mg, int(cx[1]) - mg, int(cx[2]) + mg, int(cx[3]) + mg)
ref = Image.open(os.path.join(T.AF, '..', '..', 'work', 'f30', f'{q:04d}.jpg')).convert('RGB').crop(bx)
ref = ref.resize((ref.width * Z, ref.height * Z), Image.LANCZOS)
ft = ImageFont.truetype(T.caminho(fonte), int(round(fs)))
try:
    ax = ft.get_variation_axes(); vals = []
    for e in ax:
        nm = e['name'] if isinstance(e['name'], str) else e['name'].decode()
        vals.append((wdth if wdth is not None else 100) if 'idth' in nm else (wght if wght is not None else 400) if 'eight' in nm else e['default'])
    ft.set_variation_by_axes(vals)
except Exception: pass
cam = Image.new('L', ref.size, 0); d = ImageDraw.Draw(cam)
x = (left - bx[0]) * Z; y = (base - bx[1]) * Z
for ch in texto:
    d.text((x, y), ch, font=ft, fill=255, anchor='ls'); x += ft.getlength(ch) + ls * fs
m = np.asarray(cam, np.float32)[..., None] / 255
o = np.asarray(ref, np.float32) * (1 - 0.55 * m) + np.array([255, 0, 0], np.float32) * 0.55 * m
G = Image.new('RGB', (ref.width, ref.height * 2 + 6), (60, 60, 60)); G.paste(ref, (0, 0)); G.paste(Image.fromarray(o.astype(np.uint8)), (0, ref.height + 6)); G.save(out)
print(out, G.size, 'ls=', ls, 'fs(1080)=', r['fs'], 'tinta', r['larg'], r['alt'], 'alvo', r['alvo'])
