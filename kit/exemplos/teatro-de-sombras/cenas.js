const C=document.getElementById('c'),g=C.getContext('2d'),W=1080,H=1920,PI=Math.PI,TAU=2*PI;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const S=TP.map(x=>x[0]),E=TP.map(x=>x[1]),FIM=E[8]+1.5;
const cl=x=>x<0?0:x>1?1:x,P=(t,a,d)=>cl((t-a)/d),io=x=>x*x*(3-2*x),out=x=>1-(1-x)**3,L=(a,b,x)=>a+(b-a)*x;
const back=x=>{const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
const INK='#1a0b10';
// partículas fixas
const NEVE=Array.from({length:90},()=>[R()*W,R()*1200,3+R()*7,R()*TAU,60+R()*90]),FOL=Array.from({length:26},()=>[R()*W,R()*1200,R()*TAU,80+R()*90,R()]);
// papel da tela
const TEX=mk(W,H);{const x=TEX.getContext('2d');for(let i=0;i<2600;i++){x.strokeStyle=`rgba(${R()<.5?'255,240,200':'60,20,10'},${.03+R()*.05})`;x.lineWidth=1+R()*1.5;const a=R()*W,b=R()*1300,q=R()*TAU,l=8+R()*30;x.beginPath();x.moveTo(a,b);x.lineTo(a+Math.cos(q)*l,b+Math.sin(q)*l);x.stroke()}}
const tela=(c1,c2,c3,lx=540,ly=640)=>{const r=g.createRadialGradient(lx,ly,60,lx,ly,1000);r.addColorStop(0,c1);r.addColorStop(.45,c2);r.addColorStop(1,c3);g.fillStyle=r;g.fillRect(0,0,W,1320)};
const gr=(x,y,s,r,f)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);f();g.restore()};
const pol=(p,c=INK)=>{g.fillStyle=c;g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill()};
const cir=(x,y,r,c=INK)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};
const lin=(p,w,c=INK)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke()};
const vara=(x,y,x2=x,y2=1400)=>{lin([[x,y],[x2,y2]],7,'rgba(26,11,16,.8)')};
// ---------- sininho (guizo) ----------
function sino(o={}){const b=o.boca??0,ol=o.olho??0; // raio ~100
 // brilho
 const h=g.createRadialGradient(0,0,60,0,0,230);h.addColorStop(0,'rgba(255,214,90,.55)');h.addColorStop(1,'rgba(255,200,80,0)');g.fillStyle=h;g.fillRect(-240,-240,480,480);
 g.strokeStyle=INK;g.lineWidth=17;g.beginPath();g.arc(0,-122,25,0,TAU);g.stroke();
 cir(0,0,112);const q=g.createRadialGradient(-30,-40,10,0,0,105);q.addColorStop(0,'#fff0a8');q.addColorStop(.5,'#ffc93c');q.addColorStop(1,'#ee8a1c');cir(0,0,95,q);
 lin([[-104,18],[104,18]],11);
 // olhos
 for(const s of[-1,1]){if(o.feliz){g.strokeStyle=INK;g.lineWidth=10;g.beginPath();g.arc(s*38,-18,17,PI*1.1,PI*1.9);g.stroke()}else{const pis=o.pisca?.12:1;g.save();g.translate(s*38,-26);g.scale(1,pis);cir(0,0,17);cir(5+ol*4,-6,6,'#fff6cf');g.restore()}
 if(o.bravo)lin([[s*58,-62],[s*22,-50]],9)}
 // boca = fenda do guizo
 g.fillStyle=INK;g.beginPath();g.ellipse(0,52,24+b*8,7+b*20,0,0,TAU);g.fill();if(b>.35){g.fillStyle='#e0503a';g.beginPath();g.ellipse(0,60+b*6,13,6*b+2,0,0,TAU);g.fill()}
 lin([[-44,52],[44,52]],7);cir(-48,52,8);cir(48,52,8);
 if(o.gorro){pol([[-88,-66],[88,-66],[40,-150],[120,-196],[30,-206]],INK);pol([[-66,-74],[66,-74],[26,-148],[80,-184],[28,-190]],'#e23b3b');lin([[-86,-68],[86,-68]],30);lin([[-84,-68],[84,-68]],16,'#fff3d8');cir(118,-194,24);cir(118,-194,15,'#fff3d8')}
}
const fala=t=>{for(let i=0;i<9;i++)if(t>S[i]&&t<E[i])return .25+.75*Math.abs(Math.sin(t*13+Math.sin(t*7)));return 0};
const pisca=t=>(t%2.7)<.12;
// ---------- cenário ----------
function pinheiro(x,y,s,luz,t){gr(x,y,s,0,()=>{pol([[-16,0],[16,0],[16,-70],[-16,-70]]);for(let i=0;i<4;i++){const w=150-i*32,b=-50-i*88;const p=[[0,b-150]];for(let k=0;k<=6;k++)p.push([w-k*w/3,b+(k%2?-14:8)]);pol(p)}
 if(luz)for(let i=0;i<4;i++)for(let k=0;k<4-i;k++){const c=['#ff5a4a','#ffd34d','#5fe0b0','#6fc4ff'][(i+k)%4];g.globalAlpha=.55+.45*Math.sin(t*4+i*2+k*3);cir((k-(3-i)/2)*54,-72-i*86,10,c);g.globalAlpha=1}})}
