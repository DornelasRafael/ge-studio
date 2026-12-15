# Pinta a 4096: acessórios/cabelo/barba/pele com a mesma paleta em todas; rosto (traços) fica com a textura própria (só ajuste de tom da pele).
# A paleta e o modo de pintura de cada região vêm do config:
#   "lisa" = cor chapada (boné, tira); "fios" = cor da paleta com o brilho próprio (cabelo, barba: mantém fios e brilho);
#   "pele" = ganho de tom; "cor": "auto" = mediana da região na cabeça molde (guardada em dat/paleta.json).
# uso: blender -b --factory-startup --python pintar.py -- <config.json> <Nome> [cmin=0.7] [cmax=1.6] [dbone=0] [gv=..] [kv=2]
import os, sys, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT=PINT
REG=CFG['regioes']
args=ARGS
alvo=[x for x in args if not '=' in x] or NOMES
OPT=dict(a.split('=') for a in args if '=' in a)
CLIP_CAB=(float(OPT.get('cmin',REG.get('cabelo',{}).get('brilho',[0.7,1.6])[0])),float(OPT.get('cmax',REG.get('cabelo',{}).get('brilho',[0.7,1.6])[1])))
DET_BONE=float(OPT.get('dbone',0.0))
YF_ROSTO=GEO('y_frente_rosto')
t0=time.time()
def lum(c): return 0.299*c[...,0]+0.587*c[...,1]+0.114*c[...,2]
def paleta():
    arq=S+'/dat/paleta.json'
    pal=json.load(open(arq,encoding='utf-8')) if os.path.exists(arq) else {}
    falta=[r for r,c in REG.items() if c.get('cor')=='auto' and r not in pal]
    if falta:
        mo=CFG['molde']; m=load(mo); rr=np.load(S+'/dat/rot_'+mo.lower()+'.npz'); Lm=rr['L']; vm=rr['vis'].astype(np.float32)
        colm=m['col'].astype(np.float32); Lcm=classe_cor(colm)
        for r in falta:
            i=IDS[r]; cores=[IDS[x] for x in REG[r].get('cores',[r])]
            sel=(Lm==i)&np.isin(Lcm,cores)&(vm>0.02)
            if sel.sum()<100: sel=(Lm==i)&(vm>0.02)
            assert sel.sum()>0, 'cor auto: a região %s não aparece na cabeça molde %s' % (r,mo)
            pal[r]='%02X%02X%02X'%tuple(int(round(float(x)*255)) for x in np.median(colm[sel],0))
        json.dump(pal,open(arq,'w',encoding='utf-8'),indent=1)
        print('PALETA auto (molde %s):'%mo, pal)
    out={}
    for r,c in REG.items():
        cc=c.get('cor')
        if cc is None: continue
        out[IDS[r]]=hx(pal[r] if cc=='auto' else cc)
    return out
PAL=paleta()
def preencher(arr,valido,n):
    """espalha arr dos texels válidos para os vizinhos inválidos (n passos)"""
    v=valido.copy()
    for _ in range(n):
        H,W=v.shape
        soma=np.zeros(arr.shape,np.float32); cnt=np.zeros((H,W),np.float32)
        for sh,ax in ((1,0),(-1,0),(1,1),(-1,1)):
            vs=np.roll(v,sh,ax); soma+=np.roll(arr,sh,ax)*(vs[...,None] if arr.ndim==3 else vs); cnt+=vs
        novo=~v&(cnt>0)
        if not novo.any(): break
        arr[novo]=soma[novo]/(cnt[novo][:,None] if arr.ndim==3 else cnt[novo])
        v|=novo
    return arr,v
