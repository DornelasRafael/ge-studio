# Apaga ilhas minúsculas soltas ("farelos": pontinhos escuros em volta do cabelo do Meshy) de um objeto.
# Uso: blender1.sh <entrada.blend> --python-exit-code 1 --python limpar_farelos.py -- <saida.blend> <prefixo_objeto> [min_faces=10]
import bpy, bmesh, sys, os
a = sys.argv[sys.argv.index('--') + 1:]
saida, pref = a[0], a[1]
mn = int(a[2]) if len(a) > 2 else 10
if os.path.exists(saida):
    raise SystemExit('ja existe: ' + saida)
for o in [x for x in bpy.data.objects if x.type == 'MESH' and x.name.startswith(pref)]:
    bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    visto, fora = set(), []
    for f in bm.faces:
        if f.index in visto: continue
        pilha = [f]; visto.add(f.index); il = []
        while pilha:
            g = pilha.pop(); il.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in visto:
                        visto.add(h.index); pilha.append(h)
        if len(il) < mn:
            fora += il
    bmesh.ops.delete(bm, geom=fora, context='FACES')
    soltos = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=soltos, context='VERTS')
    bm.to_mesh(o.data); bm.free(); o.data.update()
    print('FARELOS', o.name, 'faces apagadas', len(fora))
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('SALVO', saida)
