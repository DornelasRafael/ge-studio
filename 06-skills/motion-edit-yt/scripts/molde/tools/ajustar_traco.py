"""ajustar_traco.py <fonte> "TEXTO" <q> <x0,y0,x1,y1 região> <modo> : acha (espaçamento, traço) que melhor casam a fonte + contorno da mesma cor com a tinta da referência."""
import sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tinta as T, texto_css as C
fonte, texto, q, reg, modo = sys.argv[1], sys.argv[2], int(sys.argv[3]), tuple(int(v) for v in sys.argv[4].split(',')), sys.argv[5]
a = T.quadro(q)[reg[1]:reg[3], reg[0]:reg[2]]; m = T.mascara(a, modo)
ys, xs = np.nonzero(m); alvo = m[ys.min():ys.max()+1, xs.min():xs.max()+1]
Ht = 160; alvo = cv2.resize(alvo.astype(np.uint8), (round(alvo.shape[1] * Ht / alvo.shape[0]), Ht), interpolation=cv2.INTER_AREA) > 0
FS = 300; ft = ImageFont.truetype(C.caminho(fonte), FS)
def desenhar(ls, r):
    x = 100.0; pos = []
    for ch in texto: pos.append(x); x += ft.getlength(ch) + ls * FS
    im = Image.new('L', (int(x) + 200, FS * 3), 0); d = ImageDraw.Draw(im)
    for ch, px in zip(texto, pos): d.text((px, FS * 2), ch, font=ft, fill=255, anchor='ls')
    g = (np.asarray(im) > 100).astype(np.uint8)
    if r > 0:
        k = int(round(r * FS)); g = cv2.dilate(g, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
    ys, xs = np.nonzero(g); g = g[ys.min():ys.max()+1, xs.min():xs.max()+1]
    return cv2.resize(g, (round(g.shape[1] * Ht / g.shape[0]), Ht), interpolation=cv2.INTER_AREA) > 0
def nota(A, B):
    w = max(A.shape[1], B.shape[1]); a2 = np.zeros((Ht, w), bool); b2 = np.zeros((Ht, w), bool)
    a2[:, :A.shape[1]] = A; b2[:, :B.shape[1]] = B
    return (a2 & b2).sum() / max(1, (a2 | b2).sum())
res = []
for ls in np.arange(-0.06, 0.081, 0.01):
    for r in np.arange(0, 0.071, 0.005):
        res.append((nota(alvo, desenhar(ls, r)), round(float(ls), 3), round(float(r), 3)))
res.sort(reverse=True)
print(texto, '|', ' '.join(f'[{n:.3f} ls={ls:+.2f} r={r:.3f}]' for n, ls, r in res[:5]))
