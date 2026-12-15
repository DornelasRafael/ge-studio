"""Fluxo modular (corpo + mão isolada + cabeças por expressão), no Blender sem janela.

Uso (Blender 5.x):
  blender -b --python modular.py -- montar --corpo corpo.glb --mao mao.glb --cabecas Neutra=a.glb,Surpresa=b.glb --saida montagem.blend
        [--pescoco Z] [--pulso X] [--previa pasta] [--tenis-liso]
  blender -b --python modular.py -- rig --entrada montagem.blend --saida rig.blend --glb rig.glb [--previa pasta]

montar (ETAPA 2):
  - corpo: tira a cabeça (tudo acima do pescoço, menos o azul do capuz) e as mãos (pele além do punho), em cortes limpos
    pela cor da textura; ilhas soltas pequenas são apagadas.
  - mão (gerada sozinha: dedos para cima, palma para a câmera, polegar à esquerda da imagem = mão esquerda):
    gira para a pose T (dedos para fora, palma para baixo, polegar para a frente), escala pelo tamanho da mão
    original e encaixa 3 cm dentro do punho. Mao_L é a gerada, e Mao_R é o espelho em X.
  - cabeças: a primeira (Neutra) é encaixada na cabeça original do corpo (ICP com escala, aparando os piores 30%);
    as outras são encaixadas na Neutra, para a troca não "pular". Ficam na coleção Heads_Expressions.
rig (ETAPA 3): ver função rig().
brinquedo (padrão depois do rig): braço e perna rígidos encaixados em bolas (ombro, cotovelo, joelho), ver função brinquedo().
  blender -b --python modular.py -- brinquedo --entrada rig.blend --saida rig_brinquedo.blend [--teste] [--glb x.glb] [--previa pasta]
"""
import bpy, bmesh, sys, os, math, json
import numpy as np
import mathutils
from mathutils.kdtree import KDTree

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []


def arg(nome, padrao=None):
    if nome in ARGV:
        return ARGV[ARGV.index(nome) + 1]
    return padrao


# ---------------------------------------------------------------- utilidades
def importar(caminho, nome):
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=caminho)
    novos = [o for o in bpy.data.objects if o not in antes]
    malhas = [o for o in novos if o.type == 'MESH']
    o = malhas[0]
    # aplica a transformação do glTF (vértices em coordenadas do mundo) e solta dos vazios
    mw = o.matrix_world.copy()
    o.parent = None
    o.data.transform(mw)
    o.matrix_world = mathutils.Matrix.Identity(4)
    for x in novos:
        if x is not o:
            bpy.data.objects.remove(x, do_unlink=True)
    o.name = nome
    o.data.name = nome
    return o


PYLIBS = r'C:/GE_Studio/05-ferramentas/blender-pylibs'  # xatlas, pymeshlab (pip --target, Python 3.13 do Blender)


def libs_extras():
    if PYLIBS not in sys.path:
        sys.path.insert(0, PYLIBS)


def _uma_textura(o):
    """Trava: as fases de pintura trocam TODOS os nós de imagem; com mapas extras (normal, rugosidade) a cor iria parar no lugar deles."""
    imgs = [n for n in o.active_material.node_tree.nodes if n.type == 'TEX_IMAGE']
    assert len(imgs) == 1, ('%s tem %d nós de imagem (%s): só a cor é suportada; ligue só o Base Color ou adapte'
                            % (o.name, len(imgs), [n.image.name if n.image else None for n in imgs]))


def textura(o):
    for n in o.active_material.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image:
            return n.image
    return None


def cores_vertices(o):
    me = o.data
    img = textura(o)
    W, H = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(H, W, 4)
    uv = np.zeros(len(me.loops) * 2, dtype=np.float32)
    me.uv_layers.active.data.foreach_get('uv', uv)
    uv = uv.reshape(-1, 2)
    vi = np.zeros(len(me.loops), dtype=np.int64)
    me.loops.foreach_get('vertex_index', vi)
    xs = np.clip((uv[:, 0] % 1.0) * W, 0, W - 1).astype(int)
    ys = np.clip((uv[:, 1] % 1.0) * H, 0, H - 1).astype(int)
    cl = px[ys, xs, :3]
    col = np.zeros((len(me.vertices), 3), dtype=np.float32)
    col[vi] = cl
    return col


def eh_pele(C):
    # --pele-bmin: azul mínimo da pele (ex.: 0.3) para não confundir forro/detalhe laranja com pele
    bmin = float(arg('--pele-bmin') or 0)
    return (C[:, 0] > 0.6) & (C[:, 1] > 0.35) & (C[:, 1] < 0.75) & (C[:, 2] < 0.6) & (C[:, 0] - C[:, 2] > 0.2) & (C[:, 2] >= bmin)


def eh_azul(C):
    return (C[:, 2] > C[:, 0] + 0.15) & (C[:, 2] > 0.3)


def vertices(o):
    co = np.zeros(len(o.data.vertices) * 3, dtype=np.float64)
    o.data.vertices.foreach_get('co', co)
    return co.reshape(-1, 3)


def apagar_faces(o, apagar_face, ilha_min=40):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    fora = [f for f in bm.faces if apagar_face[f.index]]
    bmesh.ops.delete(bm, geom=fora, context='FACES')
    # ilhas pequenas que sobraram
    bm.faces.ensure_lookup_table()
    visto = set()
    remover = []
    for f in bm.faces:
        if f.index in visto:
            continue
        ilha = []
        pilha = [f]
        visto.add(f.index)
        while pilha:
            g = pilha.pop()
            ilha.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in visto:
                        visto.add(h.index)
                        pilha.append(h)
        if len(ilha) < ilha_min:
            remover += ilha
    if remover:
        bmesh.ops.delete(bm, geom=remover, context='FACES')
    soltos = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=soltos, context='VERTS')
    bm.to_mesh(o.data)
    bm.free()
    o.data.update()
    return len(fora), len(remover)


def ilhas_no_pescoco(o, cx, cy, raio, z_min, max_faces=150):
    """Apaga ilhas pequenas (pedaços soltos de gola/capuz) com o centro dentro do círculo do pescoço."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    visto, remover = set(), []
    for f in bm.faces:
        if f.index in visto:
            continue
        ilha, pilha = [], [f]
        visto.add(f.index)
        while pilha:
            g = pilha.pop()
            ilha.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in visto:
                        visto.add(h.index)
                        pilha.append(h)
        if len(ilha) > max_faces:
            continue
        P = np.array([v.co[:] for g in ilha for v in g.verts])
        c = P.mean(0)
        if P[:, 2].max() > z_min and math.hypot(c[0] - cx, c[1] - cy) < raio * 1.1:
            remover += ilha
    if remover:
        bmesh.ops.delete(bm, geom=remover, context='FACES')
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    bm.to_mesh(o.data)
    bm.free()
    o.data.update()
    return len(remover)


def umeyama(P, Q):
    mp, mq = P.mean(0), Q.mean(0)
    Pc, Qc = P - mp, Q - mq
    C = Qc.T @ Pc / len(P)
    U, D, Vt = np.linalg.svd(C)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    var = (Pc ** 2).sum() / len(P)
    s = np.trace(np.diag(D) @ S) / var
    t = mq - s * R @ mp
    return s, R, t


def icp_escala(fonte, alvo, s0, R0, t0, iters=40, manter=0.7, semente=7):
    rng = np.random.default_rng(semente)
    A = alvo if len(alvo) <= 20000 else alvo[rng.choice(len(alvo), 20000, replace=False)]
    kd = KDTree(len(A))
    for i, p in enumerate(A):
        kd.insert(p, i)
    kd.balance()
    F = fonte if len(fonte) <= 4000 else fonte[rng.choice(len(fonte), 4000, replace=False)]
    s, R, t = s0, R0, t0
    for _ in range(iters):
        X = (s * (R @ F.T)).T + t
        par = np.array([kd.find(x)[1] for x in X])
        d = np.linalg.norm(A[par] - X, axis=1)
        k = d <= np.quantile(d, manter)
        s, R, t = umeyama(F[k], A[par[k]])
    X = (s * (R @ F.T)).T + t
    d = np.array([kd.find(x)[2] for x in X])
    return s, R, t, float(np.median(d))


def matriz(s, R, t):
    M = mathutils.Matrix.Identity(4)
    for i in range(3):
        for j in range(3):
            M[i][j] = s * R[i, j]
        M[i][3] = t[i]
    return M


def colecao(nome):
    c = bpy.data.collections.get(nome) or bpy.data.collections.new(nome)
    if c.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(c)
    return c


def mover_para(o, col):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    col.objects.link(o)


def tenis_liso(o, z_limite):
    """Repinta de azul o amarelo dos tênis (logo) na textura: só nos triângulos abaixo de z_limite."""
    me = o.data
    img = textura(o)
    W, H = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(H, W, 4)
    V = vertices(o)
    uv = np.zeros(len(me.loops) * 2, dtype=np.float32)
    me.uv_layers.active.data.foreach_get('uv', uv)
    uv = uv.reshape(-1, 2)
    me.calc_loop_triangles()
    mask = np.zeros((H, W), bool)
    for t in me.loop_triangles:
        if max(V[i][2] for i in t.vertices) > z_limite:
            continue
        P = np.array([[uv[l][0] * W, uv[l][1] * H] for l in t.loops])
        x0, y0 = np.floor(P.min(0)).astype(int)
        x1, y1 = np.ceil(P.max(0)).astype(int)
        x0, y0 = max(x0, 0), max(y0, 0)
        x1, y1 = min(x1, W - 1), min(y1, H - 1)
        if x1 < x0 or y1 < y0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        a, b, c = P
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(d) < 1e-9:
            continue
        l1 = ((b[1] - c[1]) * (gx - c[0]) + (c[0] - b[0]) * (gy - c[1])) / d
        l2 = ((c[1] - a[1]) * (gx - c[0]) + (a[0] - c[0]) * (gy - c[1])) / d
        dentro = (l1 >= -0.02) & (l2 >= -0.02) & (l1 + l2 <= 1.02)
        mask[y0:y1 + 1, x0:x1 + 1] |= dentro
    r, g, b = px[..., 0], px[..., 1], px[..., 2]
    amarelo = mask & (r > 0.25) & (r - b > 0.12) & (g - b > 0.06)
    azul = mask & (b > r + 0.15) & (b > 0.3)
    if azul.sum() == 0 or amarelo.sum() == 0:
        return 0
    cor = np.median(px[azul][:, :3], axis=0)
    # pega também a borda do amarelo (3 pixels), sem invadir o branco
    borda = amarelo.copy()
    for _ in range(3):
        b2 = borda.copy()
        b2[1:] |= borda[:-1]; b2[:-1] |= borda[1:]; b2[:, 1:] |= borda[:, :-1]; b2[:, :-1] |= borda[:, 1:]
        borda = b2
    branco = (r > 0.7) & (g > 0.7) & (b > 0.7)
    borda &= mask & ~branco
    px[borda, :3] = cor
    img.pixels.foreach_set(px.ravel())
    img.pack()
    return int(borda.sum())


# ---------------------------------------------------------------- ETAPA 2
def montar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    corpo = importar(arg('--corpo'), 'Body')
    V = vertices(corpo)
    C = cores_vertices(corpo)
    pele = eh_pele(C)
    azul = eh_azul(C)

    # pescoço: fatia central (|x|<0.3) onde a pele é mais estreita, entre os ombros e o queixo
    zmin, zmax = V[:, 2].min(), V[:, 2].max()
    alt = zmax - zmin
    zc = arg('--pescoco')
    if zc is None:
        melhor = None
        for z in np.arange(zmin + 0.55 * alt, zmin + 0.75 * alt, alt * 0.006):
            m = (abs(V[:, 2] - z) < alt * 0.006) & (abs(V[:, 0]) < 0.16 * alt) & pele
            if m.sum() < 8:
                continue
            w = np.ptp(V[m, 0])
            if melhor is None or w < melhor[1]:
                melhor = (z, w)
        zc = melhor[0] + alt * 0.006
    zc = float(zc)

    # pulso: primeiro x (em |x|) onde a fatia do braço vira pele
    xs_pele = abs(V[pele, 0])
    xmax = abs(V[:, 0]).max()
    xp = arg('--pulso')
    if xp is None:
        for x in np.arange(0.5 * xmax, xmax, xmax * 0.01):
            m = abs(abs(V[:, 0]) - x) < xmax * 0.006
            if m.sum() > 10 and pele[m].mean() > 0.6:
                xp = x - xmax * 0.006
                break
    xp = float(xp)
    ponta = float(np.quantile(xs_pele[xs_pele > xp], 0.995))
    # centro do punho (lado +x e -x), logo antes do pulso
    punho = {}
    for lado in (1, -1):
        m = (V[:, 0] * lado > xp - 0.05 * xmax) & (V[:, 0] * lado < xp) & ~pele
        if m.sum() < 5:  # antebraço todo de pele (manga dobrada): usa a fatia logo antes do pulso
            m = (V[:, 0] * lado > xp - 0.02 * xmax) & (V[:, 0] * lado < xp)
        punho[lado] = V[m].mean(0)
        punho[lado][0] = lado * xp
    cabeca_original = V[(V[:, 2] > zc + 0.02 * alt)]
    if '--tenis-liso' in ARGV:
        print('TENIS pixels repintados', tenis_liso(corpo, zmin + 0.11 * alt))
    print('MEDIDAS pescoco %.3f pulso %.3f ponta %.3f punho %s' % (zc, xp, ponta, {k: v.round(3).tolist() for k, v in punho.items()}))

    # cortes por face (média dos vértices)
    me = corpo.data
    nf = len(me.polygons)
    fv = [p.vertices[:] for p in me.polygons]
    cz = np.array([V[list(f), 2].mean() for f in fv])
    cx = np.array([abs(V[list(f), 0]).mean() for f in fv])
    fpele = np.array([pele[list(f)].mean() > 0.5 for f in fv])
    fazul = np.array([azul[list(f)].mean() > 0.5 for f in fv])
    cab = (cz > zc) & ~(fazul & (cz < zc + 0.06 * alt))
    maos = (cx > xp) & fpele
    # restos dentro/em volta do pescoço (camiseta, pele, borda interna da gola): apareciam como um risco
    # atravessando o pescoço novo e furavam quando a cabeça girava
    anel = V[(abs(V[:, 2] - zc) < 0.006 * alt) & pele & (abs(V[:, 0]) < 0.1 * alt)]
    if len(anel) > 5:
        ncx, ncy = anel[:, 0].mean(), anel[:, 1].mean()
        raio = float(np.quantile(np.hypot(anel[:, 0] - ncx, anel[:, 1] - ncy), 0.9))
        if arg('--raio-pescoco'):  # força o raio (quando a pele do anel é só a frente do pescoço e o raio sai grande)
            ncx, ncy = (anel[:, 0].min() + anel[:, 0].max()) / 2, (anel[:, 1].min() + anel[:, 1].max()) / 2
            raio = float(arg('--raio-pescoco'))
        print('PESCOCO centro %.3f %.3f' % (ncx, ncy))
        fx =np.array([V[list(f), 0].mean() for f in fv])
        fy = np.array([V[list(f), 1].mean() for f in fv])
        d = np.hypot(fx - ncx, fy - ncy)
        dentro = (cz > zc - 0.04 * alt) & (d < raio * 0.95)
        restos = (cz > zc - 0.03 * alt) & (d < raio * 1.25) & ~fazul
        cab = cab | dentro | restos
        print('PESCOCO raio %.3f restos apagados %d' % (raio, int((dentro | restos).sum())))
    # --maos-do-corpo: as mãos são as do próprio corpo (mesmo tom de pele e encaixe exato no punho), separadas em
    # Mao_L/Mao_R, em vez da mão gerada à parte (teste de 04/12/2026: a gerada vinha mais clara e mais fina)
    maos_corpo = '--maos-do-corpo' in ARGV
    if maos_corpo:
        print('MAOS faces nao-pele depois do pulso (ficam no corpo)', int(((cx > xp) & ~fpele).sum()))
        fxs = np.array([V[list(f), 0].mean() for f in fv])
        copias = {}
        for lado, nome in ((1, 'Mao_L'), (-1, 'Mao_R')):
            c = corpo.copy()
            c.data = corpo.data.copy()
            c.name = c.data.name = nome
            bpy.context.scene.collection.objects.link(c)
            apagar_faces(c, ~(maos & (fxs * lado > 0)), ilha_min=int(arg('--ilha-min') or 40))
            c['do_corpo'] = 1
            copias[nome] = c
            print('MAO DO CORPO', nome, 'faces', len(c.data.polygons))
    # --ilha-min: tamanho mínimo (faces) dos pedaços soltos mantidos; malha muito picotada pede valor baixo (furos no forro)
    n1, n2 = apagar_faces(corpo, cab | maos, ilha_min=int(arg('--ilha-min') or 40))
    if len(anel) > 5:
        print('PESCOCO ilhas soltas apagadas (faces)', ilhas_no_pescoco(corpo, ncx, ncy, raio, zc - 0.03 * alt))
    print('CORTES faces apagadas %d, ilhas soltas %d' % (n1, n2))

    # mão
    if not maos_corpo:
        montar_mao_gerada(alt, xp, ponta, punho)
    cabecas_montar(cabeca_original, zc, xp, ponta, punho, alt, zmin, zmax)


def montar_mao_gerada(alt, xp, ponta, punho):
    mao = importar(arg('--mao'), 'Mao_L')
    H = vertices(mao)
    hz0, hz1 = H[:, 2].min(), H[:, 2].max()
    base = H[H[:, 2] < hz0 + 0.05 * (hz1 - hz0)].mean(0)
    sobra = 0.03 * alt / 1.9  # quanto a mão entra no punho
    L = (ponta - xp) + sobra
    s = L / (hz1 - hz0)
    # gerada: dedos +Z, palma -Y, polegar -X  ->  pose T esquerda: dedos +X, palma -Z, polegar -Y
    R = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=float)
    alvo = punho[1].copy()
    alvo[0] = xp - sobra
    t = alvo - s * R @ np.array([base[0], base[1], hz0])
    mao.data.transform(matriz(s, R, t))
    mao.data.update()
    mao_r = mao.copy()
    mao_r.data = mao.data.copy()
    mao_r.name = mao_r.data.name = 'Mao_R'
    bpy.context.scene.collection.objects.link(mao_r)
    esp = mathutils.Matrix.Scale(-1, 4, (1, 0, 0))
    mao_r.data.transform(esp)
    bm = bmesh.new()
    bm.from_mesh(mao_r.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.to_mesh(mao_r.data)
    bm.free()
    # ajusta a altura/fundo da direita ao punho da direita (o corpo não é perfeitamente simétrico)
    d = punho[-1] - np.array([-punho[1][0], punho[1][1], punho[1][2]])
    mao_r.data.transform(mathutils.Matrix.Translation((0, d[1], d[2])))


def cabecas_montar(cabeca_original, zc, xp, ponta, punho, alt, zmin, zmax):
    # cabeças
    col = colecao('Heads_Expressions')
    pares = [p.split('=') for p in arg('--cabecas').split(',')]
    ref = None
    info = {}
    for nome, cam in pares:
        cabeca = importar(cam, 'Head_' + nome)
        F = vertices(cabeca)
        if ref is None:
            alvo_pts = cabeca_original
            # início: largura em x e topo
            s0 = np.ptp(alvo_pts[:, 0]) / np.ptp(F[:, 0])
            R0 = np.eye(3)
            cf = np.array([(F[:, 0].min() + F[:, 0].max()) / 2, (F[:, 1].min() + F[:, 1].max()) / 2, F[:, 2].max()])
            ca = np.array([(alvo_pts[:, 0].min() + alvo_pts[:, 0].max()) / 2, (alvo_pts[:, 1].min() + alvo_pts[:, 1].max()) / 2, alvo_pts[:, 2].max()])
            t0 = ca - s0 * cf
        else:
            alvo_pts = ref
            s0 = np.ptp(ref[:, 2]) / np.ptp(F[:, 2])
            R0 = np.eye(3)
            t0 = ref.mean(0) - s0 * F.mean(0)
        s, R, t, err = icp_escala(F, alvo_pts, s0, R0, t0)
        cabeca.data.transform(matriz(s, R, t))
        cabeca.data.update()
        ang = math.degrees(math.acos(max(-1, min(1, (np.trace(R) - 1) / 2))))
        info[nome] = {'escala': round(float(s), 4), 'giro_graus': round(ang, 2), 'erro_mediano': round(err, 4)}
        print('CABECA', nome, info[nome])
        if ref is None:
            ref = vertices(cabeca)
        mover_para(cabeca, col)
        cabeca.hide_render = cabeca.hide_viewport = (nome != pares[0][0])

    medidas = {'pescoco_z': zc, 'pulso_x': xp, 'ponta_x': ponta, 'punho_L': punho[1].tolist(), 'punho_R': punho[-1].tolist(),
               'altura': float(alt), 'chao_z': float(zmin), 'topo_z': float(zmax), 'cabecas': info}
    bpy.context.scene['modular'] = json.dumps(medidas)
    saida = arg('--saida')
    bpy.ops.wm.save_as_mainfile(filepath=saida)
    print('SALVO', saida)
    pv = arg('--previa')
    if pv:
        previas(pv, [n for n, _ in pares])


# ---------------------------------------------------------------- prévia
def preparar_render(res=600):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'TEXTURE'
    sc.render.resolution_x = sc.render.resolution_y = res
    cam = sc.camera
    if cam is None:
        cam = bpy.data.objects.new('CamPrevia', bpy.data.cameras.new('CamPrevia'))
        sc.collection.objects.link(cam)
        sc.camera = cam
    cam.data.type = 'ORTHO'
    cam.data.clip_end = 100
    return cam


def foto(caminho, direcao, centro, tam):
    sc = bpy.context.scene
    cam = preparar_render()
    cam.data.ortho_scale = tam
    d = mathutils.Vector(direcao).normalized()
    cam.location = mathutils.Vector(centro) + d * 10
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = caminho
    bpy.ops.render.render(write_still=True)


def previas(pasta, nomes):
    os.makedirs(pasta, exist_ok=True)
    med = json.loads(bpy.context.scene['modular'])
    zc = med['pescoco_z']
    for nome in nomes:
        for o in bpy.data.collections['Heads_Expressions'].objects:
            o.hide_render = (o.name != 'Head_' + nome)
        for rot, d in (('frente', (0, -1, 0)), ('lado', (1, 0, 0)), ('tres4', (0.7, -1, 0.15))):
            foto(f'{pasta}/{nome}_{rot}.png', d, (0, 0, (med['chao_z'] + med['topo_z']) / 2), med['altura'] * 1.02 * 1.0 if rot != 'lado' else med['altura'] * 1.05)
        foto(f'{pasta}/{nome}_pescoco.png', (0.6, -1, 0.1), (0, 0, zc + 0.05 * med['altura']), med['altura'] * 0.45)
    px = med['punho_L']
    foto(f'{pasta}/mao_frente.png', (0, -1, 0), (px[0] + 0.1 * med['altura'] / 1.9, 0, px[2]), med['altura'] * 0.25)
    foto(f'{pasta}/mao_cima.png', (0, 0.0001, 1), (px[0] + 0.1 * med['altura'] / 1.9, px[1], px[2]), med['altura'] * 0.25)


def silhueta():
    """Contorno das mãos vistas de cima, no formato do dedos.py (fase achar acha pontas e vãos com cv2)."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    pasta = arg('--pasta')
    os.makedirs(pasta, exist_ok=True)
    med = json.loads(bpy.context.scene['modular'])
    for lado, nome, punho in (('Left', 'Mao_L', med['punho_L']), ('Right', 'Mao_R', med['punho_R'])):
        o = bpy.data.objects[nome]
        me = o.data
        me.calc_loop_triangles()
        V = vertices(o)
        tris = [[[V[i][0], V[i][1]] for i in t.vertices] for t in me.loop_triangles]
        janela = float(np.ptp(V[:, 0]) * 1.5)
        json.dump({'pulso': [punho[0], punho[1], punho[2]], 'centro': [float(V[:, 0].mean()), float(V[:, 1].mean())],
                   'janela': janela, 'res': 800, 'tris': tris, 'z_medio': float(V[:, 2].mean())},
                  open(os.path.join(pasta, f'mao_{lado}.json'), 'w'))
        print('SILHUETA', lado, len(tris))


