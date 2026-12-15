# -*- coding: utf-8 -*-
"""Acessórios procedurais (grátis, sem Meshy): ÓCULOS e RELÓGIO, feitos no Blender e ajustados à malha do personagem.

Uso (sempre pela trava de um Blender por vez):
  bash "C:/GE_Studio/05-ferramentas/blender-fila/blender1.sh" --python scripts/acessorios.py -- \
      --entrada montagem_v5.blend --saida acessorios_v1.blend [--previa pasta] [--cabeca Neutra] \
      [--oculos "dz=0.001,largura=1.05"] [--relogio "x=0.548,largura=0.032"] [--sem-oculos] [--sem-relogio]

O que faz (não cria ossos nem parentesco: o rig é feito depois por outra etapa):
  Oculos  : armação grossa preta retangular (estilo wayfarer da referência), ponte, plaquetas de nariz, 2 hastes, lentes
            transparentes (material de vidro com alfa), detalhe laranja pequeno. Medido na cabeça (olhos, sobrancelhas, orelhas,
            nariz) e empurrado para a frente até ficar com folga (padrão 2,5 mm) da pele. Confere TODAS as cabeças Head_*.
  Relogio : pulseira preta em anel que segue a seção do pulso esquerdo (+X), caixa redonda escura no dorso (+Z) com aro mais claro,
            mostrador com marcas e ponteiros. Apaga do Body as faces escuras do relógio antigo do Meshy, se o buraco ficar coberto.
  Propriedades personalizadas: Oculos['osso_pai']='Head_Bone'; Relogio['osso_pai']='ForeArm_L' (alternativo 'Hand_L').
  Objetos ficam com transformação aplicada (loc 0, rot 0, escala 1; vértices em coordenadas do mundo, como o resto da cena).

Ajustes finos: --oculos "k=v,..." e --relogio "k=v,..." (chaves em PARAMS_OCULOS / PARAMS_RELOGIO abaixo; valores em metros
na escala do personagem, que tem ~1,9 m). Nunca sobrescreve: se a saída ou a pasta de prévias existirem, para (use --sobrescrever).
Saídas extras: <saida>.acessorios.json (medidas, folgas por cabeça, faces do relógio antigo).
"""
import bpy, bmesh, sys, os, math, json
import numpy as np
import mathutils
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []


def arg(nome, padrao=None):
    if nome in ARGV:
        return ARGV[ARGV.index(nome) + 1]
    return padrao


def flag(nome):
    return nome in ARGV


def log(*a):
    print('ACESS', *a, flush=True)


# ------------------------------------------------------------------ parâmetros
PARAMS_OCULOS = dict(
    folga=0.0025,        # folga mínima entre armação e pele (m)
    largura=1.0,         # multiplica a largura das lentes (e o afastamento entre elas)
    altura=1.0,          # multiplica a altura da lente
    ow_k=0.77,           # abertura da lente / distância entre as pupilas
    oh=0.042,            # altura da abertura da lente (m)
    sep_k=1.14,          # distância entre centros das lentes / distância entre pupilas
    t_top=0.0085, t_bot=0.0065, t_out=0.0085, t_in=0.0060,   # espessura do aro: cima, baixo, lado de fora, lado do nariz
    prof=0.0130,         # profundidade da armação (frente-trás)
    raio_b=0.0018,       # arredondado da seção do aro
    r_top=0.0045, r_bot=0.0110, r_bot_nariz=0.0210, inset=0.0020,   # cantos da lente (cima quadrado, baixo redondo, canto do nariz mais aberto)
    inclina=6.0,         # inclinação da armação (graus): a parte de baixo vem para a frente (o nariz é mais saliente embaixo)
    curva=8.0,           # curvatura da armação (graus): a ponta de fora de cada lente vai para trás, acompanhando o rosto
    topo_k=0.0,          # o topo da armação fica este tanto ACIMA do fundo da sobrancelha (0 = logo abaixo dela)
    margem_olho=0.0012,  # folga entre o topo do olho e o topo da abertura da lente
    t_top_min=0.0045,    # espessura mínima da barra de cima (se o vão não couber, a armação sobe e cobre a sobrancelha)
    dx=0.0, dy=0.0, dz=0.0,   # deslocamentos finais (m): dy>0 aproxima do rosto, dy<0 afasta
    haste_larg=0.0068, haste_alt=0.0100, haste_alt_ponta=0.0125,
    haste_fim=0.0,       # 0 = automático (meio da orelha); senão y final da haste
    haste_abre_min=1.5,  # abertura mínima das hastes (graus)
    ponte_alt=0.0105,
    plaquetas=1, laranja=1, lente=1,
    cor='#111111', laranja_cor='#E8890C',
)
PARAMS_RELOGIO = dict(
    x=0.0,               # 0 = automático (cobre o buraco do relógio antigo); senão centro da pulseira em X
    largura=0.028,       # largura da pulseira ao longo do braço (m)
    espessura=0.0038,    # espessura radial da pulseira
    folga=0.0015,        # folga entre pulso e pulseira
    caixa_d=0.032,       # diâmetro da caixa
    caixa_h=0.0095,      # altura da caixa acima da pulseira
    aro_l=0.0030,        # largura do aro (bezel) claro
    apagar_antigo=1,     # apaga do Body as faces do relógio antigo (se o buraco ficar coberto)
    apagar_sobras=1,     # apaga também as sobras do Body sob a mão (x >= começo da mão): são pedaços do relógio antigo que furam a mão
    faixa_x0=0.52, faixa_x1=0.595, escuro=0.2,   # onde procurar faces escuras do relógio antigo no Body
)


def parse_ajustes(texto, base, nome):
    P = dict(base)
    if not texto:
        return P
    for kv in texto.split(','):
        if not kv.strip():
            continue
        k, v = kv.split('=')
        k = k.strip()
        assert k in P, '%s: chave desconhecida %r (válidas: %s)' % (nome, k, ', '.join(P))
        if isinstance(base[k], str):
            P[k] = v.strip()
        else:
            P[k] = type(base[k])(float(v)) if isinstance(base[k], int) else float(v)
    return P


def hex_linear(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)


