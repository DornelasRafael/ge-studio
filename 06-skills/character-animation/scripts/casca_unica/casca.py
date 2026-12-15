# Casca única v2: casca INTEIRA da doadora (sem mexer em nenhum vértice dela); de cada cabeça só o remendo do rosto,
# deformado de leve e de forma suave (bi-harmônica) para que a faixa da borda caia EXATAMENTE na pele da doadora.
# A doadora só perde as faces que ficam cobertas pelo remendo (testado no raio a partir do centro da cabeça).
# Caminhos, classes e números de posição vêm do config
# (seção "casca" e "geo"); a barba entra no remendo só perto do meio (d_barba_remendo_x), o resto fica na casca.
# uso: blender -b --factory-startup --python casca.py -- <config.json> [Nome1 Nome2 ...] [k=v]
#   k=v (opcional, por cima do config): yf zb marg bw e0 dl hmax its feat sin dmax rf nok hin proj mc fs dlu hb rs zq bx
import bmesh, time, shutil, math
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
DOA, OUT = CFG['doadora'], CASCA_DIR
alvos = [x for x in ARGS if '=' not in x] or [DOA] + [x for x in NOMES if x != DOA]
_CC = CFG.get('casca', {})
kv = {k: str(v) for k, v in _CC.get('params', {}).items()}
kv.update(dict(x.split('=') for x in ARGS if '=' in x))
V3 = PINT
os.makedirs(SCR + '/v2', exist_ok=True)
def gk(chave, geo):   # valor da linha de comando/config (já na escala deste personagem) ou o geo do config
    return float(kv[chave]) if chave in kv else GEO(geo)
RES = GEO('d_res_mascara'); X0, Z0 = GEO('x_mascara0'), GEO('z_mascara0'); NX, NZ = int(GEO('n_mascara_nx')), int(GEO('n_mascara_nz'))
XM = GEO('x_meio')
YF = gk('yf', 'y_yf'); ZB = gk('zb', 'd_zb'); MARG = int(kv.get('marg', 6))
BW = gk('bw', 'd_bw')      # faixa da borda que fica colada na pele da doadora
E0 = gk('e0', 'd_e0')      # o remendo fica este tanto acima da doadora no fim da faixa (0 na borda)
DL = gk('dl', 'd_dl')      # a doadora fica embaixo do remendo só até esta distância da borda
HMAX = gk('hmax', 'd_hmax'); ITS = int(kv.get('its', 6000)); FEAT = float(kv.get('feat', 1.0)); SIN = gk('sin', 'd_sin'); DMAX = gk('dmax', 'd_dmax'); RF = gk('rf', 'd_rf'); NOK = float(kv.get('nok', 0.6)); HIN = gk('hin', 'd_hin'); PROJ = kv.get('proj', 'radial'); FB = int(kv.get('fb', 0)); MC_ = int(kv.get('mc', 14)); FS = gk('fs', 'd_fs'); DLU = gk('dlu', 'd_dlu'); HB = gk('hb', 'd_hb'); RS = gk('rs', 'd_rs')
C0 = Vector(GEO('p_c0'))
SB = GEO('d_sb')   # distância da borda do remendo acima da qual a doadora conta como coberta
FNOR = float(kv.get('fnor', GEO('f_nor_mascara')))   # normal da máscara do rosto (só o que olha para a frente)
BARBA_REM = bool(_CC.get('barba_no_remendo', False)) and tem('barba')
BX = gk('bx', 'd_barba_remendo_x') if BARBA_REM else 0.0   # meia largura (em x, a partir do meio) da barba que vai no remendo
BZ = GEO('z_barba_remendo_min', None) if BARBA_REM else None   # (opcional) barba abaixo deste z fica na casca
os.makedirs(OUT, exist_ok=True)

def ero(m, k): return ~dilata(~m, k)
def encher(m):
    fora = np.zeros_like(m); fora[0, :] = ~m[0, :]; fora[-1, :] = ~m[-1, :]; fora[:, 0] = ~m[:, 0]; fora[:, -1] = ~m[:, -1]
    while True:
        n = dilata(fora, 1) & ~m
        if (n == fora).all(): break
        fora = n
    return ~fora
