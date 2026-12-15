"""rec.py <pasta_f30> <saida.png> <n> <x0,y0,x1,y1> <zoom> [media=K]: recorte ampliado (Lanczos). media=K faz a média de K quadros a partir de n."""
import sys
import numpy as np
from PIL import Image
d, out, n, box, z = sys.argv[1], sys.argv[2], int(sys.argv[3]), tuple(int(v) for v in sys.argv[4].split(',')), float(sys.argv[5])
k = int(sys.argv[6].split('=')[1]) if len(sys.argv) > 6 else 1
acc = None
for i in range(k):
    a = np.asarray(Image.open(f'{d}/{n+i:04d}.jpg').convert('RGB').crop(box), np.float32)
    acc = a if acc is None else acc + a
im = Image.fromarray((acc / k).round().astype(np.uint8))
im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
im.save(out); print(out, im.size)
