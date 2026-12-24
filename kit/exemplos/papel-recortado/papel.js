// Pecas do canal Pois e Lenda: papel recortado, mascote, carimbo, legenda e textura.
// Precisa de <canvas id=c width=1080 height=1920> e de window.WORDS = [[[palavra,inicio,fim],...]] carregado antes.
const C=document.getElementById('c'),g=C.getContext('2d');const W=1080,H=1920;
const K={red:'#9E1F23',dred:'#6E1217',cream:'#F7E8CA',cream2:'#EBD3A4',gold:'#E5A93B',dgold:'#B97A1E',green:'#1F5140',dgreen:'#133529',crust:'#B5692B',crustL:'#D8924A',crumb:'#F3CE7E',mold:'#7B3520',moldL:'#9C4A2B',ink:'#2B1512',white:'#FFF8EA',teal:'#2E6E74',skin:'#EDB78C',skin2:'#C98A5E',grey:'#6B5A55'};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u,P=(t,a,d)=>cl((t-a)/d);
const eo=u=>1-Math.pow(1-u,3),ei=u=>u*u*u,io=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
const back=u=>{const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const rnd=s=>{const x=Math.sin(s*127.1+31.7)*43758.5453;return x-Math.floor(x)};
let T=0;const wob=(s,a=1)=>(rnd(s+Math.floor(T*8)*7.3)-.5)*2*a; // tremida de stop-motion
// ---- papel recortado
function rough(pts,amp=3,seed=1,step=38){const o=[];for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length],d=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(d/step));for(let k=0;k<n;k++){const u=k/n,s=seed+i*13.7+k*3.1;o.push([lerp(a[0],b[0],u)+(rnd(s)-.5)*amp*2,lerp(a[1],b[1],u)+(rnd(s+.5)-.5)*amp*2])}}return o}
function path(p){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath()}
function sh(b=18,y=9,a=.38){g.shadowColor=`rgba(35,8,6,${a})`;g.shadowBlur=b;g.shadowOffsetY=y;g.shadowOffsetX=3}
function ns(){g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;g.shadowOffsetX=0}
function cut(p,f,o={}){g.save();if(o.s!==0)sh(o.s||18,o.y||9);path(o.r===0?p:rough(p,o.r||2.5,o.seed||1,o.step||38));g.fillStyle=f;g.fill();ns();if(o.e){g.strokeStyle=o.e;g.lineWidth=o.lw||4;g.stroke()}g.restore()}
const rect=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
const ell=(x,y,a,b,n=34,s=0,e=Math.PI*2)=>{const o=[];const full=Math.abs(e-s)>6.2;for(let i=0;i<(full?n:n+1);i++){const t=s+(e-s)*i/n;o.push([x+Math.cos(t)*a,y+Math.sin(t)*b])}return o};
const at=(x,y,r,sx,f,sy)=>{g.save();g.translate(x,y);g.rotate(r||0);g.scale(sx??1,sy??sx??1);f();g.restore()};
function txt(s,x,y,sz,col,o={}){g.save();g.font=`${sz}px ${o.f||'Lil'}`;g.textAlign=o.a||'center';g.textBaseline='middle';if(o.st){g.lineJoin='round';g.lineWidth=o.lw||sz*.2;g.strokeStyle=o.st;if(o.sh)sh(14,8,.4);g.strokeText(s,x,y);ns()}g.fillStyle=col;g.fillText(s,x,y);g.restore()}
function limb(x1,y1,x2,y2,cx,cy,w,c){g.save();sh(10,5,.3);g.lineCap='round';g.lineWidth=w;g.strokeStyle=c;g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo(cx,cy,x2,y2);g.stroke();g.restore()}
// fundos
function bg(c){g.fillStyle=c;g.fillRect(0,0,W,H)}
function rays(cx,cy,a,b,rot,n=16){bg(a);for(let i=0;i<n;i++){const t=rot+i/n*Math.PI*2,d=Math.PI/n;path([[cx,cy],[cx+Math.cos(t)*2200,cy+Math.sin(t)*2200],[cx+Math.cos(t+d)*2200,cy+Math.sin(t+d)*2200]]);g.fillStyle=b;g.fill()}}
function bunting(y,seed=1){g.save();g.strokeStyle=K.cream2;g.lineWidth=6;g.beginPath();g.moveTo(-20,y);g.quadraticCurveTo(540,y+130,1100,y);g.stroke();g.restore();const cs=[K.gold,K.cream,K.green,K.cream2];for(let i=0;i<9;i++){const u=(i+.5)/9,x=1120*u-20,yy=y+260*u*(1-u);at(x,yy,Math.sin(T*2+i)*.06,1,()=>cut([[-46,0],[46,0],[0,92]],cs[i%4],{seed:i+seed,s:10,y:5}))}}
function snow(n,al=.8){for(let i=0;i<n;i++){const sp=60+rnd(i)*90,x=(rnd(i+9)*W+Math.sin(T*.8+i)*30),y=((rnd(i+3)*H+T*sp)%(H+40))-20;g.globalAlpha=al;g.fillStyle=K.white;g.beginPath();g.arc(x,y,4+rnd(i+5)*7,0,7);g.fill()}g.globalAlpha=1}
// panetone: (x, base y), w, altura da forma, altura da cupula
function pan(x,y,w,mh,dh,o={}){at(x,y,o.r||0,o.sx||1,()=>{const hw=w/2,tw=hw*1.06;
 // cupula
 const d=ell(0,-mh,hw*1.17,dh,30,Math.PI,Math.PI*2);d.push([hw*1.02,-mh+26],[-hw*1.02,-mh+26]);
 cut(d,K.crust,{seed:5,r:2.5,s:24,y:12});
 g.save();path(rough(d,2.5,5));g.clip();
 cut(ell(-hw*.18,-mh-dh*.38,hw*.92,dh*.55),K.crustL,{s:0,seed:8});
 if(dh>70&&!o.face){cut([[-hw*.62,-mh-dh*.62],[-hw*.02,-mh-dh*.44],[hw*.6,-mh-dh*.68],[hw*.12,-mh-dh*.27],[hw*.3,-mh+4],[-hw*.02,-mh-dh*.16],[-hw*.42,-mh-dh*.02],[-hw*.16,-mh-dh*.3]],K.crumb,{seed:3,s:6,y:2})}
 const cs=[K.red,K.green,K.gold,K.ink,K.ink];for(let i=0;i<13;i++){const a=Math.PI*(1.06+rnd(i+2)*.88),r=o.face?.8+rnd(i+21)*.1:.35+rnd(i+21)*.55;at(Math.cos(a)*hw*r*1.1,-mh+Math.sin(a)*dh*r,rnd(i)*3,1,()=>cut(rect(-11,-8,22,17),cs[i%5],{seed:i,s:4,y:2,r:3}))}
 g.restore();
 // forma de papel
 if(mh>12){const m=[[-tw,-mh],[tw,-mh],[hw*.97,0],[-hw*.97,0]];cut(m,K.mold,{seed:11,s:14});const n=13;for(let i=1;i<n;i+=2){const u=i/n,u2=(i+1)/n;path([[lerp(-tw,tw,u),-mh+3],[lerp(-tw,tw,u2),-mh+3],[lerp(-hw,hw,u2)*.97,-3],[lerp(-hw,hw,u)*.97,-3]]);g.fillStyle=K.moldL;g.fill()}
 if(mh>90)cut([[-tw*.99,-mh*.62],[tw*.99,-mh*.62],[tw*.965,-mh*.34],[-tw*.965,-mh*.34]],K.gold,{seed:4,s:6,y:3,r:2});
 const z=[];for(let i=0;i<=18;i++)z.push([lerp(-tw*1.02,tw*1.02,i/18),-mh-(i%2?20:2)]);z.push([tw*1.02,-mh+16],[-tw*1.02,-mh+16]);cut(z,K.moldL,{r:0,s:8,y:4})}
 if(o.face)face(0,-mh-(mh<40?dh*.62:dh*.5),mh<40?Math.min(hw*.0045,dh*.0062):hw*.0045,o.face)
})}
function face(x,y,s,m){at(x,y,0,s,()=>{const bl=(T%2.7)<.12;for(const q of[-1,1]){if(bl||m==='happy'){g.strokeStyle=K.ink;g.lineWidth=9;g.lineCap='round';g.beginPath();m==='happy'?g.arc(q*50,6,18,Math.PI*1.1,Math.PI*1.9):(g.moveTo(q*50-16,0),g.lineTo(q*50+16,0));g.stroke()}else{g.fillStyle=K.white;g.beginPath();g.arc(q*50,0,24,0,7);g.fill();g.fillStyle=K.ink;g.beginPath();g.arc(q*50+(m==='side'?9:0),m==='panic'?0:3,m==='panic'?8:13,0,7);g.fill()}
 if(m==='panic'||m==='sad'){g.strokeStyle=K.ink;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(q*32,-44);g.lineTo(q*74,-30);g.stroke()}}
 g.fillStyle=K.ink;g.strokeStyle=K.ink;g.lineWidth=9;g.beginPath();if(m==='panic'){g.ellipse(0,62,20,26,0,0,7);g.fill()}else if(m==='happy'){g.arc(0,40,34,0,Math.PI);g.fill()}else if(m==='sad'){g.arc(0,78,24,Math.PI*1.15,Math.PI*1.85);g.stroke()}else{g.arc(0,42,22,.2,Math.PI-.2);g.stroke()}})}
