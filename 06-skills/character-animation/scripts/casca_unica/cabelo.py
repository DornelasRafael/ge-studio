# Cabelo como peça separada (etapa nova, depois de casca + tom).
# 1) Cabelo.blend: objeto "Cabelo" = cópia das faces de CABELO da doadora (pelo mapa de regiões), no mesmo referencial
#    das cabeças, com o mesmo UV e a mesma textura da casca (Casca_<Doadora>.png). Vai para o Head_Bone com
#    modular.py trocar_malhas --cabelo final/Cabelo.blend.
# 2) Em cada cabeça, as faces de cabelo da casca FICAM (sem furo: o crânio continua fechado), só recuam um pouco para
#    dentro (recuo, ao longo da normal, 0 na borda cabelo/pele e cheio a partir de "faixa"), para a peça de cabelo
#    ficar por cima sem piscar. O recuo é calculado UMA vez na doadora e aplicado pela posição em todas (a casca continua idêntica).
# Lê casca_unica/ e grava em final/ (não mexe na casca_unica).
# uso: blender -b --factory-startup --python cabelo.py -- <config.json> [recuo=..] [faixa=..]
import bmesh, shutil
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
kv = dict(x.split('=') for x in ARGS if '=' in x)
CS = CFG.get('cabelo_separado', {})
assert CS.get('ativo'), 'cabelo_separado.ativo = false no config'
DOA = CFG['doadora']; FIN = PAS['final']; os.makedirs(FIN, exist_ok=True)
RECUO = float(kv['recuo']) if 'recuo' in kv else GEO('d_cabelo_recuo')
FAIXA = float(kv['faixa']) if 'faixa' in kv else GEO('d_cabelo_faixa')
CLS = [IDS[x] for x in CS.get('classes', ['cabelo'])]
CASCA_PNG = 'Casca_' + DOA + '.png'

def limpar_cena():
    for x in list(bpy.data.objects): bpy.data.objects.remove(x, do_unlink=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)

# rótulo de cada face da doadora (malha original do prep) -> árvore pelos centros
limpar_cena()
oD = carregar(DOA)
labD, visD, CD = info_faces(oD.data, DOA)
kd = KDTree(len(CD))
for i, c in enumerate(CD): kd.insert(Vector(c), i)
kd.balance()
limpar_cena()

def faces_cabelo(o):
    """faces da parte da doadora (material Casca_*) que são cabelo no mapa (centro igual ao da doadora original)"""
    me = o.data
    C = np.empty(len(me.polygons) * 3, np.float32); me.polygons.foreach_get('center', C); C = C.reshape(-1, 3)
    mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi)
    da_casca = np.array([(me.materials[k] is not None and me.materials[k].name.startswith('Casca_')) for k in range(len(me.materials))])
    sel = np.zeros(len(C), bool)
    for f in np.nonzero(da_casca[mi])[0]:
        _, j, dd = kd.find(Vector(C[f]))
        sel[f] = dd < 1e-5 and labD[j] in CLS
    return sel

def casca_verts(me):
    """vértices que pertencem a faces da parte da doadora (material Casca_*)"""
    mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi)
    da_casca = np.array([(me.materials[k] is not None and me.materials[k].name.startswith('Casca_')) for k in range(len(me.materials))])
    P, F = malha(me); m = np.zeros(len(P), bool)
    for fi in np.nonzero(da_casca[mi])[0]: m[F[fi]] = True
    return P, m

def salvar_em(dst):
    for im in bpy.data.images:
        if im.source == 'FILE': im.filepath = '//' + os.path.basename(bpy.path.abspath(im.filepath))
    bpy.ops.wm.save_as_mainfile(filepath=dst, relative_remap=False)

# ---- tudo calculado UMA vez na doadora (casca inteira, nenhuma face apagada): peça de cabelo e recuo por posição
src = CASCA_DIR + '/pintar_' + DOA.lower() + '.blend'
bpy.ops.wm.open_mainfile(filepath=src)
o = bpy.data.objects['Head_' + DOA]; me = o.data
sel = faces_cabelo(o)
print(DOA, 'faces de cabelo', int(sel.sum()), 'de', len(sel))
assert sel.any(), 'nenhuma face de cabelo achada na casca da doadora'
P, F = malha(me)
vc = np.zeros(len(P), bool); vo = np.zeros(len(P), bool)
for i, f in enumerate(F):
    if sel[i]: vc[f] = True
    else: vo[f] = True