const estrela=(x,y,r,c,rot=0)=>{const p=[];for(let i=0;i<10;i++){const q=rot-PI/2+i*PI/5,z=i%2?r*.45:r;p.push([x+Math.cos(q)*z,y+Math.sin(q)*z])}pol(p,c)};
const presente=(x,y,s,c)=>gr(x,y,s,0,()=>{g.fillStyle=INK;g.fillRect(-60,-100,120,100);g.fillRect(-70,-122,140,30);g.fillStyle=c;g.fillRect(-48,-84,38,72);g.fillRect(10,-84,38,72);for(const k of[-1,1]){g.strokeStyle=INK;g.lineWidth=12;g.beginPath();g.ellipse(k*26,-138,26,14,k*.5,0,TAU);g.stroke()}});
const morro=(y,a,f,off,c)=>{g.fillStyle=c;g.beginPath();g.moveTo(-200,1400);for(let x=-200;x<=W+200;x+=20)g.lineTo(x,y+Math.sin((x+off)*f)*a+Math.sin((x+off)*f*2.3+1)*a*.4);g.lineTo(W+200,1400);g.fill()};
const neve=(t,v=0,a=.9)=>{for(const n of NEVE){const x=((n[0]+Math.sin(t*1.4+n[3])*24-t*v*(n[2]/6))%W+W)%W,y=(n[1]+t*n[4])%1260;g.globalAlpha=a*(n[2]/10);cir(x,y,n[2],'#fff8e4')}g.globalAlpha=1};
const bezS=(f,c)=>{g.fillStyle=c||INK;g.beginPath();f();g.closePath();g.fill()};
// ---------- cavalo (olhando para a direita) ----------
function perna(x,y,a,b,tr){const l1=78,l2=80;const kx=x+Math.sin(a)*l1,ky=y+Math.cos(a)*l1,fx=kx+Math.sin(a+b)*l2,fy=ky+Math.cos(a+b)*l2;lin([[x,y],[kx,ky]],tr?30:24);lin([[kx,ky],[fx,fy]],15);const q=a+b;pol([[fx-11,fy-8],[fx+11,fy-8],[fx+20,fy+16],[fx-12,fy+16]])}
function cavalo(ph,cor=0,cab=0){const an=(o,k)=>{const s=Math.sin(ph+o);return[s*.72*cor,k*(.15+.75*Math.max(0,Math.cos(ph+o)))*cor]};
 let q=an(.6,-1);perna(-118,40,...q);q=an(PI+.6,-1);perna(112,36,q[0],-q[1]*-1);
 bezS(()=>{g.moveTo(-160,-20);g.bezierCurveTo(-170,-90,-90,-92,-30,-74);g.bezierCurveTo(20,-60,70,-86,110,-88);g.bezierCurveTo(170,-80,165,20,130,52);g.bezierCurveTo(70,72,-10,48,-70,60);g.bezierCurveTo(-130,76,-165,40,-160,-20)});
 q=an(0,-1);perna(-122,34,q[0],q[1],1);q=an(PI,-1);perna(116,30,q[0],q[1],1);
 // rabo
 const w=Math.sin(ph*1)*16*cor;bezS(()=>{g.moveTo(-152,-60);g.bezierCurveTo(-210,-90,-250,-40+w,-268,40+w);g.bezierCurveTo(-232,20+w,-210,10,-150,-20)});
 // pescoço e cabeça
 g.save();g.translate(126,-50);g.rotate(cab+Math.sin(ph)*.05*cor);
 bezS(()=>{g.moveTo(-50,-30);g.bezierCurveTo(-10,-70,20,-130,46,-172);g.lineTo(92,-150);g.bezierCurveTo(84,-90,60,-20,38,40)});
 bezS(()=>{g.moveTo(40,-178);g.bezierCurveTo(70,-196,100,-178,126,-138);g.bezierCurveTo(146,-112,166,-100,160,-80);g.bezierCurveTo(152,-60,128,-66,112,-80);g.bezierCurveTo(90,-96,70,-104,58,-112)});
 pol([[48,-172],[48,-214],[74,-182]]);
 for(let i=0;i<6;i++){const u=i/5,x=L(44,-34,u),y=L(-180,-36,u);pol([[x+10,y-6],[x-44-Math.sin(ph+i)*8*cor,y+6],[x-4,y+34]])}
 cir(92,-146,7,'#ffd98a');
 lin([[60,-104],[112,-140]],6,'#ffc93c');g.restore();
 // arreio com guizos
 lin([[60,-84],[52,56]],8,'#e0503a');for(let i=0;i<4;i++)cir(L(60,53,i/3),L(-70,48,i/3),10,'#ffc93c')}