def queixo(n):
    # z do queixo: primeira altura (de baixo para cima) em que a frente do rosto passa d_queixo_salto à frente do pescoço
    if 'zq' in kv: return float(kv['zq'])
    fixo = (_CC.get('queixo_z') or {}).get(n)
    if fixo is not None: return GEO.conv('z', fixo)
    r = np.load(S + '/dat/rot_' + n.lower() + '.npz'); L = r['L']; vis = r['vis'].astype(np.float32); pos = load(n)['pos']
    P = pos[(L >= 0) & (vis > 0.02)]; P = P[(P[:, 0] > GEO('x_queixo_min')) & (P[:, 0] < GEO('x_queixo_max'))]
    passo = GEO('d_queixo_passo')
    zs = np.arange(GEO('z_queixo_ini'), GEO('z_queixo_fim'), passo); my = []
    for z in zs:
        m = (P[:, 2] >= z) & (P[:, 2] < z + passo); my.append(P[m, 1].min() if m.any() else 9)
    my = np.array(my); tem_ = np.nonzero(my < 9)[0]
    assert len(tem_), '%s: nenhuma superfície na faixa do queixo (z_queixo_ini/fim, x_queixo_*)' % n
    base = my[tem_[0]]   # na cabeça de referência a primeira altura sempre tinha superfície
    ach = np.nonzero(my < base - GEO('d_queixo_salto'))[0]
    assert len(ach), ('%s: não achei o queixo entre z %.3f e %.3f (pescoço/ombro na malha? barba?). '
                      'Ponha "queixo_z": {"%s": <z na escala do geo_ref>} na seção casca do config, ou zq=<z> na linha de comando; veja o medir.py'
                      % (n, zs[0], zs[-1], n))
    return float(zs[ach[0]])
def mascara(n, zc):
    r = np.load(S + '/dat/rot_' + n.lower() + '.npz'); L = r['L']; vis = r['vis'].astype(np.float32); d = load(n)
    pos = d['pos']; nor = d['nor'].astype(np.float32)
    cl = np.isin(L, ROSTO)
    if BARBA_REM:
        # barba do meio do rosto (bigode, em volta da boca, queixo) entra no remendo; as laterais ficam na casca da doadora
        with np.errstate(invalid='ignore'):
            bm_ = (L == BARBA) & (np.abs(pos[..., 0] - XM) < BX)
            if BZ is not None: bm_ &= pos[..., 2] > BZ
        cl |= bm_
    with np.errstate(invalid='ignore'):
        sel = cl & (vis > 0.02) & (nor[..., 1] < FNOR) & (pos[..., 1] < YF) & (pos[..., 2] > zc)
    P = pos[sel]; ix = ((P[:, 0] - X0) / RES).astype(int); iz = ((P[:, 2] - Z0) / RES).astype(int)
    m = np.zeros((NZ, NX), bool); m[np.clip(iz, 0, NZ - 1), np.clip(ix, 0, NX - 1)] = True
    return encher(ero(dilata(m, 2), 2))
def dentro(m, C):
    ix = ((C[:, 0] - X0) / RES).astype(int); iz = ((C[:, 2] - Z0) / RES).astype(int)
    ok = (ix >= 0) & (ix < NX) & (iz >= 0) & (iz < NZ)
    out = np.zeros(len(C), bool); out[ok] = m[iz[ok], ix[ok]]; return out
def material(o, nome, png):
    m = o.data.materials[0].copy(); m.name = nome; o.data.materials[0] = m
    im = bpy.data.images.load(png, check_existing=True)
    for nd in m.node_tree.nodes:
        if nd.type == 'TEX_IMAGE': nd.image = im
    return im
def grupos(P):
    k = np.round(np.asarray(P) / 1e-6).astype(np.int64)
    _, g = np.unique(k, axis=0, return_inverse=True); return g.ravel()
def media_grupo(g, A, ng=None):
    ng = ng or g.max() + 1; sh = (ng,) + A.shape[1:]
    s = np.zeros(sh); c = np.zeros(ng); np.add.at(s, g, A); np.add.at(c, g, 1)
    return s / np.maximum(c, 1).reshape((-1,) + (1,) * (A.ndim - 1))
def apagar(o, manter):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    corte = []
    for v in bm.verts:
        fk = [bool(manter[f.index]) for f in v.link_faces]
        if any(fk) and not all(fk): corte.append(v.co.copy())
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not manter[f.index]], context='FACES')
    bm.to_mesh(o.data); bm.free(); return corte
