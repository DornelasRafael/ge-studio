"""quadros.py <pasta_f30> <saida.jpg> <n1> <n2> ... [--w LARG] [--crop x0,y0,x1,y1]
Quadros escolhidos lado a lado em resolução cheia (ou recorte), com rótulo."""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]
w = 720; crop = None; cols = None
if '--w' in a: i = a.index('--w'); w = int(a[i+1]); del a[i:i+2]
if '--crop' in a: i = a.index('--crop'); crop = tuple(int(v) for v in a[i+1].split(',')); del a[i:i+2]
if '--cols' in a: i = a.index('--cols'); cols = int(a[i+1]); del a[i:i+2]
d, out = a[0], a[1]; ns = [int(v) for v in a[2:]]
font = ImageFont.truetype(next((p for p in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'Inter-Regular.ttf')) if os.path.exists(p)), 'Inter-Regular.ttf'), 22)
ims = []
for n in ns:
    im = Image.open(f'{d}/{n:04d}.jpg').convert('RGB')
    if crop: im = im.crop(crop)
    if w != im.width: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    ims.append(im)
cols = cols or len(ims); rows = (len(ims) + cols - 1) // cols
W, H = ims[0].size
G = Image.new('RGB', (cols * (W + 8) + 8, rows * (H + 34) + 8), (40, 40, 40))
for k, (n, im) in enumerate(zip(ns, ims)):
    x = 8 + (k % cols) * (W + 8); y = 8 + (k // cols) * (H + 34)
    G.paste(im, (x, y + 26)); ImageDraw.Draw(G).text((x + 2, y), f'q{n}  {n/30:.3f}s', fill=(255, 230, 80), font=font)
G.save(out, quality=92); print(out, G.size)