function gente(x,y,tipo,inc=0){gr(x,y,1,inc,()=>{ // busto
 pol([[-46,80],[46,80],[34,-6],[-34,-6]]);cir(0,-42,34);
 if(tipo){pol([[-48,-56],[48,-56],[48,-68],[-48,-68]]);g.fillStyle=INK;g.fillRect(-29,-128,58,64);g.fillStyle='#e0503a';g.fillRect(-29,-82,58,11);pol([[30,-46],[48,-36],[30,-30]])}
 else{bezS(()=>{g.moveTo(-34,-20);g.bezierCurveTo(-60,-110,40,-110,30,-62);g.lineTo(-10,-8)});cir(-34,-34,20);pol([[-30,-48],[-46,-38],[-30,-32]]);cir(-6,-84,9,'#e0503a');cir(12,-84,9,'#e0503a')}
 lin([[-32,2],[32,2]],13,tipo?'#5fc7b8':'#e0503a')})}
function treno(casal=1,bj=0){ // frente para a direita
 if(casal){gente(-52-bj*0,-92,1,bj*.16);gente(38,-84,0,-bj*.16)}
 bezS(()=>{g.moveTo(-150,-140);g.bezierCurveTo(-120,-60,-100,-50,-20,-46);g.lineTo(90,-46);g.bezierCurveTo(130,-50,140,-90,176,-104);g.bezierCurveTo(190,-40,160,40,100,44);g.lineTo(-90,44);g.bezierCurveTo(-140,30,-150,-40,-176,-138)});
 g.strokeStyle='#e0503a';g.lineWidth=9;g.beginPath();g.moveTo(-120,-20);g.bezierCurveTo(-90,24,60,22,124,-10);g.stroke();for(let i=0;i<5;i++)cir(-70+i*36,-14,8,'#ffc93c');
 lin([[-70,40],[-80,86]],12);lin([[70,40],[80,86]],12);g.strokeStyle=INK;g.lineWidth=14;g.beginPath();g.moveTo(-170,86);g.lineTo(140,86);g.bezierCurveTo(210,86,220,20,180,6);g.stroke()}
