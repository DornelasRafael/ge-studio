"""tinta.py: máscara de "tinta" e caixas, para medir peças nos quadros da referência (720x1280).
Uso direto:  tinta.py <q|q0-q1[:passo]> <x0,y0,x1,y1> [modo] [--comp] [--rdp eps]
  modo: auto (difere da borda da região), azul, azulclaro, escuro, branco, cinza, cor:#rrggbb[:tol]
  imprime por quadro: caixa (x0 y0 x1 y1), centro (cx cy), tamanho (w h), área. Com --comp lista os componentes.
Coordenadas sempre em 720x1280. Multiplique por 1,5 para o palco 1080."""
import sys, os
import numpy as np
from PIL import Image
F30 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'f30')

def quadro(q):
    return np.asarray(Image.open(f'{F30}/{q:04d}.jpg').convert('RGB'), np.float32)

def mascara(a, modo='auto', thr=None):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    if modo == 'auto':
        borda = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]); fundo = np.median(borda, 0)
        return np.abs(a - fundo).sum(-1) > (thr or 60)
    if modo == 'azul': return (b > 170) & (b - r > 110) & (b - g > 70)
    if modo == 'forte': return (b > 200) & (r < 80) & (g < 120)
    if modo == 'quente': return (np.maximum(r, g) - b) > (thr or 25)
    if modo == 'azulclaro': return (b > 200) & (b - r > 30) & (b - r <= 110)
    if modo == 'escuro': return lum < (thr or 110)
    if modo == 'cinza': return (lum < (thr or 200)) & (np.abs(r - b) < 18) & (np.abs(r - g) < 18)
    if modo == 'branco': return lum > (thr or 235)
    if modo.startswith('cor:'):
        p = modo.split(':'); h = p[1].lstrip('#'); c = np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32)
        tol = float(p[2]) if len(p) > 2 else 40
        return np.abs(a - c).sum(-1) < tol
    raise SystemExit('modo desconhecido: ' + modo)

def caixa(m, off=(0, 0)):
    ys, xs = np.nonzero(m)
    if len(xs) < 3: return None
    return (int(xs.min()) + off[0], int(ys.min()) + off[1], int(xs.max()) + 1 + off[0], int(ys.max()) + 1 + off[1], int(len(xs)))

def componentes(m, off=(0, 0), minimo=12):
    import cv2
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    out = []
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar >= minimo: out.append((int(x) + off[0], int(y) + off[1], int(x + w) + off[0], int(y + h) + off[1], int(ar)))
    return sorted(out)

def maior(m):
    import cv2
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    if n < 2: return np.zeros_like(m)
    return lab == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))

def momentos(m, off=(0, 0)):
    ys, xs = np.nonzero(m)
    if len(xs) < 12: return None
    cx, cy = xs.mean(), ys.mean(); x = xs - cx; y = ys - cy
    cov = np.array([[np.mean(x * x), np.mean(x * y)], [np.mean(x * y), np.mean(y * y)]]); w, v = np.linalg.eigh(cov)
    ang = float(np.degrees(np.arctan2(v[1, 1], v[0, 1])))
    if ang > 90: ang -= 180
    if ang <= -90: ang += 180
    # comprimento e largura equivalentes de uma pílula/elipse
    return dict(cx=cx + off[0], cy=cy + off[1], ang=ang, area=len(xs), comp=4 * np.sqrt(w[1]), larg=4 * np.sqrt(max(w[0], 0)))

def medir(q, reg, modo='auto', thr=None):
    a = quadro(q)[reg[1]:reg[3], reg[0]:reg[2]]
    return caixa(mascara(a, modo, thr), (reg[0], reg[1]))

if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    comp = '--comp' in sys.argv; mom = '--mom' in sys.argv; mai = '--maior' in sys.argv
    qs = args[0]; passo = 1
    if ':' in qs: qs, passo = qs.split(':'); passo = int(passo)
    if '-' in qs: a0, a1 = (int(v) for v in qs.split('-')); lista = range(a0, a1 + 1, passo)
    else: lista = [int(qs)]
    reg = tuple(int(v) for v in args[1].split(','))
    modo = args[2] if len(args) > 2 else 'auto'
    for q in lista:
        a = quadro(q)[reg[1]:reg[3], reg[0]:reg[2]]; m = mascara(a, modo)
        if mai: m = maior(m)
        if mom:
            v = momentos(m, (reg[0], reg[1]))
            print(f'q{q}: -' if v is None else f"q{q}: c {v['cx']:.1f},{v['cy']:.1f} ang {v['ang']:.1f} area {v['area']} comp {v['comp']:.1f} larg {v['larg']:.1f}"); continue
        if comp:
            print(f'q{q} t={q/30:.3f}:', ' | '.join(f'{c[0]},{c[1]},{c[2]},{c[3]} a{c[4]}' for c in componentes(m, (reg[0], reg[1]))))
        else:
            c = caixa(m, (reg[0], reg[1]))
            if c is None: print(f'q{q} t={q/30:.3f}: -'); continue
            print(f'q{q} t={q/30:.3f}: caixa {c[0]},{c[1]},{c[2]},{c[3]}  centro {(c[0]+c[2])/2:.1f},{(c[1]+c[3])/2:.1f}  tam {c[2]-c[0]}x{c[3]-c[1]}  area {c[4]}')
