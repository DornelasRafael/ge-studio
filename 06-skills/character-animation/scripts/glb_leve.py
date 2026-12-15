# Exporta o GLB do vídeo com texturas de no máximo 2048 px (regra da skill: 4096 no .blend, 2048 no GLB).
# Não salva o .blend (a redução fica só na memória). Uso: blender -b <arquivo.blend> --python glb_leve.py -- <saida.glb> [max_px]
import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]
sai = a[0]; mx = int(a[1]) if len(a) > 1 else 2048
assert not os.path.exists(sai), 'saida ja existe: ' + sai
for im in bpy.data.images:
    if im.size[0] > mx or im.size[1] > mx:
        w, h = im.size; k = mx / max(w, h)
        im.scale(max(1, int(w * k)), max(1, int(h * k)))
        print('REDUZIDA', im.name, (w, h), '->', tuple(im.size))
bpy.context.scene.frame_set(1)
opc = dict(filepath=sai, export_format='GLB', export_animation_mode='ACTIONS', export_skins=True, export_yup=True,
           export_apply=False, export_anim_slide_to_zero=True, export_image_format='JPEG')
try:
    bpy.ops.export_scene.gltf(export_merge_animation='ACTION', **opc)
except TypeError:
    bpy.ops.export_scene.gltf(**opc)
print('GLB', sai, os.path.getsize(sai) // 1024 // 1024, 'MB')