// pessoa: origem nos pes do tronco
function person(x,y,s,o){at(x,y,(o.r||0)+wob(o.seed||1,.006),s,()=>{const c=o.shirt||K.cream,sk=o.skin||K.skin;
 if(o.armsBack)o.armsBack();
 cut([[-120,-330],[120,-330],[165,0],[-165,0]],c,{seed:o.seed||2});
 if(o.apron){cut([[-78,-250],[78,-250],[118,0],[-118,0]],o.apron,{seed:7,s:8,y:4});g.strokeStyle=o.apron;g.lineWidth=16;g.beginPath();g.moveTo(-70,-245);g.lineTo(-46,-335);g.moveTo(70,-245);g.lineTo(46,-335);g.stroke()}
 cut(rect(-34,-375,68,66),sk,{seed:3,s:0});
 cut(ell(0,-450+wob(4,1.5),104,112),sk,{seed:6});
 for(const q of[-1,1])cut(ell(q*104,-440,22,30),sk,{seed:9,s:6,y:3});
 if(o.hair)cut([[-112,-450],[-108,-540],[-40,-585],[50,-580],[110,-535],[112,-450],[86,-505],[-20,-520],[-84,-505]],o.hair,{seed:8,s:8,y:4});
 if(o.hat==='chef'){cut(ell(-62,-640,62,62),K.white,{seed:1});cut(ell(62,-640,62,62),K.white,{seed:2});cut(ell(0,-670,76,72),K.white,{seed:3});cut(rect(-92,-640,184,108),K.white,{seed:4,s:8,y:3});cut(rect(-98,-556,196,38),K.cream2,{seed:5,s:6,y:3})}
 if(o.hat==='crown'){cut([[-96,-530],[-112,-640],[-54,-590],[0,-664],[54,-590],[112,-640],[96,-530]],K.gold,{seed:4});for(const q of[-54,0,54])cut(ell(q,-556,13,13,10),K.red,{s:3,y:1})}
 if(o.hat==='noel'){cut([[-104,-520],[-40,-670],[120,-610],[104,-520]],K.red,{seed:4});cut(rect(-116,-548,232,48),K.white,{seed:6,s:8});cut(ell(126,-606,30,30,14),K.white,{seed:7,s:8})}
 face(0,-460,.82,o.mood||'ok');
 if(o.mous)cut([[0,-424],[40,-438],[84,-418],[48,-398],[0,-408],[-48,-398],[-84,-418],[-40,-438]],o.mous,{seed:3,s:4,y:2});
 if(o.arms)o.arms()})}
