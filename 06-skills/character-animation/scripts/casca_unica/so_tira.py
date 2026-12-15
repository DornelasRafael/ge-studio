# Pedido novo: boné todo amarelo; azul só na tira com ilhós (azul a menos de T do ilhós mais perto).
# Só para personagem com boné + tira + metal (ilhós). uso: ... --python so_tira.py -- <config.json> [k=v ...] [Nomes]
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils.kdtree import KDTree
args=ARGS
T=float([a for a in args if a.startswith('t=')][0][2:]) if any(a.startswith('t=') for a in args) else 0.03
alvo=[a for a in args if '=' not in a] or NOMES
kv=dict(a.split('=') for a in args if '=' in a); NM=float(kv.get('nm',-0.6)); NA=float(kv.get('na',-0.3)); W=float(kv.get('w',0.035)); XE=float(kv.get('xe',0.04)); XD=float(kv.get('xd',0.04)); WB=float(kv.get('wb',0.035)); WT=float(kv.get('wt',0.024)); WT2=float(kv.get('wt2',0.012)); DY=float(kv.get('dy',0.012)); COR=int(kv.get('cor',1))
for n in alvo:
    r=dict(np.load(S+'/dat/rot_'+n.lower()+'.npz')); L=r['L']; d=load(n); pos=d['pos']
    if 'L_antes' in r: L=r['L_antes'].copy()
    r['L_antes']=L.copy()
    nor=d['nor'].astype(np.float32)
    # ilhós de verdade: metal virado para a frente; o resto do "metal" (costuras no casco) vira boné
    ilh=(L==METAL)&(nor[...,1]<NM)
    L[(L==METAL)&~ilh]=BONE
    mi=np.nonzero(ilh); P=pos[mi]
    kd=KDTree(len(P))
    for i,p in enumerate(P): kd.insert(p.tolist(),i)
    kd.balance()
    ai=np.nonzero((L==AZUL)|(L==BONE))
    eraz=L[ai]==AZUL
    fr_=[kd.find(p.tolist()) for p in pos[ai]]
    dd=np.array([f_[2] for f_ in fr_]); ey=np.array([f_[0][1] for f_ in fr_])
    dy=pos[ai][:,1]-ey   # >0: atrás do ilhós mais perto (ponta da tira dobrando para trás)
    # linha dos ilhós (z em função de x) e faixa de meia-altura W em volta dela
    A=np.stack([P[:,0],np.ones(len(P))],1); cf=np.linalg.lstsq(A,P[:,2],rcond=None)[0]
    res=np.abs(P[:,2]-A@cf); boa=res<np.percentile(res,80); cf=np.linalg.lstsq(A[boa],P[boa,2],rcond=None)[0]
    xa,za=pos[ai][:,0],pos[ai][:,2]
    x0,x1=np.percentile(P[:,0],[1,99])
    Lc=classe_cor(d['col'].astype(np.float32))
    dz=za-(cf[0]*xa+cf[1])
    tira=(dd<T)&(nor[ai][:,1]<NA)&(dz>-WB)&(dz<np.where((xa>x1-0.015)|(xa<x0+0.015),WT2,WT))&(xa>x0-XE)&(xa<x1+XD)&(dy<DY)&((((Lc[ai]==AZUL)&eraz)|~np.isin(Lc[ai],[BONE,CAB,PELE,BOCH])) if COR else True)
    print(n,'linha ilhos z=%.3fx+%.3f'%tuple(cf),'x',round(x0,3),round(x1,3))
    L[ai[0][~tira],ai[1][~tira]]=BONE
    # ilhós fora da tira (pontinhos no casco) viram boné
    mi2=np.nonzero(L==METAL); pm=pos[mi2]
    dzm=pm[:,2]-(cf[0]*pm[:,0]+cf[1])
    fora=(dzm<-WB)|(dzm>WT)|(pm[:,0]<x0-0.01)|(pm[:,0]>x1+0.01)
    L[mi2[0][fora],mi2[1][fora]]=BONE
    L[ai[0][tira],ai[1][tira]]=AZUL
    # pintas de cabelo isoladas dentro do boné viram boné (janela 15x15 no UV)
    def box(m,k):
        c=np.pad(m.astype(np.float32),((k+1,k),(k+1,k))).cumsum(0).cumsum(1); q=2*k+1
        return c[q:,q:]-c[:-q,q:]-c[q:,:-q]+c[:-q,:-q]
    okk=L>=0; nn=np.maximum(box(okk,7),1)
    fc=box(L==CAB,7)/nn; fb=box(L==BONE,7)/nn
    pinta=(L==CAB)&(fc<0.25)&(fb>0.6)
    L[pinta]=BONE; print(n,'pintas no boné',int(pinta.sum()))
    # pontas de cabelo que furam o casco: vizinhança 3D (cubo de ~7,5 cm) quase toda boné
    vv=(r['vis'].astype(np.float32)>0.02)&okk
    g=0.015; mn=np.nanmin(pos.reshape(-1,3),0)
    Pi=np.floor((np.nan_to_num(pos,nan=0)-mn)/g).astype(int)+3
    dim=Pi[okk].max(0)+4
    def vox(m):
        V=np.zeros(dim,np.float32); q=Pi[m]; np.add.at(V,(q[:,0],q[:,1],q[:,2]),1)
        c=np.pad(V,((1,0),(1,0),(1,0))).cumsum(0).cumsum(1).cumsum(2); k=2
        out=np.zeros_like(V)
        a=np.arange
        X0=np.clip(a(dim[0])-k,0,dim[0]);X1=np.clip(a(dim[0])+k+1,0,dim[0])
        Y0=np.clip(a(dim[1])-k,0,dim[1]);Y1=np.clip(a(dim[1])+k+1,0,dim[1])
        Z0=np.clip(a(dim[2])-k,0,dim[2]);Z1=np.clip(a(dim[2])+k+1,0,dim[2])
        ix=np.ix_
        out=(c[ix(X1,Y1,Z1)]-c[ix(X0,Y1,Z1)]-c[ix(X1,Y0,Z1)]-c[ix(X1,Y1,Z0)]
             +c[ix(X0,Y0,Z1)]+c[ix(X0,Y1,Z0)]+c[ix(X1,Y0,Z0)]-c[ix(X0,Y0,Z0)])
        return out
    VC=vox(vv&(L==CAB)); VB=vox(vv&(L==BONE)); VT=vox(vv)
    cm=L==CAB; q=Pi[cm]
    fcab=VC[q[:,0],q[:,1],q[:,2]]/np.maximum(VT[q[:,0],q[:,1],q[:,2]],1)
    fbon=VB[q[:,0],q[:,1],q[:,2]]/np.maximum(VT[q[:,0],q[:,1],q[:,2]],1)
    fura=(fcab<0.08)&(fbon>0.8)
    ci=np.nonzero(cm); L[ci[0][fura],ci[1][fura]]=BONE
    print(n,'pontas de cabelo no casco',int(fura.sum()))
    r['L']=L
    np.savez_compressed(S+'/dat/rot_'+n.lower()+'.npz',**r)
    ok=d['tri']>=0; vis=r['vis'].astype(np.float32)
    img=MAPA_RGB[np.clip(L,0,NC-1)]; img[(vis<0.02)&ok]=MAPA_RGB[INDEF]; img[~ok]=0
    salvar(img,S+'/dat/mapa2k_'+n+'.png')
    print('tira',n,'azul',int(tira.sum()))
