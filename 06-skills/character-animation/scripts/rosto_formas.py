"""rosto_formas.py: cria no Blender (sem tela) as formas "boca_aberta" e "piscar" num personagem do Meshy
(rosto só pintado na textura) e salva um GLB novo com esqueleto + formas (morphs). Grátis.

  blender -b --factory-startup -noaudio --python rosto_formas.py -- <entrada.glb> <saida.glb> <medidas.json> [<prévias_prefixo>|-] [boca_aberta,piscar]

Último argumento: quais formas criar (padrão as duas). Para o rosto 2D por cima (templates/nucleo/rosto2d.js) use só "piscar":
a forma boca_aberta desalinha o adesivo da boca.

medidas.json (coordenadas do Blender: X lado, Y profundidade (frente = negativo), Z altura, em metros), medidas numa
prévia de frente do rosto:
  {"olhos": [[x, z], [x, z]], "olho_raio": [rx, rz], "boca": {"x": cx, "labio_sup": z, "queixo": z, "meia_largura": m},
   "abertura": 0.025, "frente_y": -0.12}
Regras: só mexe em vértices com peso da cabeça (grupo Head) e de frente; nunca sobrescreve a saída.
"""
import bpy, sys, os, json, math

a = sys.argv[sys.argv.index("--") + 1:]
ent, sai, med = a[0], a[1], json.load(open(a[2], encoding="utf-8"))
prev = a[3] if len(a) > 3 and a[3] != "-" else None
quais = a[4].split(",") if len(a) > 4 else ["boca_aberta", "piscar"]
if os.path.exists(sai):
    raise SystemExit(f"já existe: {sai} (nunca sobrescrevo)")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=ent)
sc = bpy.context.scene
ob = next(o for o in sc.objects if o.type == 'MESH')
me = ob.data
M = ob.matrix_world; Mi = M.inverted()
gh = {ob.vertex_groups[n].index for n in ('Head', 'headfront', 'head_end') if n in ob.vertex_groups}  # ossos da cabeça


def suave(e0, e1, v):  # 0 em e0, 1 em e1
    if e0 == e1:
        return 1.0 if v >= e1 else 0.0
    t = min(1.0, max(0.0, (v - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


def peso_cabeca(v):
    return sum(g.weight for g in v.groups if g.group in gh)


if not me.shape_keys:
    ob.shape_key_add(name="Basis", from_mix=False)
fy = med.get("frente_y", -0.12)

# boca aberta: queixo e lábio de baixo descem; o desenho da boca (aberta) estica
b = med["boca"]; ab = med.get("abertura", 0.025)
n_b = 0
kb = ob.shape_key_add(name="boca_aberta", from_mix=False) if "boca_aberta" in quais else None
for v in (me.vertices if kb else []):
    w = M @ v.co
    pc = peso_cabeca(v)
    if pc < 0.3:
        continue
    fz_top = suave(b["labio_sup"], b["labio_sup"] - 0.02, w.z)        # 0 no lábio de cima, 1 logo abaixo
    fz_bot = suave(b["queixo"] - 0.03, b["queixo"], w.z)              # some no pescoço
    fx = 1 - suave(b["meia_largura"], b["meia_largura"] * 2.0, abs(w.x - b["x"]))
    fyy = suave(fy + 0.1, fy, w.y)                                     # só a frente do rosto
    f = fz_top * fz_bot * fx * fyy * min(1.0, pc / 0.6)
    if f > 0:
        n_b += 1
        alvo = w.copy(); alvo.z -= ab * f; alvo.y += ab * 0.15 * f    # desce e recua um pouco (queixo gira)
        kb.data[v.index].co = Mi @ alvo

# piscar: cada olho achata na vertical até uma linha um pouco abaixo do centro
kp = ob.shape_key_add(name="piscar", from_mix=False) if "piscar" in quais else None
rx, rz = med["olho_raio"]; n_p = 0
for v in (me.vertices if kp else []):
    w = M @ v.co
    if peso_cabeca(v) < 0.3 or w.y > fy + 0.05:
        continue
    for (ox, oz) in med["olhos"]:
        r = math.hypot((w.x - ox) / rx, (w.z - oz) / rz)
        s = 0.95 * (1 - suave(1.0, 1.6, r))
        if s > 0:
            n_p += 1
            linha = oz - rz * 0.25
            alvo = w.copy(); alvo.z = linha + (w.z - linha) * (1 - s)
            kp.data[v.index].co = Mi @ alvo
            break

print("FORMAS", json.dumps({"boca_aberta_vertices": n_b, "piscar_vertices": n_p}))

if prev:
    cam_d = bpy.data.cameras.new('c'); cam_d.type = 'ORTHO'; cam_d.ortho_scale = 0.5
    cam = bpy.data.objects.new('c', cam_d); sc.collection.objects.link(cam)
    cam.location = (0, -2, 0.95); cam.rotation_euler = (math.radians(90), 0, 0); sc.camera = cam
    sc.render.engine = 'BLENDER_EEVEE'
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True
    bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (1, 1, 1, 1)
    sc.render.resolution_x = sc.render.resolution_y = 500
    for nome, vals in (("neutro", (0, 0)), ("boca", (1, 0)), ("meia_boca", (0.5, 0)), ("piscar", (0, 1))):
        for nk, vv in zip(("boca_aberta", "piscar"), vals):
            if nk in me.shape_keys.key_blocks:
                me.shape_keys.key_blocks[nk].value = vv
        sc.render.filepath = f"{prev}_{nome}.png"
        bpy.ops.render.render(write_still=True)
    for kk in me.shape_keys.key_blocks:
        kk.value = 0

for kk in me.shape_keys.key_blocks:   # formas começam desligadas no arquivo (senão o olho já vem fechado)
    kk.value = 0
for o in list(sc.objects):
    if o.type == 'CAMERA':
        bpy.data.objects.remove(o)
bpy.ops.export_scene.gltf(filepath=sai, export_format='GLB', export_morph=True, export_morph_normal=False, export_skins=True,
                          export_animations=False, export_apply=False)
print("SALVO", sai)
