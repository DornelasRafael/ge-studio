"""cerebro_suave.py: sequência do cérebro girando SUAVE para a cena 6 (um PNG por quadro do vídeo novo, assets/img/cer/n_<q>.png).
- ângulo numa curva contínua (seno: acelera, gira, desacelera) do quadro 0 ao 120 do vídeo do Kling;
- quadros fracionários = mistura dos dois quadros vizinhos do Kling (nada de degrau nem de quadro repetido);
- UMA transformação fixa para todos os quadros (encaixe da vista de trás do Kling na vista de trás do original): o vídeo do Kling
  tem câmera parada, então o movimento é só a rotação (reencaixar quadro a quadro fazia o cérebro tremer)."""
import json, math, os
import numpy as np, cv2
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
info = json.load(open(f'{R}/work/cerebro_seq.json'))
F0, F1 = 296, 360            # quadros novos cobertos (a cena 6 vai de 298,5 a ~372; a saída segura o último)
G0, G1 = 299, 356            # a rotação acontece entre estes quadros novos
WW = WH = 760


def le(k):
    im = cv2.imread(f'{R}/hf/giro/{k:03d}.jpg'); m = cv2.imread(f'{R}/hf/giro_m/{k:03d}.png', 0)
    L = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    return L, m.astype(np.float32)


# transformação fixa: vista de trás do Kling (quadro 86) -> caixa da vista de trás do original (q215)
_, m86 = le(86); ys, xs = np.nonzero(m86 > 128)
x0, y0, x1, y1 = info['215']['caixa']
s = (y1 - y0) / (ys.max() - ys.min())
M = np.float32([[s, 0, (x0 + x1) / 2 - s * (xs.min() + xs.max()) / 2], [0, s, y1 - s * ys.max()]])
cache = {}


def quadro(k):
    if k not in cache:
        L, m = le(k)
        rgba = np.dstack([L, L, L, m])
        cache[k] = cv2.warpAffine(rgba, M, (WW, WH), flags=cv2.INTER_AREA, borderValue=(0, 0, 0, 0))
    return cache[k]


mapa = {}
for f in range(F0, F1 + 1):
    u = min(1.0, max(0.0, (f - G0) / (G1 - G0)))
    k = 120 * (0.5 - 0.5 * math.cos(math.pi * u))
    a, b = int(math.floor(k)), min(120, int(math.floor(k)) + 1); w = k - a
    A = quadro(a); B = quadro(b)
    # mistura pré-multiplicada (alfa certo na borda)
    pa = A[..., 3:4] / 255; pb = B[..., 3:4] / 255
    al = pa * (1 - w) + pb * w
    rgb = (A[..., :3] * pa * (1 - w) + B[..., :3] * pb * w) / np.maximum(al, 1e-4)
    out = np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8)
    cv2.imwrite(f'{R}/assets/img/cer/n_{f}.png', out)
    mapa[f] = round(k, 2)
json.dump(mapa, open(f'{R}/work/cerebro_novo.json', 'w'))
print('quadros', len(mapa), ' '.join(f'{f}:{mapa[f]}' for f in list(mapa)[::6]))
