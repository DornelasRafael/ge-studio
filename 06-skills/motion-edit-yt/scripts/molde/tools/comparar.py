"""comparar.py <pasta_snap> <saida.jpg> [larg]: grade de pares (nosso | referência) de cada tempo, com rótulo do quadro."""
import sys, glob, re, os
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 300
fr = sorted(f for f in glob.glob(d + '/*.png') if not os.path.basename(f).startswith('ref') and 'sheet' not in f and 'pair' not in f)
font = ImageFont.truetype(next((p for p in ('/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts', 'Inter-Regular.ttf')) if os.path.exists(p)), 'Inter-Regular.ttf'), 18)
def tempo(f):
    m = re.search(r'([\d.]+)s', os.path.basename(f)); return float(m.group(1)) if m else -1
pares = []
for f in sorted(fr, key=tempo):
    t = tempo(f); b = os.path.basename(f)
    cands = [os.path.join(d, 'ref-' + b), os.path.join(d, b.replace('frame-', 'ref-')), os.path.join(d, b.replace('at-', 'ref-at-'))]
    r = next((c for c in cands if os.path.exists(c) and c != f), None)
    h = int(w * 16 / 9)
    a = Image.open(f).convert('RGB').resize((w, h), Image.LANCZOS)
    p = Image.new('RGB', (2 * w + 6, h + 24), (255, 255, 255)); p.paste(a, (0, 24))
    if r: p.paste(Image.open(r).convert('RGB').resize((w, h), Image.LANCZOS), (w + 6, 24))
    ImageDraw.Draw(p).text((4, 2), f'q{round(t*30)}  t={t:.3f}  nosso | ref', fill=(200, 0, 0), font=font); pares.append(p)
if not pares: raise SystemExit('sem quadros em ' + d + ': ' + str(os.listdir(d)))
cols = min(3, len(pares)); rows = (len(pares) + cols - 1) // cols
G = Image.new('RGB', (cols * (pares[0].width + 10), rows * (pares[0].height + 10)), (90, 90, 90))
for i, p in enumerate(pares): G.paste(p, ((i % cols) * (p.width + 10), (i // cols) * (p.height + 10)))
G.save(out, quality=88); print(out, G.size)
