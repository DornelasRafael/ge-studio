# Medidas para afinar o config ANTES do rotular (não altera nada; só lê dat/ e grava dat/medidas.json e dat/medir_*.png).
# Para cada cabeça: caixa, olhos (branco na frente), boca (cor_boca) e queixo, nas UNIDADES DO geo_ref
# (as mesmas do config), ao lado das faixas do config. Para a cabeça molde: cores dominantes (k-means) em hex e HSV,
# para escrever as regras "cores", e um PNG com a classe de cor de cada texel (dat/medir_cores_<molde>.png).
# uso: blender -b --factory-startup --python medir.py -- <config.json>
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import cfg as _cfg
m = _cfg.medidas_doadora(CFG)
print('MEDIDAS doadora', CFG['doadora'], json.dumps(m))
G = GEO
V = G.volta
CB = CFG.get('cor_branco', '(s<0.2)&(v>0.72)')
CBOCA = CFG.get('cor_boca', 'branco|(v<0.55)|(((h<20)|(h>330))&(s>0.5)&(v<0.8))')
rel = {'medidas': m, 'cabecas': {}}
for n in NOMES:
    d = load(n); ok = d['tri'] >= 0; pos = d['pos']; nor = d['nor'].astype(np.float32); vis = d['vis'].astype(np.float32)
    h, s, v = hsv(d['col'].astype(np.float32)); x, y, z = pos[..., 0], pos[..., 1], pos[..., 2]
    X0 = G('x_meio')
    with np.errstate(invalid='ignore'):
        frente = ok & (y < G('y_frente')) & (nor[..., 1] < G('f_nor_frente')) & (x > G('x_frente_min')) & (x < G('x_frente_max'))
        br = frente & expr_cor(CB, h, s, v)
        # olhos: brancos na metade de cima da frente, dos dois lados do meio
        zz = z[br]; xx = x[br]
        r = {'caixa_min_ref': [round(V(k, float(a)), 3) for k, a in zip('xyz', np.nanmin(pos[ok], 0))],
             'caixa_max_ref': [round(V(k, float(a)), 3) for k, a in zip('xyz', np.nanmax(pos[ok], 0))]}
        if len(zz) > 50:
            zmed = np.median(zz)
            sup = zz > zmed - 0.25 * (np.nanmax(z[ok]) - np.nanmin(z[ok]))
            if sup.any():
                r['brancos_z_ref (olhos?)'] = [round(V('z', float(np.percentile(zz[sup], 2))), 3), round(V('z', float(np.percentile(zz[sup], 98))), 3)]
        cand = frente & expr_cor(CBOCA, h, s, v, branco=expr_cor(CB, h, s, v))
        cz = z[cand]
        if len(cz) > 30:
            r['cor_boca_z_ref (boca + o que mais casar)'] = [round(V('z', float(np.percentile(cz, 2))), 3), round(V('z', float(np.percentile(cz, 98))), 3)]
        # queixo: mesmo critério do casca.py
        P = pos[ok & (vis > 0.02)]; P = P[(P[:, 0] > G('x_queixo_min')) & (P[:, 0] < G('x_queixo_max'))]
        passo = G('d_queixo_passo'); zs = np.arange(G('z_queixo_ini'), G('z_queixo_fim'), passo); my = []
        for zq in zs:
            mm = (P[:, 2] >= zq) & (P[:, 2] < zq + passo); my.append(P[mm, 1].min() if mm.any() else 9)
        my = np.array(my); t_ = np.nonzero(my < 9)[0]; ach = np.nonzero(my < my[t_[0]] - G('d_queixo_salto'))[0] if len(t_) else []
        r['queixo_z_ref'] = round(V('z', float(zs[ach[0]])), 3) if len(ach) else 'NÃO ACHADO (use casca.queixo_z no config)'
    rel['cabecas'][n] = r
    print('MEDIR', n, json.dumps(r, ensure_ascii=False))
print('CONFIG (unidades do geo_ref): olho z', G.v['z_olho_min'], '-', G.v['z_olho_max'], '| boca z', G.v['z_boca_min'], '-', G.v['z_boca_max'],
      '| barba z_max', G.v.get('z_barba_max'), '| queixo busca z', G.v['z_queixo_ini'], '-', G.v['z_queixo_fim'])
# cores dominantes da molde
mo = CFG['molde']; d = load(mo); ok = (d['tri'] >= 0) & (d['vis'].astype(np.float32) > 0.05)
col = d['col'].astype(np.float32); X = col[ok]; rng = np.random.default_rng(0)
Sm = X[rng.choice(len(X), min(60000, len(X)), replace=False)]
K = 12; C = Sm[rng.choice(len(Sm), K, replace=False)]
for it in range(30):
    l = ((Sm[:, None] - C[None]) ** 2).sum(-1).argmin(1)
    C = np.array([Sm[l == k].mean(0) if (l == k).any() else C[k] for k in range(K)])
cnt = np.bincount(l, minlength=K); hh, ss, vv = hsv(C[None])
print('CORES da molde', mo, '(hex, texels, h s v):')
cores = []
for k in np.argsort(-cnt):
    hexs = '#%02X%02X%02X' % tuple((C[k] * 255).astype(int))
    cores.append([hexs, int(cnt[k]), round(float(hh[0, k]), 1), round(float(ss[0, k]), 3), round(float(vv[0, k]), 3)])
    print('  ', *cores[-1])
rel['cores_molde'] = cores
Lc = classe_cor(col); img = MAPA_RGB[np.clip(Lc, 0, NC - 1)]; img[~(d['tri'] >= 0)] = 0
salvar(img, S + '/dat/medir_cores_' + mo + '.png')
json.dump(rel, open(S + '/dat/medir.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('MEDIR ok ->', S + '/dat/medir.json', S + '/dat/medir_cores_' + mo + '.png')