# ------------------------------------------------------------------ utilidades de cena
def verts_mundo(o):
    co = np.zeros(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    M = np.array(o.matrix_world)
    return co @ M[:3, :3].T + M[:3, 3]


def cores_vertices(o):
    """Cor da textura em cada vértice (mesmo método do modular.py)."""
    me = o.data
    img = None
    for n in o.active_material.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image:
            img = n.image
            break
    W, H = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(H, W, 4)
    uv = np.zeros(len(me.loops) * 2, dtype=np.float32)
    me.uv_layers.active.data.foreach_get('uv', uv)
    uv = uv.reshape(-1, 2)
    vi = np.zeros(len(me.loops), dtype=np.int64)
    me.loops.foreach_get('vertex_index', vi)
    xs = np.clip((uv[:, 0] % 1.0) * W, 0, W - 1).astype(int)
    ys = np.clip((uv[:, 1] % 1.0) * H, 0, H - 1).astype(int)
    col = np.zeros((len(me.vertices), 3), dtype=np.float32)
    col[vi] = px[ys, xs, :3]
    return col


PELE_BMIN = float(arg('--pele-bmin', 0.3))     # azul mínimo da pele: o forro laranja e o cabelo não são pele (igual à montagem do modular.py)


def pele_estrita(C):
    """Mesma regra do modular.py (eh_pele) com --pele-bmin 0.3, que foi a usada para montar este personagem."""
    return (C[:, 0] > 0.6) & (C[:, 1] > 0.35) & (C[:, 1] < 0.75) & (C[:, 2] < 0.6) & (C[:, 0] - C[:, 2] > 0.2) & (C[:, 2] >= PELE_BMIN)


def colecao(nome):
    if nome in bpy.data.collections:
        return bpy.data.collections[nome]
    c = bpy.data.collections.new(nome)
    bpy.context.scene.collection.children.link(c)
    return c


def material(nome, cor, rough=0.4, metal=0.0, alfa=1.0, spec=0.5, coat=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = cor if len(cor) == 4 else tuple(cor) + (1.0,)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Alpha'].default_value = alfa
    for nome_in, v in (('Specular IOR Level', spec), ('Coat Weight', coat)):
        if nome_in in p.inputs:
            p.inputs[nome_in].default_value = v
    # cor de exibição (Workbench) e modo de mistura (Eevee)
    srgb = tuple((c * 12.92 if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055) for c in p.inputs['Base Color'].default_value[:3])
    m.diffuse_color = srgb + (alfa,)
    if alfa < 1.0:
        for atr, val in (('surface_render_method', 'BLENDED'), ('blend_method', 'BLEND')):
            try:
                setattr(m, atr, val)
            except Exception:
                pass
        try:
            m.use_backface_culling = False
        except Exception:
            pass
    return m


# ------------------------------------------------------------------ geometria básica (bmesh)
class Malha:
    """Várias peças soltas (ilhas) numa malha só, com índice de material por peça."""

    def __init__(self):
        self.bm = bmesh.new()
        self.partes = {}      # nome -> lista de faces

    def _reg(self, nome, faces):
        self.partes.setdefault(nome, []).extend(faces)

    def grade(self, G, fecha_i, fecha_j, mat=0, liso=True, nome='p'):
        """G[i][j] = Vector; quadrilátero entre i,i+1 e j,j+1."""
        bm = self.bm
        V = [[bm.verts.new(p) for p in linha] for linha in G]
        ni, nj = len(V), len(V[0])
        fs = []
        for i in range(ni if fecha_i else ni - 1):
            for j in range(nj if fecha_j else nj - 1):
                f = bm.faces.new((V[i][j], V[i][(j + 1) % nj], V[(i + 1) % ni][(j + 1) % nj], V[(i + 1) % ni][j]))
                f.material_index = mat
                f.smooth = liso
                fs.append(f)
        return V, fs

    def tampa(self, anel_verts, mat=0, liso=False):
        f = self.bm.faces.new(anel_verts)
        f.material_index = mat
        f.smooth = liso
        return f

    def fim(self, nome):
        bm = self.bm
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        me = bpy.data.meshes.new(nome)
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            pass
        return me


def secao_retangulo(w, h, r, nseg=2):
    """Pontos (a, b) de um retângulo arredondado w x h (a = largura, b = altura), anti-horário."""
    r = min(r, w / 2 - 1e-6, h / 2 - 1e-6)
    pts = []
    for (cx, cy, a0, a1) in ((w / 2 - r, h / 2 - r, 0, 90), (-w / 2 + r, h / 2 - r, 90, 180),
                             (-w / 2 + r, -h / 2 + r, 180, 270), (w / 2 - r, -h / 2 + r, 270, 360)):
        for k in range(nseg + 1):
            a = math.radians(a0 + (a1 - a0) * k / nseg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def varrer(M, pts, tam, up, raio, nseg=2, fechado=False, mat=0, liso=True, tampas=True):
    """Tubo de seção retângulo arredondado ao longo de pts. tam[k] = (largura, altura): largura na direção A = T x up, altura na B = A x T."""
    n = len(pts)
    P = [Vector(p) for p in pts]
    G = []
    for k in range(n):
        if fechado:
            T = (P[(k + 1) % n] - P[k - 1]).normalized()
        else:
            T = (P[min(k + 1, n - 1)] - P[max(k - 1, 0)]).normalized()
        A = T.cross(Vector(up))
        if A.length < 1e-6:
            A = T.cross(Vector((0, 1, 0)))
        A.normalize()
        B = A.cross(T).normalized()
        w, h = tam[k]
        G.append([P[k] + A * a + B * b for (a, b) in secao_retangulo(w, h, raio, nseg)])
    V, fs = M.grade(G, fechado, True, mat=mat, liso=liso)
    if tampas and not fechado:
        M.tampa(V[0][::-1], mat=mat)
        M.tampa(V[-1], mat=mat)
    return V, fs


# ------------------------------------------------------------------ medição do rosto
def render_frontal(visiveis, tam=0.5, res=1000, centro=(0.0, -0.05, 0.75)):
    """Render frontal ortográfico, cor chapada (sem luz), fundo transparente, só com os objetos `visiveis`.
    Devolve (RGBA[H,W,4] com a linha 0 embaixo, função (col,row)->(x,z) do mundo)."""
    sc = bpy.context.scene
    ant = (sc.render.engine, sc.render.resolution_x, sc.render.resolution_y, sc.render.film_transparent,
           sc.display.shading.light, sc.display.shading.color_type, sc.camera, sc.render.filepath)
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'FLAT'
    sc.display.shading.color_type = 'TEXTURE'
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.film_transparent = True
    try:
        sc.view_settings.view_transform = 'Standard'
    except Exception:
        pass
    estado = {}
    for o in bpy.data.objects:
        if o.type == 'MESH':
            estado[o] = o.hide_render
            o.hide_render = o not in visiveis
    cam = bpy.data.objects.new('CamMedir', bpy.data.cameras.new('CamMedir'))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = tam
    cam.data.clip_end = 100
    cam.location = Vector(centro) + Vector((0, -10, 0))
    cam.rotation_euler = Vector((0, 1, 0)).to_track_quat('-Z', 'Y').to_euler()
    arq = os.path.join(bpy.app.tempdir, 'acess_medir.png')
    sc.render.filepath = arq
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(arq)
    W, H = im.size
    a = np.empty(W * H * 4, np.float32)
    im.pixels.foreach_get(a)
    bpy.data.images.remove(im)
    a = a.reshape(H, W, 4)
    for o, v in estado.items():
        o.hide_render = v
    bpy.data.objects.remove(cam, do_unlink=True)
    sc.render.engine, sc.render.resolution_x, sc.render.resolution_y, sc.render.film_transparent = ant[:4]
    sc.display.shading.light, sc.display.shading.color_type, sc.camera, sc.render.filepath = ant[4:]

    def xz(col, row):   # centro do pixel -> mundo
        return centro[0] + (col + 0.5 - W / 2) * tam / W, centro[2] + (row + 0.5 - H / 2) * tam / H
    return a, xz


def analisar_render(img, xz, pele_ref=None):
    """Máscaras do render frontal: não-pele (olho, sobrancelha, cabelo...) e escuro; grades X e Z em metros."""
    H, W = img.shape[:2]
    X = np.array([xz(c, 0)[0] for c in range(W)])
    Z = np.array([xz(0, r)[1] for r in range(H)])
    XX, ZZ = np.meshgrid(X, Z)
    rgb = img[..., :3]
    alfa = img[..., 3] > 0.5
    if pele_ref is None:      # cor de pele de referência: bochechas, abaixo dos olhos
        caixa_pele = alfa & (np.abs(np.abs(XX) - 0.045) < 0.015) & (ZZ > 0.712) & (ZZ < 0.722)
        pele_ref = np.median(rgb[caixa_pele], axis=0)
    dist = np.linalg.norm(rgb - pele_ref, axis=2)
    nao_pele = alfa & (dist > 0.25 * max(1e-3, np.linalg.norm(pele_ref)) + 0.10)
    escuro = alfa & (rgb.mean(axis=2) < 0.35 * float(np.mean(pele_ref)))
    return dict(XX=XX, ZZ=ZZ, alfa=alfa, nao_pele=nao_pele, escuro=escuro, pele_ref=pele_ref, W=W, H=H)


def salvar_mascaras(pasta, an, nome):
    os.makedirs(pasta, exist_ok=True)
    W, H = an['W'], an['H']
    g = np.zeros((H, W, 4), np.float32)
    g[..., 0] = an['nao_pele']      # vermelho = fora da pele
    g[..., 1] = an['escuro']        # verde = escuro (amarelo = os dois)
    g[..., 3] = 1.0
    im = bpy.data.images.new(nome, W, H)
    im.pixels.foreach_set(g.ravel())
    im.filepath_raw = os.path.join(pasta, nome + '.png')
    im.file_format = 'PNG'
    im.save()
    bpy.data.images.remove(im)


def medir_rosto(cab, P):
    """Mede olhos, fundo da sobrancelha e orelhas da cabeça `cab` (coordenadas do mundo)."""
    img, xz = render_frontal([cab])
    an = analisar_render(img, xz)
    XX, ZZ, nao_pele, escuro = an['XX'], an['ZZ'], an['nao_pele'], an['escuro']
    res = {'pele_ref': [float(v) for v in an['pele_ref']]}
    centros = {}
    for lado, sel in (('pos', XX > 0.008), ('neg', XX < -0.008)):
        m = nao_pele & sel & (ZZ > 0.725) & (ZZ < 0.770) & (np.abs(XX) < 0.08)
        xs, zs = XX[m], ZZ[m]
        assert len(xs) > 200, 'olhos não encontrados (%s): %d pixels' % (lado, len(xs))
        x0, x1 = np.percentile(xs, [2, 98])
        z0, z1 = np.percentile(zs, [2, 98])
        centros[lado] = dict(x=float((x0 + x1) / 2), z=float((z0 + z1) / 2), larg=float(x1 - x0), alt=float(z1 - z0), topo=float(z1), base=float(z0))
    res['olho_pos'], res['olho_neg'] = centros['pos'], centros['neg']
    res['cx'] = (centros['pos']['x'] + centros['neg']['x']) / 2
    res['E'] = centros['pos']['x'] - centros['neg']['x']
    res['olho_z'] = (centros['pos']['z'] + centros['neg']['z']) / 2
    res['olho_topo'] = float(np.mean([centros['pos']['topo'], centros['neg']['topo']]))   # topo do olho (com a linha dos cílios)
    res['olho_base'] = float(np.mean([centros['pos']['base'], centros['neg']['base']]))
    # sobrancelhas: pixels escuros logo acima do olho, só na largura do olho
    bz = []
    for lado in ('pos', 'neg'):
        c = centros[lado]
        m = escuro & (np.abs(XX - c['x']) < c['larg'] * 0.45) & (ZZ > c['topo'] + 0.0005) & (ZZ < c['topo'] + 0.045)
        zs = ZZ[m]
        bz.append(float(np.percentile(zs, 3)) if len(zs) else float(c['topo'] + 0.008))
    res['sobr_fundo'] = float(np.mean(bz))
    res['sobr_fundo_lados'] = bz
    if arg('--depurar'):
        salvar_mascaras(arg('--depurar'), an, 'medir_mascaras')
    # orelhas a partir dos vértices de pele (regra estrita do modular.py, com --pele-bmin)
    co = verts_mundo(cab)
    pele_v = pele_estrita(cores_vertices(cab))
    cx = res['cx']
    orelha = {}
    for lado, sel in (('pos', co[:, 0] > cx + 0.09), ('neg', co[:, 0] < cx - 0.09)):
        m = sel & pele_v & (co[:, 1] > -0.085) & (co[:, 1] < -0.015) & (co[:, 2] > 0.65) & (co[:, 2] < 0.82)
        c = co[m]
        assert len(c) > 30, 'orelha %s não encontrada (%d vértices)' % (lado, len(c))
        orelha[lado] = dict(n=int(len(c)), topo=float(np.percentile(c[:, 2], 98)), y_ini=float(np.percentile(c[:, 1], 3)),
                            y_fim=float(np.percentile(c[:, 1], 97)), x_ext=float(np.abs(c[:, 0] - cx).max()))
    res['orelha'] = orelha
    res['orelha_topo'] = float(max(orelha['pos']['topo'], orelha['neg']['topo']))
    res['orelha_y_ini'] = float(max(orelha['pos']['y_ini'], orelha['neg']['y_ini']))      # frente da orelha (o mais para trás dos dois)
    res['orelha_y'] = float(np.mean([(orelha[l]['y_ini'] + orelha[l]['y_fim']) / 2 for l in orelha]))
    return res


# ------------------------------------------------------------------ BVH da cabeça (a partir dos dados: funciona com cabeça escondida)
class Cabeca:
    def __init__(self, o):
        self.o = o
        self.co = verts_mundo(o)
        self.polys = [tuple(p.vertices) for p in o.data.polygons]
        self.bvh = BVHTree.FromPolygons([tuple(v) for v in self.co], self.polys)
        try:
            self.col = cores_vertices(o)
        except Exception:
            self.col = np.ones((len(self.co), 3), np.float32)
        self.lum = self.col.mean(axis=1)
        self.pele = pele_estrita(self.col)
        log('  BVH %s: %d vértices, %d polígonos, pele %.0f%%' % (o.name, len(self.co), len(self.polys), 100 * self.pele.mean()))

    def classe(self, idx_poly):
        vs = list(self.polys[idx_poly])
        if self.pele[vs].mean() > 0.5:
            return 'pele'
        if self.lum[vs].mean() < 0.2:
            return 'escuro'      # sobrancelha, cílios, barba, cabelo escuro
        return 'outro'

    def dist(self, p):
        r = self.bvh.find_nearest(Vector(p))
        if r[0] is None:
            return 1e9, None, None, -1
        loc, nor, idx, d = r
        return d, loc, nor, idx

    def pele_mais_externa(self, orig, dire, max_hits=12):
        """Raio que atravessa a cabeça: o primeiro ponto de PELE partindo de fora (cabelo na frente é atravessado), ou None."""
        o = Vector(orig)
        d = Vector(dire).normalized()
        for _ in range(max_hits):
            r = self.bvh.ray_cast(o, d)
            if r[0] is None:
                return None
            loc, nor, idx, dist = r
            if self.classe(idx) == 'pele':
                return loc
            o = loc + d * 0.0005
        return None


# ------------------------------------------------------------------ ÓCULOS
def contorno_lente(cx, cz, w, h, rt, rb_fora, rb_nariz, inset, lado, n=6):
    """Contorno arredondado (anti-horário visto de frente): lista de (x, z, nx, nz) com a normal externa.
    lado=+1: o lado de fora da lente é +X. Canto de baixo do lado do nariz é mais redondo (abre espaço para o nariz)."""
    lim = min(w, h) / 2 - 0.0005
    rt, rb_fora, rb_nariz = min(rt, lim), min(rb_fora, lim), min(rb_nariz, lim)
    r_br = rb_fora if lado > 0 else rb_nariz      # canto de baixo, +X
    r_bl = rb_nariz if lado > 0 else rb_fora      # canto de baixo, -X
    pts = []
    for (ccx, ccz, r, a0, a1) in ((cx + w / 2 - rt, cz + h / 2 - rt, rt, 0, 90),
                                  (cx - w / 2 + rt, cz + h / 2 - rt, rt, 90, 180),
                                  (cx - w / 2 + r_bl + inset, cz - h / 2 + r_bl, r_bl, 180, 270),
                                  (cx + w / 2 - r_br - inset, cz - h / 2 + r_br, r_br, 270, 360)):
        for k in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * k / n)
            pts.append((ccx + r * math.cos(a), ccz + r * math.sin(a), math.cos(a), math.sin(a)))
    return pts


def perfil_aro(t, yF, yB, b, nseg=3):
    """Seção do aro (u para fora do vidro, y); retângulo com cantos arredondados; yF = frente (menor y), yB = trás."""
    pts = []

    def arco(cu, cy, a0, a1):
        for k in range(nseg + 1):
            a = math.radians(a0 + (a1 - a0) * k / nseg)
            pts.append((cu + b * math.cos(a), cy + b * math.sin(a)))
    arco(b, yF + b, 180, 270)
    arco(t - b, yF + b, 270, 360)
    arco(t - b, yB - b, 0, 90)
    arco(b, yB - b, 90, 180)
    return pts


def aro(M, contorno, lado, T, yF, yB, b, mat=0):
    """Anel grosso ao redor da abertura da lente. T = dict com t_top, t_bot, t_out, t_in."""
    G = []
    for (x, z, nx, nz) in contorno:
        wo = max(nx * lado, 0) ** 2
        wi = max(-nx * lado, 0) ** 2
        wt = max(nz, 0) ** 2
        wb = max(-nz, 0) ** 2
        t = (wo * T['t_out'] + wi * T['t_in'] + wt * T['t_top'] + wb * T['t_bot']) / (wo + wi + wt + wb)
        G.append([Vector((x + nx * u, y, z + nz * u)) for (u, y) in perfil_aro(t, yF, yB, b)])
    return M.grade(G, True, True, mat=mat)


def lente_placa(M, contorno, yc, esp=0.0010, ext=0.0016, mat=2):
    """Placa fina (lente) na abertura, um pouco maior que ela para ficar dentro do aro."""
    bm = M.bm
    vf = [bm.verts.new(Vector((x + nx * ext, yc - esp / 2, z + nz * ext))) for (x, z, nx, nz) in contorno]
    vt = [bm.verts.new(Vector((x + nx * ext, yc + esp / 2, z + nz * ext))) for (x, z, nx, nz) in contorno]
    n = len(vf)
    for i in range(n):
        f = bm.faces.new((vf[i], vf[(i + 1) % n], vt[(i + 1) % n], vt[i]))
        f.material_index = mat
        f.smooth = False
    for anel in (vf[::-1], vt):
        f = bm.faces.new(anel)
        f.material_index = mat
        f.smooth = False


def girar_yz(verts, py, pz, ang):
    c, s = math.cos(ang), math.sin(ang)
    for v in verts:
        dy, dz = v.co.y - py, v.co.z - pz
        v.co.y = py + dy * c - dz * s
        v.co.z = pz + dy * s + dz * c


def girar_xy(verts, px, py, ang):
    c, s = math.cos(ang), math.sin(ang)
    for v in verts:
        dx, dy = v.co.x - px, v.co.y - py
        v.co.x = px + dx * c - dy * s
        v.co.y = py + dx * s + dy * c


def geometria_frente(P, med):
    """Medidas da armação (sem y): aberturas, espessuras e alturas, ajustadas aos olhos e à sobrancelha medidos."""
    E = med['E']
    g = {}
    g['ow'] = P['ow_k'] * E * P['largura']
    g['oh'] = P['oh'] * P['altura']
    g['dc'] = P['sep_k'] * E * P['largura'] / 2
    g['cx'] = med['cx'] + P['dx']
    topo = med['sobr_fundo'] + P['topo_k'] + P['dz']
    # a barra de cima ocupa o vão entre a sobrancelha e o olho: o olho tem de caber inteiro na abertura
    t_top = min(P['t_top'], topo - (med['olho_topo'] + P['margem_olho']))
    if t_top < P['t_top_min']:
        t_top = P['t_top_min']
        topo = med['olho_topo'] + P['margem_olho'] + t_top      # sobe a armação e cobre um pouco a sobrancelha
    g['topo_z'] = topo
    g['t_top'] = t_top
    g['cz'] = topo - t_top - g['oh'] / 2
    g['T'] = dict(t_top=t_top, t_bot=P['t_bot'], t_out=P['t_out'], t_in=P['t_in'])
    return g


def construir_frente(P, med, g, yB):
    """Armação da frente (aros, lentes, detalhe laranja, ponte) com a face de trás em yB e curvatura (wrap)."""
    M = Malha()
    yF = yB - P['prof']
    ow, oh, dc, cx, cz, topo = g['ow'], g['oh'], g['dc'], g['cx'], g['cz'], g['topo_z']
    ang = math.radians(P['curva'])
    refs = {}
    for lado in (+1, -1):
        c = contorno_lente(cx + lado * dc, cz, ow, oh, P['r_top'], P['r_bot'], P['r_bot_nariz'], P['inset'], lado)
        n0 = len(M.bm.verts)
        aro(M, c, lado, g['T'], yF, yB, P['raio_b'])
        n1 = len(M.bm.verts)
        if P['lente']:
            lente_placa(M, c, (yF + yB) / 2, mat=2)
        if P['laranja']:
            xo = cx + lado * (dc + ow / 2 + P['t_out'] * 0.55)
            zc = topo - g['t_top'] * 0.55
            varrer(M, [(xo - 0.0019, yF - 0.0002, zc), (xo + 0.0019, yF - 0.0002, zc)], [(0.0008, 0.0028)] * 2, (0, 0, 1), 0.0003, nseg=1, mat=1)
        todos = list(M.bm.verts)[n0:]
        aro_v = list(M.bm.verts)[n0:n1]
        px = cx + lado * (dc - ow / 2 - P['t_in'])       # borda do aro do lado do nariz: eixo da curvatura
        py = (yF + yB) / 2
        girar_xy(todos, px, py, lado * ang)
        refs[lado] = aro_v
    # ponte: barra no topo entre os dois aros (levemente arqueada), as pontas entram nos aros
    xb = dc - ow / 2 - P['t_in'] + P['t_in'] * 0.9
    n = 9
    pts = []
    for k in range(n):
        s = -1 + 2 * k / (n - 1)
        pts.append((cx + s * xb, (yF + yB) / 2, topo - P['ponte_alt'] / 2 - 0.0004 + 0.0010 * (1 - s * s)))
    varrer(M, pts, [(P['prof'], P['ponte_alt'])] * n, (0, 0, 1), P['raio_b'] * 1.2, nseg=2)
    # inclinação: gira tudo em volta da barra de cima (a parte de baixo vem para a frente)
    girar_yz(list(M.bm.verts), (yF + yB) / 2, topo, -math.radians(P['inclina']))
    lados = {lado: [Vector(v.co) for v in refs[lado]] for lado in refs}
    return M, dict(yF=yF, yB=yB, aros=lados)


def verts_da_malha(me):
    return [v.co.copy() for v in me.vertices]


def menor_distancia(cab, vs):
    melhor = (1e9, None, None)
    for p in vs:
        d, loc, nor, idx = cab.dist(p)
        if d < melhor[0]:
            melhor = (d, Vector(p), cab.classe(idx) if idx >= 0 else '?')
    return melhor


def menor_distancia_todas(cabs, vs):
    melhor = (1e9, None, None, None)
    for nome, c in cabs.items():
        d, p, cl = menor_distancia(c, vs)
        if d < melhor[0]:
            melhor = (d, p, cl, nome)
    return melhor


def fazer_oculos(cabs, P, med):
    """cabs: dict nome -> Cabeca. A armação é ajustada para ficar com a folga em TODAS as cabeças (a pior manda)."""
    cab = cabs[med['_ref']]
    g = geometria_frente(P, med)
    log('  geometria: abertura %.4f x %.4f, t_top %.4f, topo z %.4f, centro z %.4f, dc %.4f' % (g['ow'], g['oh'], g['t_top'], g['topo_z'], g['cz'], g['dc']))
    # 1) a frente anda em Y até a menor distância à cabeça ficar igual à folga
    yB = -0.20 + P['dy']
    d = None
    for it in range(10):
        M, F = construir_frente(P, med, g, yB)
        me = M.fim('tmp_frente')
        vs = verts_da_malha(me)
        bpy.data.meshes.remove(me)
        d, p, cl, quem = menor_distancia_todas(cabs, vs)
        erro = P['folga'] - d
        log('  frente it%d yB=%.4f dmin=%.4f em %s (%s, cabeça %s)' % (it, yB, d, tuple(round(c, 3) for c in p), cl, quem))
        if abs(erro) < 0.00015:
            break
        yB -= max(-0.01, min(0.01, erro))
    for nome_, c_ in cabs.items():
        d_, p_, cl_ = menor_distancia(c_, vs)
        log('    frente x %-10s dmin=%.4f em %s (%s)' % (nome_, d_, tuple(round(c, 3) for c in p_), cl_))
    M, F = construir_frente(P, med, g, yB)
    G = dict(g)
    G.update(F)
    G['d_frente'] = d
    # 2) plaquetas de nariz: cada uma cresce do aro até chegar perto do nariz (folga em todas as cabeças)
    if P['plaquetas']:
        G['plaquetas_comprimento'] = []
        for lado in (+1, -1):
            x_pad = g['cx'] + lado * (g['dc'] - g['ow'] / 2 - P['t_in'] * 0.4)
            z_pad = g['cz'] + g['oh'] * 0.10

            def pad_pts(L):
                Mp = Malha()
                y0 = yB - 0.003 + (z_pad - g['topo_z']) * math.sin(math.radians(P['inclina']))
                p0 = Vector((x_pad + lado * 0.0005, y0, z_pad))
                p1 = Vector((x_pad - lado * 0.0012 * min(1.0, L / 0.010), y0 + L, z_pad - 0.0015 * min(1.0, L / 0.010)))
                varrer(Mp, [p0, p1], [(0.0042, 0.0095), (0.0034, 0.0075)], (0, 0, 1), 0.0014, nseg=2)
                me_ = Mp.fim('tmp_pad')
                v_ = verts_da_malha(me_)
                bpy.data.meshes.remove(me_)
                return p0, p1, v_
            melhor = 0.003
            for L in np.arange(0.003, 0.0401, 0.001):
                _, _, v_ = pad_pts(L)
                if menor_distancia_todas(cabs, v_)[0] >= P['folga']:
                    melhor = float(L)
                else:
                    break
            p0, p1, _ = pad_pts(melhor)
            varrer(M, [p0, p1], [(0.0042, 0.0095), (0.0034, 0.0075)], (0, 0, 1), 0.0014, nseg=2)
            G['plaquetas_comprimento'].append(round(melhor, 4))
    # 3) hastes: saem do canto de fora do aro, retas para trás; sobem até passar por cima da orelha; mesma inclinação nos dois lados
    h_pt, h_ar = P['haste_alt_ponta'], P['haste_alt']
    z_h = g['topo_z'] - h_pt / 2 - 0.0004
    z_r = max(z_h, med['orelha_topo'] + P['folga'] + h_ar / 2)
    y_fim = P['haste_fim'] if P['haste_fim'] else med['orelha_y']
    y_lim = med['orelha_y_ini'] - 0.002                  # a pele da face (antes da orelha) decide a abertura
    info = {}
    inicio = {}
    for lado in (+1, -1):
        zona = [v for v in F['aros'][lado] if abs(v.z - z_h) < 0.003]
        ext = max(lado * (v.x - g['cx']) for v in zona)          # ponto mais para fora do aro, na altura da haste
        y_front = min(v.y for v in zona if lado * (v.x - g['cx']) > ext - 0.001)
        inicio[lado] = (g['cx'] + lado * (ext - 0.0036), y_front + 0.004)
    s_lado = {}
    for lado in (+1, -1):
        x_h, y_s = inicio[lado]
        s_min = 0.0
        n_hit = 0
        for y in np.arange(y_s + 0.01, y_lim, 0.004):
            xs = []
            for z in np.linspace(z_h - h_pt / 2, z_r + h_ar / 2, 6):
                for cb in cabs.values():
                    loc = cb.pele_mais_externa(Vector((g['cx'] + lado * 0.6, y, z)), Vector((-lado, 0, 0)))
                    if loc is not None:
                        xs.append(lado * (loc.x - g['cx']))
            if xs:
                n_hit += 1
                need = max(xs) + P['folga'] + P['haste_larg'] / 2 - lado * (x_h - g['cx'])
                if need > 0:
                    s_min = max(s_min, need / (y - y_s))
        s_lado[lado] = s_min
        info[lado] = dict(inclinacao_graus=round(math.degrees(math.atan(s_min)), 2), x_dobradica=round(x_h, 4), y_inicio=round(y_s, 4), raios_com_pele=n_hit)
    s = max(max(s_lado.values()), math.tan(math.radians(P['haste_abre_min'])))
    G['haste_inclinacao_graus'] = round(math.degrees(math.atan(s)), 2)
    for lado in (+1, -1):
        x_h, y_s = inicio[lado]
        ns = 16
        pts, tam = [], []
        for k in range(ns):
            u = k / (ns - 1)
            y = y_s + u * (y_fim - y_s)
            x = x_h + lado * s * (y - y_s)
            z = z_h + (z_r - z_h) * min(1.0, u / 0.5)
            pts.append((x, y, z))
            alt = h_pt + (h_ar - h_pt) * min(1.0, (y - y_s) / 0.040)
            larg = P['haste_larg'] * (1.0 if u < 0.85 else 1.0 - 0.45 * (u - 0.85) / 0.15)
            if u > 0.92:
                alt *= 1.0 - 0.45 * (u - 0.92) / 0.08
            tam.append((larg, alt))
        varrer(M, pts, tam, (0, 0, 1), 0.0016, nseg=2)
        if P['laranja']:      # detalhe laranja na face de fora da haste, perto da dobradiça
            yy0, yy1 = y_s + 0.006, y_s + 0.016
            pz = lambda yy: (x_h + lado * s * (yy - y_s) + lado * (P['haste_larg'] / 2 - 0.0002), yy, z_h + (z_r - z_h) * min(1.0, ((yy - y_s) / (y_fim - y_s)) / 0.5))
            varrer(M, [pz(yy0), pz(yy1)], [(0.0010, 0.0036)] * 2, (0, 0, 1), 0.0003, nseg=1, mat=1)
    G['hastes'] = {str(k): v for k, v in info.items()}
    G['z_haste'] = [round(z_h, 4), round(z_r, 4)]
    G['haste_y_fim'] = round(y_fim, 4)
    del G['aros']
    me = M.fim('Oculos')
    return me, G


def aplicar_malha_objeto(nome, me, mats, col):
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    for m in mats:
        me.materials.append(m)
    o.location = (0, 0, 0)
    return o


def mascara_armacao(oculos):
    """Render frontal só da armação (sem lente, sem plaquetas) para saber o que ela esconde na vista de frente."""
    me = oculos.data.copy()
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == 2], context='FACES')
    bm.to_mesh(me)
    bm.free()
    tmp = bpy.data.objects.new('tmp_arm', me)
    bpy.context.scene.collection.objects.link(tmp)
    img, xz = render_frontal([tmp])
    bpy.data.objects.remove(tmp, do_unlink=True)
    bpy.data.meshes.remove(me)
    return img[..., 3] > 0.5


