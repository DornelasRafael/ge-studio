"""imagens.py: fotos novas (Higgsfield, hf/out/<lugar>.png, fundo transparente) -> assets/img/ + work/imagens.json (posição no palco).

    imagens.py [lugar ...]        lugares: poltrona (cena 1), terno (cena 2), silhueta (cena 4), costas (cena 5)

Cada foto nova é posta no mesmo lugar da foto aprovada (refs/img_padrao/), casando o ROSTO (centro e largura, Vision) ou, sem rosto
(silhueta de perfil escura, pessoa de costas), o CONTORNO (altura e topo do recorte, centro na horizontal). Cenas P&B viram cinza; o
terno ganha borda repetida (60 px à esquerda, 600 embaixo) para o empurrão e o zoom não abrirem buraco. Os geradores leem a posição
de work/imagens.json (sem o arquivo, ficam as fotos aprovadas)."""
import json, os, subprocess, sys
import numpy as np, cv2

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
ROSTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rosto')
# posição aprovada (palco 1080x1920): arquivo, left, top, largura (a altura sai da proporção), cinza?, borda (esq, baixo)
PADRAO = {
    'poltrona': dict(arq='poltrona.png', left=209.9, top=922.4, w=737.3, cinza=True, borda=(0, 0)),
    'terno': dict(arq='terno_ext.png', left=-34.6, top=703.5, w=(1744 + 60) * 0.5057, cinza=False, borda=(60, 600)),
    'silhueta': dict(arq='silhueta.png', left=-9.3, top=493.5, w=1520 * 0.531, cinza=True, borda=(0, 0)),
    'costas': dict(arq='costas.png', left=193.1, top=450.0, w=1744 * 0.375, cinza=True, borda=(0, 0)),
}


YUNET = os.path.expanduser('~/.motion-edit-yt/modelos/face_detection_yunet_2023mar.onnx')   # opencv_zoo oficial


def rosto_opencv(caminho):
    """Fora do Mac não há o Vision (tools/local/rosto): caixas de rosto pelo OpenCV. OpenCV 5: YuNet (FaceDetectorYN, modelo em
    ~/.motion-edit-yt/modelos, baixado pelo instalar-windows.ps1); OpenCV 4: Haar (CascadeClassifier). A foto aprovada e a nova
    são medidas pelo mesmo detector, então a escala relativa continua certa; sem rosto achado (perfil, costas, 3/4 forte) ou sem
    detector, a posição cai no contorno, como no Mac."""
    im = cv2.imread(caminho, cv2.IMREAD_UNCHANGED)
    if im is None: return []
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 4:                              # fundo transparente -> branco
        a = im[..., 3:4].astype(np.float32) / 255
        im = (im[..., :3].astype(np.float32) * a + 255 * (1 - a)).astype(np.uint8)
    if hasattr(cv2, 'FaceDetectorYN') and os.path.exists(YUNET):
        h, w = im.shape[:2]; k = min(1.0, 1280 / max(h, w))
        pq = cv2.resize(im, (int(w * k), int(h * k))) if k < 1 else im
        det = cv2.FaceDetectorYN.create(YUNET, '', (pq.shape[1], pq.shape[0]), 0.7)
        _, faces = det.detect(pq)
        return [[float(x / k), float(y / k), float((x + fw) / k), float((y + fh) / k)]
                for x, y, fw, fh in (faces[:, :4] if faces is not None else [])]
    if hasattr(cv2, 'CascadeClassifier'):
        cinza = cv2.equalizeHist(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
        det = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, 'haarcascade_frontalface_default.xml'))
        m = max(40, min(cinza.shape) // 20)
        faces = det.detectMultiScale(cinza, scaleFactor=1.1, minNeighbors=6, minSize=(m, m))
        return [[float(x), float(y), float(x + w), float(y + h)] for (x, y, w, h) in faces]
    print(f'AVISO: sem detector de rosto (falta {YUNET}); usando o contorno')
    return []


def rosto(caminho):
    if sys.platform == 'darwin':
        if not os.path.exists(ROSTO): return None
        r = subprocess.run([ROSTO, caminho], capture_output=True, text=True)
        caixas = [list(map(float, l.split()[1:5])) for l in r.stdout.splitlines() if l.startswith('rosto ')]
    else:
        caixas = rosto_opencv(caminho)
    if not caixas: return None
    x0, y0, x1, y1 = max(caixas, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return ((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0)


def contorno(rgba):
    a = rgba[..., 3] > 128 if rgba.shape[2] == 4 else np.ones(rgba.shape[:2], bool)
    ys, xs = np.nonzero(a)
    return xs.min(), ys.min(), xs.max(), ys.max()


def medidas(caminho):
    im = cv2.imread(caminho, cv2.IMREAD_UNCHANGED)
    return im, rosto(caminho), contorno(im)


lugares = sys.argv[1:] or [k for k in PADRAO if os.path.exists(f'{R}/hf/out/{k}.png')]
saida = f'{R}/work/imagens.json'
res = json.load(open(saida)) if os.path.exists(saida) else {}
for k in lugares:
    p = PADRAO[k]; novo = f'{R}/hf/out/{k}.png'
    if not os.path.exists(novo): print(f'{k}: sem hf/out/{k}.png'); continue
    im = cv2.imread(novo, cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    if p['cinza']:
        L = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY); im = np.dstack([L, L, L, im[..., 3]])
    esq, baixo = p['borda']
    if esq or baixo: im = cv2.copyMakeBorder(im, 0, baixo, esq, 0, cv2.BORDER_REPLICATE)
    dest = f'{R}/assets/img/{k}_novo.png'; cv2.imwrite(dest, im)
    ref_img, ref_rosto, ref_cont = medidas(f'{R}/refs/img_padrao/{p["arq"]}')
    _, n_rosto, n_cont = medidas(dest)
    s_ref = p['w'] / ref_img.shape[1]
    if ref_rosto and n_rosto:
        cx = p['left'] + s_ref * ref_rosto[0]; cy = p['top'] + s_ref * ref_rosto[1]; fw = s_ref * ref_rosto[2]
        s = fw / n_rosto[2]; left, top = cx - s * n_rosto[0], cy - s * n_rosto[1]; como = 'rosto'
    else:
        x0, y0, x1, y1 = ref_cont; h = s_ref * (y1 - y0); cx = p['left'] + s_ref * (x0 + x1) / 2; ty = p['top'] + s_ref * y0
        nx0, ny0, nx1, ny1 = n_cont; s = h / (ny1 - ny0); left, top = cx - s * (nx0 + nx1) / 2, ty - s * ny0; como = 'contorno'
    res[k] = dict(src=f'assets/img/{k}_novo.png', left=round(left, 2), top=round(top, 2), w=round(s * im.shape[1], 2),
                  h=round(s * im.shape[0], 2), por=como)
    print(f'{k}: {como}, escala {s:.4f} -> left {left:.1f} top {top:.1f} ({im.shape[1]}x{im.shape[0]})')
json.dump(res, open(saida, 'w'), ensure_ascii=False, indent=1)
print('->', saida)
