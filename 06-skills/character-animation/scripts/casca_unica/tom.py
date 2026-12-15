# tom da pele do remendo perto da emenda: puxa a pele (classe PELE, sem sardas/bochecha/olhos/boca) para o tom da pele da doadora
# uso: blender -b --factory-startup --python tom.py -- <config.json> [Nome...] [tb= tb2= lc= lf= lx=]
# Com barba, a limpeza de fios escuros só vale acima de z_tom_limpa_min (têmporas),
# para não abrir buraco cor de pele na barba da mandíbula.
import time
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils.kdtree import KDTree
DOA, OUT = CFG['doadora'], CASCA_DIR
alvos=[x for x in ARGS if '=' not in x] or [x for x in NOMES if x!=DOA]; kv=dict(x.split('=') for x in ARGS if '=' in x)
TB=float(kv.get('tb',GEO('d_tb'))); TB2=float(kv.get('tb2',GEO('d_tb2'))); LC=float(kv.get('lc',GEO('d_lc'))); LF=float(kv.get('lf',0.6)); LX=float(kv.get('lx',GEO('d_lx')))
XC=GEO('x_tom_centro'); YT=GEO('y_tom_max'); ZL=GEO('z_tom_limpa_min',None)
V3=PINT
def arv(P):
    t=KDTree(len(P))
    for i,p in enumerate(P.tolist()): t.insert(p,i)
    t.balance(); return t
rD=np.load(S+'/dat/rot_'+DOA.lower()+'.npz'); LD=rD['L']; vD=rD['vis'].astype(np.float32); pD=load(DOA)['pos']
cD=ler(V3+'/Head_'+DOA+'_pintada.png'); cD2=cD.reshape(2048,2,2048,2,3).mean((1,3))
m=(LD==PELE)&(vD>0.02)&(pD[...,1]<YT); PD=pD[m]; CD=cD2[m]; tD=arv(PD)
for T in alvos:
    t0=time.time()
    corte=np.load(SCR+'/corte_'+T.lower()+'.npy'); tc=arv(corte)
    rT=np.load(S+'/dat/rot_'+T.lower()+'.npz'); L2=rT['L']
    L4=np.repeat(np.repeat(L2,2,0),2,1)
    P4=np.load(S+'/dat/pos4_'+T.lower()+'.npy').astype(np.float32)
    img=ler(V3+'/Head_'+T+'_pintada.png')
    sel=np.isin(L4,[PELE,BOCH])&np.isfinite(P4[...,0])
    cT2=img.reshape(2048,2,2048,2,3).mean((1,3)); vT=rT['vis'].astype(np.float32); pT=load(T)['pos']
    mT=(L2==PELE)&(vT>0.02)&(pT[...,1]<YT); tT=arv(pT[mT]); CT=cT2[mT]
    # pré-filtro barato: perto da caixa da borda
    lo=corte.min(0)-TB; hi=corte.max(0)+TB
    sel&=np.all((P4>lo)&(P4<hi),-1)
    ys,xs=np.nonzero(sel); P=P4[ys,xs]; n=0
    W=np.zeros(len(P)); W2=np.zeros(len(P)); alvo=np.zeros((len(P),3)); absd=np.zeros((len(P),3))
    for i,p in enumerate(P.tolist()):
        _,_,d=tc.find(p)
        if d>TB: continue
        t=1-d/TB; W[i]=t*t*(3-2*t)
        if d<TB2: t2=1-d/TB2; W2[i]=t2*t2*(3-2*t2)
        nb=tD.find_n(p,16); nt=tT.find_n(p,24)
        absd[i]=CD[[j for _,j,_ in nb]].mean(0); alvo[i]=absd[i]/np.maximum(CT[[j for _,j,_ in nt]].mean(0),1e-3)
    k=W>0
    g=np.clip(img[ys[k],xs[k]]*(1+W[k,None]*(alvo[k]-1)),0,1)
    img[ys[k],xs[k]]=g*(1-W2[k,None])+absd[k]*W2[k,None]
    # fios escuros do cabelo da própria cabeça que ficaram no remendo perto da borda (cabelo, sem rótulo ou indefinido, só nas têmporas; nunca olho, sobrancelha, boca nem a franja do meio): viram a pele da doadora
    nl=0
    if LC>0:
        s2=np.isin(L4,[CAB,INDEF,-1])&np.isfinite(P4[...,0])&np.all((P4>lo)&(P4<hi),-1)&(np.abs(P4[...,0]-XC)>LX)  # só nas têmporas: a ponta da franja no meio da testa fica
        if ZL is not None: s2&=np.nan_to_num(P4[...,2],nan=-9)>ZL   # com barba: só acima da zona da barba
        y2,x2=np.nonzero(s2); lum=img[y2,x2].mean(-1)
        for y,x,p,l in zip(y2.tolist(),x2.tolist(),P4[y2,x2].tolist(),lum.tolist()):
            _,_,d=tc.find(p)
            if d>LC: continue
            pele=CD[[j for _,j,_ in tD.find_n(p,16)]].mean(0)
            if l<LF*pele.mean(): img[y,x]=pele; nl+=1
    print('LIMPA',T,'texels escuros virados pele',nl)
    salvar(img,OUT+'/Head_'+T+'_rosto.png')
    print('TOM',T,'texels ajustados',int(k.sum()),round(time.time()-t0,1))