borda = vc & vo; so = vc & ~vo
OFF = np.zeros((len(P), 3))
if borda.any() and RECUO > 0:
    kb = KDTree(int(borda.sum()))
    for i, p in enumerate(P[borda]): kb.insert(Vector(p), i)
    kb.balance()
    nv = np.empty(len(P) * 3, np.float32); me.vertex_normals.foreach_get('vector', nv); nv = nv.reshape(-1, 3).astype(np.float64)
    # vértices soldados (mesma posição) andam juntos: normal média por posição; só move posição em que nenhum vértice toca pele
    k_ = np.round(P / 1e-6).astype(np.int64); _, g = np.unique(k_, axis=0, return_inverse=True); g = g.ravel()
    ng = g.max() + 1; sn = np.zeros((ng, 3)); np.add.at(sn, g, nv); sn /= np.maximum(np.linalg.norm(sn, axis=1, keepdims=True), 1e-9)
    gso = np.ones(ng, bool); np.logical_and.at(gso, g, so)
    for i in np.nonzero(gso[g])[0]:
        dd = kb.find(Vector(P[i]))[2]; t = min(dd / max(FAIXA, 1e-9), 1.0); w = t * t * (3 - 2 * t)
        OFF[i] = -sn[g[i]] * RECUO * w
mov = np.nonzero(np.linalg.norm(OFF, axis=1) > 0)[0]
kmov = KDTree(max(len(mov), 1))
for k, i in enumerate(mov): kmov.insert(Vector(P[i]), k)
kmov.balance()
print('recuo', round(RECUO, 5), 'faixa', round(FAIXA, 5), 'posições recuadas na doadora', len(mov))
# peça de cabelo: cópia só das faces de cabelo da doadora
oc = o.copy(); oc.data = me.copy(); bpy.context.scene.collection.objects.link(oc)
bm = bmesh.new(); bm.from_mesh(oc.data); bm.faces.ensure_lookup_table()
bmesh.ops.delete(bm, geom=[f for f in bm.faces if not sel[f.index]], context='FACES')
bm.to_mesh(oc.data); bm.free()
oc.name = 'Cabelo'; oc.data.name = 'Cabelo_malha'
for k, m in enumerate(oc.data.materials):
    if m and m.name.startswith('Casca_'):
        m2 = m.copy(); m2.name = 'Cabelo_' + DOA; oc.data.materials[k] = m2
for x in list(bpy.data.objects):
    if x is not oc: bpy.data.objects.remove(x, do_unlink=True)
bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
for f in os.listdir(CASCA_DIR):
    if f.endswith('.png'): shutil.copyfile(CASCA_DIR + '/' + f, FIN + '/' + f)
salvar_em(FIN + '/Cabelo.blend')
print('CABELO', len(oc.data.vertices), 'vért', len(oc.data.polygons), 'faces')

# ---- cada cabeça: o mesmo recuo, achado pela posição exata (a casca é a mesma em todas): casca idêntica por construção
for T in NOMES:
    bpy.ops.wm.open_mainfile(filepath=CASCA_DIR + '/pintar_' + T.lower() + '.blend')
    me = bpy.data.objects['Head_' + T].data
    PT, mc = casca_verts(me); n_ok = 0
    if len(mov):
        for i in np.nonzero(mc)[0]:
            _, k, dd = kmov.find(Vector(PT[i]))
            if dd < 1e-6:
                PT[i] = PT[i] + OFF[mov[k]]; n_ok += 1
        me.vertices.foreach_set('co', PT.astype(np.float32).ravel()); me.update()
    print(T, 'vértices de cabelo recuados', n_ok)
    salvar_em(FIN + '/pintar_' + T.lower() + '.blend')
for f in os.listdir(FIN):
    if f.endswith('.blend1'): os.remove(os.path.join(FIN, f))
print('FIM cabelo', FIN)
