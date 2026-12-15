# Mapa de regiões: molde por cor + limpeza; transferência para as outras pelo ponto mais próximo em 3D.
# O que é de boné/tira/metal só roda se o config tiver essas regiões,
# e a barba (região nova) segue as mesmas regras do cabelo, separada pela posição (zona da barba).
# uso: blender -b --factory-startup --python rotular.py -- <config.json> [cabecas=A,B] [r=..] [dthr=..] [lam=..]
import os, sys, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils.kdtree import KDTree
P=dict(r=GEO('d_r'), dthr=GEO('d_dthr'), lam=GEO('d_lam'), molde=CFG['molde'])
for kv in ARGS:
    k,v=kv.split('='); P[k]=type(P[k])(v) if k in P else v
t0=time.time()
# rótulos novos: a paleta "auto" (dat/paleta.json) tem que ser recalculada no próximo pintar
if os.path.exists(S+'/dat/paleta.json'): os.remove(S+'/dat/paleta.json')
TB, TA, TM, TBA = tem('bone'), tem('tira'), tem('metal'), tem('barba')
G_CAB,G_BONE,G_AZUL,G_FACE,G_METAL,G_OUT,G_BARBA=0,1,2,3,4,5,6
# grupos que existem neste personagem, na ordem antiga (empate no argmax da moda vai para o primeiro)
GRUPOS=[G_CAB]+([G_BONE] if TB else [])+([G_AZUL] if TA else [])+[G_FACE]+([G_BARBA] if TBA else [])
RESTO={'bone':G_BONE,'pele':G_FACE,'cabelo':G_CAB,'tira':G_AZUL,'barba':G_BARBA}[CFG.get('grupo_resto','pele')]
X0=GEO('x_meio')
CB=CFG.get('cor_branco','(s<0.2)&(v>0.72)'); CE=CFG.get('cor_escuro','(v<0.55)')
CBOCA=CFG.get('cor_boca','branco|(v<0.55)|(((h<20)|(h>330))&(s>0.5)&(v<0.8))')
MINT=int(CFG.get('min_texels_traco',200))
def box(m,k):  # soma em janela (2k+1)^2
    c=np.pad(m.astype(np.float32),((k+1,k),(k+1,k))).cumsum(0).cumsum(1)
    n=2*k+1; return c[n:,n:]-c[:-n,n:]-c[n:,:-n]+c[:-n,:-n]
def moda(L,ok,classes,k=2,it=2,fixos=None):
    for _ in range(it):
        cnt=np.stack([box((L==c)&ok,k) for c in classes],0)
        best=np.array(classes)[cnt.argmax(0)]
        mud=ok&np.isin(L,classes)
        if fixos is not None: mud&=~fixos
        L=np.where(mud,best,L)
    return L
def hull(pts):
    pts=sorted(set(map(tuple,np.round(pts,4))))
    if len(pts)<3: return None
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return np.array(lo[:-1]+up[:-1])
def dentro(H,x,z,marg):
    m=np.ones(x.shape,bool)
    for i in range(len(H)):
        a=H[i]; b=H[(i+1)%len(H)]; e=b-a; nrm=np.array([e[1],-e[0]])/np.linalg.norm(e)  # normal p/ fora (ccw)
        m&=((x-a[0])*nrm[0]+(z-a[1])*nrm[1])<=marg
    return m