def raio(bvh, p, hmax, dirv=None):
    # ponto da superfície na reta que passa pelo centro da cabeça e por p, o mais perto de p (para fora ou para dentro)
    d = (p - C0) if dirv is None else dirv.copy(); d.normalize(); best = None
    for s in (1, -1):
        h, n, fi, dist = bvh.ray_cast(p - d * s * 1e-7, d * s, hmax)
        if h is not None and (best is None or dist < best[3]): best = (h, n, fi, dist)
    return best
def vnorm(me):
    nv = len(me.vertices); vn = np.empty(nv * 3, np.float32); me.vertex_normals.foreach_get('vector', vn); return vn.reshape(-1, 3).astype(np.float64)
def cnorm(me):
    nl = len(me.loops); cn = np.empty(nl * 3, np.float32); me.corner_normals.foreach_get('vector', cn); return cn.reshape(-1, 3).astype(np.float64)
def girar(v, a_, b_):
    # gira v pela rotação que leva a_ em b_ (Rodrigues, por linha)
    k = np.cross(a_, b_); s = np.linalg.norm(k, axis=1, keepdims=True); c = (a_ * b_).sum(1, keepdims=True)
    k = k / np.maximum(s, 1e-12)
    return v * c + np.cross(k, v) * s + k * (k * v).sum(1, keepdims=True) * (1 - c)

def biharm(ng, E, fixo, val, its):
    # minimiza |L u|^2 (L = grau - vizinhos) com u fixo nos grupos 'fixo'
    deg = np.bincount(E[:, 0], minlength=ng) + np.bincount(E[:, 1], minlength=ng)
    def L(x):
        out = deg[:, None] * x
        for k in range(3):
            out[:, k] -= np.bincount(E[:, 0], weights=x[E[:, 1], k], minlength=ng) + np.bincount(E[:, 1], weights=x[E[:, 0], k], minlength=ng)
        return out
    f = ~fixo
    def A(xf):
        x = np.zeros((ng, 3)); x[f] = xf; return L(L(x))[f]
    xc = np.zeros((ng, 3)); xc[fixo] = val[fixo]
    b = -L(L(xc))[f]
    x = np.zeros_like(b); r = b - A(x); p = r.copy(); rr = (r * r).sum(0); r0 = np.sqrt(rr.sum())
    for it in range(its):
        Ap = A(p); al = rr / np.maximum((p * Ap).sum(0), 1e-30); x += p * al; r -= Ap * al
        rn = (r * r).sum(0)
        if np.sqrt(rn.sum()) < 1e-7 * r0: break
        p = r + p * (rn / np.maximum(rr, 1e-30)); rr = rn
    print('   CG', it, 'resíduo rel %.2e' % (np.sqrt(rn.sum()) / max(r0, 1e-30)))
    out = xc.copy(); out[f] = x; return out