# ---------------------------------------------------------------- ETAPA 3
DEDOS = ('Polegar', 'Indicador', 'Medio', 'Anelar', 'Minimo')


def _v(*a):
    return mathutils.Vector(a)


def juntas(med, V, pasta_dedos, cab):
    """Posições das juntas a partir das medidas da montagem e de fatias da malha do corpo."""
    alt, z0 = med['altura'], med['chao_z']
    zc, xp = med['pescoco_z'], med['pulso_x']
    pL = med['punho_L']
    braco_z, braco_y = pL[2], pL[1]
    # virilha: maior z sem nada no meio (|x| pequeno) dentro da faixa das pernas
    joelho_z = z0 + 0.28 * alt
    perna = V[(abs(V[:, 2] - joelho_z) < 0.01 * alt)]
    ymin, ymax = perna[:, 1].min(), perna[:, 1].max()
    virilha = z0 + 0.3 * alt
    for z in np.arange(z0 + 0.3 * alt, z0 + 0.6 * alt, 0.004 * alt):
        m = (abs(V[:, 2] - z) < 0.003 * alt) & (abs(V[:, 0]) < 0.012 * alt) & (V[:, 1] > ymin) & (V[:, 1] < ymax)
        if m.sum() == 0:
            virilha = z
        else:
            break
    j = {}
    yc_q = float(V[(abs(V[:, 2] - virilha) < 0.02 * alt) & (abs(V[:, 0]) < 0.1 * alt), 1].mean())
    pesc = cab[cab[:, 2] < zc + 0.02 * alt]
    yc_p = float(pesc[:, 1].mean())
    quadril_z = virilha + 0.05 * alt
    pesc_base = braco_z + 0.55 * (zc - braco_z)
    queixo = zc + 0.025 * alt
    j['Hips'] = (_v(0, yc_q, quadril_z), _v(0, yc_q, quadril_z + 0.05 * alt))
    zs = np.linspace(quadril_z + 0.05 * alt, pesc_base, 4)
    for i, n in enumerate(('Spine', 'Spine1', 'Spine2')):
        f0, f1 = i / 3, (i + 1) / 3
        j[n] = (_v(0, yc_q + (yc_p - yc_q) * f0, zs[i]), _v(0, yc_q + (yc_p - yc_q) * f1, zs[i + 1]))
    j['Neck'] = (_v(0, yc_p, pesc_base), _v(0, yc_p, queixo))
    j['Head_Bone'] = (_v(0, yc_p, queixo), _v(0, yc_p, med['topo_z'] - 0.05 * alt))
    # tronco abaixo da axila -> ombro
    m = (abs(V[:, 2] - (braco_z - 0.07 * alt)) < 0.01 * alt) & (abs(V[:, 0]) < 0.3 * alt)
    meia = float(np.quantile(abs(V[m, 0]), 0.98))
    sx = 0.8 * meia
    for s, L in ((1, 'L'), (-1, 'R')):
        pun = med['punho_L'] if s == 1 else med['punho_R']
        def centro_braco(x):
            mm = (abs(V[:, 0] - s * x) < 0.008 * alt) & (abs(V[:, 2] - braco_z) < 0.06 * alt) & (abs(V[:, 1] - braco_y) < 0.06 * alt)
            c = V[mm].mean(0)
            return _v(s * x, c[1], c[2])
        ombro = centro_braco(sx)
        cot = centro_braco((sx + xp) / 2)
        pulso = _v(*pun)
        j['Shoulder_' + L] = (_v(s * 0.04 * alt, yc_p, ombro.z + 0.01 * alt), ombro)
        j['UpperArm_' + L] = (ombro, cot)
        j['ForeArm_' + L] = (cot, pulso)
        F = json.load(open(os.path.join(pasta_dedos, 'dedos_%s.json' % ('Left' if s == 1 else 'Right'))))
        zm = pulso.z
        base_med = _v(F['Medio']['base'][0], F['Medio']['base'][1], zm).lerp(_v(F['Medio']['ponta'][0], F['Medio']['ponta'][1], zm), float(arg('--base-dedo') or 0))
        j['Hand_' + L] = (pulso, base_med)
        for d in DEDOS:
            b = _v(F[d]['base'][0], F[d]['base'][1], zm)
            p = _v(F[d]['ponta'][0], F[d]['ponta'][1], zm)
            if d == 'Polegar':
                c = pulso.lerp(b, 0.45)
                pts = [c, b, b.lerp(p, 0.5), p]
            else:
                # --base-dedo f: a base achada no contorno fica funda na palma em mão de malha simples (mão do corpo do
                # Meshy): puxa a junta da base f do caminho para a ponta, para a palma não dobrar junto
                b = b.lerp(p, float(arg('--base-dedo') or 0))
                pts = [b, b.lerp(p, 0.45), b.lerp(p, 0.75), p]
            for k in range(3):
                j['%s%d_%s' % (d, k + 1, L)] = (pts[k], pts[k + 1])
        # perna
        mm = (abs(V[:, 2] - (virilha - 0.03 * alt)) < 0.01 * alt) & (V[:, 0] * s > 0.01 * alt)
        px_ = float(abs(V[mm, 0]).mean())
        tornozelo_z = z0 + 0.085 * alt
        mk = (abs(V[:, 2] - tornozelo_z) < 0.01 * alt) & (V[:, 0] * s > 0.01 * alt)
        ty = float(V[mk, 1].mean())
        tx = float(abs(V[mk, 0]).mean())
        mj = (abs(V[:, 2] - joelho_z) < 0.01 * alt) & (V[:, 0] * s > 0.01 * alt)
        jy = float(V[mj, 1].mean())
        jx = float(abs(V[mj, 0]).mean())
        quadril = _v(s * px_, yc_q, virilha + 0.02 * alt)
        joelho = _v(s * jx, jy, (quadril.z + tornozelo_z) / 2)
        tornoz = _v(s * tx, ty, tornozelo_z)
        pe = V[(V[:, 2] < z0 + 0.05 * alt) & (V[:, 0] * s > 0.01 * alt)]
        frente_y = float(pe[:, 1].min())
        dedo_pe = _v(s * tx, ty + 0.6 * (frente_y - ty), z0 + 0.025 * alt)
        ponta_pe = _v(s * tx, frente_y, z0 + 0.025 * alt)
        j['UpLeg_' + L] = (quadril, joelho)
        j['Leg_' + L] = (joelho, tornoz)
        j['Foot_' + L] = (tornoz, dedo_pe)
        j['Toe_' + L] = (dedo_pe, ponta_pe)
    return j


PAIS = {'Spine': 'Hips', 'Spine1': 'Spine', 'Spine2': 'Spine1', 'Neck': 'Spine2', 'Head_Bone': 'Neck'}
for _L in ('L', 'R'):
    PAIS.update({'Shoulder_' + _L: 'Spine2', 'UpperArm_' + _L: 'Shoulder_' + _L, 'ForeArm_' + _L: 'UpperArm_' + _L,
                 'Hand_' + _L: 'ForeArm_' + _L, 'UpLeg_' + _L: 'Hips', 'Leg_' + _L: 'UpLeg_' + _L,
                 'Foot_' + _L: 'Leg_' + _L, 'Toe_' + _L: 'Foot_' + _L})
    for _d in DEDOS:
        PAIS['%s1_%s' % (_d, _L)] = 'Hand_' + _L
        PAIS['%s2_%s' % (_d, _L)] = '%s1_%s' % (_d, _L)
        PAIS['%s3_%s' % (_d, _L)] = '%s2_%s' % (_d, _L)
