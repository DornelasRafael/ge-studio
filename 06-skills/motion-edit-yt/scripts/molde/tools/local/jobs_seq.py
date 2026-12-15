"""jobs_seq.py: a personalidade animada (Kling: sério -> sorriso leve) recortado quadro a quadro e posto no lugar do rosto do original
(transformação fixa pelo rosto: olhos + largura), com tronco estendido para baixo/lados (borda repetida). Um WebP com alfa por
quadro novo da cena 7 (assets/img/jobs/j_<q>.webp); o tempo do sorriso segue a fala: sério até "muda", sorri até "tudo"."""
import json, math, os
import numpy as np, cv2
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = f'{R}/assets/img/jobs'; os.makedirs(OUT, exist_ok=True)
S = 496.9 / 703.9                                   # largura do rosto: lugar do estilo (palco) / quadro do Kling (px) — medir com tools/local/rosto
T = (499.6 - S * 636.85, 1107.1 - S * 547.55)       # centro dos olhos no Kling -> centro dos olhos no lugar do estilo (palco)
CX0, CY0, CW, CH = -81.0, 705.2, 1189, 1439          # tela da foto no palco (a mesma do jobs_ext)
M = np.float32([[S, 0, T[0] - CX0], [0, S, T[1] - CY0]])
B = 8                                                # tira a borda do recorte antes de repetir
cache = {}
# área do quadro do Kling dentro da tela (fora dela não existe imagem: os ombros continuam pela inclinação medida)
_X0, _Y0 = M[0, 2] + S * B, M[1, 2] + S * B
_X1, _Y1 = _X0 + S * (1244 - 2 * B), _Y0 + S * (1664 - 2 * B)
_ombros = None


def _linhas(al):
    """retas dos ombros (esquerda e direita): pontos do contorno ainda DENTRO do quadro do Kling, no trecho logo antes de o
    ombro sair pela borda; a reta continua o ombro para fora (embaixo a camiseta ocupa a largura toda, como no original)"""
    res = []
    for lado in (0, 1):
        pts = []
        for y in range(int(_Y0 + 0.45 * (_Y1 - _Y0)), int(_Y1 - 2), 2):
            xs = np.nonzero(al[y] > 128)[0]
            if len(xs) < 10: continue
            x = xs.min() if lado == 0 else xs.max()
            dentro = (x > _X0 + 4) if lado == 0 else (x < _X1 - 4)
            if dentro: pts.append((y, x))
        pts = pts[-40:]                      # o trecho final, antes de sair pela borda
        ys = np.array([p[0] for p in pts], float); xs = np.array([p[1] for p in pts], float)
        res.append(np.polyfit(ys, xs, 1))
    return res


def quadro(k):
    global _ombros
    if k not in cache:
        im = cv2.imread(f'{R}/hf/jobsv/{k:03d}.jpg'); m = cv2.imread(f'{R}/hf/jobsv_m/{k:03d}.png', 0)
        L = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        rgba = np.dstack([L, L, L, m])[B:-B, B:-B]
        Mb = M.copy(); Mb[0, 2] += S * B; Mb[1, 2] += S * B
        w = cv2.warpAffine(rgba, Mb, (CW, CH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
        if _ombros is None: _ombros = _linhas(w[..., 3])
        (aL, bL), (aR, bR) = _ombros
        yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
        fora = (xx < _X0 + 1) | (xx > _X1 - 1) | (yy > _Y1 - 1)
        xl = aL * yy + bL; xr = aR * yy + bR
        corpo = fora & (yy > _Y1 - 300) & (xx >= xl - 1) & (xx <= xr + 1)
        # borda suave de 2 px no contorno estendido
        dist = np.minimum(xx - xl, xr - xx)
        a = np.clip(dist / 2 + 0.5, 0, 1) * 255
        w[..., 3] = np.where(corpo, a, w[..., 3])
        for c in range(3): w[..., c] = np.where(corpo, 4.0, w[..., c])
        cache[k] = w
    return cache[k]


def mono(pts):
    """cúbica monotônica (Fritsch-Carlson): velocidade contínua, sem parada nos pontos do meio"""
    xs = [float(p[0]) for p in pts]; ys = [float(p[1]) for p in pts]; n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1): m[i] = 0.0 if d[i - 1] * d[i] <= 0 else (d[i - 1] + d[i]) / 2
    for i in range(n - 1):
        if d[i] == 0: m[i] = m[i + 1] = 0; continue
        a, b = m[i] / d[i], m[i + 1] / d[i]; t = a * a + b * b
        if t > 9: tau = 3 / math.sqrt(t); m[i] = tau * a * d[i]; m[i + 1] = tau * b * d[i]
    def f(x):
        if x <= xs[0]: return ys[0]
        if x >= xs[-1]: return ys[-1]
        i = max(j for j in range(n - 1) if xs[j] <= x); h = xs[i + 1] - xs[i]; u = (x - xs[i]) / h
        return (2*u**3 - 3*u**2 + 1) * ys[i] + (u**3 - 2*u**2 + u) * h * m[i] + (-2*u**3 + 3*u**2) * ys[i + 1] + (u**3 - u**2) * h * m[i + 1]
    return f


kf = mono([(363, 10), (380, 60), (392, 88), (404, 112), (418, 120)])
mapa = {}
for q in range(363, 419):
    k = kf(q); a = int(math.floor(k)); b = min(120, a + 1); w = k - a
    A = quadro(a); Bq = quadro(b)
    pa = A[..., 3:4] / 255; pb = Bq[..., 3:4] / 255; al = pa * (1 - w) + pb * w
    rgb = (A[..., :3] * pa * (1 - w) + Bq[..., :3] * pb * w) / np.maximum(al, 1e-4)
    out = np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8)
    cv2.imwrite(f'{OUT}/j_{q}.webp', cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA), [cv2.IMWRITE_WEBP_QUALITY, 92])
    mapa[q] = round(k, 2)
json.dump(mapa, open(f'{R}/work/jobs_seq.json', 'w'))
print('quadros', len(mapa), ' '.join(f'{q}:{mapa[q]}' for q in list(mapa)[::5]))