def cobertura_cabeca(cab_obj, mask_arm, med, G):
    """Vista frontal: quanto de olho e sobrancelha a armação esconde (a armação fica na frente)."""
    img, xz = render_frontal([cab_obj])
    an = analisar_render(img, xz, pele_ref=np.array(med['pele_ref']))
    XX, ZZ = an['XX'], an['ZZ']
    z_ab = G['topo_z'] - G['t_top']          # topo da abertura da lente
    r = {}
    for lado in ('pos', 'neg'):
        c = med['olho_' + lado]
        col = np.abs(XX - c['x']) < 0.022
        zona_barra = an['escuro'] & col & (ZZ > z_ab - 0.0005) & (ZZ < G['topo_z'] + 0.012)
        olho = an['nao_pele'] & col & (ZZ > med['olho_base'] - 0.004) & (ZZ <= z_ab - 0.0005)
        r[lado] = dict(
            acima_da_abertura_n=int(zona_barra.sum()),
            acima_da_abertura_escondido_pct=round(100.0 * (zona_barra & mask_arm).sum() / max(1, zona_barra.sum()), 1),
            menor_z_acima=(round(float(ZZ[zona_barra].min()), 4) if zona_barra.any() else None),
            olho_na_abertura_escondido_pct=round(100.0 * (olho & mask_arm).sum() / max(1, olho.sum()), 1),
        )
    return r


