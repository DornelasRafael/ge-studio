# pintar_<nome>.blend na pasta pintura/: cabeça com UV novo, textura ligada à Head_<Nome>_pintada.png (caminho relativo)
# uso: blender -b --python empacotar.py -- <config.json> <Nome>
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
N=ARGS[0]
OUT=PINT
bpy.ops.wm.open_mainfile(filepath=S+'/prep/p2_'+N.lower()+'.blend')
o=bpy.data.objects['Head_'+N]
im=bpy.data.images.load(OUT+'/Head_'+N+'_pintada.png', check_existing=False); im.name='Textura_'+N+'_pintada'
for nd in o.active_material.node_tree.nodes:
    if nd.type=='TEX_IMAGE': nd.image=im
for x in list(bpy.data.images):
    if x is not im and x.users==0: bpy.data.images.remove(x)
dst=OUT+'/pintar_'+N.lower()+'.blend'
bpy.ops.wm.save_as_mainfile(filepath=dst)
im.filepath='//Head_'+N+'_pintada.png'
bpy.ops.wm.save_as_mainfile(filepath=dst)
for f in os.listdir(OUT):
    if f.endswith('.blend1'): os.remove(os.path.join(OUT, f))
print('SALVO', N, im.filepath, im.size[:])