def zonas(d,nome='?'):
    """olhos, boca e sobrancelhas pela cor própria, presos a zonas do rosto."""
    col=d['col'].astype(np.float32); pos=d['pos']; ok=d['tri']>=0; nor=d['nor'].astype(np.float32)
    h,s,v=hsv(col); x,y,z=pos[...,0],pos[...,1],pos[...,2]
    with np.errstate(invalid='ignore'):
        frente=ok&(y<GEO('y_frente'))&(nor[...,1]<GEO('f_nor_frente'))&(x>GEO('x_frente_min'))&(x<GEO('x_frente_max'))&(z>GEO('z_frente_min'))&(z<GEO('z_frente_max'))
        branco=expr_cor(CB,h,s,v)
        olho=np.zeros(ok.shape,bool); sob=np.zeros(ok.shape,bool); boca=np.zeros(ok.shape,bool)
        for lado in (-1,1):
            sc=frente&branco&(z>GEO('z_olho_min'))&(z<GEO('z_olho_max'))&((x-X0)*lado>GEO('d_olho_sep'))&(np.abs(x-X0)<GEO('d_olho_larg'))
            if sc.sum()<GEO('n_olho_min'): continue
            H=hull(np.stack([x[sc],z[sc]],1)[::3])
            zo=frente&((x-X0)*lado>-GEO('d_olho_lado'))&dentro(H,np.nan_to_num(x),np.nan_to_num(z),GEO('d_olho_hull'))
            olho|=zo
            xmn,xmx=x[sc].min(),x[sc].max(); ztop=z[sc].max()
            escuro=expr_cor(CE,h,s,v)&~branco
            sb=frente&~zo&escuro&(z>ztop-GEO('d_sob_baixo'))&(z<ztop+GEO('d_sob_cima'))&(x>xmn-GEO('d_sob_x'))&(x<xmx+GEO('d_sob_x'))
            sob|=sb
        # boca: sem barba, qualquer escuro pode contar; com bigode/barba use só lábio + dente (cor_boca no config)
        cand=frente&(z>GEO('z_boca_min'))&(z<GEO('z_boca_max'))&(np.abs(x-X0)<GEO('d_boca_x'))&expr_cor(CBOCA,h,s,v,branco=branco)
        cand&=~olho
        if cand.sum()>GEO('n_boca_min'):
            H=hull(np.stack([x[cand],z[cand]],1)[::2])
            boca=frente&dentro(H,np.nan_to_num(x),np.nan_to_num(z),GEO('d_boca_hull'))&~olho
    # trava: sem olho/sobrancelha/boca achados, nada prende os traços e a casca poderia mexer neles
    falta=[k for k,m in (('olho',olho),('sobrancelha',sob),('boca',boca)) if int(m.sum())<MINT]
    assert not falta, ('%s: não achei %s (texels olho %d, sobrancelha %d, boca %d). Ajuste no config as zonas geo (z_olho_*, z_boca_*, ...) '
                       'ou as regras cor_branco/cor_escuro/cor_boca; veja o medir.py' % (nome,falta,olho.sum(),sob.sum(),boca.sum()))
    return olho,sob,boca,frente
def grupo_cor(col,d=None):
    L=classe_cor(col); g=np.full(L.shape,G_OUT,np.int8)
    g[L==CAB]=G_CAB
    if TB: g[L==BONE]=G_BONE
    if TA: g[L==AZUL]=G_AZUL
    g[(L==PELE)|(L==BOCH)]=G_FACE
    if TBA:
        # cabelo e barba têm quase a mesma cor: quem separa é a posição (zona da barba)
        pel=(L==CAB)|(L==BARBA); zb=zona_barba(d['pos'],d['tri']>=0)
        g[pel&zb]=G_BARBA; g[pel&~zb]=G_CAB
    return L,g
def metal_zona(d,g):
    pos=d['pos']; ok=d['tri']>=0
    with np.errstate(invalid='ignore'):
        faixa=ok&(pos[...,2]>GEO('z_metal_min'))&(pos[...,2]<GEO('z_metal_max'))&(pos[...,1]<GEO('y_metal_max'))
    perto_azul=dilata(g==G_AZUL,5)
    return faixa&perto_azul&(g==G_OUT)
