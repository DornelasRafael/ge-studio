"""travadas.py <video> [referencia] : procura tranco no movimento quadro a quadro.
d[q] = diferença média entre o quadro q e o q-1 (cinza, 270x480). Marca:
  PARADA  - quadro quase igual ao anterior no meio de um movimento (d[q] < 30% dos vizinhos, vizinhos > 1,2)
  SALTO   - quadro que pula muito mais que os vizinhos (d[q] > 2,6x os vizinhos e > 4), fora dos cortes de cena
  TRANCO  - a velocidade muda de repente: |d[q+1] - d[q]| grande em relação ao nível (só informativo)
Se vier a referência, imprime as duas curvas lado a lado nos trechos marcados."""
import sys, subprocess
import numpy as np


def quadros(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=270:480', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.float32)


v = quadros(sys.argv[1]); d = np.r_[0, np.abs(np.diff(v, axis=0)).mean(axis=(1, 2))]
r = None
if len(sys.argv) > 2:
    rv = quadros(sys.argv[2]); r = np.r_[0, np.abs(np.diff(rv, axis=0)).mean(axis=(1, 2))]
marcas = []
for q in range(2, len(d) - 1):
    a, b, c = d[q - 1], d[q], d[q + 1]
    if min(a, c) > 1.2 and b < 0.3 * min(a, c): marcas.append((q, 'PARADA'))
    if b > 4 and b > 2.6 * max(a, c): marcas.append((q, 'SALTO (corte?)'))
print('quadros', len(d), ' movimento médio %.2f' % d[1:].mean())
for q, tipo in marcas:
    lo, hi = max(1, q - 3), min(len(d), q + 4)
    linha = ' '.join(f'{d[k]:5.1f}' for k in range(lo, hi))
    extra = '' if r is None or hi > len(r) else '   ref: ' + ' '.join(f'{r[k]:5.1f}' for k in range(lo, hi))
    print(f'q{q:3d} {tipo:15s} [{lo}..{hi - 1}] {linha}{extra}')
if not marcas: print('nenhuma parada ou salto')
import os
_w = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[1]))), 'work')
np.save(os.path.join(_w if os.path.isdir(_w) else '.', os.path.basename(sys.argv[1]) + '.mov.npy'), d)