def conferir_oculos(oculos, cabs, cabecas, P, med, G):
    """Para cada cabeça (sem mexer nela): menor distância armação-pele nos dois sentidos, penetração (sinal pela normal da armação)
    e, na vista frontal, quanto olho/sobrancelha a armação esconde."""
    me = oculos.data
    V = verts_mundo(oculos)
    polys = [tuple(p.vertices) for p in me.polygons if p.material_index in (0, 1)]
    usados = sorted(set(i for p in polys for i in p))
    bvh_arm = BVHTree.FromPolygons([tuple(v) for v in V], polys)
    vs_arm = [Vector(V[i]) for i in usados]
    mask_arm = mascara_armacao(oculos)
    out = {}
    for nome, cab_obj in cabecas.items():
        cab = cabs[nome]
        # sentido 1: pontos da armação -> cabeça (por tipo de superfície)
        d_all, p_all, cl_all = 1e9, None, None
        por_classe = {}
        for v in vs_arm:
            d, loc, nor, idx = cab.dist(v)
            cl = cab.classe(idx) if idx >= 0 else '?'
            if d < por_classe.get(cl, (1e9, None))[0]:
                por_classe[cl] = (d, tuple(round(c, 4) for c in v))
            if d < d_all:
                d_all, p_all, cl_all = d, v, cl
        # sentido 2: vértices da cabeça perto da armação -> armação (com sinal: negativo = dentro da armação)
        caixa_ = (cab.co[:, 0] > V[:, 0].min() - 0.03) & (cab.co[:, 0] < V[:, 0].max() + 0.03) & \
                 (cab.co[:, 2] > V[:, 2].min() - 0.03) & (cab.co[:, 2] < V[:, 2].max() + 0.03) & \
                 (cab.co[:, 1] > V[:, 1].min() - 0.03) & (cab.co[:, 1] < V[:, 1].max() + 0.03)
        d2_pele, p2_pele, d2_all, p2_all = 1e9, None, 1e9, None
        dentro, dentro_tipo = 0, {}
        faixa_sobr = (cab.co[:, 2] > G['topo_z'] - G['t_top'] - 0.004) & (cab.co[:, 2] < G['topo_z'] + 0.03) & (cab.co[:, 1] < -0.15) & \
                     (np.abs(cab.co[:, 0] - med['cx']) < 0.075)
        d_sob, p_sob, dentro_sob = 1e9, None, 0
        for i in np.nonzero(caixa_)[0]:
            r = bvh_arm.find_nearest(Vector(cab.co[i]))
            if r[0] is None:
                continue
            loc, nor, _, d = r
            ins = (Vector(cab.co[i]) - loc).dot(nor) < 0
            if d < d2_all:
                d2_all, p2_all = d, tuple(round(c, 4) for c in cab.co[i])
            if cab.pele[i] and d < d2_pele:
                d2_pele, p2_pele = d, tuple(round(c, 4) for c in cab.co[i])
            if ins and d < 0.006:
                dentro += 1
                k = 'pele' if cab.pele[i] else 'cabelo/outro'
                dentro_tipo[k] = dentro_tipo.get(k, 0) + 1
            if faixa_sobr[i]:
                dd = -d if ins else d
                if dd < d_sob:
                    d_sob, p_sob = dd, tuple(round(c, 4) for c in cab.co[i])
                if ins:
                    dentro_sob += 1
        out[nome] = dict(
            folga_pele_minima=round(min(por_classe.get('pele', (1e9,))[0], d2_pele), 4),
            folga_qualquer_minima=round(min(d_all, d2_all), 4),
            armacao_para_cabeca=dict(min=round(d_all, 4), onde=tuple(round(c, 4) for c in p_all), tipo=cl_all,
                                     por_tipo={k: round(v[0], 4) for k, v in por_classe.items()}),
            cabeca_para_armacao=dict(min_pele=round(d2_pele, 4), onde_pele=p2_pele, min_qualquer=round(d2_all, 4), onde=p2_all),
            verts_da_cabeca_dentro_da_armacao=int(dentro), dentro_por_tipo=dentro_tipo,
            faixa_da_sobrancelha=dict(menor_distancia_com_sinal=(round(d_sob, 4) if p_sob else None), onde=p_sob, verts_dentro=int(dentro_sob)),
            vista_frontal=cobertura_cabeca(cab_obj, mask_arm, med, G),
        )
    return out


