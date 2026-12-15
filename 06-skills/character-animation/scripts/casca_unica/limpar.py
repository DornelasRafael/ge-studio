# v3: limpeza fina pela superfície 3D visível (não pelo UV).
# Ilhas pequenas (componentes conexos em voxels de 4 mm) de cabelo/boné/azul/pele são absorvidas pela região vizinha maior.
# uso: ... --python limpar.py -- <config.json> [n=120] [g=..] [vt=..] [Nomes]
# Generalizado: grupo 4 = barba (comporta-se como o cabelo); sem barba o resultado é o mesmo do original.
import time
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
args=ARGS
kv=dict(a.split('=') for a in args if '=' in a)
G=float(kv.get('g',GEO('d_voxel_limpar'))); NMIN=int(kv.get('n',40)); VT=float(kv.get('vt',0.005))
alvo=[a for a in args if '=' not in a] or NOMES
# grupos: 0 cabelo, 1 boné, 2 azul(+ilhós), 3 rosto/pele, 4 barba
YF_ROSTO=GEO('y_frente_rosto')
def grupo(L):
    g=np.full(L.shape,-1,np.int8)
    g[L==CAB]=0; g[L==BONE]=1; g[(L==AZUL)|(L==METAL)]=2
    g[np.isin(L,[PELE,BOCH,OLHO,SOBR,BOCA])]=3
    g[L==BARBA]=4
    return g
OFF=[(dx,dy,dz) for dx in (-1,0,1) for dy in (-1,0,1) for dz in (-1,0,1) if (dx,dy,dz)>(0,0,0)]
OFF26=[(dx,dy,dz) for dx in (-1,0,1) for dy in (-1,0,1) for dz in (-1,0,1) if (dx,dy,dz)!=(0,0,0)]
for n in alvo:
    t0=time.time()
    r=dict(np.load(S+'/dat/rot_'+n.lower()+'.npz')); L=r['L'].copy(); d=load(n); pos=d['pos']
    vis=r['vis'].astype(np.float32); ok=L>=0
    total=0
    for passada in range(2):
        gp=grupo(L); vv=ok&(vis>VT)&(gp>=0)
        yy,xx=np.nonzero(vv); P=pos[yy,xx]; gg=gp[yy,xx]
        Q=np.floor(P/G).astype(np.int64)
        # classe de cada voxel = mais comum entre seus texels
        key=(Q[:,0]*1000003+Q[:,1])*1000003+Q[:,2]
        uk,inv=np.unique(key,return_inverse=True)
        cnt=np.zeros((len(uk),5),np.int32); np.add.at(cnt,(inv,gg),1)
        vcl=cnt.argmax(1)
        Qu=np.zeros((len(uk),3),np.int64); Qu[inv]=Q
        idx={tuple(q):i for i,q in enumerate(Qu.tolist())}
        par=list(range(len(uk)))
        def f(a):
            while par[a]!=a:
                par[a]=par[par[a]]; a=par[a]
            return a
        Ql=Qu.tolist()
        for i,q in enumerate(Ql):
            c=vcl[i]
            for o in OFF:
                j=idx.get((q[0]+o[0],q[1]+o[1],q[2]+o[2]))
                if j is not None and vcl[j]==c:
                    a,b=f(i),f(j)
                    if a!=b: par[a]=b
        root=np.array([f(i) for i in range(len(uk))])
        ur,rinv,rc=np.unique(root,return_inverse=True,return_counts=True)
        tam=rc[rinv]   # nº de voxels da ilha de cada voxel
        novo=vcl.copy(); mudou=0
        peq=np.nonzero(tam<NMIN)[0]
        # vizinhos de cada ilha pequena
        viz={}
        for i in peq:
            q=Ql[i]; ri=rinv[i]
            for o in OFF26:
                j=idx.get((q[0]+o[0],q[1]+o[1],q[2]+o[2]))
                if j is not None and vcl[j]!=vcl[i]:
                    v=viz.setdefault(ri,np.zeros(5,np.int32)); v[vcl[j]]+=1
        for ri,v in viz.items():
            c=vcl[np.nonzero(rinv==ri)[0][0]] if False else None
        ymed={}
        for i in peq: ymed.setdefault(rinv[i],Ql[i][1]*G)
        comp_cls={}
        for i in peq: comp_cls[rinv[i]]=vcl[i]
        destino={}
        for ri,v in viz.items():
            c=comp_cls[ri]; v=v.copy()
            if c==3: # pele solta só vira cabelo/boné se quase toda cercada por eles
                if v[0]+v[1]+v[4] < 0.8*v.sum(): continue
                v[3]=0; v[2]=0
            if c in (0,4) and (ymed[ri]<YF_ROSTO or v[3]<0.9*v.sum()): v[3]=0   # cabelo (ou barba) pequeno só vira pele fora da frente do rosto (orelha, nuca) e se cercado de pele
            if c==2: v[3]=0
            if v.sum()==0: continue
            destino[ri]=int(v.argmax())
        mvox=np.array([destino.get(rinv[i],-1) for i in range(len(uk))])
        tex_dest=mvox[inv]
        # só muda texels cuja classe é a classe da ilha (rosto/ilhós/olhos nunca mudam, só PELE solta)
        mud=(tex_dest>=0)&(gg==vcl[inv])
        mud&=~np.isin(L[yy,xx],[METAL,OLHO,SOBR,BOCA,BOCH])
        cls_map=np.array([CAB,BONE,AZUL,PELE,BARBA])
        L[yy[mud],xx[mud]]=cls_map[tex_dest[mud]]
        total+=int(mud.sum())
        print(n,'passada',passada,'voxels',len(uk),'ilhas',len(ur),'pequenas absorvidas',len(destino),'texels',int(mud.sum()))
    r['L']=L
    np.savez_compressed(S+'/dat/rot_'+n.lower()+'.npz',**r)
    img=MAPA_RGB[np.clip(L,0,NC-1)]; img[(vis<0.02)&ok]=MAPA_RGB[INDEF]; img[~ok]=0
    salvar(img,S+'/dat/mapa2k_'+n+'.png')
    print('limpa',n,total,round(time.time()-t0,1))
