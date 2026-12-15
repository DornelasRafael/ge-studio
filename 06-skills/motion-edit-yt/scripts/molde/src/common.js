// ===== diretor: tudo é função pura do tempo GLOBAL do vídeo (segundos) =====
// K([[t,v],...]) -> f(t): cúbica monotônica (Fritsch–Carlson); nunca passa do alvo
function K(keys){
  const n=keys.length, xs=keys.map(k=>k[0]), ys=keys.map(k=>k[1]);
  if(n===1) return ()=>ys[0];
  const d=[],m=new Array(n).fill(0);
  for(let i=0;i<n-1;i++) d[i]=(ys[i+1]-ys[i])/(xs[i+1]-xs[i]);
  for(let i=1;i<n-1;i++) m[i]=(d[i-1]*d[i]<=0)?0:(d[i-1]+d[i])/2;
  for(let i=0;i<n-1;i++){
    if(d[i]===0){m[i]=0;m[i+1]=0;continue;}
    const a=m[i]/d[i], b=m[i+1]/d[i], s=a*a+b*b;
    if(s>9){const tau=3/Math.sqrt(s); m[i]=tau*a*d[i]; m[i+1]=tau*b*d[i];}
  }
  return t=>{
    if(t<=xs[0]) return ys[0]; if(t>=xs[n-1]) return ys[n-1];
    let i=0; while(t>xs[i+1]) i++;
    const h=xs[i+1]-xs[i], u=(t-xs[i])/h, u2=u*u, u3=u2*u;
    return (2*u3-3*u2+1)*ys[i]+(u3-2*u2+u)*h*m[i]+(-2*u3+3*u2)*ys[i+1]+(u3-u2)*h*m[i+1];
  };
}
// Q([[q,v],...]): igual a K, mas com o tempo em QUADROS da referência (30 qps)
function Q(keys){return K(keys.map(k=>[k[0]/30,k[1]]));}
// L: linear por trechos (tempo em quadros)
function L(keys){const xs=keys.map(k=>k[0]/30), ys=keys.map(k=>k[1]);return t=>{if(t<=xs[0])return ys[0];const n=xs.length;if(t>=xs[n-1])return ys[n-1];let i=0;while(t>xs[i+1])i++;return ys[i]+(ys[i+1]-ys[i])*(t-xs[i])/(xs[i+1]-xs[i]);};}
// E(q0,q1,v0,v1,ease): tween simples com easing do GSAP (tempo em quadros)
function E(q0,q1,v0,v1,ease){const f=gsap.parseEase(ease||"power2.inOut"),t0=q0/30,t1=q1/30;return t=>{const u=Math.min(1,Math.max(0,(t-t0)/(t1-t0)));return v0+(v1-v0)*f(u);};}
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const lerp=(a,b,u)=>a+(b-a)*u;
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
// aplica transform/opacity/blur num elemento
function P(el,o){
  if(!el) return;
  const tr=[];
  if(o.persp) tr.push(`perspective(${o.persp}px)`);
  if(o.x!==undefined||o.y!==undefined) tr.push(`translate(${(o.x||0).toFixed(2)}px,${(o.y||0).toFixed(2)}px)`);
  if(o.rx) tr.push(`rotateX(${o.rx.toFixed(3)}deg)`);
  if(o.ry) tr.push(`rotateY(${o.ry.toFixed(3)}deg)`);
  if(o.r) tr.push(`rotate(${o.r.toFixed(3)}deg)`);
  if(o.kx) tr.push(`skewX(${o.kx.toFixed(3)}deg)`);
  if(o.s!==undefined) tr.push(`scale(${o.s.toFixed(5)})`);
  if(o.sx!==undefined) tr.push(`scale(${o.sx.toFixed(5)},${(o.sy===undefined?1:o.sy).toFixed(5)})`);
  el.style.transform=tr.join(' ');
  if(o.o!==undefined) el.style.opacity=clamp(o.o,0,1).toFixed(3);
  if(o.b!==undefined) el.style.filter=o.b>0.2?`blur(${o.b.toFixed(2)}px)`:'none';
}
// registra a cena: render(t) recebe o tempo GLOBAL
function dirigir(id,ini,dur,render){
  const tl=gsap.timeline({paused:true}); const clock={t:0};
  const f=tt=>render(ini+tt+DESLOC);
  tl.to(clock,{t:dur,duration:dur,ease:"none",onUpdate:()=>f(clock.t)});
  f(0);
  window.__timelines=window.__timelines||{}; window.__timelines[id]=tl;
}
// digitação: mostra as letras (.ch) uma a uma a partir do quadro q0, cps letras por segundo
function digitar(el,q0,cps,t,sobe){
  const chs=el.querySelectorAll('.ch'), t0=q0/30;
  chs.forEach((c,i)=>{const u=clamp((t-t0-i/cps)*cps/1.2,0,1); c.style.opacity=u.toFixed(3); if(sobe) c.style.transform=`translateY(${((1-u)*sobe).toFixed(3)}em)`;});
}
// abrir: letras chegam espaçadas e claras e fecham (q0 = início, dq = quadros de cada letra, esc = atraso entre letras em quadros, ab = abertura em em)
function abrir(el,q0,t,o){
  o=o||{}; const dq=(o.dq||7)/30, esc=(o.esc||1.2)/30, ab=o.ab===undefined?0.35:o.ab, chs=el.querySelectorAll('.ch'), n=chs.length, t0=q0/30;
  const ease=gsap.parseEase(o.ease||"power3.out");
  chs.forEach((c,i)=>{const u=clamp((t-t0-i*esc)/dq,0,1), e=ease(u);
    c.style.opacity=(o.op0===undefined?e:lerp(o.op0,1,e)).toFixed(3);
    c.style.transform=`translate(${((1-e)*ab*i).toFixed(3)}em,${((1-e)*(o.dy||0)).toFixed(3)}em)`;});
}
// traço que se desenha: mostra o trecho [a,b] (0..1) de um path
function trim(path,a,b){
  const L0=path.__len||(path.__len=path.getTotalLength());
  a=clamp(a,0,1); b=clamp(b,0,1);
  if(b<=a){path.style.opacity=0;return;}
  path.style.opacity=1;
  path.style.strokeDasharray=`${((b-a)*L0).toFixed(2)} ${(L0+10).toFixed(2)}`;
  path.style.strokeDashoffset=(-a*L0).toFixed(2);
}
// caminho por pontos (Catmull-Rom -> Bézier), para a bolha e os traços
function caminho(pts){
  if(pts.length<2) return '';
  let d=`M${pts[0][0]},${pts[0][1]}`;
  for(let i=0;i<pts.length-1;i++){
    const p0=pts[Math.max(0,i-1)],p1=pts[i],p2=pts[i+1],p3=pts[Math.min(pts.length-1,i+2)];
    d+=`C${(p1[0]+(p2[0]-p0[0])/6).toFixed(1)},${(p1[1]+(p2[1]-p0[1])/6).toFixed(1)} ${(p2[0]-(p3[0]-p1[0])/6).toFixed(1)},${(p2[1]-(p3[1]-p1[1])/6).toFixed(1)} ${p2[0]},${p2[1]}`;
  }
  return d;
}
// contagem inteira
const inteiro=v=>String(Math.round(v));
// ===== formas de svg que a FHmotion02 (CapCut) sabe ler nos casos especiais =====
// cartão de canto redondo com bico embaixo (marcador de mapa, balão): w x h, raio r, bico de altura b e meia largura bw
function cartaoBico(w,h,r,b,bw){
  const x0=-w/2,x1=w/2,y0=-h/2,y1=h/2;
  let d=`M${x0+r},${y0}H${x1-r}Q${x1},${y0} ${x1},${y0+r}V${y1-r}Q${x1},${y1} ${x1-r},${y1}`;
  if(b>0.5) d+=`H${bw}L0,${y1+b}L${-bw},${y1}`;
  d+=`H${x0+r}Q${x0},${y1} ${x0},${y1-r}V${y0+r}Q${x0},${y0} ${x0+r},${y0}Z`;
  return d;
}
// retângulo de canto redondo (para o contorno que corre: path com stroke + trim): centro deslocado em (ox,oy)
function retRedondo(w,h,r,ox,oy){ox=ox||0;oy=oy||0;const x0=-w/2+ox,x1=w/2+ox,y0=-h/2+oy,y1=h/2+oy;return `M${x0+r},${y0}H${x1-r}A${r},${r} 0 0 1 ${x1},${y0+r}V${y1-r}A${r},${r} 0 0 1 ${x1-r},${y1}H${x0+r}A${r},${r} 0 0 1 ${x0},${y1-r}V${y0+r}A${r},${r} 0 0 1 ${x0+r},${y0}Z`;}
// quadrado de lados curvos (ícone que muda de forma): s = meia largura, k = curvatura do lado (negativo = côncavo), rc = raio do canto (fração de s)
function quadradoCurvo(s,k,rc){
  const r=rc*s, c=[[-s,-s],[s,-s],[s,s],[-s,s]]; let d='';
  for(let i=0;i<4;i++){const p=c[i], n=c[(i+1)%4], m=[(p[0]+n[0])/2,(p[1]+n[1])/2], dir=[n[0]-p[0],n[1]-p[1]], L=Math.hypot(dir[0],dir[1]), u=[dir[0]/L,dir[1]/L], out=[u[1],-u[0]];
    const a=[p[0]+u[0]*r,p[1]+u[1]*r], b=[n[0]-u[0]*r,n[1]-u[1]*r], ctrl=[m[0]+out[0]*k*s,m[1]+out[1]*k*s];
    if(i===0) d+=`M${a[0].toFixed(1)},${a[1].toFixed(1)}`;
    d+=`Q${ctrl[0].toFixed(1)},${ctrl[1].toFixed(1)} ${b[0].toFixed(1)},${b[1].toFixed(1)}`;
    const nn=c[(i+2)%4], u2=[(nn[0]-n[0])/L,(nn[1]-n[1])/L], a2=[n[0]+u2[0]*r,n[1]+u2[1]*r];
    d+=`Q${n[0]},${n[1]} ${a2[0].toFixed(1)},${a2[1].toFixed(1)}`;
  }
  return d+'Z';
}
// arco de elipse (órbita): centro, raios, giro da elipse e ângulos em graus
function arcoElipse(cx,cy,rx,ry,rot,a0,a1){const pts=[];for(let i=0;i<=20;i++){const a=(a0+(a1-a0)*i/20)*Math.PI/180, x=rx*Math.cos(a), y=ry*Math.sin(a), r=rot*Math.PI/180;pts.push([(cx+x*Math.cos(r)-y*Math.sin(r)).toFixed(1),(cy+x*Math.sin(r)+y*Math.cos(r)).toFixed(1)]);}return 'M'+pts.map(p=>p.join(',')).join('L');}