# ------------------------------------------------------------------ RELÓGIO
def revolver(M, perfil_rz, centro, nseg=48, mat=0, liso=True, fechado_perfil=True):
    """Gira um perfil (r, dz) em volta do eixo Z passando por `centro`."""
    G = []
    for k in range(nseg):
        a = 2 * math.pi * k / nseg
        ca, sa = math.cos(a), math.sin(a)
        G.append([Vector((centro[0] + r * ca, centro[1] + r * sa, centro[2] + dz)) for (r, dz) in perfil_rz])
    return M.grade(G, True, fechado_perfil, mat=mat, liso=liso)


def perfil_cilindro(r, h, b, nseg=2, z0=0.0):
    """Perfil fechado (r, z) de um cilindro com cantos arredondados, de z0 a z0+h. Começa no eixo? Não: usa tampas à parte."""
    pts = []
    # perfil só da parede lateral: base -> topo (sem passar pelo eixo); tampas planas fecham em cima e embaixo
    for k in range(nseg + 1):
        a = math.radians(270 + 90 * k / nseg)       # canto de baixo: do fundo para a lateral
        pts.append((r - b + b * math.cos(a), z0 + b + b * math.sin(a)))
    for k in range(nseg + 1):
        a = math.radians(0 + 90 * k / nseg)         # canto de cima: da lateral para o topo
        pts.append((r - b + b * math.cos(a), z0 + h - b + b * math.sin(a)))
    return pts


