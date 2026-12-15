# Tapa furos pequenos de uma malha (corpo do Meshy multi-image vem com furinhos que mostram o escuro de dentro:
# "pontinhos pretos" no forro do capuz e na camiseta — teste de 04/12/2026).
# Só fecha contornos fechados de até N arestas; bordas grandes (gola, mangas, barra) ficam. As faces novas
# ganham o UV do próprio vértice na face vizinha (mesma ilha de UV), então pegam a cor de volta.
# Uso: blender1.sh <entrada.blend> --python-exit-code 1 --python tapar_furos.py -- <saida.blend> [objeto=Body] [max_arestas=12]
import bpy, bmesh, sys, os
a = sys.argv[sys.argv.index('--') + 1:]
saida = a[0]
nome = a[1] if len(a) > 1 else 'Body'
maxa = int(a[2]) if len(a) > 2 else 12
if os.path.exists(saida):
    raise SystemExit('ja existe: ' + saida)
o = bpy.data.objects[nome]
bm = bmesh.new()
bm.from_mesh(o.data)
uv = bm.loops.layers.uv.active
antes = set(bm.faces)
borda = [e for e in bm.edges if e.is_boundary]
r = bmesh.ops.holes_fill(bm, edges=borda, sides=maxa)
novas = [f for f in r['faces'] if f not in antes]
sem_uv = 0
for f in novas:
    for l in f.loops:
        viz = [l2 for l2 in l.vert.link_loops if l2.face not in novas and l2.face is not f]
        if viz:
            l[uv].uv = viz[0][uv].uv.copy()
        else:
            sem_uv += 1
    f.smooth = True
    f.material_index = next((g.material_index for e in f.edges for g in e.link_faces if g is not f), 0)
# normais das novas iguais às vizinhas: numa aresta em comum, as duas faces devem andar em sentidos opostos
virar = []
for f in novas:
    for lf in f.loops:
        lg = next((x for x in lf.edge.link_loops if x.face is not f and x.face not in novas), None)
        if lg is not None:
            if lg.vert is lf.vert:
                virar.append(f)
            break
if virar:
    bmesh.ops.reverse_faces(bm, faces=virar)
bm.to_mesh(o.data)
bm.free()
o.data.update()
print('FUROS tapados', len(novas), 'loops sem uv', sem_uv)
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('SALVO', saida)
