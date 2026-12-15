# posição 3D por texel a 4096 (só cobertura+posição), para subir os rótulos de 2048 para 4096
# uso: blender -b --python dados4.py -- <config.json> <Nome>
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
N=ARGS[0]; n=N.lower()
f, out = S+'/prep/p2_'+n+'.blend', S+'/dat/pos4_'+n+'.npy'; R=4096
bpy.ops.wm.open_mainfile(filepath=f)
o=[x for x in bpy.data.objects if x.type=='MESH'][0]
me=o.data; me.calc_loop_triangles()
uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
nt=len(me.loop_triangles)
TL=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',TL); TL=TL.reshape(-1,3)
TV=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',TV); TV=TV.reshape(-1,3)
pos=np.full((R,R,3),np.nan,np.float16)
U=uv[TL]*R
for t in range(nt):
    u=U[t]
    x0,y0=np.floor(u.min(0)).astype(int); x1,y1=np.ceil(u.max(0)).astype(int)
    x0=max(x0,0);y0=max(y0,0);x1=min(x1,R-1);y1=min(y1,R-1)
    if x1<x0 or y1<y0: continue
    X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
    A,Bq,C=u; d=(Bq[1]-C[1])*(A[0]-C[0])+(C[0]-Bq[0])*(A[1]-C[1])
    if abs(d)<1e-12: continue
    l1=((Bq[1]-C[1])*(X-C[0])+(C[0]-Bq[0])*(Y-C[1]))/d
    l2=((C[1]-A[1])*(X-C[0])+(A[0]-C[0])*(Y-C[1]))/d
    l3=1-l1-l2; m=(l1>-0.02)&(l2>-0.02)&(l3>-0.02)
    if not m.any(): continue
    P=co[TV[t]]
    pos[Y[m].astype(int),X[m].astype(int)]=(l1[m,None]*P[0]+l2[m,None]*P[1]+l3[m,None]*P[2])
np.save(out,pos); print('PRONTO',out)