def cilindro_fechado(M, centro, r, h, b, z0=0.0, nseg=48, mat=0):
    prof = perfil_cilindro(r, h, b, z0=z0)
    V, _ = revolver(M, prof, centro, nseg=nseg, mat=mat, fechado_perfil=False)
    # tampas (n-gon plano) embaixo e em cima
    M.tampa([V[k][0] for k in range(nseg)][::-1], mat=mat)
    M.tampa([V[k][-1] for k in range(nseg)], mat=mat)
    return V


def apagar_relogio_antigo(body, P, x_mao0):
    """Acha no Body (1) as faces escuras do relógio do Meshy (x entre faixa_x0 e faixa_x1) e (2) as sobras do Body que ficam sob a mão
    (x >= começo da mão) e furam a pele dela. Devolve (faces_escuras, sobras, caixa das escuras)."""
    me = body.data
    co = verts_mundo(body)
    col = cores_vertices(body)
    escuro = col.mean(axis=1) < P['escuro']
    sel, sobras = [], []
    for p in me.polygons:
        vs = list(p.vertices)
        xc = co[vs][:, 0].mean()
        if P['faixa_x0'] < xc < P['faixa_x1']:
            if escuro[vs].mean() > 0.5:
                sel.append(p.index)
            elif P['apagar_sobras'] and xc >= x_mao0 - 0.0005:
                sobras.append(p.index)
    caixa_ = None
    if sel:
        pts = np.array([co[list(me.polygons[i].vertices)] for i in sel]).reshape(-1, 3)
        caixa_ = [pts.min(axis=0).round(4).tolist(), pts.max(axis=0).round(4).tolist()]
    return sel, sobras, caixa_


def verts_somem_e_borda(body, faces_idx):
    """Vértices que somem junto com as faces apagadas e vértices que ficam na borda do buraco (usados também por faces que ficam)."""
    me = body.data
    apagadas = set(faces_idx)
    em_del, em_resto = set(), set()
    for p in me.polygons:
        (em_del if p.index in apagadas else em_resto).update(p.vertices)
    return em_del - em_resto, em_del & em_resto


def angulos_raios(pts, yc, zc, nb=72):
    th = np.arctan2(pts[:, 2] - zc, pts[:, 1] - yc)
    rr = np.hypot(pts[:, 2] - zc, pts[:, 1] - yc)
    return ((th + math.pi) / (2 * math.pi) * nb).astype(int) % nb, rr


def secao_pulso(body, mao, x0, x1, excluir_verts=None):
    """Contorno do pulso entre x0 e x1 (vértices do Body que ficam + mão). Devolve centro (y,z), r(θ) por 72 ângulos (envelope) e nb."""
    excl = excluir_verts or set()
    cob = verts_mundo(body)
    mesh_pts = [cob[i] for i in range(len(cob)) if x0 <= cob[i][0] <= x1 and i not in excl]
    if mao is not None:
        cm = verts_mundo(mao)
        mesh_pts += [p for p in cm if x0 <= p[0] <= x1]
    A = np.array(mesh_pts)
    yc = (A[:, 1].min() + A[:, 1].max()) / 2
    zc = (A[:, 2].min() + A[:, 2].max()) / 2
    nb = 72
    bins, rr = angulos_raios(A, yc, zc, nb)
    r = np.zeros(nb)
    for k in range(nb):
        sel = rr[bins == k]
        r[k] = sel.max() if len(sel) else np.nan
    idx = np.arange(nb)
    ok = ~np.isnan(r)
    r = np.interp(idx, idx[ok], r[ok], period=nb)
    # envelope: máximo numa janela de 5 e média numa de 5, sempre >= o original
    rmax = np.array([r[(idx + k) % nb] for k in (-2, -1, 0, 1, 2)]).max(axis=0)
    rs = np.array([rmax[(idx + k) % nb] for k in (-2, -1, 0, 1, 2)]).mean(axis=0)
    rs = np.maximum(rs, r)
    return yc, zc, rs, nb