# ---------- molde
M=load(P['molde']); okM=M['tri']>=0
Lc,gM=grupo_cor(M['col'],M)
olho,sob,boca,frente=zonas(M,P['molde'])
met=metal_zona(M,gM) if TM else np.zeros(okM.shape,bool)
gM[met]=G_METAL
gM[(olho|sob|boca)]=G_FACE
gM[frente&(gM==G_OUT)]=G_FACE
gM=moda(gM,okM,GRUPOS+[G_OUT],k=2,it=2,fixos=met|olho|boca|sob)
# o que sobrou "fora" vira a classe vizinha mais comum
gM=moda(gM,okM,GRUPOS+[G_OUT],k=3,it=3,fixos=met|olho|boca|sob)
gM[(gM==G_OUT)&okM]=RESTO
visM=M['vis'].astype(np.float32)
sel=okM&(visM>0.02); sel[1::2,:]=False; sel[:,1::2]=False
iy,ix=np.nonzero(sel); PM=M['pos'][iy,ix]; GM=gM[iy,ix]; NM=M['nor'][iy,ix].astype(np.float32)
kd=KDTree(len(iy))
for i in range(len(iy)): kd.insert(PM[i].tolist(),i)
kd.balance()
kdg={}
for gg in GRUPOS:
    idx=np.nonzero(GM==gg)[0]
    if len(idx)==0: continue
    t=KDTree(len(idx))
    for i in idx: t.insert(PM[i].tolist(),int(i))
    t.balance(); kdg[gg]=t
if TM and (GM==G_METAL).any():
    kmet=KDTree(int((GM==G_METAL).sum()))
    for i in np.nonzero(GM==G_METAL)[0]: kmet.insert(PM[i].tolist(),int(i))
    kmet.balance()
    DMET=np.array([kmet.find(PM[i].tolist())[2] for i in range(len(iy))],np.float32)
else:
    DMET=np.full(len(iy),9.0,np.float32)
BD=np.full(len(iy),9.0,np.float32)
for i in range(len(iy)):
    p=PM[i].tolist(); gi=GM[i]
    for gg,t in kdg.items():
        if gg==gi or (gi==G_METAL and gg==G_AZUL): continue
        r=t.find(p)
        if r[2]<BD[i]: BD[i]=r[2]