CONECTADOS = {'Spine', 'Spine1', 'Spine2', 'Neck', 'Head_Bone', 'ForeArm_L', 'ForeArm_R', 'Hand_L', 'Hand_R',
              'Leg_L', 'Leg_R', 'Foot_L', 'Foot_R', 'Toe_L', 'Toe_R', 'UpperArm_L', 'UpperArm_R'}


def criar_armature(j):
    arm_d = bpy.data.armatures.new('Armature')
    arm = bpy.data.objects.new('Armature', arm_d)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_d.edit_bones
    for n, (h, t) in j.items():
        b = eb.new(n)
        b.head, b.tail = h, t
    for n in j:
        b = eb[n]
        if n in PAIS:
            b.parent = eb[PAIS[n]]
            b.use_connect = n in CONECTADOS or any(n.startswith(d) and not n.startswith(d + '1') for d in DEDOS)
        vertical = n in ('Hips', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head_Bone') or n.split('_')[0] in ('UpLeg', 'Leg')
        if vertical:
            b.align_roll(_v(0, -1, 0))
        elif n.split('_')[0] in ('Foot', 'Toe'):
            b.align_roll(_v(0, 0, 1))
        else:
            b.align_roll(_v(0, 0, 1))
    bpy.ops.object.mode_set(mode='OBJECT')
    return arm


def pesos_proxy(arm, o, voxel):
    """Pesos por cópia fechada (remesh por voxel): o calor dos ossos falha em malha picotada (Meshy multi-image).
    Calcula Automatic Weights na cópia e transfere para a malha original (Data Transfer, face mais perto)."""
    px = o.copy()
    px.data = o.data.copy()
    px.name = o.name + '_proxy'
    bpy.context.scene.collection.objects.link(px)
    px.vertex_groups.clear()
    md = px.modifiers.new('voxel', 'REMESH')
    md.mode = 'VOXEL'
    md.voxel_size = voxel
    for ob in bpy.context.view_layer.objects:
        ob.select_set(False)
    bpy.context.view_layer.objects.active = px
    px.select_set(True)
    bpy.ops.object.modifier_apply(modifier=md.name)
    px.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    o.vertex_groups.clear()
    for g in px.vertex_groups:
        o.vertex_groups.new(name=g.name)
    dt = o.modifiers.new('pesos', 'DATA_TRANSFER')
    dt.object = px
    dt.use_vert_data = True
    dt.data_types_verts = {'VGROUP_WEIGHTS'}
    dt.vert_mapping = 'POLYINTERP_NEAREST'
    dt.layers_vgroup_select_src = 'ALL'
    dt.layers_vgroup_select_dst = 'NAME'
    bpy.ops.object.mode_set(mode='OBJECT')
    for ob in bpy.context.view_layer.objects:
        ob.select_set(False)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.modifier_move_to_index(modifier=dt.name, index=0)
    bpy.ops.object.modifier_apply(modifier=dt.name)
    nv = len(px.data.vertices)
    bpy.data.objects.remove(px, do_unlink=True)
    # liga à armature sem recalcular pesos
    mw = o.matrix_world.copy()
    o.parent = arm
    o.matrix_world = mw
    if not any(m.type == 'ARMATURE' for m in o.modifiers):
        am = o.modifiers.new('Armature', 'ARMATURE')
        am.object = arm
    return nv


def pesos_distancia(arm, o, alt, pot=6.0, faixa=0.025):
    """Pesos por distância aos ossos, com regiões (para malha em lâminas abertas, onde o calor dos ossos falha
    até numa cópia por voxel — teste de 04/12/2026).
    tronco (|x| < ombro): só Hips/Spine*/Shoulder; braço (|x| > ombro): Shoulder/UpperArm/ForeArm do lado;
    perna (z < quadril): UpLeg/Leg/Foot/Toe do lado + Hips perto da virilha. Faixas de transição de `faixa`*alt.
    Dentro das regiões permitidas: peso = 1/d^pot, normalizado, 3 maiores."""
    B = arm.data.bones
    mw = arm.matrix_world
    seg = {b.name: (np.array(mw @ b.head_local), np.array(mw @ b.tail_local)) for b in B if b.use_deform}
    V = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices])
    def dist(n):
        a, b = seg[n]
        ab = b - a
        t = np.clip(((V - a) @ ab) / max(1e-12, ab @ ab), 0, 1)
        return np.linalg.norm(a + t[:, None] * ab - V, axis=1)
    fx = faixa * alt
    xo = float(np.mean([abs(seg['UpperArm_' + L][0][0]) for L in 'LR']))
    zq = float(np.mean([seg['UpLeg_' + L][0][2] for L in 'LR']))
    ax = np.abs(V[:, 0])
    lado = np.where(V[:, 0] >= 0, 'L', 'R')
    tronco = ['Hips', 'Spine', 'Spine1', 'Spine2']
    # braço = perto do eixo do braço (manga), acima do quadril; o resto do lado do corpo é tronco
    r_braco = float(arg('--raio-braco') or 0.05) * alt
    d_braco = {L: np.minimum(dist('UpperArm_' + L), dist('ForeArm_' + L)) for L in 'LR'}
    perto_braco = np.where(lado == 'L', d_braco['L'], d_braco['R']) < r_braco
    braco = perto_braco & (ax > xo - fx) & (V[:, 2] > zq)
    braco_firme = perto_braco & (ax > xo + fx) & (V[:, 2] > zq)
    cand = {}
    for n in seg:
        if n in tronco:
            m = ~braco_firme & (V[:, 2] > zq - 2 * fx)
            if n == 'Hips':
                m = ~braco_firme & (V[:, 2] > zq - 4 * fx)
        elif n.startswith('Shoulder_'):
            m = (lado == n[-1]) & (V[:, 2] > zq) & (ax > 0.6 * xo) & ~braco_firme
        elif n.startswith(('UpperArm_', 'ForeArm_')):
            m = (lado == n[-1]) & braco
        elif n.startswith(('UpLeg_', 'Leg_', 'Foot_', 'Toe_')):
            m = (lado == n[-1]) & (V[:, 2] < zq + fx) & (ax < 2.5 * xo)  # bolsos laterais da calça larga
        else:
            continue  # Neck, Head_Bone, mãos e dedos: o corpo não usa
        cand[n] = m
    nomes = list(cand)
    W = np.zeros((len(V), len(nomes)))
    for k, n in enumerate(nomes):
        d = dist(n)
        W[:, k] = np.where(cand[n], 1.0 / (d + 1e-3 * alt) ** pot, 0.0)
    sem = W.sum(1) == 0
    if sem.any():  # sobra: osso mais perto entre os do corpo
        D = np.stack([dist(n) for n in nomes], 1)
        W[sem, D[sem].argmin(1)] = 1.0
    ordem = np.argsort(-W, 1)[:, 3:]
    np.put_along_axis(W, ordem, 0.0, 1)
    W /= W.sum(1, keepdims=True)
    o.vertex_groups.clear()
    grupos = {n: o.vertex_groups.new(name=n) for n in nomes}
    for k, n in enumerate(nomes):
        idx = np.where(W[:, k] > 1e-4)[0]
        g = grupos[n]
        for i in idx:
            g.add([int(i)], float(W[i, k]), 'REPLACE')
    mwo = o.matrix_world.copy()
    o.parent = arm
    o.matrix_world = mwo
    if not any(m.type == 'ARMATURE' for m in o.modifiers):
        am = o.modifiers.new('Armature', 'ARMATURE')
        am.object = arm
    return {'ombro_x': round(xo, 3), 'quadril_z': round(zq, 3), 'sem_regiao': int(sem.sum())}


def pesos_mao_corpo(arm, o, L, xp, alt, pot=6.0, banda=0.02):
    """Mão tirada do próprio corpo (--maos-do-corpo): pesos por distância aos ossos da mão e dos dedos do lado
    (2 maiores) e, no punho, passagem suave do ForeArm (peso 1 na borda, igual ao corpo: sem fresta) para a mão."""
    mw = arm.matrix_world
    nomes = ['Hand_' + L] + ['%s%d_%s' % (d, k, L) for d in DEDOS for k in (1, 2, 3)]
    V = np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices])
    W = np.zeros((len(V), len(nomes)))
    for k, n in enumerate(nomes):
        b = arm.data.bones[n]
        a, c = np.array(mw @ b.head_local), np.array(mw @ b.tail_local)
        ab = c - a
        t = np.clip(((V - a) @ ab) / max(1e-12, ab @ ab), 0, 1)
        d = np.linalg.norm(a + t[:, None] * ab - V, axis=1)
        W[:, k] = 1.0 / (d + 1e-3 * alt) ** pot
    ordem = np.argsort(-W, 1)[:, 2:]
    np.put_along_axis(W, ordem, 0.0, 1)
    W /= W.sum(1, keepdims=True)
    f = np.clip((np.abs(V[:, 0]) - xp) / (banda * alt), 0, 1)  # 0 no corte do punho, 1 depois da banda
    W *= f[:, None]
    o.vertex_groups.clear()
    ga = o.vertex_groups.new(name='ForeArm_' + L)
    for i in np.where(f < 1)[0]:
        ga.add([int(i)], float(1 - f[i]), 'REPLACE')
    for k, n in enumerate(nomes):
        g = o.vertex_groups.new(name=n)
        for i in np.where(W[:, k] > 1e-4)[0]:
            g.add([int(i)], float(W[i, k]), 'REPLACE')
    mwo = o.matrix_world.copy()
    o.parent = arm
    o.matrix_world = mwo
    if not any(m.type == 'ARMATURE' for m in o.modifiers):
        am = o.modifiers.new('Armature', 'ARMATURE')
        am.object = arm
    return {'vertices': len(V), 'na_banda_do_punho': int((f < 1).sum())}


def pesos_auto(arm, objs):
    # mãos tiradas do corpo: pesos próprios (distância + passagem suave no punho)
    med = json.loads(bpy.context.scene['modular'])
    for o in [o for o in objs if o.get('do_corpo')]:
        print('MAO_CORPO', o.name, pesos_mao_corpo(arm, o, o.name[-1], med['pulso_x'], med['altura']))
        objs = [x for x in objs if x is not o]
    # --pesos-distancia: o Body ganha pesos por distância com regiões (malha em lâminas, calor dos ossos falha)
    if '--pesos-distancia' in ARGV:
        alt = json.loads(bpy.context.scene['modular'])['altura']
        corpo = next(o for o in objs if o.name == 'Body')
        print('DISTANCIA', pesos_distancia(arm, corpo, alt, float(arg('--pot') or 6), float(arg('--faixa') or 0.025)))
        objs = [o for o in objs if o is not corpo]
    # --pesos-proxy [voxel]: o Body ganha pesos pela cópia fechada (malha picotada do Meshy multi-image)
    proxy = '--pesos-proxy' in ARGV
    if proxy:
        alt = json.loads(bpy.context.scene['modular'])['altura']
        voxel = float(arg('--voxel') or 0.008 * alt / 1.9)
        corpo = next(o for o in objs if o.name == 'Body')
        print('PROXY vertices', pesos_proxy(arm, corpo, voxel), 'voxel', voxel)
        objs_auto = [o for o in objs if o is not corpo]
    else:
        objs_auto = objs
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in objs_auto:
        o.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    # vértice sem peso (o calor dos ossos às vezes falha em ilhas soltas): osso mais perto
    segs = [(b.name, arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local) for b in arm.data.bones if b.use_deform]
    relatorio = {}
    for o in objs:
        nomes = {g.index: g.name for g in o.vertex_groups}
        sem = [v for v in o.data.vertices if not any(g.weight > 1e-4 for g in v.groups)]
        for v in sem:
            p = o.matrix_world @ v.co
            def dist(sg):
                _, a, b = sg
                ab = b - a
                t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
                return (a + ab * t - p).length
            n = min(segs, key=dist)[0]
            g = o.vertex_groups.get(n) or o.vertex_groups.new(name=n)
            g.add([v.index], 1.0, 'REPLACE')
        relatorio[o.name] = {'vertices': len(o.data.vertices), 'sem_peso_corrigidos': len(sem)}
    return relatorio


def pescoco_fora_do_corpo(corpo, destino='Spine2'):
    """Corpo sem peso de Neck/Head_Bone: a gola e os ombros não giram com a cabeça (só a cabeça, que tem o próprio
    pescoço, gira por dentro da gola). O peso vai para o Spine2."""
    alvo = corpo.vertex_groups.get(destino) or corpo.vertex_groups.new(name=destino)
    tirar = [corpo.vertex_groups[n] for n in ('Neck', 'Head_Bone') if n in corpo.vertex_groups]
    idx_t = {g.index for g in tirar}
    n = 0
    for v in corpo.data.vertices:
        w = sum(g.weight for g in v.groups if g.group in idx_t)
        if w <= 0:
            continue
        atual = next((g.weight for g in v.groups if g.group == alvo.index), 0.0)
        alvo.add([v.index], atual + w, 'REPLACE')
        for g in tirar:
            g.remove([v.index])
        n += 1
    return n


def prender_mochila(arm, corpo, j, alt):
    """Mochila e alças (amarelo/marrom no tronco) seguem só a coluna: com o peso automático, a alça embaixo do
    braço pegava peso do braço e esticava quando ele subia."""
    V = vertices(corpo)
    C = cores_vertices(corpo)
    r, g, b = C[:, 0], C[:, 1], C[:, 2]
    amarelo = (r > 0.45) & (g > 0.3) & (b < 0.32) & (r - b > 0.25)
    marrom = (r > 0.15) & (r < 0.65) & (g < 0.42) & (b < 0.28) & (r > g + 0.05) & (g > b - 0.02)
    z1 = j['Spine1'][0].z
    z2 = j['Spine2'][0].z
    xo = abs(j['UpperArm_L'][0].x) + 0.03 * alt
    sel = (amarelo | marrom) & (V[:, 2] > j['Hips'][0].z) & (V[:, 2] < j['Neck'][1].z) & (abs(V[:, 0]) < xo)
    idx = np.where(sel)[0]
    s1 = corpo.vertex_groups.get('Spine1') or corpo.vertex_groups.new(name='Spine1')
    s2 = corpo.vertex_groups.get('Spine2') or corpo.vertex_groups.new(name='Spine2')
    grupos = list(corpo.vertex_groups)
    for i in idx:
        i = int(i)
        for gr in grupos:
            gr.remove([i])
        w2 = float(np.clip((V[i, 2] - z1) / max(1e-6, z2 - z1), 0, 1))
        if w2 > 0:
            s2.add([i], w2, 'REPLACE')
        if w2 < 1:
            s1.add([i], 1 - w2, 'REPLACE')
    return int(len(idx))


def eixos(y, zdica):
    y = mathutils.Vector(y).normalized()
    z = mathutils.Vector(zdica)
    z = (z - y * z.dot(y)).normalized()
    x = y.cross(z)
    return mathutils.Matrix((x, y, z)).transposed()


def espelhar(v):
    return (-v[0], v[1], v[2])


def pose_braco(arm, L, braco, ante, mao, zdica, curvar):
    """braco/ante/mao: direção (do lado esquerdo; o direito é espelhado). zdica: costas da mão."""
    s = 1 if L == 'L' else -1
    f = (lambda v: v) if s == 1 else espelhar
    for n, d in (('UpperArm_', braco), ('ForeArm_', ante), ('Hand_', mao)):
        pb = arm.pose.bones[n + L]
        R = eixos(f(d), f(zdica))
        M = R.to_4x4()
        M.translation = pb.head
        pb.matrix = M
        bpy.context.view_layer.update()
        pb.location = (0, 0, 0)
    for d in DEDOS:
        for k in (1, 2, 3):
            pb = arm.pose.bones['%s%d_%s' % (d, k, L)]
            ang = curvar * (0.6 if d == 'Polegar' else 1.0) * (1.0 if k == 1 else 1.2)
            pb.rotation_quaternion = mathutils.Quaternion((1, 0, 0), math.radians(-ang))


