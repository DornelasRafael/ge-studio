"""folhas.py <pasta_f30> <saida_dir> [passo=3] [cols=6] [rows=3] [larg=320] [ini=0] [fim=-1]
Folhas de contato com rótulo (quadro e tempo) de cada quadro."""
import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
passo = int(sys.argv[3]) if len(sys.argv) > 3 else 3
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6
rows = int(sys.argv[5]) if len(sys.argv) > 5 else 3
w = int(sys.argv[6]) if len(sys.argv) > 6 else 320
ini = int(sys.argv[7]) if len(sys.argv) > 7 else 0
fim = int(sys.argv[8]) if len(sys.argv) > 8 else -1
pref = sys.argv[9] if len(sys.argv) > 9 else 'folha'
fr = sorted(glob.glob(d + '/*.jpg'))
if fim < 0: fim = len(fr) - 1
idx = list(range(ini, fim + 1, passo))
_w0, _h0 = Image.open(fr[0]).size
h = int(w * _h0 / _w0)
try: font = ImageFont.truetype(next((p for p in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'Inter-Regular.ttf')) if os.path.exists(p)), 'Inter-Regular.ttf'), 20)
except Exception: font = ImageFont.load_default()
os.makedirs(out, exist_ok=True)
per = cols * rows
for p in range(0, len(idx), per):
    grupo = idx[p:p + per]
    G = Image.new('RGB', (cols * (w + 6) + 6, rows * (h + 30) + 6), (40, 40, 40))
    for k, n in enumerate(grupo):
        im = Image.open(fr[n]).convert('RGB').resize((w, h), Image.LANCZOS)
        x = 6 + (k % cols) * (w + 6); y = 6 + (k // cols) * (h + 30)
        G.paste(im, (x, y + 24))
        ImageDraw.Draw(G).text((x + 2, y), f'q{n}  {n/30:.3f}s', fill=(255, 230, 80), font=font)
    nome = f'{out}/{pref}_{grupo[0]:04d}_{grupo[-1]:04d}.jpg'
    G.save(nome, quality=90)
    print(nome, G.size)