const coracao=(x,y,s,c)=>gr(x,y,s,0,()=>bezS(()=>{g.moveTo(0,30);g.bezierCurveTo(-60,-14,-30,-54,0,-22);g.bezierCurveTo(30,-54,60,-14,0,30)},c));
// ---------- texto ----------
const txt=(s,x,y,z,c,it,al='center')=>{g.font=`${it?'italic ':''}900 ${z}px PF`;g.fillStyle=c;g.textAlign=al;g.textBaseline='alphabetic';g.fillText(s,x,y)};
const LEG=["Oi! Eu sou o *sininho* do Jingle Bells!","Todo mundo jura que eu nasci no *Natal*.","Ih... *que nada!*","Eu estreei em *setembro*, num teatro de Boston, em *1857*!","E a letra original *nunca* falou de Natal.","Fala de corrida de *trenó*, de *paquera*...","e de um belo *tombo* na neve!","O Natal só me adotou *décadas* depois.","E eu? *Adorei* a carona!"];
const LX=LEG.map(s=>{let on=false;return s.split(' ').map(w=>{const a=w.startsWith('*');if(a)on=true;const r={w:w.replace(/\*/g,''),d:on};if(w.replace('*','').includes('*')||(!a&&w.includes('*')))on=false;return r})});
function legenda(t){let i=-1;for(let k=0;k<9;k++)if(t>=S[k]-.05)i=k;if(i<0||t>E[8]+.9)return;const ws=LX[i],z=60;g.font=`900 ${z}px PF`;const sp=17,li=[[]];let w=0;for(const o of ws){o.l=g.measureText(o.w).width;if(w+o.l>800){li.push([]);w=0}li[li.length-1].push(o);w+=o.l+sp}
 const tot=ws.reduce((a,o)=>a+o.w.length+1,0);let ac=0;const y0=1462-(li.length-1)*37;li.forEach((l,r)=>{const lw=l.reduce((a,o)=>a+o.l+sp,-sp);let x=540-lw/2;for(const o of l){const a=out(P(t,S[i]-.05+(E[i]-S[i])*.86*ac/tot,.16));ac+=o.w.length+1;g.globalAlpha=a;txt(o.w,x,y0+r*76+(1-a)*18,z,o.d?'#ffcf4a':'#fdeccb',0,'left');x+=o.l+sp}});g.globalAlpha=1}
// ---------- palco ----------
const PALCO=mk(W,H);{const x=PALCO.getContext('2d');
 const f=x.createLinearGradient(0,1270,0,1920);f.addColorStop(0,'#4a1622');f.addColorStop(.12,'#2a0c16');f.addColorStop(1,'#5a2028');x.fillStyle=f;x.fillRect(0,1270,W,650);x.fillStyle='#c98a2e';x.fillRect(0,1262,W,12);x.fillStyle='#7a3a1c';x.fillRect(0,1274,W,10);
 // moldura da legenda
 x.strokeStyle='#c98a2e';x.lineWidth=5;x.beginPath();x.roundRect(80,1325,920,270,34);x.stroke();x.lineWidth=2;x.beginPath();x.roundRect(94,1339,892,242,24);x.stroke();x.fillStyle='#c98a2e';for(const[a,b]of[[80,1460],[1000,1460]]){x.save();x.translate(a,b);x.rotate(PI/4);x.fillRect(-14,-14,28,28);x.restore()}}
function cortina(ab){ // ab 0 fechada, 1 aberta
 for(const s of[-1,1]){const w=L(560,92,ab),n=9;for(let i=0;i<n;i++){const a=w*i/n,b=w*(i+1)/n+1,x=s<0?a:W-b;const q=g.createLinearGradient(x,0,x+b-a,0);q.addColorStop(0,'#5c0d18');q.addColorStop(.45,'#b5202c');q.addColorStop(1,'#4a0a14');g.fillStyle=q;g.fillRect(x,0,b-a+1,1264)}g.fillStyle='#e0a63e';g.fillRect(s<0?w-6:W-w-2,0,8,1264)}
 for(let i=0;i<6;i++){const x=i*180+90;const q=g.createRadialGradient(x,40,10,x,60,150);q.addColorStop(0,'#c72a35');q.addColorStop(1,'#5c0d18');g.fillStyle=q;g.beginPath();g.ellipse(x,70,96,104,0,0,TAU);g.fill();g.strokeStyle='#e0a63e';g.lineWidth=9;g.beginPath();g.ellipse(x,70,92,100,0,.25,PI-.25);g.stroke()}g.fillStyle='#7d1520';g.fillRect(0,0,W,64);g.fillStyle='#e0a63e';g.fillRect(0,60,W,8)}