def curvas(idb):
    ad = idb.animation_data
    if not ad or not ad.action:
        return []
    try:
        from bpy_extras.anim_utils import action_get_channelbag_for_slot
        cb = action_get_channelbag_for_slot(ad.action, ad.action_slot)
        return list(cb.fcurves) if cb else []
    except ImportError:
        return list(ad.action.fcurves)


def chave(arm, quadro):
    for pb in arm.pose.bones:
        pb.keyframe_insert('rotation_quaternion', frame=quadro)


def rig():
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    sc = bpy.context.scene
    med = json.loads(sc['modular'])
    corpo = bpy.data.objects['Body']
    V = vertices(corpo)
    cabs = list(bpy.data.collections['Heads_Expressions'].objects)
    neutra = next(o for o in cabs if o.name.endswith('Neutra'))
    j = juntas(med, V, arg('--dedos'), vertices(neutra))
    arm = criar_armature(j)
    rel = pesos_auto(arm, [corpo, bpy.data.objects['Mao_L'], bpy.data.objects['Mao_R']])
    rel['pescoco_para_spine2'] = pescoco_fora_do_corpo(corpo)
    if '--sem-mochila' not in ARGV:
        rel['mochila_vertices_na_coluna'] = prender_mochila(arm, corpo, j, med['altura'])
    print('PESOS', rel)
    # cabeças: filhas do Head_Bone, mantendo o lugar
    bpy.context.view_layer.update()
    for o in cabs:
        mw = o.matrix_world.copy()
        o.parent = arm
        o.parent_type = 'BONE'
        o.parent_bone = 'Head_Bone'
        bpy.context.view_layer.update()
        o.matrix_world = mw
    bpy.context.view_layer.update()

    # ação de teste: 60 quadros a 30 fps
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, 60
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    arm.animation_data_create()
    acao = bpy.data.actions.new('Teste_60f')
    arm.animation_data.action = acao
    baixo = (0.3, -0.12, -1)
    explicar = dict(braco=baixo, ante=(0.12, -1, -0.15), mao=(0.1, -1, 0.0), zdica=(0.5, 0, -0.85), curvar=18)
    levantar = dict(braco=(0.35, -0.25, -0.9), ante=(-0.05, -0.75, 0.65), mao=(-0.05, -0.6, 0.8), zdica=(0.6, 0, -0.6), curvar=5)
    surpresa = dict(braco=(0.45, -0.2, -0.85), ante=(0.15, -0.6, 0.78), mao=(0.12, -0.45, 0.88), zdica=(0, 1, 0.3), curvar=0)
    apontar = dict(braco=(0.3, -0.35, -0.85), ante=(0.25, -1, 0.15), mao=(0.25, -1, 0.2), zdica=(0.4, 0, -0.9), curvar=10)
    roteiro = [
        (1, explicar, explicar, (0, 0, 0)),
        (15, levantar, explicar, (0, 0, 7)),
        (30, surpresa, surpresa, (-6, 0, -3)),
        (45, explicar, apontar, (3, 5, -6)),
        (60, explicar, explicar, (0, 0, 0)),
    ]
    for quadro, dir_, esq, cab in roteiro:
        sc.frame_set(quadro)
        for pb in arm.pose.bones:
            pb.rotation_quaternion = (1, 0, 0, 0)
        bpy.context.view_layer.update()
        pose_braco(arm, 'L', **esq)
        pose_braco(arm, 'R', **dir_)
        e = mathutils.Euler([math.radians(a) for a in cab], 'XYZ')
        arm.pose.bones['Head_Bone'].rotation_quaternion = e.to_quaternion()
        arm.pose.bones['Neck'].rotation_quaternion = mathutils.Euler([math.radians(a * 0.4) for a in cab], 'XYZ').to_quaternion()
        arm.pose.bones['Spine2'].rotation_quaternion = mathutils.Euler((0, math.radians(cab[1] * 0.3), math.radians(-cab[2] * 0.2)), 'XYZ').to_quaternion()
        chave(arm, quadro)
    # troca de expressão no quadro 30: visibilidade (Blender) e escala 0/1 (glTF/three.js), interpolação constante
    pref = bpy.context.preferences.edit
    antiga = pref.keyframe_new_interpolation_type
    pref.keyframe_new_interpolation_type = 'CONSTANT'
    for o in cabs:
        neutra_o = o is neutra
        o.animation_data_create()
        o.animation_data.action = acao  # mesma ação (slot próprio): o GLB sai com um clipe só
        surpresa_o = o.name.endswith('Surpresa')
        for quadro, vis in ((1, neutra_o), (30, surpresa_o)):
            # hide_render esconde no render; hide_viewport NÃO (tira do cálculo e o exportador lê valores velhos).
            # escala: esconde no viewport e no GLB (three.js). 0 quebra a decomposição no exportador; 0,001 some.
            o.hide_viewport = False
            o.hide_render = not vis
            o.scale = (1, 1, 1) if vis else (0.001, 0.001, 0.001)
            o.keyframe_insert('hide_render', frame=quadro)
            o.keyframe_insert('scale', frame=quadro)
    pref.keyframe_new_interpolation_type = antiga
    for o in cabs:
        for fc in curvas(o):
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT'
    sc.frame_set(1)
    medidas = dict(med)
    medidas['pesos'] = rel
    sc['modular'] = json.dumps(medidas)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('SALVO', arg('--saida'))
    glb = arg('--glb')
    if glb:
        sc.name = 'Teste_60f'
        opc = dict(filepath=glb, export_format='GLB', export_animation_mode='ACTIONS',
                   export_skins=True, export_yup=True, export_apply=False, export_anim_slide_to_zero=True)
        try:
            bpy.ops.export_scene.gltf(export_merge_animation='ACTION', **opc)
        except TypeError:
            bpy.ops.export_scene.gltf(**opc)
        print('GLB', glb)
    pv = arg('--previa')
    if pv:
        os.makedirs(pv, exist_ok=True)
        alt = med['altura']
        meio = (0, 0, (med['chao_z'] + med['topo_z']) / 2)
        for q in (1, 15, 29, 30, 45, 60):
            sc.frame_set(q)
            foto(f'{pv}/q{q:02d}_frente.png', (0, -1, 0), meio, alt * 1.05)
            foto(f'{pv}/q{q:02d}_tres4.png', (0.8, -1, 0.2), meio, alt * 1.05)
        sc.frame_set(30)
        foto(f'{pv}/q30_mao.png', (0.3, -1, 0.2), arm.pose.bones['Hand_L'].head, alt * 0.3)
        foto(f'{pv}/q30_ombro.png', (0.5, -1, 0.3), arm.pose.bones['UpperArm_L'].head, alt * 0.4)
        sc.frame_set(1)
        foto(f'{pv}/q01_mao.png', (0.3, -1, 0.4), arm.pose.bones['Hand_L'].head, alt * 0.3)


# ---------------------------------------------------------------- teste de gestos de mão
POSES_MAO = {
    # graus de dobra por falange [1, 2, 3]; positivo fecha
    'aberta':    {d: (0, 0, 0) for d in DEDOS},
    'relaxada':  {'Polegar': (6, 8, 6), 'Indicador': (12, 15, 10), 'Medio': (15, 18, 12), 'Anelar': (18, 22, 14), 'Minimo': (22, 25, 16)},
    'positivo':  {'Polegar': (0, 0, 0), 'Indicador': (85, 100, 70), 'Medio': (88, 100, 70), 'Anelar': (88, 100, 70), 'Minimo': (85, 100, 70)},
    'indicador': {'Polegar': (12, 25, 20), 'Indicador': (0, 0, 0), 'Medio': (88, 100, 70), 'Anelar': (88, 100, 70), 'Minimo': (85, 100, 70)},
}


def mao_pose(arm, L, nome):
    # --fechar f: escala a dobra dos dedos (mão de malha simples amassa no punho fechado; ex.: 0.85)
    fator = float(arg('--fechar') or 1)
    for d, angs in POSES_MAO[nome].items():
        for k, a in enumerate(angs):
            arm.pose.bones['%s%d_%s' % (d, k + 1, L)].rotation_quaternion = mathutils.Quaternion((1, 0, 0), math.radians(-a * fator))


def mao_matriz(arm, L, eixo, para, palma):
    """Matriz 3x3 (espaço do esqueleto) da mão com 'eixo' (polegar ou dedos) para 'para' e a palma para 'palma'.
    Vetores do lado esquerdo; o direito é espelhado."""
    f = (lambda v: mathutils.Vector(v)) if L == 'L' else (lambda v: mathutils.Vector(espelhar(v)))
    hb = arm.data.bones['Hand_' + L]
    Mh = hb.matrix_local.to_3x3()
    if eixo == 'polegar':
        a1 = Mh.inverted() @ (arm.data.bones['Polegar3_' + L].tail_local - arm.data.bones['Polegar1_' + L].head_local)
    else:
        a1 = mathutils.Vector((0, 1, 0))
    a1.normalize()
    a2 = mathutils.Vector((0, 0, -1))
    a2 = (a2 - a1 * a2.dot(a1)).normalized()
    b1 = f(para).normalized()
    b2 = f(palma)
    b2 = (b2 - b1 * b2.dot(b1)).normalized()
    A = mathutils.Matrix((a1, a2, a1.cross(a2))).transposed()
    B = mathutils.Matrix((b1, b2, b1.cross(b2))).transposed()
    return B @ A.transposed()


def mao_absoluta(arm, L, eixo, para, palma):
    pb = arm.pose.bones['Hand_' + L]
    M = mao_matriz(arm, L, eixo, para, palma).to_4x4()
    M.translation = pb.head
    pb.matrix = M
    bpy.context.view_layer.update()
    pb.location = (0, 0, 0)


def _rot_y(v, graus):
    return tuple(mathutils.Matrix.Rotation(math.radians(graus), 3, 'Y') @ mathutils.Vector(v))


def gesto(nome, onda=0.0):
    """Pose do braço que faz o gesto (lado esquerdo; usado no direito por espelho)."""
    if nome == 'repouso':
        return dict(braco=(0.2, -0.05, -1), ante=(0.15, -0.45, -1), mao=(0.12, -0.5, -1), zdica=(1, 0, 0), curvar=0), None, 'relaxada'
    if nome == 'positivo':
        return dict(braco=(0.4, -0.45, -0.8), ante=(0.3, -0.85, 0.5 + onda), mao=(0.3, -0.85, 0.5), zdica=(1, 0, 0), curvar=0), ('polegar', (0, 0, 1), (-1, 0, 0)), 'positivo'
    if nome == 'negativo':
        # dedos para a frente e palma para fora: o polegar (45° dos dedos) aponta para baixo e para a frente
        frente = (0.25, -1, 0.12 + onda)
        return dict(braco=(0.4, -0.45, -0.8), ante=frente, mao=frente, zdica=(-1, 0, 0), curvar=0), ('dedos', frente, (1, 0, 0)), 'positivo'
    if nome == 'negar':
        return dict(braco=(0.3, -0.3, -0.9), ante=(0.05, -0.6, 0.8), mao=(0.05, -0.3, 1), zdica=(0, 1, 0), curvar=0), ('dedos', _rot_y((0, -0.15, 1), onda), (0, -1, 0)), 'indicador'
    if nome == 'acenar':
        ante = _rot_y((0.15, -0.25, 1), onda)
        return dict(braco=(0.75, -0.15, -0.65), ante=ante, mao=ante, zdica=(0, 1, 0), curvar=0), ('dedos', ante, (0, -1, 0)), 'aberta'
    if nome == 'explicar':
        return dict(braco=(0.3, -0.15, -1), ante=(0.12, -1, -0.15 + onda), mao=(0.1, -1, 0.0 + onda), zdica=(0.5, 0, -0.85), curvar=0), None, 'relaxada'
    if nome == 'surpresa':
        return dict(braco=(0.45, -0.2, -0.85), ante=(0.15, -0.6, 0.78), mao=(0.12, -0.45, 0.88), zdica=(0, 1, 0.3), curvar=0), None, 'aberta'
    raise ValueError(nome)


def gestos():
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    sc = bpy.context.scene
    med = json.loads(sc['modular'])
    arm = bpy.data.objects['Armature']
    # cabeças paradas na Neutra (a ação Teste_60f troca no quadro 30)
    for o in bpy.data.collections['Heads_Expressions'].objects:
        neutra_o = o.name.endswith('Neutra')
        if o.animation_data:
            o.animation_data.action = None
        o.hide_render = not neutra_o
        o.scale = (1, 1, 1) if neutra_o else (0.001, 0.001, 0.001)
    acao = bpy.data.actions.new('Gestos_Mao')
    arm.animation_data.action = acao
    sc.render.fps = 30
    # (quadro, gesto da mão direita, onda, cabeça (acenar, virar, inclinar))
    roteiro = [(1, 'repouso', 0, (0, 0, 0)), (14, 'positivo', 0, (5, 0, 4)), (20, 'positivo', 0.15, (8, 0, 4)),
               (26, 'positivo', 0, (5, 0, 4)), (42, 'positivo', 0, (4, 0, 3))]
    roteiro += [(54, 'negativo', 0, (0, 0, -5)), (60, 'negativo', -0.15, (3, 0, -6)), (66, 'negativo', 0, (0, 0, -5)), (84, 'negativo', 0, (0, 0, -4))]
    q = 96
    roteiro.append((q, 'negar', 0, (0, 0, 0)))
    for i in range(8):
        q += 4
        lado = 1 if i % 2 == 0 else -1
        roteiro.append((q, 'negar', 16 * lado, (0, -8 * lado, 0)))
    roteiro.append((q + 6, 'negar', 0, (0, 0, 0)))
    q += 18
    roteiro.append((q, 'acenar', 0, (0, 0, 6)))
    for i in range(8):
        q += 5
        lado = 1 if i % 2 == 0 else -1
        roteiro.append((q, 'acenar', 22 * lado, (0, 0, 6)))
    roteiro.append((q + 8, 'acenar', 0, (0, 0, 5)))
    q += 22
    roteiro.append((q, 'repouso', 0, (0, 0, 0)))
    roteiro.append((q + 12, 'repouso', 0, (0, 0, 0)))
    sc.frame_start, sc.frame_end = 1, q + 12
    for quadro, nome, onda, cab in roteiro:
        sc.frame_set(quadro)
        for pb in arm.pose.bones:
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = (1, 0, 0, 0)
        bpy.context.view_layer.update()
        braco, orient, mao_nome = gesto(nome, onda)
        if orient and orient[0] == 'polegar':
            Rm = mao_matriz(arm, 'L', *orient)          # lado esquerdo = termos do gesto
            y = Rm @ mathutils.Vector((0, 1, 0))
            y.z *= 0.35                                  # pulso dobra só um pouco para cima/baixo
            y.z += braco['ante'][2] * 0.5
            braco = dict(braco, ante=tuple(y.normalized()), zdica=tuple(Rm @ mathutils.Vector((0, 0, 1))))
        rep, _, rep_mao = gesto('repouso')
        pose_braco(arm, 'L', **rep)
        mao_pose(arm, 'L', rep_mao)
        pose_braco(arm, 'R', **braco)
        if orient:
            mao_absoluta(arm, 'R', *orient)
        mao_pose(arm, 'R', mao_nome)
        e = mathutils.Euler([math.radians(a) for a in cab], 'XYZ')
        arm.pose.bones['Head_Bone'].rotation_quaternion = e.to_quaternion()
        arm.pose.bones['Neck'].rotation_quaternion = mathutils.Euler([math.radians(a * 0.4) for a in cab], 'XYZ').to_quaternion()
        chave(arm, quadro)
    sc.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('SALVO', arg('--saida'), 'quadros', sc.frame_end)
    glb = arg('--glb')
    if glb:
        opc = dict(filepath=glb, export_format='GLB', export_animation_mode='ACTIONS',
                   export_skins=True, export_yup=True, export_apply=False, export_anim_slide_to_zero=True)
        try:
            bpy.ops.export_scene.gltf(export_merge_animation='ACTION', **opc)
        except TypeError:
            bpy.ops.export_scene.gltf(**opc)
        print('GLB', glb)
    pv = arg('--previa')
    if pv:
        os.makedirs(pv, exist_ok=True)
        alt = med['altura']
        for nome, quadro in (('positivo', 30), ('negativo', 72), ('negar', 104), ('acenar', 150)):
            sc.frame_set(quadro)
            centro = (0, 0, med['punho_L'][2] + 0.05 * alt)
            foto(f'{pv}/{nome}_frente.png', (0, -1, 0.05), centro, alt * 0.75)
            foto(f'{pv}/{nome}_lado.png', (-0.8, -1, 0.1), centro, alt * 0.75)