def fazer_relogio(body, mao, P, col, log_):
    # faces escuras do relógio antigo
    cob_ = verts_mundo(body)
    x_mao0 = float(verts_mundo(mao)[:, 0].min()) if mao is not None else 1e9      # a mão começa aqui e cobre o que está além
    escuras, sobras, caixa_velha = apagar_relogio_antigo(body, P, x_mao0)
    faces_velhas = escuras + sobras
    info = dict(faces_antigas=len(escuras), faces_sobras_sob_a_mao=len(sobras), caixa_antiga=caixa_velha)
    somem, borda = verts_somem_e_borda(body, faces_velhas) if faces_velhas else (set(), set())
    if faces_velhas:
        xmin_velho = min(cob_[list(body.data.polygons[i].vertices)][:, 0].min() for i in faces_velhas)
        buraco = (float(xmin_velho), min(x_mao0, max(caixa_velha[1][0], xmin_velho)))     # parte do buraco que a mão não cobre
    else:
        buraco = (0.540, 0.555)
    info['buraco_x'] = [round(buraco[0], 4), round(buraco[1], 4)]
    info['mao_comeca_em_x'] = round(x_mao0, 4)
    w = P['largura']
    xc = P['x'] if P['x'] else (buraco[0] + buraco[1]) / 2 + 0.001
    xa, xb = xc - w / 2, xc + w / 2
    # o buraco só é "coberto" se TODO vértice da borda dele estiver sob a pulseira (em X) ou além do começo da mão
    borda_x = [float(cob_[v][0]) for v in borda]
    descobertos = [x for x in borda_x if not (xa + 0.001 <= x <= xb - 0.001) and x < x_mao0 + 0.0005]
    cobre = bool(faces_velhas) and len(descobertos) == 0
    info['pulseira_x'] = [round(xa, 4), round(xb, 4)]
    info['borda_do_buraco'] = dict(vertices=len(borda_x), x_min=(round(min(borda_x), 4) if borda_x else None), x_max=(round(max(borda_x), 4) if borda_x else None),
                                   fora_da_pulseira_e_da_mao=len(descobertos))
    info['buraco_coberto'] = bool(cobre)
    apagou = bool(faces_velhas) and bool(P['apagar_antigo']) and cobre
    # seção do pulso (sem o que some com o relógio antigo) onde a pulseira vai
    yc, zc, r, nb = secao_pulso(body, mao, xa - 0.004, xb + 0.004, somem if apagou else None)
    t = P['espessura']
    path_r = r + P['folga'] + t / 2
    info['pulso_centro'] = [round(float(yc), 4), round(float(zc), 4)]
    info['pulso_raio_min_max'] = [round(float(r.min()), 4), round(float(r.max()), 4)]
    M = Malha()
    # pulseira: anel fechado (a seção acompanha o contorno do pulso)
    pts, tam = [], []
    for k in range(nb):
        a = -math.pi + 2 * math.pi * (k + 0.5) / nb
        pts.append((xc, yc + path_r[k] * math.cos(a), zc + path_r[k] * math.sin(a)))
        tam.append((t, w))
    # seção: largura (A = T x up) é radial; altura (B) fica ao longo de X
    varrer(M, pts, tam, (1, 0, 0), 0.0012, nseg=2, fechado=True, mat=0)
    # caixa no dorso (+Z): assenta na pulseira, com a base afundada para cobrir a curva
    k_top = int(nb * 0.75) % nb      # θ = +90° (cima)
    ztop = zc + path_r[k_top] + t / 2
    yt = yc
    dcx = P['caixa_d']
    rc = dcx / 2
    base_z = ztop - 0.0045
    alt = P['caixa_h'] + 0.0045
    centro = (xc, yt, 0.0)
    cilindro_fechado(M, (xc, yt, base_z), rc, alt, 0.0016, mat=1)
    # aro (bezel) claro, fino
    r_in = rc - P['aro_l']
    topo_caixa = base_z + alt
    prof_aro = [(r_in, 0.0), (rc - 0.0004, 0.0), (rc - 0.0004 + 0.0002, 0.0006), (rc, 0.0010), (rc, 0.0020), (rc - 0.0006, 0.0026), (r_in + 0.0006, 0.0026), (r_in, 0.0018)]
    revolver(M, prof_aro, (xc, yt, topo_caixa - 0.0004), nseg=48, mat=2)
    # mostrador escuro (um pouco abaixo do topo do aro)
    z_dial = topo_caixa + 0.0008
    r_dial = r_in + 0.0003
    cilindro_fechado(M, (xc, yt, z_dial - 0.0006), r_dial, 0.0006, 0.0002, mat=3)
    # marcas das horas (12 pontinhos/risquinhos) e ponteiros. 12 h para +Y, 3 h para +X (relógio no pulso esquerdo, palma para baixo)
    for h in range(12):
        ang = math.radians(90 - h * 30)
        dirv = Vector((math.cos(ang), math.sin(ang), 0))
        comp = 0.0035 if h % 3 == 0 else 0.0022
        r1 = r_dial - 0.0016
        p0 = Vector((xc, yt, z_dial + 0.0002)) + dirv * (r1 - comp)
        p1 = Vector((xc, yt, z_dial + 0.0002)) + dirv * r1
        varrer(M, [p0, p1], [(0.0010 if h % 3 == 0 else 0.0007, 0.0004)] * 2, (0, 0, 1), 0.00015, nseg=1, mat=4)
    for (graus, comp, larg, mat_, dz) in ((-60.0, 0.0072, 0.0016, 4, 0.0006), (60.0, 0.0105, 0.0012, 4, 0.0009), (200.0, 0.0115, 0.0005, 5, 0.0012)):
        ang = math.radians(90 - graus)
        dirv = Vector((math.cos(ang), math.sin(ang), 0))
        c0 = Vector((xc, yt, z_dial + dz))
        varrer(M, [c0 - dirv * (0.0016 if mat_ == 5 else 0.0), c0 + dirv * comp], [(larg, 0.0004)] * 2, (0, 0, 1), 0.00015, nseg=1, mat=mat_)
    # coroa (botão) no lado do 3 h (+X) e dois pinos
    for (dz_, comp_) in ((0.0, 0.0034), ):
        p0 = Vector((xc + rc - 0.0012, yt, base_z + alt * 0.58))
        varrer(M, [p0, p0 + Vector((0.0034, 0, 0))], [(0.0036, 0.0036), (0.0030, 0.0030)], (0, 0, 1), 0.0010, nseg=2, mat=2)
    for sinal in (+1, -1):
        p0 = Vector((xc + rc * 0.82, yt + sinal * rc * 0.57, base_z + alt * 0.58))
        d = Vector((0.55, sinal * 0.83, 0)).normalized()
        varrer(M, [p0, p0 + d * 0.0030], [(0.0026, 0.0026), (0.0022, 0.0022)], (0, 0, 1), 0.0008, nseg=2, mat=1)
    me = M.fim('Relogio')
    o = aplicar_malha_objeto('Relogio', me, [
        material('Relogio_Pulseira', hex_linear('#161616'), rough=0.55),
        material('Relogio_Caixa', hex_linear('#26272B'), rough=0.3, metal=0.6),
        material('Relogio_Aro', hex_linear('#8C9096'), rough=0.25, metal=0.85),
        material('Relogio_Mostrador', hex_linear('#0B0D12'), rough=0.2),
        material('Relogio_Marcas', hex_linear('#D9DADC'), rough=0.4),
        material('Relogio_Segundos', hex_linear('#E8890C'), rough=0.4),
    ], col)
    o['osso_pai'] = 'ForeArm_L'
    o['osso_pai_alternativo'] = 'Hand_L'
    o['acessorio'] = 'relogio'
    # apaga o relógio antigo do Body (só se o buraco ficou coberto pela pulseira)
    if apagou:
        bm = bmesh.new()
        bm.from_mesh(body.data)
        bm.faces.ensure_lookup_table()
        geom = [bm.faces[i] for i in faces_velhas]
        bmesh.ops.delete(bm, geom=geom, context='FACES')
        soltos = [v for v in bm.verts if not v.link_faces]
        bmesh.ops.delete(bm, geom=soltos, context='VERTS')
        bm.to_mesh(body.data)
        bm.free()
        body.data.update()
        info['faces_apagadas'] = len(faces_velhas)
    else:
        info['faces_apagadas'] = 0
        info['motivo_nao_apagou'] = 'buraco não coberto pela pulseira' if faces_velhas and not cobre else ('opção desligada' if faces_velhas else 'nada a apagar')
    info['faces_antigas_indices'] = escuras
    info['faces_sobras_indices'] = sobras
    # conferência geométrica: nenhum vértice do Body/mão dentro da faixa da pulseira pode ficar para fora da face de dentro dela
    furam = 0
    total = 0
    sources = [verts_mundo(body)] + ([verts_mundo(mao)] if mao is not None else [])
    for cob in sources:
        sel = cob[(cob[:, 0] >= xa) & (cob[:, 0] <= xb)]
        if len(sel) == 0:
            continue
        bins, rr = angulos_raios(sel, yc, zc, nb)
        interno = (r + P['folga'])
        # raio interno interpolado no ângulo exato de cada vértice
        th = np.arctan2(sel[:, 2] - zc, sel[:, 1] - yc)
        fr = (th + math.pi) / (2 * math.pi) * nb - 0.5
        i0 = np.floor(fr).astype(int) % nb
        i1 = (i0 + 1) % nb
        w1 = fr - np.floor(fr)
        r_int = interno[i0] * (1 - w1) + interno[i1] * w1
        furam += int((rr > r_int + 0.0003).sum())
        total += len(sel)
    info['verts_na_faixa_da_pulseira'] = total
    info['verts_furando_a_pulseira'] = furam
    return o, info


# ------------------------------------------------------------------ prévias
def preparar_eevee(res):
    sc = bpy.context.scene
    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    try:
        sc.eevee.taa_render_samples = 24
    except Exception:
        pass
    sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w_acess')
    sc.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.80, 0.84, 0.90, 1)
    bg.inputs[1].default_value = 0.55
    cam = bpy.data.objects.new('CamAcess', bpy.data.cameras.new('CamAcess'))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type = 'PERSP'
    cam.data.sensor_width = 36
    cam.data.clip_end = 50
    return cam


def luz_sol(nome, direcao, energia, ang=20):
    l = bpy.data.objects.new(nome, bpy.data.lights.new(nome, 'SUN'))
    bpy.context.scene.collection.objects.link(l)
    l.data.energy = energia
    l.data.angle = math.radians(ang)
    l.rotation_euler = (-Vector(direcao).normalized()).to_track_quat('-Z', 'Y').to_euler()
    return l


def apontar(cam, alvo, azim_graus, elev_graus, dist, foco):
    """Câmera em volta do alvo: azimute 0 = de frente (câmera em -Y), 90 = lado +X; elevação em graus."""
    az, el = math.radians(azim_graus), math.radians(elev_graus)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.data.lens = foco
    cam.location = Vector(alvo) + d * dist
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()


def render_arquivo(caminho):
    sc = bpy.context.scene
    sc.render.filepath = caminho
    bpy.ops.render.render(write_still=True)


def tira(arquivos, saida):
    """Junta PNGs lado a lado numa tira (numpy)."""
    linhas = []
    for f in arquivos:
        im = bpy.data.images.load(f)
        W, H = im.size
        a = np.empty(W * H * 4, np.float32)
        im.pixels.foreach_get(a)
        bpy.data.images.remove(im)
        linhas.append(a.reshape(H, W, 4))
    folha = np.concatenate(linhas, axis=1)
    im = bpy.data.images.new('tira', folha.shape[1], folha.shape[0])
    im.pixels.foreach_set(folha.ravel())
    im.filepath_raw = saida
    im.file_format = 'PNG'
    im.save()
    bpy.data.images.remove(im)