t0 = time.time()
for x in list(bpy.data.objects): bpy.data.objects.remove(x, do_unlink=True)
zD = queixo(DOA)
print('QUEIXO', DOA, round(zD, 4))
shutil.copyfile(V3 + '/Head_' + DOA + '_pintada.png', OUT + '/Casca_' + DOA + '.png')
for T in alvos:
    t1 = time.time()
    oD = carregar(DOA); oD.data = oD.data.copy()
    material(oD, 'Casca_' + DOA, OUT + '/Casca_' + DOA + '.png')
    if T != DOA:
        zT = queixo(T); zc = min(zT, zD) - GEO('d_queixo_folga')
        MT = mascara(T, zc - ZB); MD = mascara(DOA, zc - ZB); M = MT & MD; MB = ero(M, 2); ME = ero(M, MARG)
        labD, visD, CDc = info_faces(oD.data, DOA); PD, FD = malha(oD.data)
        bvhS, idxS = bvh_faces(PD, FD, ~(np.isin(labD, CASCA) & (visD > 0.02)) & ~np.isin(labD, [OLHO, BOCA]))   # pele da doadora (vista ou escondida)
        bvhA, idxA = bvh_faces(PD, FD, ~np.isin(labD, [OLHO, BOCA]))   # tudo da doadora (inclusive cabelo)
        # normal suave da doadora (média por vértice soldado)
        cnD = cnorm(oD.data); lvD = np.empty(len(oD.data.loops), np.int32); oD.data.loops.foreach_get('vertex_index', lvD)
        gD = grupos(PD); vnD = media_grupo(gD, media_grupo(lvD, cnD, len(PD)))[gD]; vnD /= np.maximum(np.linalg.norm(vnD, axis=1, keepdims=True), 1e-9)
        # ---- remendo
        shutil.copyfile(V3 + '/Head_' + T + '_pintada.png', OUT + '/Head_' + T + '_rosto.png')
        oT = carregar(T); oT.data = oT.data.copy(); material(oT, 'Rosto_' + T, OUT + '/Head_' + T + '_rosto.png')
        labT, visT, CT = info_faces(oT.data, T)
        cav = (visT <= 0.02) & (CT[:, 0] > GEO('x_cav_min')) & (CT[:, 0] < GEO('x_cav_max')) & (CT[:, 2] < GEO('z_cav_max')) & (CT[:, 1] < GEO('y_cav_max')) & (CT[:, 2] > zc)
        rem = (dentro(M, CT) & (CT[:, 1] < YF) & (CT[:, 2] > zc - ZB)) | (cav & dentro(M, CT))
        rem &= ~(np.isin(labT, CASCA) & (visT > 0.02) & ~dentro(MB, CT))
        ZCR = GEO('z_cabelo_remendo_max', None)   # (opcional) acima deste z o cabelo da cabeça nunca entra no remendo: na testa fica o da doadora
        if ZCR is not None: rem &= ~(np.isin(labT, CASCA) & (visT > 0.02) & (CT[:, 2] > ZCR))
        # traços da doadora (olho/sobrancelha/boca visíveis) fora do miolo apagado: o remendo cresce até cobri-los
        fdo = np.isin(labD, TRACOS) & (visD > 0.02) & (CDc[:, 1] < YF) & ~(dentro(ME, CDc) & (CDc[:, 2] > zc + GEO('d_queixo_dentro')))
        if fdo.any():
            kf = KDTree(int(fdo.sum()))
            for i, c in enumerate(CDc[fdo]): kf.insert(Vector(c), i)
            kf.balance()
            perto = np.array([kf.find(Vector(c))[2] < RF for c in CT]) & (CT[:, 1] < YF) & ~(np.isin(labT, CASCA) & (visT > 0.02))
            print(T, 'traços da doadora fora do miolo', int(fdo.sum()), '-> faces a mais no remendo', int((perto & ~rem).sum()))
            rem |= perto
        # traço do rosto (olho/sobrancelha/boca) por vértice, para medir quanto os traços se mexem
        PT0, FT0 = malha(oT.data); featv = np.zeros(len(PT0), bool)
        for i in np.nonzero(rem & np.isin(labT, TRACOS))[0]: featv[FT0[i]] = True
        oT.data.attributes.new('traco', 'BOOLEAN', 'POINT').data.foreach_set('value', featv)
        corte = apagar(oT, rem)
        me = oT.data; P, F = malha(me); n = len(P)
        tr = np.zeros(n, bool); me.attributes['traco'].data.foreach_get('value', tr)
        kc = KDTree(len(corte))
        for i, c in enumerate(corte): kc.insert(c, i)
        kc.balance()
        borda = np.array([kc.find(Vector(p))[2] < 1e-7 for p in P])
        np.save(SCR + '/corte_' + T.lower() + '.npy', P[borda & (P[:, 1] < YF)])
        kb = KDTree(int(borda.sum()))
        for i, p in enumerate(P[borda]): kb.insert(Vector(p), i)
        kb.balance()
        s = np.array([kb.find(Vector(p))[2] for p in P])
        # faixa da borda: alvo = ponto da pele da doadora na mesma reta radial, um tiquinho para fora
        g = grupos(P); ng = g.max() + 1
        alvo = np.zeros((n, 3)); tem = np.zeros(n, bool); nband = np.zeros((n, 3)); mot = np.full(n, -1)
        VT = media_grupo(g, vnorm(me))[g]; VT /= np.maximum(np.linalg.norm(VT, axis=1, keepdims=True), 1e-9)
        for i in np.nonzero(s < BW)[0]:
            ix = idxS
            r = raio(bvhS, Vector(P[i]), DMAX, None if PROJ == 'radial' else Vector(VT[i]))
            mot[i] = 1 if r is None else 0
            if r is not None and r[1].dot(Vector(VT[i])) < NOK: r = None; mot[i] = 2     # bateu em outra parte (orelha, verso)
            if r is None and s[i] < HB:
                # junto da linha do cabelo a doadora não tem pele: a borda encosta na raiz do cabelo dela
                r = raio(bvhA, Vector(P[i]), DMAX); ix = idxA
                if r is not None and r[1].dot(Vector(VT[i])) < 0.0: r = None
                if r is not None: mot[i] = 3
            if r is None: continue
            h, nf, fi, dist = r; f = FD[ix[fi]]
            bc = np.linalg.lstsq(np.array([PD[f[0]] - PD[f[2]], PD[f[1]] - PD[f[2]]]).T, np.array(h) - PD[f[2]], rcond=None)[0]
            nn =vnD[f[0]] * bc[0] + vnD[f[1]] * bc[1] + vnD[f[2]] * (1 - bc[0] - bc[1]); nn /= max(np.linalg.norm(nn), 1e-9)
            t = min(s[i] / BW, 1); e = E0 * t * t * (3 - 2 * t)
            alvo[i] = np.array(h) + nn * e - P[i]; tem[i] = True; nband[i] = nn
        cg = np.zeros(ng); np.add.at(cg, g, tem)
        fixo = cg > 0
        val = np.zeros((ng, 3)); np.add.at(val, g, alvo); val /= np.maximum(cg, 1)[:, None]
        np.savez(SCR + '/v2/diag_' + T.lower() + '.npz', P=P, s=s, tem=tem, alvo=alvo, tr=tr, borda=borda, lab=np.array([0]))
        ub = np.linalg.norm(val[fixo], axis=1)
        print(T, 'deslocamento da faixa: p50 %.4f p90 %.4f p99 %.4f máx %.4f' % tuple(np.percentile(ub, [50, 90, 99, 100])))
        # miolo preso (u = 0): traços do rosto e tudo a mais de SIN da borda -> a transição fica num anel
        Sg = media_grupo(g, s); ft = (Sg > SIN) & ~fixo
        if FEAT > 0: tg = np.zeros(ng, bool); np.logical_or.at(tg, g, tr); tg &= ~(fixo & (Sg < FS)); ft |= tg; fixo &= ~tg   # traço colado na borda ainda encosta na doadora
        val[ft] = 0; fixo = fixo | ft
        E = []
        for f in F:
            for j in range(len(f)): E.append((f[j], f[(j + 1) % len(f)]))
        E = g[np.array(E)]; E = np.sort(E, 1); E = np.unique(E[E[:, 0] != E[:, 1]], axis=0)
        u = biharm(ng, E, fixo, val, ITS)
        # pedaços soltos (sem nenhum ponto preso): andam junto com os vizinhos mais próximos já resolvidos
        comp = np.arange(ng)
        for _ in range(5000):
            c2 = comp.copy(); np.minimum.at(c2, E[:, 0], comp[E[:, 1]]); np.minimum.at(c2, E[:, 1], comp[E[:, 0]])
            if (c2 == comp).all(): break
            comp = c2
        comp_fixo = np.zeros(ng, bool); comp_fixo[np.unique(comp[fixo])] = True; ok = comp_fixo[comp]
        Pg = media_grupo(g, P)
        if (~ok).any():
            kt = KDTree(int(ok.sum())); idk = np.nonzero(ok)[0]
            for i, j in enumerate(idk): kt.insert(Vector(Pg[j]), i)
            kt.balance()
            for j in np.nonzero(~ok)[0]:
                nb = kt.find_n(Vector(Pg[j]), 8); u[j] = np.mean([u[idk[k]] for _, k, _ in nb], 0)
        U = u[g]; P2 = P + U
        mov_tr = np.linalg.norm(U[tr], axis=1) if tr.any() else np.zeros(1)
        print(T, 'faixa presa', int(fixo.sum()), 'de', ng, '| desloc. dos traços: média %.4f máx %.4f' % (mov_tr.mean(), mov_tr.max()),
              '| máx geral %.4f' % np.linalg.norm(U, axis=1).max())
        # normais: as do Meshy giradas pela deformação; na faixa da borda, a normal da doadora
        vn0 = media_grupo(g, vnorm(me))[g]; cn0 = cnorm(me)
        fn0 = np.empty(len(me.polygons) * 3, np.float32); me.polygons.foreach_get('normal', fn0)
        me.vertices.foreach_set('co', P2.astype(np.float32).ravel()); me.update()
        fn1 = np.empty(len(me.polygons) * 3, np.float32); me.polygons.foreach_get('normal', fn1)
        vira = (fn0.reshape(-1, 3) * fn1.reshape(-1, 3)).sum(1) < 0.2
        print(T, 'faces do remendo que viraram/dobraram', int(vira.sum()))
        vn1 = media_grupo(g, vnorm(me))[g]
        for V_ in (vn0, vn1): V_ /= np.maximum(np.linalg.norm(V_, axis=1, keepdims=True), 1e-9)
        lv = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', lv)
        cn1 = girar(cn0, vn0[lv], vn1[lv])
        nbg = media_grupo(g, nband)[g]; nbg_ok = np.linalg.norm(nbg, axis=1) > 0.5
        wb = np.clip(1 - s / BW, 0, 1); wb = wb * wb * (3 - 2 * wb); wb[~nbg_ok] = 0
        nbg = nbg / np.maximum(np.linalg.norm(nbg, axis=1, keepdims=True), 1e-9)
        cn1 = cn1 * (1 - wb[lv, None]) + nbg[lv] * wb[lv, None]
        cn1 /= np.maximum(np.linalg.norm(cn1, axis=1, keepdims=True), 1e-9)
        me.normals_split_custom_set([tuple(x) for x in cn1.tolist()])
        # ---- doadora: sai o que o remendo cobre (exceto uma tirinha junto da borda, que fica por baixo)
        bvhP = BVHTree.FromPolygons([tuple(p) for p in P2], F)
        kb2 = KDTree(int(borda.sum()))
        for i, p in enumerate(P2[borda]): kb2.insert(Vector(p), i)
        kb2.balance()
        solta = borda & ~(cg[g] > 0)   # vértices da borda sem alvo na doadora
        kbU = KDTree(max(int(solta.sum()), 1))
        for i, p in enumerate(P2[solta]): kbU.insert(Vector(p), i)
        kbU.balance()
        print(T, 'vértices da borda sem encostar na doadora', int(solta.sum()), 'de', int(borda.sum()), '| sem pele na reta', int((solta & (mot == 1)).sum()), '| normal diferente', int((solta & (mot == 2)).sum()), '| traço preso', int((solta & (mot == 0)).sum()), '| no alto', int((solta & (P[:, 2] > GEO('z_alto'))).sum()))
        # coberto = o remendo passa por fora dele na reta radial; ou ele está na frente do remendo, dentro da área do rosto
        cob = np.zeros(len(PD), bool); cobA = np.zeros(len(PD), bool); naM = dentro(M, PD) & (PD[:, 2] > zc - ZB); regra = np.zeros(len(PD), int); dmin = np.zeros(len(PD))
        naF = np.zeros(len(PD), bool)
        for i in np.nonzero(fdo)[0]: naM[FD[i]] = True; naF[FD[i]] = True
        for i in np.nonzero(PD[:, 1] < YF + GEO('d_yf_folga'))[0]:
            p = Vector(PD[i]); d = p - C0; d.normalize()
            for sg in (1, -1):
                h, nf, fi, dist = bvhP.ray_cast(p - d * sg * 1e-7, d * sg, HMAX)
                if h is None or nf.dot(d) <= 0.2: continue
                sb = kb2.find(h)[2]
                if sb > SB and naF[i]: cob[i] = True; regra[i] = 3
                if DLU > 0 and solta.any() and kbU.find(h)[2] < DLU: sb = 0.0   # borda que não encostou na doadora: a doadora fica por baixo
                if sb > SB: cobA[i] = True
                if sb > DL and (sg == 1 or naM[i] or dist < HIN):
                    cob[i] = True; regra[i] = 1 if sg == 1 else 2; dmin[i] = dist
        # miolo do rosto: sai em qualquer profundidade (boca aberta), desde que o remendo esteja na mesma reta
        MC = ero(M, MC_)   # centro do rosto (longe da borda): sai sempre; perto da borda só se o remendo estiver na mesma reta
        apg1 = dentro(ME, CDc) & (CDc[:, 2] > zc + GEO('d_queixo_dentro')) & (dentro(MC, CDc) | np.array([all(cobA[v] for v in f) for f in FD]))
        apg = (np.array([all(cob[v] for v in f) for f in FD]) | apg1) & (CDc[:, 1] < YF) & ~(np.isin(labD, CASCA) & (visD > 0.02))
        np.savez(SCR + '/v2/apg_' + T.lower() + '.npz', apg=apg, apg1=apg1, cobf=np.array([all(cob[v] for v in f) for f in FD]), regra=regra, dmin=dmin)
        # o que sobra de olho/sobrancelha/boca da doadora fora do remendo (deveria ser zero)
        sobra = np.isin(labD, TRACOS) & (visD > 0.02) & ~apg & (CDc[:, 1] < YF)
        print(T, 'faces da doadora apagadas', int(apg.sum()), '| traços da doadora que sobraram', int(sobra.sum()))
        np.save(SCR + '/v2/sobra_' + T.lower() + '.npy', CDc[sobra])
        # sobras de olho/sobrancelha/boca da doadora que o remendo não cobre (têmporas): essas faces e as vizinhas passam a
        # usar um ponto de pele da própria textura da casca (só nas outras cabeças; a malha não muda)
        if sobra.any():
            ks = KDTree(int(sobra.sum()))
            for i, c in enumerate(CDc[sobra]): ks.insert(Vector(c), i)
            ks.balance()
            ds = np.array([ks.find(Vector(c))[2] for c in CDc])
            alvo_uv = (ds < RS) & ~apg & ~(np.isin(labD, CASCA) & (visD > 0.02))
            fonte = (labD == PELE) & (visD > 0.05) & ~apg & (ds > RS * 1.5)
            kp = KDTree(int(fonte.sum())); idf = np.nonzero(fonte)[0]
            for i, j in enumerate(idf): kp.insert(Vector(CDc[j]), i)
            kp.balance()
            uvl = oD.data.uv_layers.active.data; meD = oD.data
            uv = np.empty(len(uvl) * 2, np.float32); uvl.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
            for fi in np.nonzero(alvo_uv)[0]:
                _, k, _ = kp.find(Vector(CDc[fi])); src = meD.polygons[int(idf[k])]
                c = uv[src.loop_start:src.loop_start + src.loop_total].mean(0)
                pg = meD.polygons[int(fi)]; uv[pg.loop_start:pg.loop_start + pg.loop_total] = c
            uvl.foreach_set('uv', uv.ravel())
            print(T, 'faces da doadora com sobra de traço pintadas de pele (UV num ponto de pele)', int(alvo_uv.sum()))
        apagar(oD, ~apg)
        for o in (oD, oT): o.select_set(True)
        bpy.context.view_layer.objects.active = oD
        with bpy.context.temp_override(active_object=oD, selected_editable_objects=[oD, oT], object=oD):
            bpy.ops.object.join()
    alvo = oD
    alvo.name = 'Head_' + T; alvo.data.name = 'Head_' + T + '_malha'
    if 'traco' in alvo.data.attributes: alvo.data.attributes.remove(alvo.data.attributes['traco'])
    for x in list(bpy.data.objects):
        if x is not alvo: bpy.data.objects.remove(x, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    for m in list(bpy.data.materials):
        if m.users == 0: bpy.data.materials.remove(m)
    for im in list(bpy.data.images):
        if im.users == 0 and im.source == 'FILE': bpy.data.images.remove(im)
    for m in alvo.data.materials:
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE' and nd.image: nd.image.filepath = '//' + nd.image.name
    dst = OUT + '/pintar_' + T.lower() + '.blend'
    bpy.ops.wm.save_as_mainfile(filepath=dst, relative_remap=False)
    print('CASCA', T, len(alvo.data.vertices), 'vért', len(alvo.data.polygons), 'faces', [m.name for m in alvo.data.materials],
          [im.filepath for im in bpy.data.images if im.users], round(time.time() - t1, 1))
    for x in list(bpy.data.objects): bpy.data.objects.remove(x, do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.users == 0: bpy.data.meshes.remove(m)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
for f in os.listdir(OUT):
    if f.endswith('.blend1'): os.remove(os.path.join(OUT, f))
print('FIM', round(time.time() - t0, 1))