# ---------------------------------------------------------------- expressões + gestos pela narração
# emoção (léxico do gestos_narracao.py) -> (expressão, gesto da mão direita, gesto da esquerda, cabeça [acenar, virar, inclinar])
MAPA_EMOCAO = {
    'negacao':    ('Serio', 'negar', 'repouso', (2, 0, 0)),
    'raiva':      ('Serio', 'negar', 'repouso', (4, 0, 0)),
    'tristeza':   ('Serio', 'repouso', 'repouso', (8, 0, 4)),
    'afirmacao':  ('Feliz', 'positivo', 'repouso', (5, 0, 4)),
    'carinho':    ('Feliz', 'repouso', 'repouso', (2, 0, 8)),
    'saudacao':   ('Feliz', 'acenar', 'repouso', (0, 0, 6)),
    'despedida':  ('Feliz', 'acenar', 'repouso', (0, 0, 6)),
    'pergunta':   ('Pensativo', 'explicar', 'explicar', (-4, 6, 9)),
    'duvida':     ('Pensativo', 'repouso', 'repouso', (-4, 6, 9)),
    'pensamento': ('Pensativo', 'repouso', 'repouso', (-6, 8, 8)),
    'segredo':    ('Pensativo', 'repouso', 'repouso', (3, 5, 6)),
    'explicacao': ('Neutra', 'explicar', 'explicar', (2, -3, 3)),
    'enfase':     ('Empolgado', 'positivo', 'repouso', (-3, 0, 0)),
    'alegria':    ('Empolgado', 'positivo', 'repouso', (-3, 0, 5)),
    'celebracao': ('Empolgado', 'surpresa', 'surpresa', (-5, 0, 0)),
    'surpresa':   ('Surpresa', 'surpresa', 'surpresa', (-6, 0, -3)),
    'neutro':     ('Neutra', 'repouso', 'repouso', (0, 0, 0)),
}
OSSOS_BRACO = ('UpperArm_', 'ForeArm_', 'Hand_')


def _chave_ossos(arm, nomes, quadro):
    for n in nomes:
        arm.pose.bones[n].keyframe_insert('rotation_quaternion', frame=quadro)