const arm=(q,x,y,cx,cy,c,sk=K.skin)=>{limb(q*112,-290,x,y,cx,cy,58,c);cut(ell(x,y,34,34,16),sk,{seed:3,s:8,y:4})};
function label(s,x,y,sz,o={}){g.save();g.font=`${sz}px Lil`;const w=g.measureText(s).width+sz*1.1;g.restore();at(x,y,o.r||0,o.k??1,()=>{cut(rect(-w/2,-sz*.78,w,sz*1.56),o.bg||K.cream,{seed:o.seed||3,r:4});txt(s,0,sz*.06,sz,o.c||K.ink)})}
function burst(x,y,t,n=12,cs=[K.gold,K.cream,K.red]){if(t<0||t>.8)return;const u=eo(t/.8);for(let i=0;i<n;i++){const a=i/n*6.283+.2,r=lerp(120,430,u)*(1+rnd(i)*.4);g.globalAlpha=1-u*u;at(x+Math.cos(a)*r,y+Math.sin(a)*r,a+u*3,1,()=>cut(rect(-16,-10,32,20),cs[i%cs.length],{seed:i,s:5,y:2}))}g.globalAlpha=1}
// mascote: balao de fala desconfiado
function balao(x,y,s,r){at(x,y,r||0,s,()=>{
 const p=ell(0,0,250,205,44);const q=[];p.forEach((v,i)=>{q.push(v);});
 cut([[-120,120],[-215,300],[20,185]],K.cream,{seed:4,s:30,y:16,r:2});
 cut(p,K.cream,{seed:6,r:3,s:30,y:16});cut([[-112,110],[-190,262],[10,170]],K.cream,{seed:4,s:0,r:2});
 for(const k of[-1,1]){const ex=k*88;cut(ell(ex,-22,62,66,26),K.white,{seed:k+5,s:8,y:4,r:1.5});g.fillStyle=K.ink;g.beginPath();g.arc(ex+24,-14,33,0,7);g.fill();g.fillStyle=K.white;g.beginPath();g.arc(ex+35,-26,10,0,7);g.fill()}
 // palpebra desconfiada e sobrancelhas
 cut([[-156,-98],[-20,-98],[-20,-30],[-156,-46]],K.cream,{seed:2,s:0,r:1});
 g.strokeStyle=K.ink;g.lineCap='round';g.lineWidth=20;g.beginPath();g.moveTo(-150,-46);g.lineTo(-28,-32);g.stroke();
 g.beginPath();g.moveTo(34,-128);g.quadraticCurveTo(92,-166,152,-120);g.stroke();
 g.lineWidth=18;g.beginPath();g.moveTo(-34,98);g.quadraticCurveTo(24,112,78,78);g.stroke()})}