// ===== desfoque direcional (filtro SVG anisotrópico), para os movimentos rápidos: a referência borra muito mais que um
// obturador de 180°. mblur(el, sx, sy, b): desvio sx (horizontal) e sy (vertical) + desfoque comum b, em px LOCAIS do elemento
// (o filtro vem antes do transform: divida pela escala do elemento para ter px de tela).
function mblur(el,sx,sy,b){
  if(!el) return;
  if(!el.__mb){
    window.__mbn=(window.__mbn||0)+1; const id='mb'+window.__mbn+'x'+Math.round(Math.abs(DESLOC)*1e6);
    const ns='http://www.w3.org/2000/svg', s=document.createElementNS(ns,'svg');
    s.setAttribute('width','0'); s.setAttribute('height','0'); s.style.position='absolute'; s.style.left='0'; s.style.top='0';
    const f=document.createElementNS(ns,'filter'); f.setAttribute('id',id);
    f.setAttribute('x','-30%'); f.setAttribute('y','-30%'); f.setAttribute('width','160%'); f.setAttribute('height','160%');
    f.setAttribute('color-interpolation-filters','sRGB');
    const g=document.createElementNS(ns,'feGaussianBlur'); g.setAttribute('stdDeviation','0 0'); 
    f.appendChild(g); s.appendChild(f); (el.parentNode||document.body).appendChild(s);
    el.__mb={id,g};
  }
  sx=Math.max(0,sx||0); sy=Math.max(0,sy||0);
  const iso=(b||0)>0.2?` blur(${b.toFixed(2)}px)`:'';
  if(sx<0.3&&sy<0.3){ el.style.filter=iso?iso.trim():'none'; return; }
  el.__mb.g.setAttribute('stdDeviation',sx.toFixed(2)+' '+sy.toFixed(2));
  el.style.filter=`url(#${el.__mb.id})`+iso;
}
// velocidade de uma curva (px de medida por quadro) no tempo t
function vel(f,t){return (f(t+0.5/30)-f(t-0.5/30));}

// ===== suave(lista, q, w): versão SUAVE de um sinal em degraus [(início, fim, valor), ...] (quadros): média numa janela de w quadros,
// com rampa em S (smoothstep) — letras que piscam e entradas sem nada seco
function suave(lista,q,w){
  w=w||2.5; let acc=0, ws=0; const N=15, sg=w/2.5;
  for(let k=0;k<N;k++){const x=-w+2*w*(k+0.5)/N, qq=q+x, g=Math.exp(-x*x/(2*sg*sg)); let v=0;
    for(const [a,b,val] of lista) if(qq>=a&&qq<b) v=val; acc+=v*g; ws+=g;}
  return acc/ws;   // janela gaussiana: cada troca vira uma curva em S de ~w quadros
}
// rampa em S entre dois quadros (0 -> 1)
function rampa(q,q0,q1){const u=clamp((q-q0)/(q1-q0),0,1); return u*u*(3-2*u);}
