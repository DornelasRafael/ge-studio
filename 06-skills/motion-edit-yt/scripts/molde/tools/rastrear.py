"""rastrear.py <q_ref> <x0,y0,x1,y1> <q_ini>-<q_fim>[:passo] [--esc min,max] [--rot min,max,passo] [--janela margem] [--cinza]
Segue uma peça rígida: usa o recorte do quadro q_ref como molde e procura em cada quadro a escala (e rotação) e a posição que melhor casam.
Saída por quadro: escala, centro (x,y) em 720, rotação, nota (0..1). Use para tirar a "câmera" de uma cena."""
import sys, os
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tinta as T
a = sys.argv[1:]
def op(n, d=None):
    if n in a: i = a.index(n); v = a[i + 1]; del a[i:i + 2]; return v
    return d
esc = tuple(float(v) for v in op('--esc', '0.5,1.3').split(',')); rot = op('--rot'); jan = op('--janela')
qref = int(a[0]); bx = tuple(int(v) for v in a[1].split(',')); qs = a[2]; passo = 1
if ':' in qs: qs, passo = qs.split(':'); passo = int(passo)
q0, q1 = (int(v) for v in qs.split('-'))
def cinza(q): return cv2.cvtColor(T.quadro(q).astype(np.uint8), cv2.COLOR_RGB2GRAY)
def lab(q):  # usa cor (Lab) para distinguir azul de cinza
    return cv2.cvtColor(T.quadro(q).astype(np.uint8), cv2.COLOR_RGB2Lab).astype(np.float32)
ref = lab(qref)[bx[1]:bx[3], bx[0]:bx[2]]
h0, w0 = ref.shape[:2]
def casar(img, s, ang=0.0, win=None):
    tw, th = max(8, round(w0 * s)), max(8, round(h0 * s))
    t = cv2.resize(ref, (tw, th), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    if ang:
        M = cv2.getRotationMatrix2D((tw / 2, th / 2), -ang, 1.0); t = cv2.warpAffine(t, M, (tw, th), borderMode=cv2.BORDER_REPLICATE)
    I = img; ox = oy = 0
    if win:
        x0, y0, x1, y1 = win; x0 = max(0, x0); y0 = max(0, y0); x1 = min(I.shape[1], x1); y1 = min(I.shape[0], y1)
        I = I[y0:y1, x0:x1]; ox, oy = x0, y0
    if I.shape[0] < th or I.shape[1] < tw: return (-1, 0, 0)
    r = cv2.matchTemplate(I, t, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r)
    return (mx, loc[0] + ox + tw / 2, loc[1] + oy + th / 2)
ant = None
rots = [0.0]
if rot:
    r0, r1, rp = (float(v) for v in rot.split(',')); rots = list(np.arange(r0, r1 + 1e-6, rp))
for q in range(q0, q1 + 1, passo):
    img = lab(q); win = None
    if jan and ant: m = int(jan); win = (int(ant[1] - w0 * ant[0] / 2 - m), int(ant[2] - h0 * ant[0] / 2 - m), int(ant[1] + w0 * ant[0] / 2 + m), int(ant[2] + h0 * ant[0] / 2 + m))
    melhor = (-1,)
    for s in np.linspace(esc[0], esc[1], 17):
        for g in rots:
            n, x, y = casar(img, s, g, win)
            if n > melhor[0]: melhor = (n, s, x, y, g)
    # refino da escala
    d = (esc[1] - esc[0]) / 16
    for _ in range(4):
        d /= 2.5
        for s in (melhor[1] - d, melhor[1] + d):
            n, x, y = casar(img, s, melhor[4], win)
            if n > melhor[0]: melhor = (n, s, x, y, melhor[4])
    n, s, x, y, g = melhor; ant = (s, x, y)
    print(f'q{q}: esc {s:.4f} centro {x:.1f},{y:.1f}' + (f' rot {g:.1f}' if rot else '') + f' nota {n:.3f}')
