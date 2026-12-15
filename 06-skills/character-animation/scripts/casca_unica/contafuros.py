# Conta os furos: magenta preso dentro da cabeça nos renders do modo "furos" do rend.py.
# uso: blender -b --factory-startup --python contafuros.py -- <config.json> <pasta_dos_renders>
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import json
R=ARGS[0].rstrip('/')+'/'
res={}
for n in [x.lower() for x in NOMES]:
    out=[]; res[n]={}
    for v in ['frente','f34e','f34d','ladoe','ladod','baixo']:
        im=ler(R+'F_'+n+'_'+v+'.png'); mg=(im[...,0]>0.9)&(im[...,1]<0.1)&(im[...,2]>0.9)
        fora=np.zeros_like(mg); fora[0,:]=mg[0,:]; fora[-1,:]=mg[-1,:]; fora[:,0]=mg[:,0]; fora[:,-1]=mg[:,-1]
        while True:
            nf=dilata(fora,4)&mg
            if (nf==fora).all(): break
            fora=nf
        h=mg&~fora; out.append('%s:%d'%(v,h.sum())); res[n][v]=int(h.sum())
        vis=im.copy(); vis[h]=[0,1,0]; vis[dilata(h,3)&~h]=[0,1,0]; salvar(vis,R+'x_'+n+'_'+v+'.png')
    print('FUROS',n,' '.join(out))
json.dump(res,open(R+'furos.json','w',encoding='utf-8'),indent=1)
