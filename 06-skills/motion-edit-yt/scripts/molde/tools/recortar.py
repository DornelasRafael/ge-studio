"""recortar.py <q> <x0,y0,x1,y1> <saida.png> [--fundo #rrggbb] [--tol 22] [--chave #rrggbb:tol ...] [--escala 2] [--furos]
Recorta uma peça da referência com alfa: o fundo é tudo que é da cor de fundo (ou das cores-chave) e está ligado à borda do recorte.
--furos: também tira as ilhas de fundo fechadas dentro da peça. Saída ampliada (Lanczos)."""
import sys, os
import numpy as np, cv2
from PIL import Image
a = sys.argv[1:]
def op(n, d=None):
    if n in a: i = a.index(n); v = a[i + 1]; del a[i:i + 2]; return v
    return d
def cor(h): h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32)
fundo = cor(op('--fundo', '#fefefe')); tol = float(op('--tol', 22)); esc = float(op('--escala', 2)); furos = '--furos' in a
if furos: a.remove('--furos')
maior = '--maior' in a
if maior: a.remove('--maior')
chaves = []
while '--chave' in a:
    v = op('--chave'); c, t = v.split(':'); chaves.append((cor(c), float(t)))
ABAIXO = int(op('--abaixo', 0))
q = int(a[0]); bx = tuple(int(v) for v in a[1].split(',')); out = a[2]
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'f30')
im = np.asarray(Image.open(f'{d}/{q:04d}.jpg').convert('RGB').crop(bx), np.float32)
bg = np.abs(im - fundo).max(-1) < tol
abaixo = int(op('--abaixo', 0)) if False else ABAIXO
for c, t in chaves:
    k = np.abs(im - c).max(-1) < t; k[:abaixo] = False; bg |= k
if furos: fora = bg
else:
    n, lab = cv2.connectedComponents(bg.astype(np.uint8), connectivity=4)
    borda = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fora = np.isin(lab, list(borda)) & bg
alfa = (~fora).astype(np.float32)
if maior:
    n2, lab2, st, _ = cv2.connectedComponentsWithStats((alfa > 0).astype(np.uint8), 8)
    if n2 > 1: alfa = (lab2 == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))).astype(np.float32)
alfa = cv2.erode(alfa, np.ones((2, 2), np.uint8))          # tira a franja de mistura com o fundo
H, W = alfa.shape; nh, nw = round(H * esc), round(W * esc)
rgb = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_LANCZOS4).clip(0, 255)
al = cv2.resize(alfa, (nw, nh), interpolation=cv2.INTER_CUBIC).clip(0, 1); al = cv2.GaussianBlur(al, (0, 0), 0.6 * esc / 2)
# espalha a cor de dentro para a borda (evita halo branco)
dentro = (al > 0.98).astype(np.uint8); rgb2 = rgb.copy()
for _ in range(4):
    k = np.ones((3, 3), np.float32); s = cv2.filter2D(rgb2 * dentro[..., None], -1, k); c = cv2.filter2D(dentro.astype(np.float32), -1, k)
    novo = (c > 0) & (dentro == 0); rgb2[novo] = (s[novo] / c[novo][:, None]); dentro = (dentro | novo).astype(np.uint8)
Image.fromarray(np.dstack([rgb2.clip(0, 255), al * 255]).astype(np.uint8), 'RGBA').save(out)
print(out, (nw, nh), 'caixa', bx)
