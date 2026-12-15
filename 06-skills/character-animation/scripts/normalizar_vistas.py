"""normalizar_vistas.py: deixa as vistas de um turnaround na mesma escala e com os pés na mesma linha (grátis, local).

  <python com cv2> normalizar_vistas.py <saida> <vista1.png> [<vista2.png> ...] [--altura 1600] [--chao 1840]

Para cada vista: acha o personagem no fundo claro, recorta, redimensiona para a mesma altura, centraliza
num quadro 1080x1920 branco com os pés na linha do chão. Mantém o nome do arquivo. Não sobrescreve.
Python: o do motion-edit-yt tem cv2 (%USERPROFILE%\\.motion-edit-yt\\venv\\Scripts\\python.exe).
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

W, H = 1080, 1920


def caixa(img):
    fundo = np.median(np.concatenate([img[:8].reshape(-1, 3), img[-8:].reshape(-1, 3)]), axis=0)
    dif = np.abs(img.astype(np.int16) - fundo.astype(np.int16)).max(axis=2)
    m = (dif > 18).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, rot, st, _ = cv2.connectedComponentsWithStats(m)
    grandes = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 400]
    ys, xs = np.where(np.isin(rot, grandes))
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1, fundo


def main():
    a = sys.argv[1:]
    altura = int(a[a.index('--altura') + 1]) if '--altura' in a else 1600
    chao = int(a[a.index('--chao') + 1]) if '--chao' in a else 1840
    a = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]
    saida, vistas = Path(a[0]), [Path(x) for x in a[1:]]
    saida.mkdir(parents=True, exist_ok=True)
    rel = []
    for v in vistas:
        dest = saida / v.name
        if dest.exists():
            sys.exit(f'já existe {dest}: use outra pasta')
        img = cv2.imread(str(v), cv2.IMREAD_COLOR)
        x0, y0, x1, y1, fundo = caixa(img)
        rec = img[y0:y1, x0:x1]
        k = altura / rec.shape[0]
        nw = round(rec.shape[1] * k)
        if nw > W - 40:
            sys.exit(f'{v.name}: largo demais ({nw}px) para a altura {altura}; use --altura menor')
        rec = cv2.resize(rec, (nw, altura), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
        quadro = np.full((H, W, 3), 255, np.uint8)
        x = (W - nw) // 2
        quadro[chao - altura:chao, x:x + nw] = rec
        cv2.imwrite(str(dest), quadro)
        rel.append({'vista': v.name, 'caixa_original': [int(x0), int(y0), int(x1), int(y1)], 'altura_original': int(y1 - y0), 'escala': round(k, 3)})
    print(json.dumps(rel, ensure_ascii=False))


if __name__ == '__main__':
    main()
