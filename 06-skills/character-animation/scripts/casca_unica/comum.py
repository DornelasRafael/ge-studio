# funções comuns da casca (importado pelos scripts dentro do Blender), com os caminhos e as classes do config.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils import Vector
from mathutils.kdtree import KDTree
from mathutils.bvhtree import BVHTree
_C = CFG.get('casca', {})
ROSTO = [IDS[x] for x in _C.get('classes_rosto', ['pele', 'bochecha', 'olho', 'sobrancelha', 'boca'])]   # o que forma a máscara do remendo
CASCA = [IDS[x] for x in _C.get('classes_casca', ['cabelo', 'bone', 'tira', 'metal'])]                  # o que é sempre da doadora
TRACOS = [IDS[x] for x in _C.get('tracos', ['olho', 'sobrancelha', 'boca'])]                            # traços: nunca se mexem


def info_faces(me, n):
    me.calc_loop_triangles()
    lt = np.empty(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get('polygon_index', lt)
    r = np.load(S + '/dat/rot_' + n.lower() + '.npz'); L = r['L']; vis = r['vis'].astype(np.float32); tri = load(n)['tri']
    ok = (tri >= 0) & (L >= 0); pi = lt[tri[ok]]; lab = L[ok].astype(int)
    npg = len(me.polygons); cnt = np.zeros((npg, NC), np.int32); np.add.at(cnt, (pi, lab), 1)
    vs = np.zeros(npg); np.add.at(vs, pi, vis[ok]); nn = cnt.sum(1)
    labp = cnt.argmax(1); visp = vs / np.maximum(nn, 1)
    C = np.empty(npg * 3, np.float32); me.polygons.foreach_get('center', C); C = C.reshape(-1, 3)
    falta = nn == 0
    if falta.any():
        t = KDTree(int((~falta).sum())); idx = np.nonzero(~falta)[0]
        for i, j in enumerate(idx): t.insert(C[j], i)
        t.balance()
        for j in np.nonzero(falta)[0]:
            _, i, _ = t.find(C[j]); labp[j] = labp[idx[i]]; visp[j] = visp[idx[i]]
    return labp, visp, C


def carregar(nome):
    with bpy.data.libraries.load(S + '/prep/p2_' + nome.lower() + '.blend', link=False) as (src, dst):
        dst.objects = ['Head_' + nome]
    o = dst.objects[0]; bpy.context.scene.collection.objects.link(o); return o


def malha(me):
    nv = len(me.vertices); P = np.empty(nv * 3, np.float32); me.vertices.foreach_get('co', P)
    npg = len(me.polygons); ls = np.empty(npg, np.int32); me.polygons.foreach_get('loop_total', ls)
    lv = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', lv)
    st = np.empty(npg, np.int32); me.polygons.foreach_get('loop_start', st)
    return P.reshape(-1, 3).astype(np.float64), [lv[s:s + k].tolist() for s, k in zip(st, ls)]


def bvh_faces(P, F, sel):
    idx = np.nonzero(sel)[0]
    return BVHTree.FromPolygons([tuple(p) for p in P], [F[i] for i in idx]), idx