function plateia(t){for(let i=0;i<8;i++){const x=i*150+(i%2)*20,b=Math.sin(t*5+i*1.7)*7;cir(x,1838+b+(i%3)*14,62,'#07030a');g.fillStyle='#07030a';g.beginPath();g.ellipse(x,1950+b,112,90,0,0,TAU);g.fill();if(i==2||i==5){g.fillRect(x-66,1786+b+(i%3)*14,132,13);g.fillRect(x-40,1712+b+(i%3)*14,80,80)}if(i==6)cir(x,1766+b,30,'#07030a')}}
const luzes=t=>{for(let i=0;i<9;i++){const x=60+i*120;const h=g.createRadialGradient(x,1662,4,x,1662,64);h.addColorStop(0,'rgba(255,214,120,.8)');h.addColorStop(1,'rgba(255,180,70,0)');g.fillStyle=h;g.fillRect(x-64,1598,128,128);g.fillStyle='#c98a2e';g.beginPath();g.arc(x,1684,26,PI,0);g.fill()}};
// ---------- cenas ----------
function cena(t){const b=fala(t),pk=pisca(t);
 if(t<S[2]){ // 1 e 2
  const n=io(P(t,S[1]-.15,.7));tela(n?'#fff0b8':'#fff3c0','#ffb950','#a63a1c');
  if(n>0){neve(t,0,.7*n);const u=k=>1300-(1300-1250)*0+(1-back(P(t,S[1]-.1+k*.14,.55)))*900;
   g.save();pinheiro(250,u(0),1.25,1,t);pinheiro(850,u(1),1.45,1,t+1);presente(420,u(2),.95,'#e23b3b');presente(690,u(3),.8,'#3fa58c');g.restore()
   for(let i=0;i<5;i++){const y=260+(i%2)*70-(1-back(P(t,S[1]+i*.08,.5)))*400;lin([[190+i*175,0],[190+i*175,y-30]],3);estrela(190+i*175,y,34,INK);estrela(190+i*175,y,20,'#ffe27a')}}
  const d=back(P(t,.15,.7)),y=L(-300,L(690,700,n),d);const r=Math.sin(t*3.2)*.13;vara(540,y-140,540,-20);gr(540,y,L(1.95,1.55,n),r,()=>sino({boca:b,pisca:pk,gorro:n>.6}));
  return}
 if(t<S[3]){ // 3 que nada
  tela('#ffe9ad','#ff9a42','#8c2418');const f=P(t,S[2]+.18,.8),q=f*f*1500;gr(250,1250+q,1.25,f*.5,()=>pinheiro(0,0,1,1,t));gr(850,1250+q*1.1,1.45,-f*.6,()=>pinheiro(0,0,1,1,t));gr(420,1250+q,.95,-f,()=>presente(0,0,1,'#e23b3b'));gr(690,1250+q*1.2,.8,f,()=>presente(0,0,1,'#3fa58c'));
  for(let i=0;i<5;i++)estrela(190+i*175,260+(i%2)*70+q*1.1,34,INK,f*5);
  const r=Math.sin((t-S[2])*19)*.24*(1-P(t,E[2],.3));vara(540,560,540,-20);gr(540,700,1.55+.35*out(P(t,S[2],.4)),r,()=>sino({boca:b,bravo:1}));return}
 if(t<S[4]-.1){ // 4 setembro, teatro
  const a=S[3],k=io(P(t,a+1.55,.7));tela('#ffe3a0','#ff9d3c','#7d2a14',540,L(560,800,k));
  for(const f of FOL){const x=((f[0]+Math.sin(t*1.7+f[2])*60+t*40)%W+W)%W,y=(f[1]+t*f[3])%1260;gr(x,y,.9+f[4]*.6,f[2]+t*2,()=>{g.fillStyle=f[4]<.5?INK:'#c9481f';g.beginPath();g.ellipse(0,0,24,11,0,0,TAU);g.fill();lin([[20,0],[36,4]],4)})}
  // folhinha
  if(k<1)gr(540,L(L(-500,640,back(P(t,a-.1,.55))),-700,k),1,Math.sin(t*2.4)*.04,()=>{lin([[-150,-240],[-150,-900]],4);lin([[150,-240],[150,-900]],4);g.fillStyle=INK;g.beginPath();g.roundRect(-300,-250,600,520,26);g.fill();g.fillStyle='#ffe9ad';g.fillRect(-262,-108,524,340);g.fillStyle='#d8412f';g.fillRect(-262,-214,524,92);txt('1857',0,-142,78,'#ffe9ad');txt('SETEMBRO',0,10,84,INK);
   for(let r=0;r<3;r++)for(let c=0;c<7;c++)if(!(r==1&&c==3)){g.globalAlpha=.75;g.fillStyle=INK;g.fillRect(-222+c*66,50+r*54,40,32);g.globalAlpha=1}estrela(-4,120,34,'#d8412f',t)});
  // teatro
  if(k>0)gr(540,L(1900,1262,k),1,0,()=>{g.fillStyle=INK;g.fillRect(-360,-520,720,520);pol([[-410,-520],[410,-520],[0,-760]]);g.fillRect(-410,-540,820,34);for(let i=0;i<4;i++){g.fillStyle='#ffce5c';const x=-330+i*(i>1?0:0);}
    for(const x of[-290,-170,110,230]){const lu=P(t,a+2.2+Math.abs(x)*.001,.25);g.globalAlpha=.25+.75*lu;bezS(()=>{g.moveTo(x,-140);g.lineTo(x,-300);g.arc(x+30,-300,30,PI,0);g.lineTo(x+60,-140)},'#ffce5c');g.globalAlpha=1}
    bezS(()=>{g.moveTo(-70,0);g.lineTo(-70,-190);g.arc(0,-190,70,PI,0);g.lineTo(70,0)},'#ffe9ad');
    g.fillStyle='#d8412f';g.fillRect(-300,-470,600,120);for(let i=0;i<13;i++){g.globalAlpha=.6+.4*Math.sin(t*6+i*PI);cir(-300+i*50,-470,8,'#ffe27a');cir(-300+i*50,-350,8,'#ffe27a');g.globalAlpha=1}txt('TEATRO DE BOSTON',0,-393,50,'#fff0c4');
    const m=P(t,a+3.5,.3);if(m>0)gr(0,-628,L(2.4,1,out(m)),0,()=>{g.globalAlpha=m;txt('1857',0,22,86,'#ffce5c');g.globalAlpha=1})});
  // sininho sai da porta
  const z=back(P(t,a+2.6,.5));if(z>0){const x=540,y=1262-120+Math.sin(t*9)*6;gr(x,y,.62*z,Math.sin(t*6)*.12,()=>sino({boca:b,pisca:pk}))}return}
 if(t<S[5]-.1){ // 5 letra
  const a=S[4]-.1;tela('#e8fbe6','#7cc9b4','#134a50');const u=back(P(t,a,.6));vara(540,1100);gr(540,L(1900,680,u),1,-.03+Math.sin(t*1.6)*.012,()=>{g.fillStyle=INK;g.beginPath();g.roundRect(-330,-440,660,840,16);g.fill();g.fillStyle='#fbf3cf';g.fillRect(-300,-410,600,780);txt('One Horse',0,-325,64,INK,1);txt('Open Sleigh',0,-258,64,INK,1);
   for(let r=0;r<5;r++){const y=-170+r*108;for(let i=0;i<4;i++)lin([[-262,y+i*13],[262,y+i*13]],2.5,'rgba(26,11,16,.55)');for(let i=0;i<8;i++){const nx=-225+i*62,ny=y+((i*5+r*3)%4)*12;g.save();g.translate(nx,ny);g.rotate(-.35);g.fillStyle=INK;g.beginPath();g.ellipse(0,0,14,10,0,0,TAU);g.fill();g.restore();lin([[nx+12,ny-3],[nx+12,ny-44]],4)}}
   const m=P(t,S[4]+1.05,.22);if(m>0)gr(0,60,L(2.2,1,out(m)),-.13,()=>{g.globalAlpha=m;g.fillStyle='#d8412f';g.beginPath();g.roundRect(-270,-88,540,176,22);g.fill();g.strokeStyle='#fbf3cf';g.lineWidth=6;g.beginPath();g.roundRect(-256,-74,512,148,14);g.stroke();txt('SEM NATAL!',0,26,82,'#fbf3cf');g.globalAlpha=1})});
  const lx=540+Math.sin((t-a)*2.6)*230,ly=1000+Math.cos((t-a)*1.7)*20;gr(lx,ly+40,.95,Math.sin(t*4)*.1,()=>{sino({boca:b,olho:Math.sin((t-a)*2.6),pisca:pk});lin([[86,-40],[140,-110]],22);g.strokeStyle=INK;g.lineWidth=20;g.beginPath();g.arc(192,-176,72,0,TAU);g.stroke();cir(192,-176,62,'rgba(255,255,255,.35)')});return}
 if(t<S[7]-.1){ // 6 corrida e 7 tombo
  const a=S[5]-.1,q=S[6]+.42,f=P(t,q,.75),v=t<q?t-a:q-a+.35*(1-Math.exp(-(t-q)*3)),o=v*620;tela('#fff0f4','#f0a0b8','#5a2a63',760,420);cir(800,400,120,'#fff6d8');g.save();g.translate(540,1262);g.scale(.8,.8);g.translate(-520,-1262);
  morro(900,60,.006,o*.25,'rgba(90,40,90,.35)');for(let i=0;i<9;i++){const x=((i*230-o*.5)%2070+2070)%2070-300;g.globalAlpha=.55;pinheiro(x,1010+(i%3)*14,.5+(i%3)*.12,0,t);g.globalAlpha=1}
  morro(1150,16,.007,o,INK);neve(t,520*(t<q?1:.05));
  const pul=Math.abs(Math.sin(t*11))*14*(t<q?1:0),bj=io(P(t,S[5]+1.35,.4));
  const ent=L(-700,0,out(P(t,a,.6))),y0=1010-pul*.6;
  // cavalo
  lin([[330+ent,y0+44],[660+ent+(f>0?40*f:0),y0-24]],8);
  gr(770+ent+60*f,y0-10+(f>0?12:0),1.02,-.05*(f>0?0:1),()=>cavalo(f>0?.4:t*11,f>0?.12:1,f>.5?-.12:0));
  if(f<=0)gr(300+ent,y0+48,1.08,Math.sin(t*11)*.03,()=>treno(1,bj));
  else{gr(L(300,470,f),y0+48-Math.sin(f*PI)*210+(f>=1?26:26*f),1.08,-f*2.75,()=>treno(0));
   // casal voa e afunda
   const m=(x0,x1,k)=>{const u=P(t,q,.62),x=L(x0,x1,u),y=L(900,1130,u)-Math.sin(u*PI)*420;if(u<1)gr(x,y,1.05,u*7*(k?1:-1),()=>gente(0,0,k));else{const s=Math.sin(t*14+k)*.22;gr(x,1150,1,0,()=>{for(const e of[-1,1]){const w=e*.28+s*e;lin([[e*16,10],[e*16+Math.sin(w)*110,-110]],27);for(let z=1;z<5;z++){const j=z/5;lin([[e*16+Math.sin(w)*110*j-9,10-120*j],[e*16+Math.sin(w)*110*j+9,10-120*j]],8,k?'#5fc7b8':'#e0503a')};const xx=e*16+Math.sin(w)*110;pol([[xx-15,-108],[xx+15,-108],[xx+16,-136],[xx+44,-150],[xx+40,-164],[xx-15,-160]])}g.fillStyle='#fff6e6';g.beginPath();g.ellipse(0,26,96,42,0,PI,0);g.fill()})}};m(240,80,1);m(350,235,0);
   const e=P(t,q+.5,.7);if(e>0&&e<1)for(let i=0;i<26;i++){const an=-PI*(i+.5)/26,r=out(e)*(170+(i*37%120));g.globalAlpha=1-e;cir(350+Math.cos(an)*r*1.5,1130+Math.sin(an)*r+e*e*120,10+(i%4)*5,'#fff8ea')}g.globalAlpha=1}
  if(bj>0&&f<=0)for(let i=0;i<4;i++){const u=((t-S[5]-1.35)*.8+i*.27)%1.1;if(t-S[5]-1.35>i*.2){g.globalAlpha=cl(1.6-u*1.5);coracao(300-u*120+Math.sin(u*7+i)*24,800-u*380,1.1+.2*i,'#d8412f');g.globalAlpha=1}}
  g.restore();
  // sininho vai no arreio do cavalo, comenta do alto
  {const x=230,y=390+Math.sin(t*3)*14;vara(x,y-90,x,-20);gr(x,y,.85,Math.sin(t*(f>0?16:5))*.14,()=>sino({boca:b,feliz:f>0,pisca:pk}))}return}
 if(t<S[8]-.1){ // 8 adoção
  const a=S[7]-.1;tela('#fff3b8','#ffb347','#9c2f1c',540,420);neve(t,0,.8);const u=back(P(t,a,.6));vara(540,1250);pinheiro(540,L(2300,1262,u),1.72,1,t);
  const hx=[170,910];hx.forEach((x,i)=>presente(x,L(1800,1262,back(P(t,a+.2+i*.12,.5))),1.15,i?'#3fa58c':'#e23b3b'));
  // mão de luva traz o sininho
  const m=io(P(t,a+.35,1.0)),so=P(t,a+1.5,.5);const x=L(1300,540,m),y=L(420,450,m)-Math.sin(m*PI)*50;
  gr(x,y,.95,Math.sin(t*5)*.1*(1-so*.6),()=>sino({boca:b,feliz:t>a+1.4,gorro:0}));
  const rx=x+so*700;gr(rx+20,y-140-so*120,1.15,.25,()=>{pol([[40,-30],[420,-190],[470,-60],[70,60]]);pol([[90,-20],[400,-150],[430,-78],[104,42]],'#d8412f');lin([[72,-36],[104,52]],40);lin([[72,-36],[104,52]],22,'#fff3d8');bezS(()=>{g.moveTo(80,-40);g.bezierCurveTo(10,-60,-40,-20,-34,20);g.bezierCurveTo(-20,60,50,70,96,48)});lin([[10,-20],[-26,26]],24)});
  if(so>0)for(let i=0;i<14;i++){const an=i/14*TAU+t*.4,r=170+20*Math.sin(t*6+i);g.globalAlpha=so*.8;lin([[540+Math.cos(an)*r,450+Math.sin(an)*r],[540+Math.cos(an)*(r+46),450+Math.sin(an)*(r+46)]],9,'#fff0a8')}g.globalAlpha=1;return}
 // 9 final: voo diante da lua
 const a=S[8]-.1;tela('#fff8dc','#8fb2dc','#1b2350',540,560);cir(540,600,330,'rgba(255,248,214,.55)');cir(540,600,290,'#fff6d0');neve(t,60);
 morro(1130,40,.006,t*50,'#2a2550');for(let i=0;i<7;i++)pinheiro(i*175+10,1230,.55+(i%3)*.16,1,t+i);morro(1215,14,.01,0,INK);
 const u=io(P(t,a,1.5)),x=L(-900,150,u)+(t-a)*14,y=L(800,640,u)+Math.sin(t*4)*16;gr(x,y,.95,-.1,()=>{lin([[300,40],[540,-20]],8);gr(610,-10,.9,0,()=>cavalo(t*9,.95));gr(250,50,1,0,()=>{gr(-20,-128,.78,Math.sin(t*7)*.14,()=>sino({boca:b,feliz:1,gorro:1}));treno(0)});for(let i=0;i<9;i++)estrela(60-i*46,90+Math.sin(t*5+i)*26,16-i,'#ffcf4a',t*3+i)})}