def narracao():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gestos_narracao as GN
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    sc = bpy.context.scene
    fps = 30
    sc.render.fps = fps
    ini, fim = float(arg('--ini', 0)), arg('--fim')
    fim = float(fim) if fim is not None else None
    ws = GN.ler_palavras(arg('--palavras'), ini, fim)
    dur = fim - ini if fim is not None else ws[-1]['fim'] + 0.8
    grupos = GN.frases(ws)
    arm = bpy.data.objects['Armature']
    cabs = {o.name.replace('Head_', ''): o for o in bpy.data.collections['Heads_Expressions'].objects}
    acao = bpy.data.actions.new('Narracao')
    arm.animation_data.action = acao
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
        pb.rotation_quaternion = (1, 0, 0, 0)
    q_fim = int(round(dur * fps)) + 1
    sc.frame_start, sc.frame_end = 1, q_fim
    Q = lambda t: int(round(t * fps)) + 1

    # plano por frase
    plano, eventos = [], []
    ultimo_gesto_fim = -9.0
    for i, g in enumerate(grupos):
        a = GN.analisar(g, i, len(grupos))
        emo = a['emocao'] if a['emocao'] in MAPA_EMOCAO else 'neutro'
        expr, gd, ge, cab = MAPA_EMOCAO[emo]
        if expr not in cabs:
            expr = 'Neutra'
        t0, t1 = g[0]['ini'], g[-1]['fim']
        prox = grupos[i + 1][0]['ini'] if i + 1 < len(grupos) else dur
        # o gesto fica dentro da frase (termina antes da expressão da frase seguinte) e dura pelo menos 1 s
        g_fim = min(t1 + 0.2, prox - 0.1)
        ta = max(t0, a['ancora']['ini'] - 0.5)
        ta = min(ta, max(t0, g_fim - 1.0))
        g_fim = min(g_fim, ta + 2.6)
        tem_gesto = (gd != 'repouso' or ge != 'repouso') and ta - ultimo_gesto_fim > 0.6 and g_fim - ta >= 0.7
        if not tem_gesto:
            gd = ge = 'repouso'
        if tem_gesto:
            ultimo_gesto_fim = g_fim
        plano.append({'frase': i, 't': round(t0, 2), 'texto': a['texto'], 'emocao': emo, 'expressao': expr,
                      'gesto_dir': gd, 'gesto_esq': ge, 'gesto_ini': round(ta, 2), 'gesto_fim': round(g_fim, 2)})
        eventos.append((t0, t1, ta, g_fim, expr, gd, ge, cab))

    # braços: repouso -> gesto (0,3 s) -> segura (com "onda" para negar/acenar/explicar) -> repouso (0,35 s)
    def pose_lado(L, nome, onda):
        braco, orient, mao_nome = gesto(nome, onda)
        if orient and orient[0] == 'polegar':
            Rm = mao_matriz(arm, 'L', *orient)
            y = Rm @ mathutils.Vector((0, 1, 0))
            y.z *= 0.35
            y.z += braco['ante'][2] * 0.5
            braco = dict(braco, ante=tuple(y.normalized()), zdica=tuple(Rm @ mathutils.Vector((0, 0, 1))))
        pose_braco(arm, L, **braco)
        if orient:
            mao_absoluta(arm, L, *orient)
        mao_pose(arm, L, mao_nome)

    def ossos_lado(L):
        n = [o + L for o in OSSOS_BRACO]
        n += ['%s%d_%s' % (d, k, L) for d in DEDOS for k in (1, 2, 3)]
        return n

    def chave_bracos(t, gd, ge, onda_d=0.0, onda_e=0.0):
        q = Q(t)
        sc.frame_set(q)
        for L, nome, onda in (('R', gd, onda_d), ('L', ge, onda_e)):
            for n in ossos_lado(L):
                arm.pose.bones[n].rotation_quaternion = (1, 0, 0, 0)
            bpy.context.view_layer.update()
            pose_lado(L, nome, onda)
            _chave_ossos(arm, ossos_lado(L), q)

    def ondas(nome, k):
        if nome == 'negar':
            return 16 * (1 if k % 2 == 0 else -1)
        if nome == 'acenar':
            return 22 * (1 if k % 2 == 0 else -1)
        if nome == 'explicar':
            return 0.18 * (1 if k % 2 == 0 else -1)
        if nome == 'positivo':
            return 0.12 if k == 0 else 0.0
        return 0.0

    chave_bracos(0, 'repouso', 'repouso')
    for (t0, t1, ta, tf, expr, gd, ge, cab) in eventos:
        if gd == 'repouso' and ge == 'repouso':
            continue
        chave_bracos(max(0, ta - 0.05), 'repouso', 'repouso')
        chave_bracos(ta + 0.3, gd, ge)
        passo = {'negar': 0.14, 'acenar': 0.17, 'explicar': 0.45, 'positivo': 0.25}
        t, k = ta + 0.3, 0
        dt = min(passo.get(gd, 9), passo.get(ge, 9))
        while dt < 9 and t + dt < tf - 0.2:
            t += dt
            chave_bracos(t, gd, ge, ondas(gd, k), ondas(ge, k))
            k += 1
        chave_bracos(tf - 0.35, gd, ge)
        chave_bracos(tf, 'repouso', 'repouso')
    chave_bracos(dur, 'repouso', 'repouso')

    # cabeça: alvo da emoção da frase + balanço suave + "negando" junto do negar
    def ruido(t, sem, per):
        return (math.sin(2 * math.pi * t / per + sem) * 0.6 + math.sin(2 * math.pi * t / (per * 0.53) + sem * 1.7) * 0.4)
    t = 0.0
    while t <= dur + 1e-6:
        alvo = (0, 0, 0)
        for (t0, t1, ta, tf, expr, gd, ge, cab) in eventos:
            if t0 - 0.2 <= t <= t1 + 0.3:
                alvo = cab
                if gd == 'negar' and ta + 0.3 <= t <= tf - 0.1:
                    alvo = (cab[0], 8 * math.sin(2 * math.pi * t / 0.56), cab[2])
        e = (alvo[0] + 2.0 * ruido(t, 0.3, 3.1), alvo[1] + 3.0 * ruido(t, 1.1, 4.3), alvo[2] + 2.0 * ruido(t, 2.2, 3.7))
        q = Q(t)
        arm.pose.bones['Head_Bone'].rotation_quaternion = mathutils.Euler([math.radians(a) for a in e]).to_quaternion()
        arm.pose.bones['Neck'].rotation_quaternion = mathutils.Euler([math.radians(a * 0.4) for a in e]).to_quaternion()
        # respiração (período 3,8 s)
        r = math.sin(2 * math.pi * t / 3.8)
        arm.pose.bones['Spine1'].rotation_quaternion = mathutils.Euler((math.radians(-1.2 * r), 0, 0)).to_quaternion()
        arm.pose.bones['Spine2'].rotation_quaternion = mathutils.Euler((math.radians(-0.8 * r), 0, 0)).to_quaternion()
        _chave_ossos(arm, ('Head_Bone', 'Neck', 'Spine1', 'Spine2'), q)
        t += 0.14

    # expressões: troca seca (constante) no começo da frase (0,1 s antes)
    trocas = [(0.0, 'Neutra')]
    for (t0, t1, ta, tf, expr, gd, ge, cab) in eventos:
        if expr != trocas[-1][1]:
            trocas.append((max(0.0, t0 - 0.1), expr))
    for nome, o in cabs.items():
        if o.animation_data is None:
            o.animation_data_create()
        o.animation_data.action = acao
        o.hide_viewport = False
        for (t, expr) in trocas:
            vis = (nome == expr)
            o.hide_render = not vis
            o.scale = (1, 1, 1) if vis else (0.001, 0.001, 0.001)
            o.keyframe_insert('hide_render', frame=Q(t))
            o.keyframe_insert('scale', frame=Q(t))
        for fc in curvas(o):
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT'
    sc.frame_set(1)
    pl = arg('--plano')
    if pl:
        json.dump({'duracao': dur, 'trocas': trocas, 'frases': plano}, open(pl, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for f in plano:
        print('FRASE %5.2f %-10s %-9s %-9s/%-9s %s' % (f['t'], f['emocao'], f['expressao'], f['gesto_dir'], f['gesto_esq'], f['texto'][:60]))
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('SALVO', arg('--saida'), 'quadros', q_fim)
    glb = arg('--glb')
    if glb:
        opc = dict(filepath=glb, export_format='GLB', export_animation_mode='ACTIONS',
                   export_skins=True, export_yup=True, export_apply=False, export_anim_slide_to_zero=True)
        try:
            bpy.ops.export_scene.gltf(export_merge_animation='ACTION', **opc)
        except TypeError:
            bpy.ops.export_scene.gltf(**opc)
        print('GLB', glb)


# ---------------------------------------------------------------- ombro de boneco de brinquedo
CADEIA_BRACO = ('Shoulder_', 'UpperArm_', 'ForeArm_', 'Hand_')


def _secao(V, P, d, t, larg, raio_max):
    """vértices numa fatia perpendicular ao eixo (P, d) na posição t."""
    rel = V - P
    tt = rel @ d
    perp = rel - np.outer(tt, d)
    dist = np.linalg.norm(perp, axis=1)
    m = (abs(tt - t) < larg) & (dist < raio_max)
    return m, dist


def _eixo(V0, h, t, fracs, raio, larg, filtro=None):
    """eixo do membro pelo centro da caixa de 2 fatias (dobras do tecido não puxam o centro)."""
    comp = float(np.linalg.norm(t - h))
    d = (t - h) / comp
    P = h
    Vf = V0 if filtro is None else V0[filtro]
    for _ in range(3):
        cs = []
        for f in fracs:
            m, _d = _secao(Vf, P, d, f * comp, larg, raio)
            cs.append((Vf[m].min(0) + Vf[m].max(0)) / 2)
        d = (cs[1] - cs[0]) / np.linalg.norm(cs[1] - cs[0])
        P = cs[0] - d * ((cs[0] - h) @ d)
    return P, d, comp


def _lado(co, P, d):
    return float((np.asarray(co) - P) @ d)


def _dist(co, P, d):
    r = np.asarray(co) - P
    return float(np.linalg.norm(r - d * (r @ d)))


def brinquedo():
    """Boneco de brinquedo: braço e perna viram peças rígidas encaixadas em bolas (ombro, cotovelo, joelho).
    - ombro: corta a manga onde ela sai do tronco; bola da cor do moletom com centro afundado no tronco (--fundo);
    - cotovelo: corta no osso do cotovelo; bola do tamanho da manga, centro no meio da manga;
    - joelho: corta no joelho; bola cor de pele;
    - quadril: moletom, cinto e mochila só no tronco; a bermuda acompanha a coxa (embaixo rígida, em cima passa para
      o quadril aos poucos) e a coxa de fora é rígida (cortar a bermuda larga abriria buraco no meio);
    - cada osso gira exatamente no centro da sua bola (o script confere): bola centrada no pivô não abre buraco.
    --teste cria a ação Teste_Juntas (cotovelos e pernas) para conferir."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    sc = bpy.context.scene
    med = json.loads(sc['modular'])
    alt = med['altura']
    corpo = bpy.data.objects['Body']
    arm = bpy.data.objects['Armature']
    folga = float(arg('--folga', 0.004)) * alt / 1.89
    raio_extra = float(arg('--raio', 1.02))
    fundo_ombro = float(arg('--fundo', 0.6))
    V0 = vertices(corpo)
    C0 = cores_vertices(corpo)
    r_, g_, b_ = C0[:, 0], C0[:, 1], C0[:, 2]
    mochila = ((r_ > 0.45) & (g_ > 0.3) & (b_ < 0.32) & (r_ - b_ > 0.25)) | \
              ((r_ > 0.15) & (r_ < 0.65) & (g_ < 0.42) & (b_ < 0.28) & (r_ > g_ + 0.05) & (g_ > b_ - 0.02))
    # mochila só do quadril para cima (o tênis tem amarelo/marrom e ficava preso no tronco)
    mochila &= V0[:, 2] > min(arm.data.bones['UpLeg_' + L].head_local.z for L in 'LR')
    azul = eh_azul(C0)
    pele = eh_pele(C0)
    gi = {g.name: g.index for g in corpo.vertex_groups}
    for L in 'LR':
        for n in ('Spine2', 'Hips') + tuple(x + L for x in ('UpperArm_', 'ForeArm_', 'UpLeg_', 'Leg_')):
            if n not in gi:
                gi[n] = corpo.vertex_groups.new(name=n).index
    B = arm.data.bones

    # materiais das bolas
    mat0 = corpo.data.materials[0]
    bs0 = next((n for n in mat0.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)

    def material(nome, cor):
        m = bpy.data.materials.new(nome)
        m.use_nodes = True
        bs = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        if bs0 is not None:
            for k in ('Roughness', 'Metallic'):
                if not bs0.inputs[k].is_linked:
                    bs.inputs[k].default_value = bs0.inputs[k].default_value
        lin = (*[float(c) ** 2.2 for c in cor], 1.0)
        bs.inputs['Base Color'].default_value = lin
        m.diffuse_color = lin  # prévia (workbench)
        corpo.data.materials.append(m)
        return len(corpo.data.materials) - 1

    # eixos (pose T): braço inteiro reto; perna pela coxa e pela canela (só o lado dela)
    E = {}
    for s, L in ((1, 'L'), (-1, 'R')):
        h, t = np.array(B['UpperArm_' + L].head_local), np.array(B['UpperArm_' + L].tail_local)
        P, d, comp = _eixo(V0, h, t, (0.5, 0.9), 0.06 * alt, 0.006 * alt)
        m, dist = _secao(V0, P, d, 0.6 * comp, 0.006 * alt, 0.08 * alt)
        r_braco = float(np.quantile(dist[m], 0.9))
        t_ombro = None
        for tt in np.arange(-0.05 * comp, 0.6 * comp, 0.002 * alt):
            m, dist = _secao(V0, P, d, tt, 0.003 * alt, 4 * r_braco)
            if m.sum() >= 8 and not (dist[m] > 1.45 * r_braco).any():  # nada do tronco na fatia: só manga
                t_ombro = float(tt) + folga
                break
        t_cot = _lado(B['ForeArm_' + L].head_local, P, d)
        lado_f = V0[:, 0] * s > 0.005 * alt
        hk, tk = np.array(B['Leg_' + L].head_local), np.array(B['Leg_' + L].tail_local)
        Pk, dk, ck = _eixo(V0, hk, tk, (0.15, 0.55), 0.06 * alt, 0.006 * alt, lado_f)
        m, dist = _secao(V0[lado_f], Pk, dk, 0.35 * ck, 0.006 * alt, 0.06 * alt)
        r_perna = float(np.quantile(dist[m], 0.9))
        E[L] = dict(s=s, P=P, d=d, r=r_braco, t_ombro=t_ombro, t_cot=t_cot, Pk=Pk, dk=dk, rk=r_perna, ck=ck)

    def eh_ombro(c, moch, L):
        e = E[L]
        return _lado(c, e['P'], e['d']) > e['t_ombro'] and _dist(c, e['P'], e['d']) < 3 * e['r'] and not moch

    def eh_cotovelo(c, moch, L):
        e = E[L]
        return eh_ombro(c, moch, L) and _lado(c, e['P'], e['d']) > e['t_cot']

    def eh_joelho(c, moch, L):
        e = E[L]
        return (c[0] * e['s'] > 0.005 * alt and _lado(c, e['Pk'], e['dk']) > 0
                and _dist(c, e['Pk'], e['dk']) < 6 * e['rk'] and not moch)  # abaixo do joelho, desse lado, só há a perna

    bm = bmesh.new()
    bm.from_mesh(corpo.data)
    dl = bm.verts.layers.deform.verify()
    lm = bm.verts.layers.int.new('mochila')
    bm.verts.ensure_lookup_table()
    for i, v in enumerate(bm.verts):
        v[lm] = int(mochila[i])

    def face_moch(f):
        return any(v[lm] for v in f.verts)

    mats_bola = set()
    bolas = {}  # vértices das bolas -> osso

    def cortar(Pc, d, r, distal):
        perto = [f for f in bm.faces if f.material_index not in mats_bola
                 and any(abs(_lado(v.co, Pc, d)) < 0.03 * alt for v in f.verts) and _dist(f.calc_center_median(), Pc, d) < 2.2 * r]
        geom = list({e for f in perto for e in f.edges}) + perto + list({v for f in perto for v in f.verts})
        bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-6, plane_co=Pc, plane_no=d)
        fs = {f for f in bm.faces if f.material_index not in mats_bola and distal(f.calc_center_median(), face_moch(f))}
        borda = [e for e in bm.edges if len(e.link_faces) == 2 and ((e.link_faces[0] in fs) != (e.link_faces[1] in fs))]
        bmesh.ops.split_edges(bm, edges=borda)
        anel = [v for f in fs for v in f.verts if abs(_lado(v.co, Pc, d)) < 2e-4 * alt]
        A = np.array([tuple(v.co) for v in set(anel)])
        return A

    def bola(C, R, osso, mi):
        res = bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=R,
                                        matrix=mathutils.Matrix.Translation(mathutils.Vector(C)), calc_uvs=True)
        for v in res['verts']:
            v[dl].clear()
            v[dl][gi[osso]] = 1.0
            bolas[v] = osso
        for f in {f for v in res['verts'] for f in v.link_faces}:
            f.material_index = mi
            f.smooth = True

    def cor_perto(mask, Pc, d):
        idx = np.where(mask & (abs((V0 - Pc) @ d) < 0.03 * alt))[0]
        return np.median(C0[idx], axis=0) if len(idx) else None

    def _hex(h):
        h = h.lstrip('#')
        return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], dtype=np.float32)

    # --cor-ombro / --cor-joelho (hex, ex. #1B2238): cor das bolas quando o moletom não é "azul" ou o joelho é calça
    if arg('--cor-ombro'):
        cor_moletom = _hex(arg('--cor-ombro'))
    else:
        cor_moletom = np.median(np.array([c for c in (cor_perto(azul, E[L]['P'] + E[L]['d'] * E[L]['t_ombro'], E[L]['d']) for L in 'LR') if c is not None]), axis=0)
    if arg('--cor-joelho'):
        cor_pele = _hex(arg('--cor-joelho'))
    else:
        cor_pele = np.median(np.array([c for c in (cor_perto(pele, E[L]['Pk'], E[L]['dk']) for L in 'LR') if c is not None]), axis=0)
    mi_moletom = material('Junta_Moletom', cor_moletom)
    mi_pele = material('Junta_Pele', cor_pele)
    mats_bola = {mi_moletom, mi_pele}

    rel = {}
    pivos = {}
    for L in 'LR':
        e = E[L]
        # ombro
        Pc = e['P'] + e['d'] * e['t_ombro']
        A = cortar(Pc, e['d'], e['r'], lambda c, m, L=L: eh_ombro(c, m, L))
        r_anel = float(np.linalg.norm(A - A.mean(0), axis=1).max())
        C = A.mean(0) - e['d'] * fundo_ombro * r_anel
        R = float(np.linalg.norm(A - C, axis=1).max()) * raio_extra
        bola(C, R, 'UpperArm_' + L, mi_moletom)
        pivos['UpperArm_' + L] = C
        rel['ombro_' + L] = {'centro': [round(float(x), 4) for x in C], 'raio': round(R, 4), 'anel': len(A)}
        # cotovelo
        Pc = e['P'] + e['d'] * e['t_cot']
        A = cortar(Pc, e['d'], e['r'], lambda c, m, L=L: eh_cotovelo(c, m, L))
        C = A.mean(0)
        R = float(np.linalg.norm(A - C, axis=1).max())
        bola(C, R, 'UpperArm_' + L, mi_moletom)
        pivos['ForeArm_' + L] = C
        rel['cotovelo_' + L] = {'centro': [round(float(x), 4) for x in C], 'raio': round(R, 4), 'anel': len(A)}
        # joelho
        A = cortar(e['Pk'], e['dk'], e['rk'], lambda c, m, L=L: eh_joelho(c, m, L))
        C = A.mean(0)
        R = float(np.linalg.norm(A - C, axis=1).max())
        bola(C, R, 'UpLeg_' + L, mi_pele)
        pivos['Leg_' + L] = C
        rel['joelho_' + L] = {'centro': [round(float(x), 4) for x in C], 'raio': round(R, 4), 'anel': len(A)}

    # peça de cada face (mesmas regras do corte) -> peso rígido
    peca_v = {}
    for f in bm.faces:
        if f.material_index in mats_bola:
            continue
        c = f.calc_center_median()
        mo = face_moch(f)
        p = None
        for L in 'LR':
            if eh_ombro(c, mo, L):
                p = ('ForeArm_' if eh_cotovelo(c, mo, L) else 'UpperArm_') + L
            elif eh_joelho(c, mo, L):
                p = 'Leg_' + L
            if p:
                break
        for v in f.verts:
            if p:
                peca_v[v] = p
    braco_g = {gi[n + L] for n in CADEIA_BRACO for L in 'LR' if n + L in gi}
    perna_g = {gi[n + L] for n in ('UpLeg_', 'Leg_', 'Foot_', 'Toe_') for L in 'LR' if n + L in gi}
    z_alto = float(np.mean([B['UpLeg_' + L].head_local.z for L in 'LR']))
    z_joelho = float(np.mean([pivos['Leg_' + L][2] for L in 'LR']))
    z_baixo = z_alto + 0.6 * (z_joelho - z_alto)  # dali para baixo a bermuda é rígida com a coxa
    costura = 0.015 * alt
    cont = {'braco': 0, 'canela': 0, 'tronco': 0, 'quadril': 0}
    for v in bm.verts:
        if v in bolas:
            continue
        w = v[dl]
        p = peca_v.get(v)
        if p and p.split('_')[0] in ('UpperArm', 'ForeArm'):
            w.clear()
            w[gi[p]] = 1.0
            cont['braco'] += 1
        elif p:  # canela: rígida perto do joelho; tornozelo/pé continuam macios
            L = p[-1]
            keep = {gi[n + L] for n in ('Leg_', 'Foot_', 'Toe_') if n + L in gi}
            novo = {g: x for g, x in w.items() if g in keep}
            novo[gi[p]] = novo.get(gi[p], 0) + sum(x for g, x in w.items() if g not in keep)
            e = E[L]
            if _lado(v.co, pivos[p], e['dk']) < 0.6 * e['ck']:
                novo = {gi[p]: 1.0}
            tot = sum(novo.values()) or 1.0
            w.clear()
            for g, x in novo.items():
                if x / tot > 1e-4:
                    w[g] = x / tot
            cont['canela'] += 1
        else:  # tronco
            z = v.co.z
            fora_b = sum(x for g, x in w.items() if g in braco_g)
            for g in [g for g in w.keys() if g in braco_g]:
                del w[g]
            if fora_b:
                w[gi['Spine2']] = w.get(gi['Spine2'], 0) + fora_b
            if z >= z_alto or v[lm]:
                fora_p = sum(x for g, x in w.items() if g in perna_g)
                for g in [g for g in w.keys() if g in perna_g]:
                    del w[g]
                if fora_p:
                    w[gi['Hips']] = w.get(gi['Hips'], 0) + fora_p
                cont['tronco'] += 1
            else:
                k = float(np.clip((z_alto - z) / (z_alto - z_baixo), 0, 1))
                k = k * k * (3 - 2 * k)
                x = v.co.x
                wl = k * float(np.clip(0.5 + x / (2 * costura), 0, 1))
                w.clear()
                if 1 - k > 1e-4:
                    w[gi['Hips']] = 1 - k
                if wl > 1e-4:
                    w[gi['UpLeg_L']] = wl
                if k - wl > 1e-4:
                    w[gi['UpLeg_R']] = k - wl
                cont['quadril'] += 1
    rel['vertices'] = cont
    bm.verts.layers.int.remove(lm)
    bm.to_mesh(corpo.data)
    bm.free()

    # cada osso gira no centro da sua bola
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    pai = {'UpperArm_': 'Shoulder_', 'ForeArm_': 'UpperArm_', 'Leg_': 'UpLeg_'}
    for n, C in pivos.items():
        L = n[-1]
        C = mathutils.Vector(C)
        eb[pai[n[:-1]] + L].tail = C
        eb[n].head = C
    bpy.ops.object.mode_set(mode='OBJECT')
    for n, C in pivos.items():
        erro = (arm.data.bones[n].head_local - mathutils.Vector(C)).length
        assert erro < 1e-5, ('pivô fora do centro da bola', n, erro)
    print('BRINQUEDO', json.dumps(rel))
    medidas = dict(med)
    medidas['brinquedo'] = rel
    sc['modular'] = json.dumps(medidas)

    if '--teste' in ARGV:
        teste_juntas(arm)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('SALVO', arg('--saida'))
    glb = arg('--glb')
    if glb:
        opc = dict(filepath=glb, export_format='GLB', export_animation_mode='ACTIONS',
                   export_skins=True, export_yup=True, export_apply=False, export_anim_slide_to_zero=True)
        try:
            bpy.ops.export_scene.gltf(export_merge_animation='ACTION', **opc)
        except TypeError:
            bpy.ops.export_scene.gltf(**opc)
        print('GLB', glb)
    pv = arg('--previa')
    if pv:
        os.makedirs(pv, exist_ok=True)
        acao = bpy.data.actions.get(arg('--acao', 'Teste_Juntas' if '--teste' in ARGV else 'Teste_60f'))
        if acao:
            arm.animation_data.action = acao
        meio = (0, 0, (med['chao_z'] + med['topo_z']) / 2)
        for q in [int(x) for x in arg('--quadros', '1,20,60,80').split(',')]:
            sc.frame_set(q)
            foto(f'{pv}/q{q:03d}_frente.png', (0, -1, 0.05), meio, alt * 1.05)
            foto(f'{pv}/q{q:03d}_lado.png', (1, -0.15, 0.05), meio, alt * 1.05)
            for L in 'LR':
                for n, tam in (('UpperArm_', 0.3), ('ForeArm_', 0.25), ('Leg_', 0.3)):
                    c = arm.matrix_world @ arm.pose.bones[n + L].head
                    foto(f'{pv}/q{q:03d}_{n[:-1]}_{L}.png', (E[L]['s'] * 0.8, -1, 0.3), c, alt * tam)


def _apontar(arm, nome, L, direcao, zdica):
    f = (lambda v: v) if L == 'L' else espelhar
    pb = arm.pose.bones[nome + L]
    M = eixos(f(direcao), f(zdica)).to_4x4()
    M.translation = pb.head
    pb.matrix = M
    bpy.context.view_layer.update()
    pb.location = (0, 0, 0)


def teste_juntas(arm):
    """Ação Teste_Juntas (120 quadros): cotovelos dobrando e pernas chutando/andando."""
    sc = bpy.context.scene
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, 120
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    acao = bpy.data.actions.new('Teste_Juntas')
    arm.animation_data_create()
    arm.animation_data.action = acao
    rep = gesto('repouso')[0]
    def braco(cot):
        if cot == 'reto':
            return rep
        if cot == '90':
            return dict(braco=(0.22, -0.08, -1), ante=(0.12, -1, 0.02), mao=(0.12, -1, 0.02), zdica=(1, 0, 0), curvar=10)
        return dict(braco=(0.22, -0.12, -1), ante=(0.12, -0.45, 0.88), mao=(0.12, -0.35, 0.93), zdica=(1, 0, 0), curvar=10)
    def perna(g_coxa, g_canela):
        a, b = math.radians(g_coxa), math.radians(g_canela)
        return ((0, -math.sin(a), -math.cos(a)), (0, -math.cos(a), math.sin(a)),
                (0, -math.sin(b), -math.cos(b)), (0, -math.cos(b), math.sin(b)))
    roteiro = [  # quadro, cotovelo L, cotovelo R, (coxa, canela) L, (coxa, canela) R
        (1, 'reto', 'reto', (0, 0), (0, 0)),
        (20, 'reto', '90', (40, -25), (0, 0)),
        (40, 'reto', 'reto', (0, 0), (0, 0)),
        (60, 'flex', 'reto', (0, 0), (40, -25)),
        (80, '90', '90', (-15, -40), (20, 5)),
        (95, '90', '90', (20, 5), (-15, -40)),
        (120, 'reto', 'reto', (0, 0), (0, 0)),
    ]
    for q, cl, cr, pl, pr in roteiro:
        sc.frame_set(q)
        for pb in arm.pose.bones:
            pb.rotation_quaternion = (1, 0, 0, 0)
        bpy.context.view_layer.update()
        pose_braco(arm, 'L', **braco(cl))
        pose_braco(arm, 'R', **braco(cr))
        for L, (gc, gk) in (('L', pl), ('R', pr)):
            if gc or gk:
                yc, zc, yk, zk = perna(gc, gk)
                _apontar(arm, 'UpLeg_', L, yc, zc)
                _apontar(arm, 'Leg_', L, yk, zk)
        chave(arm, q)
    # cabeças: só a Neutra (mesma ação, escala STEP)
    for o in bpy.data.collections['Heads_Expressions'].objects:
        o.animation_data_create()
        o.animation_data.action = acao
        vis = o.name.endswith('Neutra')
        o.hide_render = not vis
        o.scale = (1, 1, 1) if vis else (0.001, 0.001, 0.001)
        o.keyframe_insert('hide_render', frame=1)
        o.keyframe_insert('scale', frame=1)
        for fc in curvas(o):
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT'
    sc.frame_set(1)



# ---------------------------------------------------------------- troca de cabeça (nova geração do Meshy)
def trocar_cabecas():
    """Troca a malha de cabeças já montadas por uma geração nova, sem refazer rig/juntas/animação.
    A nova é encaixada (ICP com escala) na Neutra atual, como no montar; se a trocada for a própria Neutra,
    encaixa na Neutra antiga. O objeto Head_<Nome> continua o mesmo (osso pai, ação, visibilidade)."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    sc = bpy.context.scene
    med = json.loads(sc['modular'])
    ref = vertices(bpy.data.objects['Head_Neutra'])
    info = med.get('cabecas', {})
    for nome, cam in [p.split('=') for p in arg('--cabecas').split(',')]:
        o = bpy.data.objects['Head_' + nome]
        alvo = vertices(o) if nome == 'Neutra' else ref
        novo = importar(cam, 'tmp_' + nome)
        F = vertices(novo)
        s0 = np.ptp(alvo[:, 2]) / np.ptp(F[:, 2])
        t0 = alvo.mean(0) - s0 * F.mean(0)
        s, R, t, err = icp_escala(F, alvo, s0, np.eye(3), t0)
        novo.data.transform(matriz(s, R, t))
        novo.data.update()
        malha = novo.data
        bpy.data.objects.remove(novo, do_unlink=True)
        o.data = malha
        malha.name = 'Head_' + nome
        ang = math.degrees(math.acos(max(-1, min(1, (np.trace(R) - 1) / 2))))
        info[nome] = {'escala': round(float(s), 4), 'giro_graus': round(ang, 2), 'erro_mediano': round(err, 4), 'arquivo': os.path.basename(cam)}
        print('TROCADA', nome, info[nome])
    med['cabecas'] = info
    sc['modular'] = json.dumps(med)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('SALVO', arg('--saida'))


# ---------------------------------------------------------------- pintura à mão (Blender com janela)
def _texels_compartilhados(me, W, H, uv_nome=None):
    """Máscara (H, W) dos pixels da textura usados por 2 lugares distantes da malha (UV sobreposto)."""
    me.calc_loop_triangles()
    lay = me.uv_layers[uv_nome] if uv_nome else me.uv_layers.active
    uv = np.empty(len(me.loops) * 2, np.float32); lay.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    alt = np.ptp(co[:, 2])
    dono = np.full((H, W, 3), np.nan, np.float32)
    ruim = np.zeros((H, W), bool)
    for t in me.loop_triangles:
        U = uv[list(t.loops)] * (W, H); P = co[list(t.vertices)]
        x0, y0 = np.floor(U.min(0)).astype(int); x1, y1 = np.ceil(U.max(0)).astype(int)
        x0 = max(x0, 0); y0 = max(y0, 0); x1 = min(x1, W - 1); y1 = min(y1, H - 1)
        if x1 < x0 or y1 < y0:
            continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        a, b, c = U
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(d) < 1e-12:
            continue
        l1 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / d
        l2 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / d
        l3 = 1 - l1 - l2
        m = (l1 > -0.01) & (l2 > -0.01) & (l3 > -0.01)
        if not m.any():
            continue
        pts = l1[m, None] * P[0] + l2[m, None] * P[1] + l3[m, None] * P[2]
        xi = X[m].astype(int); yi = Y[m].astype(int)
        ant = dono[yi, xi]; tem = ~np.isnan(ant[:, 0])
        longe = tem & (np.linalg.norm(ant - pts, axis=1) > 0.03 * alt)
        ruim[yi[longe], xi[longe]] = True
        dono[yi[~tem], xi[~tem]] = pts[~tem]
    return ruim


def _preencher_vizinhos(cor, valido, buraco, margem=8):
    """Preenche os pixels de `buraco` com a cor do pixel válido mais perto; depois engorda as ilhas `margem` px (sangria)."""
    H, W = valido.shape
    inv = ~valido
    borda = valido & (np.roll(inv, 1, 0) | np.roll(inv, -1, 0) | np.roll(inv, 1, 1) | np.roll(inv, -1, 1))
    by, bx = np.nonzero(borda)
    kd = KDTree(len(by))
    for k in range(len(by)):
        kd.insert((float(bx[k]), float(by[k]), 0.0), k)
    kd.balance()
    hy, hx = np.nonzero(buraco & ~valido)
    for y, x in zip(hy, hx):
        _, k, _ = kd.find((float(x), float(y), 0.0))
        cor[y, x] = cor[by[k], bx[k]]
    v = valido | buraco
    for _ in range(margem):
        soma = np.zeros_like(cor); n = np.zeros((H, W), np.float32)
        for sh, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
            vs = np.roll(v, sh, ax)
            soma += np.roll(cor, sh, ax) * vs[..., None]; n += vs
        novo = ~v & (n > 0)
        cor[novo] = soma[novo] / n[novo][:, None]
        v |= novo
    return cor


def _uv_xatlas(me, camada, T, folga_px):
    """UV sem sobreposição com xatlas (MIT): cartas e empacotamento melhores que o smart project. Escreve em `camada`."""
    libs_extras()
    import xatlas
    nv = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', nv)
    assert (nv == 3).all(), 'xatlas aqui só com malha toda em triângulos (a do Meshy é); use --metodo smart'
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    me.calc_loop_triangles()
    tri_v = np.array([t.vertices[:] for t in me.loop_triangles], np.uint32)
    tri_l = np.array([t.loops[:] for t in me.loop_triangles], np.int64)
    at = xatlas.Atlas()
    at.add_mesh(co, tri_v)
    po = xatlas.PackOptions(); po.resolution = T; po.padding = folga_px; po.bilinear = True; po.rotate_charts = True
    at.generate(xatlas.ChartOptions(), po)
    vmap, ind, uvs = at[0]
    assert len(ind) == len(tri_l), 'xatlas mudou o número de triângulos'
    uv = np.zeros((len(me.loops), 2), np.float32)
    uv[tri_l.ravel()] = uvs[ind.ravel()]
    camada.data.foreach_set('uv', uv.ravel())
    print('XATLAS cartas', at.chart_count, 'ocupação %.1f%%' % (100 * at.utilization[0] if hasattr(at.utilization, '__len__') else 100 * at.utilization))


def refazer_uv():
    """UV novo sem sobreposição para pintar à mão (o UV do Meshy reaproveita pedaços da imagem em 2 lugares).
    Fonte: a textura atual do arquivo de pintura. Os pixels que eram compartilhados viram buraco no UV novo
    e recebem a cor da vizinhança de cada lugar (boné fica amarelo, faixa fica azul)."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    nome = arg('--cabeca', 'Neutra')
    o = bpy.data.objects['Head_' + nome]
    _uma_textura(o)
    me = o.data
    img_atual = textura(o)
    W, H = img_atual.size
    uv_velho = me.uv_layers.active.name
    ruim = _texels_compartilhados(me, W, H)
    for _ in range(2):  # engorda 2 px
        r = ruim.copy()
        r[1:] |= ruim[:-1]; r[:-1] |= ruim[1:]; r[:, 1:] |= ruim[:, :-1]; r[:, :-1] |= ruim[:, 1:]
        ruim = r
    print('PIXELS compartilhados', int(ruim.sum()), 'de', W * H)
    mk = np.zeros((H, W, 4), np.float32)
    mk[..., 0] = ruim; mk[..., 1] = 1; mk[..., 3] = 1
    img_mask = bpy.data.images.new('mask_tmp', W, H, alpha=True)
    img_mask.colorspace_settings.name = 'Non-Color'
    img_mask.pixels.foreach_set(mk.ravel())
    # UV novo
    novo = me.uv_layers.new(name='UV_pintura')
    me.uv_layers.active = novo
    for x in bpy.context.selected_objects:
        x.select_set(False)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    T = int(arg('--res', '4096'))
    metodo = arg('--metodo', 'xatlas')
    if metodo == 'xatlas':
        _uv_xatlas(me, novo, T, int(arg('--folga-px', '12')))
    else:
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=math.radians(float(arg('--angulo', '30'))), island_margin=0.0, area_weight=0.0, scale_to_bounds=True)
        # 30° + pack: 0 sobreposição. Margem 0,003 (~12 px em 4096): com 0,0015 a sangria ficava curta (risquinhos nas bordas)
        bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=float(arg('--margem', '0.003')), shape_method='CONCAVE')
        bpy.ops.object.mode_set(mode='OBJECT')
    mat_orig = o.active_material
    slots = [s.material for s in o.material_slots]
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 1

    def assar(fonte, interp, cs):
        alvo = bpy.data.images.new('bake_tmp', T, T, alpha=False)
        alvo.colorspace_settings.name = cs
        tmp = bpy.data.materials.new('bake_tmp'); tmp.use_nodes = True
        nt = tmp.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        uvn = nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map = uv_velho
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = fonte; tx.interpolation = interp
        em = nt.nodes.new('ShaderNodeEmission')
        out = nt.nodes.new('ShaderNodeOutputMaterial')
        nt.links.new(uvn.outputs['UV'], tx.inputs['Vector'])
        nt.links.new(tx.outputs['Color'], em.inputs['Color'])
        nt.links.new(em.outputs[0], out.inputs['Surface'])
        tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = alvo
        nt.nodes.active = tn
        for s in o.material_slots:
            s.material = tmp
        bpy.ops.object.bake(type='EMIT', margin=0, use_clear=True)
        px = np.empty(T * T * 4, np.float32); alvo.pixels.foreach_get(px)
        bpy.data.images.remove(alvo); bpy.data.materials.remove(tmp)
        return px.reshape(T, T, 4)

    cor = assar(img_atual, 'Linear', 'sRGB')[..., :3].copy()
    mb = assar(img_mask, 'Closest', 'Non-Color')
    for s, mt in zip(o.material_slots, slots):
        s.material = mt
    cobre = mb[..., 1] > 0.5
    buraco = cobre & (mb[..., 0] > 0.5)
    print('BURACOS no UV novo', int(buraco.sum()), 'cobertos', int(cobre.sum()))
    cor = _preencher_vizinhos(cor, cobre & ~buraco, buraco, margem=16)
    alvo = bpy.data.images.new('Textura_' + nome + '_uvnova', T, T, alpha=False)
    sai = np.ones((T, T, 4), np.float32); sai[..., :3] = cor
    alvo.pixels.foreach_set(sai.ravel())
    # UV novo vira o único (no lugar do velho), para o GLB e para o rig
    arr = np.empty(len(me.loops) * 2, np.float32)
    me.uv_layers['UV_pintura'].data.foreach_get('uv', arr)
    me.uv_layers[uv_velho].data.foreach_set('uv', arr)
    me.uv_layers.remove(me.uv_layers['UV_pintura'])
    me.uv_layers.active = me.uv_layers[uv_velho]
    png = arg('--png')
    alvo.filepath_raw = png; alvo.file_format = 'PNG'; alvo.save()
    ext = bpy.data.images.load(png, check_existing=False)
    ext.name = 'Textura_' + nome
    for n in mat_orig.node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image = ext
    resto = _texels_compartilhados(me, T, T)
    print('COMPARTILHADOS depois', int(resto.sum()))
    for im in (img_mask, alvo):
        bpy.data.images.remove(im)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('PRONTO', arg('--saida'), png)


VISTAS8 = (('frente', (0, -1, 0.15)), ('34e', (-0.7, -0.7, 0.2)), ('34d', (0.7, -0.7, 0.2)), ('lado_e', (-1, -0.1, 0.15)),
           ('lado_d', (1, -0.1, 0.15)), ('34tras', (0.6, 0.6, 0.3)), ('tras', (0, 1, 0.3)), ('cima', (0.2, 0.6, 1)))


def _checar_malha(o):
    """Números de malha: normais viradas (arestas com faces de sentido oposto), bordas abertas, pedaços, vértices duplicados, materiais sem imagem."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    viradas = 0
    for e in bm.edges:
        if len(e.link_loops) == 2:
            l1, l2 = e.link_loops
            if l1.vert is l2.vert:
                viradas += 1
    borda = sum(1 for e in bm.edges if e.is_boundary)
    kd = KDTree(len(bm.verts))
    for v in bm.verts:
        kd.insert(v.co, v.index)
    kd.balance()
    dup = sum(1 for v in bm.verts if len(kd.find_range(v.co, 1e-5)) > 1)
    # pedaços (componentes conectados)
    pai = list(range(len(bm.verts)))
    def raiz(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]; i = pai[i]
        return i
    for e in bm.edges:
        a, b = raiz(e.verts[0].index), raiz(e.verts[1].index)
        if a != b:
            pai[a] = b
    pedacos = len({raiz(i) for i in range(len(bm.verts))})
    bm.free()
    sem_img = []
    for m in o.data.materials:
        if m and m.node_tree and not any(n.type == 'TEX_IMAGE' and n.image for n in m.node_tree.nodes):
            sem_img.append(m.name)
    furos = None
    try:
        libs_extras(); import pymeshlab
        me = o.data
        co = np.empty(len(me.vertices) * 3, np.float64); me.vertices.foreach_get('co', co)
        me.calc_loop_triangles()
        f = np.array([t.vertices[:] for t in me.loop_triangles], np.int32)
        ms = pymeshlab.MeshSet(); ms.add_mesh(pymeshlab.Mesh(co.reshape(-1, 3), f))
        tm = ms.get_topological_measures()
        furos = int(tm.get('number_holes', -1))
        if furos < 0:  # o pymeshlab não conta furos em malha não-manifold: informa as arestas problemáticas
            furos = 'n/d (%d arestas não-manifold, %d de borda)' % (tm['non_two_manifold_edges'], tm['boundary_edges'])
    except Exception as ex:
        print('pymeshlab indisponível:', ex)
    return dict(normais_viradas=viradas, arestas_borda=borda, furos_pymeshlab=furos, pedacos=pedacos,
                vertices_duplicados=dup, uv=len(o.data.uv_layers), materiais_sem_imagem=sem_img)


def conferir_cabecas():
    """Conferência das cabeças de expressão de um rig (ou .blend com objetos Head_*).
    Mesma câmera para todas, 8 vistas, cor chapada. Mede o 'pulo' na troca de cabeça FORA do rosto (faixa de cima: boné/cabelo)
    comparando cada cabeça com a de referência; gera sobreposição colorida (ciano = só na ref., amarelo = só na cabeça,
    vermelho = cor diferente) e os números de malha. Não altera nada.
    Uso: conferir_cabecas --entrada rig.blend --saida pasta [--ref Neutra] [--res 512] [--limite 1.0] [--faixa 0.3 (fração de cima da altura)]
         [--faixa-baixo 0.3 --limite-baixo 5.0]  faixa de BAIXO (queixo/barba): mede só a SILHUETA (o queixo é do remendo e
                                                 muda de propósito); padrão 0 = desligada (comportamento antigo)
         [--barro]  teste do barro: cinza, sem textura, sol rasante da esquerda e da direita (frente, 3/4 esq, 3/4 dir)"""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    out = arg('--saida'); os.makedirs(out, exist_ok=True)
    R = int(arg('--res', '512')); ref = 'Head_' + arg('--ref', 'Neutra'); lim = float(arg('--limite', '1.0'))
    cab = sorted([o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('Head_')], key=lambda o: o.name != ref)
    assert cab and cab[0].name == ref, 'cabeça de referência não encontrada: ' + ref
    for o in bpy.data.objects:
        if o.type == 'MESH' and o not in cab:
            o.hide_render = True
    for o in cab:
        if o.animation_data:
            o.animation_data_clear()
        o.scale = (1, 1, 1); o.hide_render = False; o.hide_viewport = False
    sc = bpy.context.scene; sc.frame_set(1)
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'TEXTURE'
    sc.render.resolution_x = sc.render.resolution_y = R; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ mathutils.Vector(c) for o in cab for c in o.bound_box]
    cen = sum(pts, mathutils.Vector()) / len(pts); r = max((p - cen).length for p in pts)
    cam = bpy.data.objects.new('cam_conf', bpy.data.cameras.new('cam_conf')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.1 * r
    imgs = {}
    for o in cab:
        for x in cab:
            x.hide_render = x is not o
        for nv, d in VISTAS8:
            d = mathutils.Vector(d).normalized(); cam.location = cen + d * 4 * r
            cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
            f = os.path.join(out, '%s_%s.png' % (o.name[5:], nv)); sc.render.filepath = f
            bpy.ops.render.render(write_still=True)
            im = bpy.data.images.load(f); a = np.empty(R * R * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
            imgs[(o.name, nv)] = a.reshape(R, R, 4)
    fb = float(arg('--faixa-baixo', '0') or 0); lim_b = float(arg('--limite-baixo', '') or lim)
    rel = {'ref': ref, 'cabecas': {}}
    if fb > 0:
        rel['faixa_baixo'] = {'fracao': fb, 'limite_pct': lim_b, 'medida': 'silhueta (sem cor)'}
    linhas = []
    for o in cab:
        info = _checar_malha(o); info['pulo_pct_por_vista'] = {}
        if o.name != ref:
            tiras = []
            if fb > 0:
                info['pulo_baixo_pct_por_vista'] = {}
            for nv, _ in VISTAS8:
                A = imgs[(ref, nv)]; Bm = imgs[(o.name, nv)]
                ma, mb = A[..., 3] > 0.5, Bm[..., 3] > 0.5
                uni = ma | mb
                ys = np.nonzero(uni.any(1))[0]
                topo = np.zeros_like(uni)
                if len(ys):  # imagem de baixo para cima: o alto da cabeça são as linhas de índice maior
                    y1, y0 = ys.max(), ys.min(); topo[int(y1 - float(arg('--faixa', '0.3')) * (y1 - y0)):y1 + 1] = True
                cor = np.abs(A[..., :3] - Bm[..., :3]).max(-1) > 0.12
                dif = (ma ^ mb) | (ma & mb & cor)
                pct = 100.0 * (dif & topo).sum() / max(1, (uni & topo).sum())
                info['pulo_pct_por_vista'][nv] = round(float(pct), 2)
                if fb > 0:  # faixa de baixo (linhas de índice menor): só silhueta
                    baixo = np.zeros_like(uni)
                    if len(ys):
                        baixo[y0:int(y0 + fb * (y1 - y0)) + 1] = True
                    pb = 100.0 * ((ma ^ mb) & baixo).sum() / max(1, (uni & baixo).sum())
                    info['pulo_baixo_pct_por_vista'][nv] = round(float(pb), 2)
                ov = np.zeros((R, R, 4), np.float32); ov[..., 3] = 1
                ov[ma & mb] = (0.55, 0.55, 0.55, 1); ov[ma & ~mb] = (0, 1, 1, 1); ov[mb & ~ma] = (1, 1, 0, 1); ov[ma & mb & cor] = (1, 0, 0, 1)
                ov[topo & ~uni] = (0.12, 0.12, 0.2, 1)
                if fb > 0:
                    ov[baixo & ~uni] = (0.2, 0.12, 0.12, 1)
                tiras.append(ov)
            folha = np.concatenate(tiras, axis=1)
            im = bpy.data.images.new('ov', folha.shape[1], folha.shape[0]); im.pixels.foreach_set(folha.ravel())
            im.filepath_raw = os.path.join(out, 'pulo_%s.png' % o.name[5:]); im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
            pior = max(info['pulo_pct_por_vista'].values())
            info['pulo_pior_pct'] = pior
            info['pulo_ok'] = pior <= lim
            if fb > 0:
                pb = max(info['pulo_baixo_pct_por_vista'].values())
                info['pulo_baixo_pior_pct'] = pb
                info['pulo_baixo_ok'] = pb <= lim_b
        rel['cabecas'][o.name] = info
        linhas.append('%-16s pulo_max=%-6s normais_viradas=%-4d furos=%-5s pedacos=%-5d duplicados=%-6d sem_imagem=%s' % (
            o.name, info.get('pulo_pior_pct', '-'), info['normais_viradas'], info['furos_pymeshlab'], info['pedacos'],
            info['vertices_duplicados'], info['materiais_sem_imagem']) + (
            '  pulo_baixo_max=%s' % info.get('pulo_baixo_pior_pct', '-') if fb > 0 else ''))
    json.dump(rel, open(os.path.join(out, 'conferencia.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('CONFERENCIA (pulo = %% de pixels diferentes na faixa de cima, limite %.2f%%)' % lim)
    if fb > 0:
        print('  faixa de baixo: %.0f%% da altura, só silhueta, limite %.2f%% (a vista "cima" mostra a nuca nessa faixa)' % (fb * 100, lim_b))
    for l in linhas:
        print('  ' + l)
    if '--barro' in ARGV:
        _barro_cabecas(cab, out, cen, r, R)


def _barro_cabecas(cab, out, cen, r, R):
    """Teste do barro (regra de 04/12/2026): material cinza sem textura e sol forte rasante de um lado, depois do outro.
    Mostra degrau, caroço e vinco de emenda que a textura esconde. Gera barro_<Nome>_<lado>_<vista>.png e barro_<lado>.png (tira)."""
    sc = bpy.context.scene
    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            sc.render.engine = eng; break
        except TypeError:
            pass
    try:
        sc.eevee.taa_render_samples = 16
    except Exception:
        pass
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w_barro'); sc.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 0.92, 1); bg.inputs[1].default_value = 0.35
    mb = bpy.data.materials.new('barro'); mb.use_nodes = True
    p = next(n for n in mb.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = (0.45, 0.45, 0.45, 1); p.inputs['Roughness'].default_value = 0.5
    bpy.context.view_layer.material_override = mb
    luz = bpy.data.objects.new('sol_barro', bpy.data.lights.new('sol_barro', 'SUN')); sc.collection.objects.link(luz)
    luz.data.energy = 4.0; luz.data.angle = math.radians(3)
    cam = sc.camera
    vistas = [v for v in VISTAS8 if v[0] in ('frente', '34e', '34d')]
    for lado, dl in (('esq', (-1.0, -0.6, 0.5)), ('dir', (1.0, -0.6, 0.5))):   # mesmas direções do rend3.py da casca única
        luz.rotation_euler = (-mathutils.Vector(dl).normalized()).to_track_quat('-Z', 'Y').to_euler()
        tira = []
        for o in cab:
            for x in cab:
                x.hide_render = x is not o
            linha = []
            for nv, d in vistas:
                d = mathutils.Vector(d).normalized(); cam.location = cen + d * 4 * r
                cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
                f = os.path.join(out, 'barro_%s_%s_%s.png' % (o.name[5:], lado, nv)); sc.render.filepath = f
                bpy.ops.render.render(write_still=True)
                im = bpy.data.images.load(f); a = np.empty(R * R * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
                linha.append(a.reshape(R, R, 4))
            tira.append(np.concatenate(linha, axis=1))
        folha = np.concatenate(tira[::-1], axis=0)   # imagem de baixo para cima: a referência fica na linha de cima
        im = bpy.data.images.new('barro', folha.shape[1], folha.shape[0]); im.pixels.foreach_set(folha.ravel())
        im.filepath_raw = os.path.join(out, 'barro_%s.png' % lado); im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
    bpy.context.view_layer.material_override = None
    print('BARRO', out, 'barro_esq.png / barro_dir.png')


def trocar_malhas():
    """Troca a MALHA (com materiais e texturas) das cabeças do rig pela de arquivos pintar_<nome>.blend
    que estão no MESMO referencial local (saídas de preparar_pintura/refazer_uv/casca única). Osso pai, ação e chaves ficam.
    [--cabelo Cabelo.blend]: põe também a peça de cabelo separada (objeto "Cabelo", scripts/casca_unica/cabelo.py),
    presa ao mesmo osso das cabeças, sempre visível, escala 1 e sem ação; a textura igual à da casca entra uma vez só."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    pasta = arg('--pasta')
    nomes = [n.strip() for n in arg('--cabecas', 'Neutra,Feliz,Surpresa,Empolgado,Pensativo,Serio').split(',') if n.strip()]
    vistas = {}

    def uma_textura(malha):
        for m in malha.materials:
            if m and m.node_tree:
                for n in m.node_tree.nodes:
                    if n.type == 'TEX_IMAGE' and n.image:
                        chave = os.path.normcase(os.path.abspath(bpy.path.abspath(n.image.filepath, library=n.image.library))) if n.image.filepath else n.image.name
                        if chave in vistas and vistas[chave] is not n.image:
                            velha = n.image; n.image = vistas[chave]  # mesma textura (ex.: casca única): uma cópia só
                            if velha.users == 0:
                                bpy.data.images.remove(velha)
                        else:
                            vistas[chave] = n.image
                            if not n.image.packed_file:
                                n.image.pack()
    for nome in nomes:
        arq = os.path.join(pasta, 'pintar_' + nome.lower() + '.blend')
        with bpy.data.libraries.load(arq, link=False) as (src, dst):
            dst.objects = ['Head_' + nome]
        novo = dst.objects[0]
        o = bpy.data.objects['Head_' + nome]
        assert not o.vertex_groups or o.parent_type == 'BONE', 'cabeça com grupos de vértices: precisa transferir pesos'
        malha = novo.data
        o.data = malha
        o.data.name = 'Head_' + nome + '_malha'
        for sl_o, sl_n in zip(o.material_slots, novo.material_slots):
            sl_o.link = 'DATA'
        uma_textura(malha)
        bpy.data.objects.remove(novo, do_unlink=True)
        print('TROCADA', nome, len(malha.vertices), 'vértices', [m.name for m in malha.materials])
    if arg('--cabelo'):
        assert 'Cabelo' not in bpy.data.objects, 'o rig já tem um objeto Cabelo'
        with bpy.data.libraries.load(arg('--cabelo'), link=False) as (src, dst):
            dst.objects = ['Cabelo']
        c = dst.objects[0]
        h = bpy.data.objects['Head_' + nomes[0]]
        for col in h.users_collection:
            col.objects.link(c)
        if c.animation_data:
            c.animation_data_clear()
        # mesmo pai e referencial das cabeças; as cabeças trocam pela escala (0,001 escondida), o cabelo fica sempre em 1
        c.parent = h.parent
        c.parent_type = h.parent_type
        if h.parent_type == 'BONE':
            c.parent_bone = h.parent_bone
        c.matrix_parent_inverse = h.matrix_parent_inverse.copy()
        c.location = h.location.copy()
        c.rotation_mode = h.rotation_mode
        c.rotation_euler = h.rotation_euler.copy(); c.rotation_quaternion = h.rotation_quaternion.copy()
        c.scale = (1, 1, 1)
        c.hide_render = c.hide_viewport = False
        uma_textura(c.data)
        print('CABELO', len(c.data.vertices), 'vértices, pai', c.parent.name if c.parent else None, c.parent_bone, [m.name for m in c.data.materials])
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('PRONTO', arg('--saida'))


def preparar_pintura():
    """Arquivo só com a cabeça escolhida, textura num PNG externo (para pintar no modo Texture Paint e salvar com Alt+S)."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    nome = arg('--cabeca', 'Neutra')
    o = bpy.data.objects['Head_' + nome]
    if o.animation_data:
        o.animation_data_clear()
    mw = o.matrix_world.copy()
    o.parent = None
    o.matrix_world = mw
    o.scale = (1, 1, 1)
    o.location = (0, 0, 0)
    o.hide_render = o.hide_viewport = False
    o.hide_set(False)
    _uma_textura(o)
    for x in list(bpy.data.objects):
        if x is not o:
            bpy.data.objects.remove(x, do_unlink=True)
    if o.name not in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.link(o)
    img = textura(o)
    W, H = img.size
    px = np.empty(W * H * 4, dtype=np.float32)
    img.pixels.foreach_get(px)
    png = arg('--png')
    os.makedirs(os.path.dirname(png), exist_ok=True)
    tmp = bpy.data.images.new('tmp_export', W, H, alpha=True)
    tmp.pixels.foreach_set(px)
    tmp.filepath_raw = png
    tmp.file_format = 'PNG'
    tmp.save()
    bpy.data.images.remove(tmp)
    ext = bpy.data.images.load(png)
    ext.name = 'Textura_' + nome
    for n in o.active_material.node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image = ext
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('PRONTO', arg('--saida'), png)


def aplicar_pintura():
    """Põe a textura pintada (PNG) na cabeça do rig e salva um rig novo."""
    bpy.ops.wm.open_mainfile(filepath=arg('--entrada'))
    nome = arg('--cabeca', 'Neutra')
    o = bpy.data.objects['Head_' + nome]
    uv_de = arg('--uv-de', None)
    if uv_de:
        with bpy.data.libraries.load(uv_de, link=False) as (src, dst):
            dst.objects = ['Head_' + nome]
        o2 = dst.objects[0]
        assert len(o2.data.loops) == len(o.data.loops), 'malhas diferentes'
        arr = np.empty(len(o.data.loops) * 2, np.float32)
        o2.data.uv_layers.active.data.foreach_get('uv', arr)
        o.data.uv_layers.active.data.foreach_set('uv', arr)
        bpy.data.objects.remove(o2, do_unlink=True)
        print('UV copiado de', uv_de)
    _uma_textura(o)
    nova = bpy.data.images.load(arg('--png'))
    nova.name = 'Textura_' + nome + '_pintada'
    nova.pack()
    for n in o.active_material.node_tree.nodes:
        if n.type == 'TEX_IMAGE':
            n.image = nova
    bpy.ops.wm.save_as_mainfile(filepath=arg('--saida'))
    print('APLICADA', nome, arg('--saida'))


if __name__ == '__main__' and ARGV:
    fase = ARGV[0]
    if fase == 'montar':
        montar()
    elif fase == 'silhueta':
        silhueta()
    elif fase == 'gestos':
        gestos()
    elif fase == 'narracao':
        narracao()
    elif fase == 'brinquedo':
        brinquedo()
    elif fase == 'trocar_cabecas':
        trocar_cabecas()
    elif fase == 'preparar_pintura':
        preparar_pintura()
    elif fase == 'aplicar_pintura':
        aplicar_pintura()
    elif fase == 'refazer_uv':
        refazer_uv()
    elif fase == 'trocar_malhas':
        trocar_malhas()
    elif fase == 'conferir_cabecas':
        conferir_cabecas()
    elif fase == 'rig':
        rig()