def subir(L2,pos2,pos4):
    """rótulo 2048 -> 4096 pelo vizinho 2048 mais perto em 3D"""
    R=4096; cov=~np.isnan(pos4[...,0]); P4=np.nan_to_num(pos4.astype(np.float32),nan=99)
    yy,xx=np.mgrid[0:R,0:R]; best=np.full((R,R),9.0,np.float32); L4=np.full((R,R),-1,np.int8)
    P2=np.nan_to_num(pos2,nan=-99)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            y2=np.clip(yy//2+dy,0,2047); x2=np.clip(xx//2+dx,0,2047)
            d=np.linalg.norm(P2[y2,x2]-P4,axis=-1)
            l=L2[y2,x2]; m=(l>=0)&(d<best)
            best[m]=d[m]; L4[m]=l[m]
    L4[~cov]=-1; L4[cov&(best>GEO('d_subir'))]=-1
    return L4,cov
for n in alvo:
    d=load(n); r=np.load(S+'/dat/rot_'+n.lower()+'.npz'); L2=r['L']; vis2=r['vis']
    pos4=np.load(S+'/dat/pos4_'+n.lower()+'.npy')
    L4,cov=subir(L2,d['pos'],pos4); del pos4
    # texels cobertos sem rótulo: pega do vizinho
    for it in range(6):
        falta=cov&(L4<0)
        if not falta.any(): break
        for sh,ax in ((1,0),(-1,0),(1,1),(-1,1)):
            nb=np.roll(L4,sh,ax); m=falta&(nb>=0)&(L4<0); L4[m]=nb[m]
    vis4=np.repeat(np.repeat(vis2,2,0),2,1)
    # v3: borda boné/cabelo/azul(/barba) suavizada pela maioria na superfície 3D visível (cubo de ~1,5 cm)
    GV=float(OPT.get('gv',GEO('d_voxel_borda'))); KV=int(OPT.get('kv',2))
    if KV>0:
        pos4=np.load(S+'/dat/pos4_'+n.lower()+'.npy')
        gp2=np.full(L2.shape,-1,np.int8); gp2[L2==CAB]=0; gp2[L2==BONE]=1; gp2[(L2==AZUL)|(L2==METAL)]=2
        gp2[np.isin(L2,[PELE,BOCH,OLHO,SOBR,BOCA])]=3; gp2[L2==BARBA]=4
        vv=(vis2>0.005)&(gp2>=0); P2=d['pos'][vv]; g2=gp2[vv]
        mn=P2.min(0)-0.05; dim=(np.ceil((P2.max(0)+0.05-mn)/GV)).astype(int)+1
        def caixa(m):
            V=np.zeros(dim,np.float32); q=np.floor((P2[m]-mn)/GV).astype(int); np.add.at(V,(q[:,0],q[:,1],q[:,2]),1)
            k=KV
            for ax in range(3):
                c=np.cumsum(np.pad(V,[(k+1,k) if a==ax else (0,0) for a in range(3)]),axis=ax,dtype=np.float32)
                q2=2*k+1
                V=np.take(c,np.arange(q2,c.shape[ax]),axis=ax)-np.take(c,np.arange(0,c.shape[ax]-q2),axis=ax)
            return V
        CN=[caixa(g2==k) for k in range(5)]
        alvo4=np.isin(L4,[CAB,BONE,AZUL,PELE,BARBA])&cov
        ty,tx=np.nonzero(alvo4)
        u=(pos4[ty,tx].astype(np.float32)-mn)/GV-0.5; q0=np.clip(np.floor(u).astype(int),0,dim-2); w=np.clip(u-q0,0,1)
        F=np.zeros((len(ty),5),np.float32)
        for a in (0,1):
            for b in (0,1):
                for c in (0,1):
                    wt=(w[:,0] if a else 1-w[:,0])*(w[:,1] if b else 1-w[:,1])*(w[:,2] if c else 1-w[:,2])
                    for k,C in enumerate(CN): F[:,k]+=wt*C[q0[:,0]+a,q0[:,1]+b,q0[:,2]+c]
        tot=F.sum(1)
        best=F.argmax(1); fr=F.max(1)/np.maximum(tot,1)
        cmap=np.array([CAB,BONE,AZUL,PELE,BARBA],np.int8)
        cur=L4[ty,tx]
        yv=pos4[ty,tx,1].astype(np.float32)
        ch=(tot>3)&np.isin(best,[0,1,4])&(fr>0.5)&(cmap[best]!=cur)&(cur!=PELE)&(cur!=AZUL)
        ch|=(tot>3)&(best==2)&(fr>0.6)&(cur==BONE)   # buraquinhos amarelos na tira
        # pintas de cabelo/boné/azul no meio da pele fora da frente do rosto (orelha, nuca, pescoço) viram pele
        ch2=(tot>3)&(best==3)&(fr>0.7)&(cur!=PELE)&(yv>YF_ROSTO)
        L4[ty[ch2],tx[ch2]]=PELE
        L4[ty[ch],tx[ch]]=cmap[best[ch]]
        print(n,'suavizados',int(ch.sum()))
        del CN,pos4
    col=ler(S+'/prep/Head_'+n+'_v2.png').astype(np.float32)
    Lc=classe_cor(col)
    out=col.copy()
    # tom da pele: ganho por canal para a mediana bater com a paleta
    sk=(L4==PELE)&(Lc==PELE)&(vis4>0.02)
    med=np.median(col[sk],0); ganho=np.clip(PAL[PELE]/med,0.85,1.15)
    face=np.isin(L4,[PELE,BOCH,OLHO,SOBR,BOCA])
    out[face]=np.clip(col[face]*ganho,0,1)
    manchas=[IDS[x] for x in REG['pele'].get('manchas',['bone','tira','cabelo'])]
    m=(L4==PELE)&np.isin(Lc,manchas); out[m]=PAL[PELE]
    # fora da frente do rosto (orelha, nuca, pescoço): pinta que não é cor de pele vira pele com o sombreado próprio
    p4=np.load(S+'/dat/pos4_'+n.lower()+'.npy',mmap_mode='r'); p4y=p4[...,1]
    fora=(L4==PELE)&~np.isin(Lc,[PELE,BOCH])&(np.nan_to_num(p4y.astype(np.float32),nan=-1)>YF_ROSTO)
    ls=np.median(lum(col[sk])); out[fora]=np.clip(PAL[PELE]*np.clip(lum(col[fora])/ls,0.95,1.02)[:,None],0,1)
    del p4y
    # cabelo e barba ("fios"): cor da paleta com o brilho próprio (preso numa faixa)
    lms={}
    for rg,c in REG.items():
        if c.get('pintura')!='fios': continue
        K=IDS[rg]; cores=[IDS[x] for x in c.get('cores',[rg])]
        clip_=CLIP_CAB if K==CAB else tuple(c.get('brilho',[0.7,1.6]))
        hc=(L4==K)&np.isin(Lc,cores)
        m=L4==K
        if not m.any(): continue
        out[m]=PAL[K]
        if hc.any():
            lm=np.median(lum(col[hc])); lms[rg]=round(float(lm),3)
            det=np.clip(lum(col)/lm,*clip_)
            out[hc]=np.clip(PAL[K]*det[hc,None],0,1)
    for rg,c in REG.items():
        if c.get('pintura')!='lisa': continue
        K=IDS[rg]; m=L4==K
        if DET_BONE>0:
            bc=m&(Lc==K); lb=np.median(lum(col[bc]))
            dt=np.clip(lum(col)/lb,1-DET_BONE,1+DET_BONE); out[m]=PAL[K]
            out[bc]=np.clip(PAL[K]*dt[bc,None],0,1)
        else: out[m]=PAL[K]
    if tem('metal') and AZUL in PAL:
        # METAL: textura própria só no ilhós cinza/claro; mancha escura ou azulada na tira vira azul da paleta
        hh,ss,vv_=hsv(col)
        m=(L4==METAL)&((ss>0.3)|(vv_<0.35)); out[m]=PAL[AZUL]
    out,_=preencher(out,cov,10)
    salvar(out,OUT+'/Head_'+n+'_pintada.png')
    mapa=MAPA_RGB[np.clip(L4,0,NC-1)].astype(np.float32); mapa[cov&(vis4<0.02)]=MAPA_RGB[INDEF]
    # orelha e pescoço: só no mapa de conferência (na pintura e na casca continuam pele)
    if tem('orelha') or tem('pescoco'):
        with np.errstate(invalid='ignore'):
            px_=np.asarray(p4[...,0],np.float32); pz_=np.asarray(p4[...,2],np.float32)
            sp=(L4==PELE)&cov&(vis4>=0.02)
            if tem('orelha'): mapa[sp&(np.abs(px_-GEO('x_meio'))>GEO('d_orelha_x'))&(pz_>GEO('z_pescoco_max'))]=MAPA_RGB[ORELHA]
            if tem('pescoco'): mapa[sp&(pz_<GEO('z_pescoco_max'))]=MAPA_RGB[PESCOCO]
        del px_,pz_
    del p4
    mapa[~cov]=0; mapa,_=preencher(mapa,cov,4)
    # mapa sem misturar cores: arredonda para a classe mais perto (só as classes deste personagem)
    ativas=sorted(set(ATIVAS)|({ORELHA} if tem('orelha') else set())|({PESCOCO} if tem('pescoco') else set()))
    flat=mapa.reshape(-1,3); idx=np.zeros(len(flat),np.int8); bestd=np.full(len(flat),9.0,np.float32)
    for k in ativas:
        dd=((flat-MAPA_RGB[k])**2).sum(1); m=dd<bestd; bestd[m]=dd[m]; idx[m]=k
    mapa=MAPA_RGB[idx].reshape(mapa.shape); mapa[(bestd>0.5).reshape(mapa.shape[:2])]=0
    salvar(mapa,OUT+'/Head_'+n+'_mapa.png')
    print('pintada',n,'ganho pele',ganho.round(3),'lum fios',lms,time.time()-t0)