def previas(pasta, cabecas, oculos, relogio, med, res=900, so=None):
    """Prévias com Eevee: óculos em todas as cabeças (frente, 3/4, lado), teste do barro na Neutra e o relógio de perto."""
    os.makedirs(pasta, exist_ok=True)
    sc = bpy.context.scene
    cam = preparar_eevee(res)
    luz_sol('sol_a', (-0.6, -0.8, 0.7), 3.0, 25)
    luz_sol('sol_b', (0.8, -0.5, 0.3), 1.2, 40)
    estado = {n: (o.hide_render, o.hide_viewport) for n, o in cabecas.items()}
    nomes = [n for n in cabecas if (not so or n in so)]
    vistas = (('frente', 0, 4), ('tres4', 38, 6), ('lado', 90, 3))
    if oculos is not None:
        alvo = Vector((med['cx'], -0.07, med['olho_z'] + 0.005))
        gerados = {}
        for nome in nomes:
            for n2, o2 in cabecas.items():
                o2.hide_render = (n2 != nome)
            arqs = []
            for (vn, az, el) in vistas:
                apontar(cam, alvo, az, el, 1.1, 130)
                f = os.path.join(pasta, 'oculos_%s_%s.png' % (nome, vn))
                render_arquivo(f)
                arqs.append(f)
            gerados[nome] = arqs
        for i, (vn, az, el) in enumerate(vistas):      # tiras por vista com as cabeças
            if len(nomes) >= 3:
                tira([gerados[n][i] for n in nomes[:3]], os.path.join(pasta, 'oculos_todas_%s_a.png' % vn))
            if len(nomes) > 3:
                tira([gerados[n][i] for n in nomes[3:6]], os.path.join(pasta, 'oculos_todas_%s_b.png' % vn))
        # teste do barro: material cinza e luz rasante dos dois lados, na cabeça de referência
        ref = cabecas.get('Neutra') or list(cabecas.values())[0]
        for n2, o2 in cabecas.items():
            o2.hide_render = (o2 is not ref)
        barro = material('barro', (0.45, 0.45, 0.45, 1), rough=0.55)
        guardados = []
        for o in (ref, oculos):
            for i, sl in enumerate(o.material_slots):
                if o is oculos and i == 2:
                    continue
                guardados.append((o, i, sl.material))
                sl.material = barro
        luzes = [o for o in bpy.data.objects if o.type == 'LIGHT']
        for l in luzes:
            l.hide_render = True
        bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND')
        bg.inputs[1].default_value = 0.30
        arq_barro = []
        for lado, dl in (('esq', (-1.0, -0.6, 0.5)), ('dir', (1.0, -0.6, 0.5))):
            sol = luz_sol('sol_barro_' + lado, dl, 4.0, 3)
            for (vn, az, el) in vistas:
                apontar(cam, alvo, az, el, 1.1, 130)
                f = os.path.join(pasta, 'barro_oculos_%s_%s.png' % (lado, vn))
                render_arquivo(f)
                arq_barro.append(f)
            bpy.data.objects.remove(sol, do_unlink=True)
        tira(arq_barro[:3], os.path.join(pasta, 'barro_oculos_esq.png'))
        tira(arq_barro[3:], os.path.join(pasta, 'barro_oculos_dir.png'))
        for (o, i, m) in guardados:
            o.material_slots[i].material = m
        bg.inputs[1].default_value = 0.55
        for l in luzes:
            l.hide_render = False
        for n2, o2 in cabecas.items():
            o2.hide_render = (o2 is not ref)
    # relógio
    if relogio is not None:
        V = verts_mundo(relogio)
        cen = Vector(((V[:, 0].min() + V[:, 0].max()) / 2, (V[:, 1].min() + V[:, 1].max()) / 2, (V[:, 2].min() + V[:, 2].max()) / 2 - 0.004))
        for (vn, az, el, dist, foco) in (('cima', 0, 80, 0.55, 120), ('frente', 20, 35, 0.55, 120), ('tras', 200, 35, 0.55, 120),
                                         ('palma', 0, -70, 0.55, 120), ('lado_mao', 100, 20, 0.55, 120)):
            apontar(cam, cen, az, el, dist, foco)
            render_arquivo(os.path.join(pasta, 'relogio_%s.png' % vn))
        apontar(cam, Vector((0.0, 0.0, 0.0)), 0, 0, 6.5, 85)       # corpo todo, T-pose
        render_arquivo(os.path.join(pasta, 'corpo_frente.png'))
    for n, (a, b) in estado.items():
        cabecas[n].hide_render = a
        cabecas[n].hide_viewport = b
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']:
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.objects.remove(cam, do_unlink=True)


# ------------------------------------------------------------------ principal
def main():
    entrada, saida = arg('--entrada'), arg('--saida')
    assert entrada and saida, 'use --entrada X.blend --saida Y.blend'
    pasta_previa = arg('--previa')
    sobrescrever = flag('--sobrescrever')
    if os.path.exists(saida) and not sobrescrever:
        raise SystemExit('A saída já existe (não sobrescrevo): %s' % saida)
    if pasta_previa and os.path.isdir(pasta_previa) and os.listdir(pasta_previa) and not sobrescrever:
        raise SystemExit('A pasta de prévias já tem arquivos (não sobrescrevo): %s' % pasta_previa)
    Po = parse_ajustes(arg('--oculos'), PARAMS_OCULOS, '--oculos')
    Pr = parse_ajustes(arg('--relogio'), PARAMS_RELOGIO, '--relogio')
    bpy.ops.wm.open_mainfile(filepath=entrada)
    cabecas = {o.name[5:]: o for o in bpy.data.collections['Heads_Expressions'].objects if o.name.startswith('Head_')}
    ref_nome = arg('--cabeca', 'Neutra')
    col = colecao('Acessorios')
    relatorio = {'entrada': entrada, 'saida': saida, 'cabeca_referencia': ref_nome, 'params_oculos': Po, 'params_relogio': Pr}
    oculos = relogio = None
    med = None
    if not flag('--sem-oculos'):
        log('medindo o rosto em', ref_nome)
        med = medir_rosto(cabecas[ref_nome], Po)
        log('  medidas:', json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in med.items() if k not in ('orelha',)}))
        log('  orelhas:', json.dumps(med['orelha']))
        if flag('--so-medir'):
            return
        cabs = {n: Cabeca(o) for n, o in cabecas.items()}
        med['_ref'] = ref_nome
        me, G = fazer_oculos(cabs, Po, med)
        oculos = aplicar_malha_objeto('Oculos', me, [
            material('Oculos_Preto', hex_linear(Po['cor']), rough=0.38, spec=0.35, coat=0.0),
            material('Oculos_Laranja', hex_linear(Po['laranja_cor']), rough=0.4),
            material('Oculos_Lente', (0.80, 0.90, 0.95, 1), rough=0.04, spec=0.8, alfa=0.10),
        ], col)
        oculos['osso_pai'] = 'Head_Bone'
        oculos['acessorio'] = 'oculos'
        oculos['cabeca_referencia'] = ref_nome
        relatorio['medidas_rosto'] = med
        relatorio['oculos'] = dict(G)
        relatorio['oculos']['faces'] = len(oculos.data.polygons)
        log('óculos: %d faces' % len(oculos.data.polygons))
        log('  hastes:', json.dumps(G['hastes']), 'inclinação usada', G['haste_inclinacao_graus'], 'graus; plaquetas', G.get('plaquetas_comprimento'))
        conf = conferir_oculos(oculos, cabs, cabecas, Po, med, G)
        relatorio['folgas_por_cabeca'] = conf
        for n, c in conf.items():
            vf = c['vista_frontal']
            log('  %-10s folga pele=%.4f qualquer=%.4f | dentro=%d %s | faixa sobrancelha dist=%s dentro=%d | frontal (+x/-x): sobr. escondida %s%%/%s%% olho escondido %s%%/%s%%' % (
                n, c['folga_pele_minima'], c['folga_qualquer_minima'], c['verts_da_cabeca_dentro_da_armacao'], c['dentro_por_tipo'],
                c['faixa_da_sobrancelha']['menor_distancia_com_sinal'], c['faixa_da_sobrancelha']['verts_dentro'],
                vf['pos']['acima_da_abertura_escondido_pct'], vf['neg']['acima_da_abertura_escondido_pct'],
                vf['pos']['olho_na_abertura_escondido_pct'], vf['neg']['olho_na_abertura_escondido_pct']))
    if not flag('--sem-relogio'):
        body = bpy.data.objects['Body']
        mao = bpy.data.objects.get('Mao_L')
        relogio, info = fazer_relogio(body, mao, Pr, col, log)
        relatorio['relogio'] = {k: v for k, v in info.items() if k not in ('faces_antigas_indices', 'faces_sobras_indices')}
        relatorio['relogio_antigo_faces'] = info['faces_antigas_indices']
        relatorio['relogio_sobras_faces'] = info['faces_sobras_indices']
        log('relógio:', json.dumps(relatorio['relogio']))
    bpy.context.scene['acessorios'] = json.dumps({k: relatorio[k] for k in relatorio if k in ('medidas_rosto', 'folgas_por_cabeca')}, default=str)
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=saida, compress=True)
    json.dump(relatorio, open(saida + '.acessorios.json', 'w'), indent=1, default=str)
    log('salvo', saida)
    if pasta_previa:      # as prévias mexem em luz, câmera e mundo: vêm DEPOIS de salvar
        so = arg('--previa-so')
        previas(pasta_previa, cabecas, oculos, relogio, med or {}, res=int(arg('--res', 900)), so=(so.split(',') if so else None))
        log('prévias em', pasta_previa)


main()