window.ready=(async()=>{await document.fonts.load('900 60px PF');await document.fonts.load('italic 900 60px PF');await document.fonts.ready})();
window.draw=t=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);
 g.save();g.beginPath();g.rect(0,0,W,1264);g.clip();cena(t);g.drawImage(TEX,0,0);
 // luz da lamparina e troca de cena (sombra passa)
 g.fillStyle=`rgba(255,190,90,${.04+.025*Math.sin(t*9)+.015*Math.sin(t*23)})`;g.fillRect(0,0,W,1264);
 for(const c of[S[3],S[4]-.1,S[5]-.1,S[7]-.1,S[8]-.1]){const d=1-Math.abs(t-c)/.16;if(d>0){g.fillStyle=`rgba(20,6,10,${d})`;g.fillRect(0,0,W,1264)}}
 const v=g.createRadialGradient(540,640,420,540,640,980);v.addColorStop(0,'rgba(20,4,8,0)');v.addColorStop(1,'rgba(20,4,8,.62)');g.fillStyle=v;g.fillRect(0,0,W,1264);
 const ab=io(P(t,0,.75))*(1-io(P(t,FIM-.85,.7)));cortina(ab);g.restore();
 if(t>FIM-.5){g.globalAlpha=P(t,FIM-.5,.25);txt('Fim',540,690,190,'#ffcf4a',1);g.globalAlpha=1}
 g.drawImage(PALCO,0,0);legenda(t);luzes(t);plateia(t)};
