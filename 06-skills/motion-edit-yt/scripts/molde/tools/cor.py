"""cor.py <pasta_f30> q:x,y[:rótulo] ... : cor média 5x5 de cada ponto (coordenadas em 720x1280)."""
import sys
import numpy as np
from PIL import Image
d = sys.argv[1]
for a in sys.argv[2:]:
    p = a.split(':'); q = int(p[0]); x, y = (int(v) for v in p[1].split(',')); lab = p[2] if len(p) > 2 else ''
    im = np.asarray(Image.open(f'{d}/{q:04d}.jpg').convert('RGB'), np.float32)
    c = im[max(0,y-2):y+3, max(0,x-2):x+3].reshape(-1, 3).mean(0).round().astype(int)
    print(f'q{q} ({x},{y}) #{c[0]:02x}{c[1]:02x}{c[2]:02x}  {lab}')
