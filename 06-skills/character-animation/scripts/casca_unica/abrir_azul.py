# v3: "abertura" da tira azul pela distância 3D (sem voxel): tira lascas e franjas finas da tira que invadem o boné.
# núcleo = azul a mais de R de qualquer amarelo visível; fica azul só o que está a até R+e de um núcleo. Nunca cria azul.
# Só para personagem com tira. uso: ... --python abrir_azul.py -- <config.json> [k=v ...] [Nomes]
import time
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils.kdtree import KDTree
args=ARGS
kv=dict(a.split('=') for a in args if '=' in a)
NMIN=int(kv.get('n',150)); R=float(kv.get('r',0.005)); E=float(kv.get('e',0.0007)); VT=float(kv.get('vt',0.005))
alvo=[a for a in args if '=' not in a] or NOMES
def arvore(P):
    t=KDTree(len(P))
    for i,p in enumerate(P.tolist()): t.insert(p,i)
    t.balance(); return t
for n in alvo:
    t0=time.time()
    r=dict(np.load(S+'/dat/rot_'+n.lower()+'.npz')); L=r['L'].copy(); pos=load(n)['pos']
    vis=r['vis'].astype(np.float32); vv=(L>=0)&(vis>VT)
    ya,xa=np.nonzero(vv&np.isin(L,[AZUL,METAL])); PA=pos[ya,xa].astype(np.float64)
    PA_lo=PA.min(0)-0.03; PA_hi=PA.max(0)+0.03
    yb,xb=np.nonzero(vv&(L==BONE)); PB=pos[yb,xb].astype(np.float64)
    m=np.all((PB>PA_lo)&(PB<PA_hi),1); PB=PB[m]
    tb=arvore(PB)
    db=np.array([tb.find(p)[2] for p in PA.tolist()])
    nuc=db>R
    tn=arvore(PA[nuc]) if nuc.any() else None
    dn=np.array([tn.find(p)[2] for p in PA.tolist()]) if tn else np.full(len(PA),9.)
    sai=dn>R+E
    # pedacinhos de azul soltos (sem ligação com a tira) viram boné
    fica=np.nonzero(~sai)[0]; PF=PA[fica]; tf=arvore(PF); par=np.arange(len(PF))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i,p in enumerate(PF.tolist()):
        for _,j,_ in tf.find_range(p,0.002):
            a,b=f(i),f(j)
            if a!=b: par[a]=b
    raiz=np.array([f(i) for i in range(len(PF))]); u,ri,cn=np.unique(raiz,return_inverse=True,return_counts=True)
    solto=cn[ri]<NMIN; sai[fica[solto]]=True
    print(n,'pedacos azuis',len(u),'soltos removidos',int(solto.sum()))
    L[ya[sai],xa[sai]]=BONE
    r['L']=L
    np.savez_compressed(S+'/dat/rot_'+n.lower()+'.npz',**r)
    img=MAPA_RGB[np.clip(L,0,NC-1)]; ok=L>=0; img[(vis<0.02)&ok]=MAPA_RGB[INDEF]; img[~ok]=0
    salvar(img,S+'/dat/mapa2k_'+n+'.png')
    print('abre azul',n,'azul',len(PA),'nucleo',int(nuc.sum()),'lascas->bone',int(sai.sum()),round(time.time()-t0,1))