function carimbo(s,x,y,r,k,w,sz){at(x,y,r,k,()=>{cut(rect(-w/2,-95,w,190),K.cream,{seed:3,r:4,s:24,y:12});g.strokeStyle=K.red;g.lineWidth=11;g.strokeRect(-w/2+20,-75,w-40,150);txt(s,0,7,sz,K.red)})}
// legendas por palavra
const groups=[];WORDS.forEach((b,bi)=>{let c=[];b.forEach((w,i)=>{c.push(w);const L=c.map(x=>x[0]).join(' ').length,nx=b[i+1];if(/[.!?:]$/.test(w[0])||(/,$/.test(w[0])&&c.length>1)||!nx||c.length>=4||L+(nx[0].length)>19){groups.push(c);c=[]}})});
const show=s=>s.replace(/^mil$/,'mil');
function caps(t){let k=-1;for(let i=0;i<groups.length;i++)if(t>=groups[i][0][1]-.04)k=i;if(k<0)return;const G=groups[k],nx=groups[k+1],end=Math.min(G[G.length-1][2]+.45,nx?nx[0][1]-.04:99);if(t>end)return;const sz=84;g.save();g.font=`${sz}px Lil`;const sp=22,ws=G.map(w=>g.measureText(w[0]).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(G.length-1),sc=Math.min(1,900/tw);const u=lerp(.88,1,back(P(t,G[0][1]-.04,.14)));g.translate(540,1500);g.scale(sc*u,sc*u);let x=-tw/2;G.forEach((w,i)=>{const on=t>=w[1]-.03&&(i==G.length-1||t<G[i+1][1]-.03);txt(show(w[0]),x,0,sz,on?'#FFD257':K.white,{a:'left',st:K.ink,lw:24,sh:1});x+=ws[i]+sp});g.restore()}
// textura
const N=document.createElement('canvas');N.width=W;N.height=H;{const q=N.getContext('2d'),d=q.createImageData(W,H);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=s%256;d.data[i]=d.data[i+1]=d.data[i+2]=v<128?0:255;d.data[i+3]=(Math.abs(v-128)/128)**2*26}q.putImageData(d,0,0);q.globalAlpha=.05;for(let i=0;i<500;i++){q.strokeStyle=rnd(i)>.5?'#fff':'#000';q.lineWidth=1.5;const x=rnd(i+1)*W,y=rnd(i+2)*H,a=rnd(i+3)*6;q.beginPath();q.moveTo(x,y);q.quadraticCurveTo(x+Math.cos(a)*30,y+Math.sin(a)*30,x+Math.cos(a+.8)*60,y+Math.sin(a+.8)*60);q.stroke()}
q.globalAlpha=1;const r=q.createRadialGradient(540,900,700,540,960,1250);r.addColorStop(0,'rgba(20,4,3,0)');r.addColorStop(1,'rgba(20,4,3,.38)');q.fillStyle=r;q.fillRect(0,0,W,H)}
window.ready=document.fonts.load('80px Lil').then(()=>document.fonts.load('80px Fell'));
