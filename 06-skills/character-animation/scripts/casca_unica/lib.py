# Funções comuns (dentro do Blender). Caminhos, regiões e regras vêm do config.
# Todo script desta pasta é chamado assim:  blender -b ... --python X.py -- <config.json> [args...]
import os, sys, numpy as np, bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cfg as _cfg

_A = sys.argv[sys.argv.index('--') + 1:]
CFG = _cfg.carregar(_A[0])
ARGS = _A[1:]
PAS = _cfg.pastas(CFG)
S = PAS['trab']                # dat/ e prep/ ficam aqui
PINT = PAS['pintura']          # PNGs pintados e pintar_*.blend
CASCA_DIR = PAS['casca']       # cabeças com a casca única
SCR = PAS['scr']               # arquivos de diagnóstico da casca
for _p in PAS.values():
    os.makedirs(_p, exist_ok=True)
NOMES = list(CFG['cabecas'])
GEO = _cfg.Geo(CFG, _cfg.medidas_doadora(CFG) if CFG.get('geo_normalizar') else None)


def tem(r):
    return _cfg.tem(CFG, r)


def hx(s):
    s = s.lstrip('#'); return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


# classes (ids fixos; ver cfg.IDS)
CAB, BONE, PELE, AZUL, METAL, OLHO, SOBR, BOCA, BOCH, INDEF, BARBA, ORELHA, PESCOCO = range(13)
NC = _cfg.NC
IDS = _cfg.IDS
_MAPA_PADRAO = {'cabelo': '00FF00', 'bone': '0000FF', 'pele': 'FF0000', 'tira': 'FFFF00', 'metal': 'FF00FF', 'olho': '00FFFF',
                'sobrancelha': 'FF8000', 'boca': '800080', 'bochecha': 'FFC0CB', 'indef': '808080', 'barba': '006400',
                'orelha': 'FF6060', 'pescoco': 'A00000'}
MAPA = {}
for _n, _i in _cfg.IDS.items():
    MAPA[_i] = CFG['regioes'].get(_n, {}).get('mapa', _MAPA_PADRAO[_n])
MAPA_RGB = np.array([hx(MAPA[k]) for k in range(NC)])
# classes que existem neste personagem (+ indefinido): o mapa final só arredonda para elas
ATIVAS = sorted({_cfg.IDS[n] for n in CFG['regioes']} | {INDEF})


def load(n):
    d = np.load(S + '/dat/' + n.lower() + '.npz'); return {k: d[k] for k in d.files}


def hsv(c):
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    mx = c.max(-1); mn = c.min(-1); df = mx - mn + 1e-9
    h = np.where(mx == r, ((g - b) / df) % 6, np.where(mx == g, (b - r) / df + 2, (r - g) / df + 4)) * 60
    s = np.where(mx > 0, (mx - mn) / (mx + 1e-9), 0); return h, s, mx


def salvar(arr, path):
    H, W = arr.shape[:2]
    px = np.ones((H, W, 4), np.float32); px[..., :3] = arr[..., :3]
    im = bpy.data.images.new('tmp_s', W, H, alpha=True); im.pixels.foreach_set(px.ravel())
    im.filepath_raw = path; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)


def ler(path):
    im = bpy.data.images.load(path, check_existing=False); W, H = im.size
    px = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(px); bpy.data.images.remove(im)
    return px.reshape(H, W, 4)[..., :3].copy()


def dilata(m, n=1):
    m = m.copy()
    for _ in range(n):
        r = m.copy(); r[1:] |= m[:-1]; r[:-1] |= m[1:]; r[:, 1:] |= m[:, :-1]; r[:, :-1] |= m[:, 1:]; m = r
    return m


def expr_cor(txt, h, s, v, **extra):
    """avalia uma regra de cor do config (texto numpy com h, s, v; ex.: '(v<0.5)&(s>0.3)')"""
    ns = dict(h=h, s=s, v=v, np=np); ns.update(extra)
    return eval(txt, {'__builtins__': {}}, ns)


def classe_cor(col):
    """classe por cor, na ordem do config (a regra de baixo ganha)."""
    h, s, v = hsv(col.astype(np.float32))
    L = np.full(col.shape[:2], INDEF, np.int8)
    for nome, regra in CFG['cores']:
        L[expr_cor(regra, h, s, v)] = _cfg.IDS[nome]
    return L


def zona_barba(pos, ok):
    """onde cabelo escuro conta como barba (abaixo de z_barba_max e na frente de y_barba_max)"""
    with np.errstate(invalid='ignore'):
        return ok & (pos[..., 2] < GEO('z_barba_max')) & (pos[..., 1] < GEO('y_barba_max'))


def mapa_img(L, vis, ok):
    img = MAPA_RGB[np.clip(L, 0, NC - 1)]; img[(vis < 0.02) & ok] = MAPA_RGB[INDEF]; img[~ok] = 0
    return img
