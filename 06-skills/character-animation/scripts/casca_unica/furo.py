# v3: cabelo que atravessa o boné. Para cada texel visível de cabelo, lança um raio para dentro (contra a normal):
# se bate no casco do boné a menos de 3 cm, esse cabelo está por cima do casco -> vira boné (amarelo).
# Só para personagem com boné. uso: ... --python furo.py -- <config.json> [d=0.03] [Nomes]
import mathutils
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils.bvhtree import BVHTree
args=ARGS
kv=dict(a.split('=') for a in args if '=' in a); DMAX=float(kv.get('d',0.03))
for n in [a for a in args if '=' not in a] or NOMES:
    bpy.ops.wm.open_mainfile(filepath=S+'/prep/p2_'+n.lower()+'.blend')
    o=[x for x in bpy.data.objects if x.type=='MESH'][0]; me=o.data; me.calc_loop_triangles()
    nv=len(me.vertices); nt=len(me.loop_triangles)
    co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    TV=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('vertices',TV); TV=TV.reshape(-1,3)
    TL=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',TL); TL=TL.reshape(-1,3)
    uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
    bvh=BVHTree.FromPolygons([tuple(v) for v in co],[tuple(t) for t in TV])
    r=dict(np.load(S+'/dat/rot_'+n.lower()+'.npz')); L=r['L']; vis=r['vis'].astype(np.float32)
    d=load(n); pos=d['pos']; nor=d['nor'].astype(np.float32); R=L.shape[0]
    yy,xx=np.nonzero((L==CAB)&(vis>0.005))
    marca=np.zeros(len(yy),bool)
    for i in range(len(yy)):
        p=pos[yy[i],xx[i]]; nn=nor[yy[i],xx[i]]
        v=mathutils.Vector(p.tolist()); dn=mathutils.Vector((-nn).tolist())
        h=bvh.ray_cast(v+dn*0.002,dn,DMAX)
        if h[0] is None: continue
        t=h[2]; P=co[TV[t]]; q=np.array(h[0])
        # baricêntricas no triângulo
        v0=P[1]-P[0]; v1=P[2]-P[0]; v2=q-P[0]
        d00=v0@v0; d01=v0@v1; d11=v1@v1; d20=v2@v0; d21=v2@v1; den=d00*d11-d01*d01
        if abs(den)<1e-14: continue
        b1=(d11*d20-d01*d21)/den; b2=(d00*d21-d01*d20)/den; b0=1-b1-b2
        U=b0*uv[TL[t,0]]+b1*uv[TL[t,1]]+b2*uv[TL[t,2]]
        ux=min(max(int(U[0]*R),0),R-1); uy=min(max(int(U[1]*R),0),R-1)
        if L[uy,ux] in (BONE,AZUL): marca[i]=True
    L[yy[marca],xx[marca]]=BONE
    r['L']=L; np.savez_compressed(S+'/dat/rot_'+n.lower()+'.npz',**r)
    ok=L>=0; img=MAPA_RGB[np.clip(L,0,NC-1)]; img[(vis<0.02)&ok]=MAPA_RGB[INDEF]; img[~ok]=0
    salvar(img,S+'/dat/mapa2k_'+n+'.png')
    print('furo',n,'cabelo testado',len(yy),'por cima do casco',int(marca.sum()))