print('molde pronto',time.time()-t0,'pontos',len(iy),'grupos',{int(g_):int((GM==g_).sum()) for g_ in GRUPOS+[G_METAL]})
np.savez_compressed(S+'/dat/molde_grupos.npz',g=gM)
# ---------- cada cabeça
def rotulo_final(n):
    d=load(n); ok=d['tri']>=0; pos=d['pos']; col=d['col'].astype(np.float32); vis=d['vis'].astype(np.float32)
    Lc,go=grupo_cor(col,d)
    olho,sob,boca,frente=zonas(d,n)
    ff=olho|sob|boca
    yy,xx=np.nonzero(ok); Q=pos[yy,xx]
    pri=np.empty(len(yy),np.int8); bd=np.empty(len(yy),np.float32); dist=np.empty(len(yy),np.float32); dme=np.empty(len(yy),np.float32)
    NQ=d['nor'][yy,xx].astype(np.float32)
    for i in range(len(yy)):
        res=kd.find_n(Q[i].tolist(),10); nq=NQ[i]
        best=None
        for (_,j,dd) in res:
            sc=dd+P['lam']*(1-float(NM[j]@nq))
            if best is None or sc<best[0]: best=(sc,j,dd)
        _,j,dd=best; pri[i]=GM[j]; bd[i]=BD[j]; dist[i]=dd; dme[i]=DMET[j]
    G=np.full(ok.shape,-1,np.int8); G[yy,xx]=pri
    BDm=np.full(ok.shape,9.0,np.float32); BDm[yy,xx]=bd
    DI=np.full(ok.shape,0.0,np.float32); DI[yy,xx]=dist
    perto=BDm<P['r']; longe=DI>P['dthr']
    F=G.copy()
    # cabelo próprio onde a geometria difere do molde (mechas) ou perto da borda do molde
    frc=box((go==G_CAB)&ok,4)/np.maximum(box(ok,4),1)
    F[(G!=G_CAB)&(G!=G_METAL)&(go==G_CAB)&(longe|perto)&(frc>0.5)&~ff]=G_CAB
    if TB: F[longe&(G!=G_METAL)&(go==G_BONE)&~ff]=G_BONE
    if TA: F[longe&(G==G_AZUL)&(go==G_AZUL)]=G_AZUL
    F[longe&(go==G_FACE)&(BDm<3*P['r'])]=G_FACE
    # pele própria só na borda cabelo/rosto (nunca em boné/faixa)
    F[(G==G_CAB)&(go==G_FACE)&perto]=G_FACE
    if TB:
        # boné próprio só na borda cabelo/boné
        frb=box((go==G_BONE)&ok,4)/np.maximum(box(ok,4),1)
        F[(G==G_CAB)&(frb>0.5)&~ff]=G_BONE
    if TA:
        # faixa: azul próprio na zona da faixa
        with np.errstate(invalid='ignore'):
            zf=ok&(pos[...,2]>GEO('z_tira_min'))&(pos[...,2]<GEO('z_tira_max'))&(pos[...,1]<GEO('y_tira_max'))
        F[zf&(go==G_AZUL)&(G!=G_CAB)]=G_AZUL
    if TM:
        DM=np.full(ok.shape,9.0,np.float32); DM[yy,xx]=dme
        met=metal_zona(d,go)&((G==G_AZUL)|(G==G_METAL)|(G==G_BONE))&(DM<0.02)
        F[(G==G_METAL)&~met]=G_AZUL
        F[met]=G_METAL
    else:
        met=np.zeros(ok.shape,bool)
    if TBA:
        # barba: mesmas regras do cabelo (própria onde a forma difere ou na borda) e pele própria na borda barba/rosto
        frba=box((go==G_BARBA)&ok,4)/np.maximum(box(ok,4),1)
        F[(G!=G_BARBA)&(G!=G_METAL)&(go==G_BARBA)&(longe|perto)&(frba>0.5)&~ff]=G_BARBA
        F[(G==G_BARBA)&(go==G_FACE)&perto]=G_FACE
        if CFG.get('barba',{}).get('cor_propria_na_frente',True):
            # a barba em volta da boca anda com a boca: na frente do rosto vale a cor da própria cabeça
            zb=zona_barba(pos,ok)&frente
            F[zb&(go==G_BARBA)&~ff]=G_BARBA
            F[zb&(go==G_FACE)&(F==G_BARBA)]=G_FACE
    F[ff]=G_FACE
    if TB: F[(F==G_CAB)&(frb>0.5)&~ff]=G_BONE   # pintas escuras dentro do boné
    F=moda(F,ok,GRUPOS,k=2,it=2,fixos=met|ff)
    # classes finais
    L=np.full(ok.shape,INDEF,np.int8)
    L[F==G_CAB]=CAB; L[F==G_BONE]=BONE; L[F==G_AZUL]=AZUL; L[F==G_METAL]=METAL; L[F==G_BARBA]=BARBA
    fc=F==G_FACE
    L[fc]=PELE
    L[fc&(Lc==BOCH)]=BOCH
    L[fc&(Lc==CAB)&~ff]=CAB   # mecha escura dentro do rosto
    if TBA:
        zb=zona_barba(pos,ok)
        L[fc&np.isin(Lc,[CAB,BARBA])&~ff&zb]=BARBA   # fio escuro dentro do rosto, na zona da barba
        L[fc&(Lc==BARBA)&~ff&~zb]=CAB
        L[(L==CAB)&zb]=BARBA   # na zona da barba, fio escuro é sempre barba (a zona define)
    L[olho&fc&(Lc!=PELE)&(Lc!=BOCH)]=OLHO
    L[sob&fc]=SOBR
    L[boca&fc&((Lc!=PELE)|bool(CFG.get('boca_inclui_pele',False)))]=BOCA   # lábio cor de pele também é boca (fica preso na casca)
    L[~ok]=-1
    np.savez_compressed(S+'/dat/rot_'+n.lower()+'.npz',L=L,vis=vis,dist=DI,bd=BDm,pri=G)
    salvar(mapa_img(L,vis,ok),S+'/dat/mapa2k_'+n+'.png')
    print('rotulada',n,time.time()-t0, 'longe %.3f'%(longe[ok].mean()), 'perto %.3f'%(perto[ok].mean()),
          {k_:int((L==i_).sum()) for k_,i_ in (('olho',OLHO),('sobr',SOBR),('boca',BOCA),('barba',BARBA),('cabelo',CAB))})
alvo=[x for x in P.get('cabecas','').split(',') if x] or NOMES
for n in alvo: rotulo_final(n)
