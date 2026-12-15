# Renders de conferência com câmera FIXA (centro/raio da doadora, do config): cor chapada,
# luz direcional EEVEE (cor e barro) e teste de furos (fundo magenta),
# todos os modos numa abertura só do Blender (um Blender por vez).
# uso: blender -b <arquivo.blend> --python rend.py -- <config.json> <pasta> <tag> <res> <modos> [Cabelo.blend]
#   modos (vírgula): FLAT | STUDIO | furos | cor:esq | cor:dir | barro:esq | barro:dir | mat:esq ...
#   saídas: FLAT/STUDIO -> <tag>_<vista>.png (8 vistas); furos -> F_<tag>_<vista>.png (6 vistas);
#           <modo>:<lado> -> L_<lado>_<modo>_<tag>_<vista>.png (7 vistas, inclusive a câmera do vídeo)
#   barro = teste do barro: material cinza igual em tudo, sem textura, sol rasante de um lado (regra de 04/12/2026)
import os, sys, math, mathutils
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
pasta = ARGS[0].rstrip('/'); tag = ARGS[1]; res = int(ARGS[2]); modos = ARGS[3].split(',')
if len(ARGS) > 4 and ARGS[4]:   # peça de cabelo separada (final/Cabelo.blend): entra na cena junto com a cabeça
    with bpy.data.libraries.load(ARGS[4], link=False) as (src, dst):
        dst.objects = ['Cabelo']
    bpy.context.scene.collection.objects.link(dst.objects[0])
V8 = 'frente,f34e,f34d,ladoe,ladod,t34,tras2,cima'.split(',')
VF = 'frente,f34e,f34d,ladoe,ladod,baixo'.split(',')
VL = 'frente,f34e,f34d,ladoe,ladod,baixo,video'.split(',')
sc = bpy.context.scene
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x = sc.render.resolution_y = res
for o in bpy.data.objects:
    if o.type == 'MESH': o.hide_render = False
cen = mathutils.Vector(GEO('p_cam_centro')); r = GEO('d_cam_raio')
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
V = {'frente': (0, -1, 0.15), 'baixo': (0, -1, -0.6), 'f34e': (-0.7, -0.7, 0.15), 'f34d': (0.7, -0.7, 0.15),
     'ladoe': (-1, 0, 0.15), 'ladod': (1, 0, 0.15), 'video': (-0.08, -1, 0.04), 'cima': (0.2, 0.6, 1), 't34': (0.7, 0.7, 0.25),
     't34e': (-0.7, 0.7, 0.25), 'tras2': (0, 1, 0.2)}
# cores originais dos materiais (o modo "mat" troca e depois devolve)
ORIG = {}
for m in bpy.data.materials:
    if not m.node_tree: continue
    p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None: continue
    ORIG[m.name] = [(l.from_socket, l.to_socket) for l in p.inputs['Base Color'].links]
w_orig = sc.world

def fotos(vistas, pref):
    for nome in vistas:
        d = mathutils.Vector(V[nome]).normalized()
        if nome == 'video':
            k = r / 0.682   # 0.682 = raio da cabeça de referência (geo_ref), onde a câmera do vídeo foi acertada
            cam.data.type = 'PERSP'; cam.data.angle = math.radians(14); cam.location = cen + mathutils.Vector((0, 0, -0.05 * k)) + d * 4.0 * k
        else:
            cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.1 * r * 0.8; cam.location = cen + d * 4 * r
        cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = pref + '_' + nome + '.png'; bpy.ops.render.render(write_still=True)

def limpar_luz():
    for o in list(bpy.data.objects):
        if o.type == 'LIGHT': bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.view_layer.material_override = None
    sc.world = w_orig
    for m in bpy.data.materials:
        if m.name not in ORIG: continue
        p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        for l in list(p.inputs['Base Color'].links): m.node_tree.links.remove(l)
        for a, b in ORIG[m.name]: m.node_tree.links.new(a, b)

for md in modos:
    modo, _, lado = md.partition(':'); lado = lado or 'esq'
    limpar_luz()
    if modo in ('FLAT', 'STUDIO', 'furos'):
        sc.render.engine = 'BLENDER_WORKBENCH'
        sh = sc.display.shading; sh.light = 'FLAT' if modo == 'furos' else modo; sh.color_type = 'TEXTURE'; sh.show_backface_culling = True
        if modo == 'furos':
            w = bpy.data.worlds.new('w_furos'); sc.world = w; w.color = (1, 0, 1); sh.background_type = 'WORLD'
            fotos(VF, pasta + '/F_' + tag)
            sh.background_type = 'THEME'
        else:
            fotos(V8, pasta + '/' + tag)
        continue
    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try: sc.render.engine = eng; break
        except TypeError: pass
    try: sc.eevee.taa_render_samples = 16
    except Exception: pass
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 0.92, 1); bg.inputs[1].default_value = 0.35
    l = bpy.data.objects.new('sol', bpy.data.lights.new('sol', 'SUN')); sc.collection.objects.link(l)
    l.data.energy = 4.0; l.data.angle = math.radians(3)
    # frente do personagem é -y, cima é +z; luz rasante de um lado (relevo aparece)
    D = {'esq': (-1.0, -0.6, 0.5), 'dir': (1.0, -0.6, 0.5), 'cima': (-0.4, -0.8, 0.8)}
    v = mathutils.Vector(D[lado]).normalized(); l.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
    if modo == 'barro':   # só a forma: material cinza claro igual em tudo
        mb = bpy.data.materials.get('barro') or bpy.data.materials.new('barro'); mb.use_nodes = True
        p = next(n for n in mb.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (0.45, 0.45, 0.45, 1); p.inputs['Roughness'].default_value = 0.5
        bpy.context.view_layer.material_override = mb
    if modo == 'mat':     # forma + qual peça: rosto verde, cabelo separado marrom, casca cinza
        for m in bpy.data.materials:
            if m.name not in ORIG: continue
            p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
            for lk in list(p.inputs['Base Color'].links): m.node_tree.links.remove(lk)
            p.inputs['Base Color'].default_value = (0.25, 0.6, 0.25, 1) if m.name.startswith('Rosto') else ((0.45, 0.3, 0.15, 1) if m.name.startswith('Cabelo') else (0.5, 0.5, 0.5, 1))
    fotos(VL, pasta + '/L_' + lado + '_' + modo + '_' + tag)
print('REND ok', tag, modos)
