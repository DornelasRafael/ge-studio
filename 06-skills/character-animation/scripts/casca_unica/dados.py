# Extrai, para uma cabeça (p2_*.blend com UV novo), mapas por texel a 2048: posição 3D, normal, triângulo, visibilidade, cor.
# uso: blender -b --python dados.py -- <config.json> <Nome>
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import time, mathutils
from mathutils.bvhtree import BVHTree
N=ARGS[0]; n=N.lower()
f, png, out = S+'/prep/p2_'+n+'.blend', S+'/prep/Head_'+N+'_v2.png', S+'/dat/'+n+'.npz'
R=2048
t0=time.time()
bpy.ops.wm.open_mainfile(filepath=f)
o=[x for x in bpy.data.objects if x.type=='MESH'][0]
me=o.data; me.calc_loop_triangles()
nl=len(me.loops); nv=len(me.vertices)
uv=np.empty(nl*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
vn=np.empty(nv*3,np.float32); me.vertices.foreach_get('normal',vn); vn=vn.reshape(-1,3)
nt=len(me.loop_triangles)
TL=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',TL); TL=TL.reshape(-1,3)
TV=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',TV); TV=TV.reshape(-1,3)
# visibilidade por vértice: raios em 96 direções; conta quantos escapam
bvh=BVHTree.FromPolygons([tuple(v) for v in co],[tuple(t) for t in TV])
k=np.arange(96)+0.5; phi=np.arccos(1-2*k/96); th=np.pi*(1+5**0.5)*k
D=np.stack([np.cos(th)*np.sin(phi),np.sin(th)*np.sin(phi),np.cos(phi)],1)
alt=np.ptp(co[:,2]); eps=1e-3*alt
esc=np.zeros(nv,np.float32)
Dv=[mathutils.Vector(d) for d in D]
for i in range(nv):
    p=mathutils.Vector(co[i]); c=0
    for d in Dv:
        h=bvh.ray_cast(p+d*eps,d)
        if h[0] is None: c+=1
    esc[i]=c/96.0
print('vis ok',time.time()-t0)
# rasteriza
tri=np.full((R,R),-1,np.int32); bar=np.zeros((R,R,3),np.float32)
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
    xi=X[m].astype(int); yi=Y[m].astype(int)
    tri[yi,xi]=t; bar[yi,xi,0]=l1[m]; bar[yi,xi,1]=l2[m]; bar[yi,xi,2]=l3[m]
print('rast ok',time.time()-t0, (tri>=0).sum())
ok=tri>=0
V=TV[np.maximum(tri,0)]
pos=(bar[...,0,None]*co[V[...,0]]+bar[...,1,None]*co[V[...,1]]+bar[...,2,None]*co[V[...,2]])
nor=(bar[...,0,None]*vn[V[...,0]]+bar[...,1,None]*vn[V[...,1]]+bar[...,2,None]*vn[V[...,2]])
nor/=np.maximum(np.linalg.norm(nor,axis=-1,keepdims=True),1e-9)
vis=(bar[...,0]*esc[V[...,0]]+bar[...,1]*esc[V[...,1]]+bar[...,2]*esc[V[...,2]])
pos[~ok]=np.nan; vis[~ok]=0
im=bpy.data.images.load(png); W,H=im.size
px=np.empty(W*H*4,np.float32); im.pixels.foreach_get(px); px=px.reshape(H,W,4)[...,:3]
s=W//R; col=px.reshape(R,s,R,s,3).mean((1,3))
np.savez_compressed(out,pos=pos.astype(np.float32),nor=nor.astype(np.float16),tri=tri,vis=vis.astype(np.float16),col=col.astype(np.float16),esc=esc,co=co,TV=TV)
print('PRONTO',out,time.time()-t0)
