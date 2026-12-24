const C=document.getElementById('c'),G=C.getContext('2d'),L=document.createElement('canvas');L.width=216;L.height=384;let g=L.getContext('2d');const W=216,H=384;
const K={k:'#1a1c2c',p:'#5d275d',r:'#b13e53',R:'#d94a4a',o:'#ef7d57',y:'#ffcd75',l:'#a7f070',g:'#38b764',t:'#257179',n:'#29366f',b:'#3b5dc9',c:'#41a6f6',a:'#73eff7',w:'#f4f4f4',s:'#94b0c2',d:'#566c86',m:'#333c57',sk:'#f2b48a',br:'#7a4030',bd:'#4a2430'};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,d)=>cl((t-a)/d),lerp=(a,b,u)=>a+(b-a)*u,R=Math.round,rnd=s=>{const x=Math.sin(s*127.1+31.7)*43758.5453;return x-Math.floor(x)},eo=u=>1-Math.pow(1-u,3),bk=u=>{const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const q=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(R(x),R(y),R(w),R(h))};
let TX=[];const tx=(s,x,y,sz,c,o={})=>TX.push([s,x,y,sz,c,o]);
const disc=(cx,cy,rx,ry,c)=>{g.fillStyle=c;for(let y=-ry;y<=ry;y++){const w=Math.round(rx*Math.sqrt(1-(y/(ry+.4))**2));g.fillRect(R(cx-w),R(cy+y),w*2+1,1)}};
// sprite com contorno automatico
function spr(w,h,fn,x,y,o={}){const s=document.createElement('canvas');s.width=w+4;s.height=h+4;const old=g;g=s.getContext('2d');g.translate(2,2);fn();g.setTransform(1,0,0,1,0,0);const d=g.getImageData(0,0,w+4,h+4),e=g.createImageData(w+4,h+4),A=(i,j)=>i<0||j<0||i>=w+4||j>=h+4?0:d.data[(j*(w+4)+i)*4+3];
 for(let j=0;j<h+4;j++)for(let i=0;i<w+4;i++){const k=(j*(w+4)+i)*4;if(A(i,j)>127){for(let z=0;z<3;z++)e.data[k+z]=o.sil?[26,28,44][z]:d.data[k+z];e.data[k+3]=255}else if(A(i-1,j)>127||A(i+1,j)>127||A(i,j-1)>127||A(i,j+1)>127){e.data[k]=o.brilho?255:26;e.data[k+1]=o.brilho?205:28;e.data[k+2]=o.brilho?117:44;e.data[k+3]=255}}
 g.putImageData(e,0,0);g=old;const z=o.z||1;g.save();g.imageSmoothingEnabled=false;g.translate(R(x),R(y));if(o.flip)g.scale(-1,1);if(o.a!=null)g.globalAlpha=o.a;g.drawImage(s,R(-(w+4)*z/2),R(-(h+2)*z),(w+4)*z,(h+4)*z);g.restore()}
// Papai Noel em pixel
function noel(x,y,z,o={}){const c=o.cor||K.R,c2=o.cor?'#6b7287':K.r,b=o.barriga??1,f=o.f||0;spr(48,58,()=>{const bw=R(lerp(11,18,b));
 q(14,50,8,6,K.bd);q(26,50,8,6,K.bd);q(12,54,10,3,K.k);q(26,54,10,3,K.k);
 disc(24,38,bw,12,c);disc(24,42,bw-1,9,c2);disc(24,37,bw,11,c);q(24-bw+1,47,bw*2-1,4,K.w);q(22,27,5,20,K.w);q(24-bw,36,bw*2+1,4,K.k);q(20,35,9,6,K.y);q(23,37,3,2,K.k);
 q(24-bw-5,29+f,7,10,c);q(24-bw-6,38+f,8,3,K.w);q(24-bw-5,41+f,6,4,K.g);q(24+bw-1,29-f,7,10,c);q(24+bw-1,38-f,8,3,K.w);q(24+bw,41-f,6,4,K.g);
 q(15,12,19,14,K.sk);q(18,16,3,3,K.k);q(28,16,3,3,K.k);q(18,16,1,1,K.w);q(28,16,1,1,K.w);q(23,18,4,3,K.o);
 if(o.barba!==0){q(13,19,4,8,K.w);q(32,19,4,8,K.w);q(14,22,21,8,K.w);q(17,30,15,4,K.w);q(21,34,7,2,K.w);q(18,20,13,3,K.w);q(22,24,5,2,K.r);q(16,28,17,1,K.s)}else q(21,22,7,2,K.br);
 q(13,8,23,5,K.w);q(15,3,19,5,c);q(18,0,14,3,c);q(32,1,6,3,c);q(37,3,5,5,K.w)},x,y,{z,...o})}
// detetive
function det(x,y,z,o={}){const f=o.f||0;spr(34,44,()=>{q(10,37,6,6,K.bd);q(19,37,6,6,K.bd);if(f){q(8,37,6,5,K.bd);q(22,37,6,5,K.bd)}
 q(8,21,19,17,'#c98a4b');q(8,34,19,4,'#a56c38');q(16,21,3,17,'#a56c38');q(10,28,3,2,K.y);q(22,28,3,2,K.y);q(8,21,19,3,K.p);
 q(5,23,4,10,'#c98a4b');q(5,33,4,3,'#9c5b3c');q(26,23-f,4,8,'#c98a4b');q(26,31-f,4,3,'#9c5b3c');
 q(9,9,17,12,'#c27d52');q(7,8,4,14,K.bd);q(24,8,4,14,K.bd);q(13,13,3,3,K.k);q(20,13,3,3,K.k);q(13,13,1,1,K.w);q(20,13,1,1,K.w);q(16,18,5,1,K.r);
 q(5,6,25,3,'#8a5a2c');q(9,1,17,5,'#c98a4b');q(9,4,17,2,K.p);if(o.lupa!==0){q(28,20-f,1,1,K.w)}},x,y,{z,...o});
 if(o.lupa!==0){const lx=x+(o.flip?-1:1)*15*z,ly=y-22*z-(f*z);g.strokeStyle=K.y;g.lineWidth=2*z;g.strokeRect(R(lx-1*z),R(ly-10*z),9*z,9*z);g.fillStyle='rgba(115,239,247,.45)';g.fillRect(R(lx),R(ly-9*z),7*z,7*z);q(lx+2*z,ly,3*z,7*z,K.br)}}
// garrafa vilã (sem marca)
function gar(x,y,z,o={}){spr(26,58,()=>{q(9,0,8,4,K.y);q(10,4,6,10,K.br);q(8,14,10,3,K.br);q(6,17,14,6,K.br);q(5,23,16,33,K.br);q(4,30,18,14,K.w);q(4,30,18,2,K.s);q(4,42,18,2,K.s);q(7,18,2,11,'#a5614a');q(7,46,2,8,'#a5614a');
 const m=o.m||'mau';if(m==='mau'){q(7,33,5,1,K.k);q(8,34,4,1,K.k);q(14,33,5,1,K.k);q(14,34,4,1,K.k)}q(8,35,3,3,K.k);q(15,35,3,3,K.k);q(8,35,1,1,K.w);q(15,35,1,1,K.w);
 if(m==='mau')q(10,40,6,1,K.k);else{q(9,39,1,1,K.k);q(10,40,6,1,K.k);q(16,39,1,1,K.k)}
 if(m==='bebe'){q(3,2,3,2,K.a)}},x,y,{z,...o})}
function ceu(a,b,c){q(0,0,W,90,a);q(0,90,W,70,b);q(0,160,W,H,c);for(let i=0;i<W;i+=2){q(i,89,1,1,b);q(i+1,159,1,1,c)}}
function vila(t,v,sep){const off=(t*v)%120;for(let i=-1;i<4;i++){const x=i*80-off*.4%80;const h=30+rnd(i+5)*22;const c=sep?'#6b4a3a':K.n;for(let k=0;k<40;k++)q(x+k,212-Math.min(k,40-k)*1.4-h*.3,1,70,c)}
 for(let i=-1;i<4;i++){const x=i*72-(t*v)%72,h=34+Math.floor(rnd(((i+Math.floor(t*v/72))%7+7)%7)*3)*8,c=sep?'#8a5e45':K.m,rf=sep?'#e8d5b0':K.w;q(x+8,250-h,48,h,c);for(let k=0;k<14;k++)q(x+4+k*2,250-h-k,56-k*4,1,k>10?rf:rf);q(x+16,250-h+10,9,10,K.y);q(x+38,250-h+10,9,10,K.y);q(x+20,250-h+10,1,10,c);q(x+42,250-h+10,1,10,c);q(x+27,234,10,16,sep?'#5c3a2c':K.p)}
 q(0,250,W,H,sep?'#e8d5b0':K.w);for(let i=0;i<30;i++){const x=((i*23-t*v)%240+240)%240-10;q(x,254+rnd(i)*14,6+rnd(i+3)*8,2,sep?'#cdb38a':K.s)}q(0,266,W,H,sep?'#8a5e45':K.d)}
function neve(t,n){for(let i=0;i<n;i++){const y=(rnd(i)*260+t*(18+rnd(i+2)*24))%262,x=(rnd(i+7)*230+Math.sin(t+i)*5+230-t*6)%230-5;q(x,y,i%4?1:2,i%4?1:2,K.w)}}
function painel(x,y,w,h,c=K.k,b=K.w){q(x+2,y,w-4,h,b);q(x,y+2,w,h-4,b);q(x+2,y+2,w-4,h-4,c)}
function hud(t,f,pts){painel(8,30,200,20,K.k,K.d);tx(f,16,40,28,K.y,{a:'left'});for(let i=0;i<3;i++){const x=112+i*12;q(x+1,37,3,2,K.R);q(x+5,37,3,2,K.R);q(x,39,9,2,K.R);q(x+1,41,7,1,K.R);q(x+2,42,5,1,K.R);q(x+3,43,3,1,K.R)}tx(String(pts).padStart(5,'0'),200,40,28,K.w,{a:'right'})}
function confete(t,n){for(let i=0;i<n;i++){const y=(rnd(i)*280+t*(50+rnd(i+1)*60))%300-10;q(rnd(i+3)*W,y,3,3,[K.y,K.R,K.l,K.a,K.o][i%5])}}
const pisca=(t,f=4)=>Math.floor(t*f)%2;
const CENAS=[
[0,t=>{ceu(K.k,K.n,K.b);for(let i=0;i<24;i++)if((i+Math.floor(t*3))%5)q(rnd(i)*W,50+rnd(i+9)*80,1,1,K.w);disc(176,84,13,13,K.y);disc(181,80,11,11,K.k);vila(t,34);neve(t,60);
 hud(t,'FASE 1',R(t*40));const v=t>2.9;noel(142,250,1.55,{cor:v?null:K.s,f:pisca(t,3),brilho:v&&t<3.4});det(lerp(-20,52,eo(P(t,.1,1))),252,1.6,{f:t<1.1?pisca(t,10):0});
 if(t>.05){const u=bk(P(t,.05,.3));painel(24,70-40*(1-u),168,48,K.r,K.w);tx('QUEM VESTIU',108,86,48,K.w);tx('O NOEL?',108,104,56,K.y)}if(t>1.6&&!v&&pisca(t,5))tx('?',142,143,90,K.y,{s:1})}],
[3.92,t=>{const a=t+3.92;ceu('#2a0f1e',K.p,K.r);for(let i=0;i<14;i++)q(0,150+i*8,W,1,'#8a2f4c');q(0,250,W,H,K.k);for(let i=0;i<14;i++)q(i*18-(t*20)%18,250,9,3,K.p);
 hud(t,'CHEFE',160+R(t*20));if(t<1.1&&pisca(t,6)){painel(18,62,180,26,K.R,K.y);tx('! SUSPEITO !',108,75,52,K.w)}
 const u=bk(P(a,4.65,.5));gar(150,lerp(60,250,cl(u,0,1.05))+Math.sin(t*6)*2,2.6,{m:'mau'});det(42,252,1.6,{f:pisca(t,3)});
 if(t>1.1){painel(20,62,176,14,K.k,K.w);q(23,65,170*P(a,5.1,.8),8,K.R);tx('REFRIGERANTE',108,84,30,K.w)}
 if(a>6.7){const z=bk(P(a,6.7,.3));painel(14,lerp(260,104,z),76,92,'#ffe8b8',K.y);if(z>.6){g.save();g.beginPath();g.rect(18,108,68,64);g.clip();q(18,108,68,64,K.g);noel(52,186,1.25,{f:pisca(t,3)});g.restore();tx('CARTAZ',52,180,28,K.r);if(a>7.36)tx('1931',52,189,48,K.k)}}}],
[9.1,t=>{const a=t+9.1;ceu(K.k,K.m,K.n);for(let i=0;i<W;i+=12)q(i,50,1,200,'#222845');for(let j=50;j<250;j+=12)q(0,j,W,1,'#222845');q(0,250,W,H,K.k);hud(t,'PISTAS',260);
 const c=P(a,9.3,.9),trava=a>10.44;painel(16,72,184,46,K.k,K.w);tx('CULPA',108,84,40,K.w);q(26,94,164,14,K.m);for(let i=0;i<16;i++)if(i/16<c*.92)q(27+i*10.2,96,9,10,i>11?K.R:i>6?K.o:K.y);if(!trava)tx(R(c*92)+'%',108,101.5,34,K.w,{s:1});
 det(56,252,2,{f:trava?0:pisca(t,3)});gar(158,250,2.1,{m:'mau',a:trava&&pisca(t,3)?.5:1});if(trava){tx('!',56,150,110,K.y,{s:1});for(let i=0;i<9;i++)q(rnd(i+Math.floor(t*5))*W,55+rnd(i*3+Math.floor(t*5))*190,30+rnd(i)*60,3,[K.a,K.R,K.y][i%3])}}],
[11.45,t=>{const a=t+11.45,u=P(a,11.6,1.35);q(0,0,W,H,K.k);for(let i=0;i<70;i++){const an=rnd(i)*6.283,r=((rnd(i+4)*160-t*130)%160+160)%160+6;q(108+Math.cos(an)*r*.9,155+Math.sin(an)*r,2+r/50,2+r/50,[K.b,K.a,K.c,K.p][i%4])}for(let k=0;k<5;k++){const r=((k*34-t*90)%170+170)%170;g.strokeStyle=[K.b,K.p,K.c][k%3];g.lineWidth=2;g.strokeRect(R(108-r),R(155-r*1.1),R(r*2),R(r*2.2))}
 hud(t,'<< VOLTA',260);det(108,205+Math.sin(t*9)*4,2.2,{f:pisca(t,10),flip:1});painel(48,68,120,34,K.k,K.a);tx(String(R(lerp(1931,1881,u))),108,86,96,K.a)}],
[13.02,t=>{const a=t+13.02;ceu('#d9b98a','#e6cda0','#f0ddb8');vila(t,0,1);hud(t,'1881',400+(a>16.5?100:0)+(a>17.4?100:0)+(a>17.9?300:0));
 painel(62,66,146,186,'#fff4d8','#7a4b2e');q(66,70,138,178,'#fbeccb');const b=P(a,16.52,.35),bb=a>17.4,r=a>18.0;
 if(a>14.2)noel(134,246,2.55,{barriga:b,barba:bb?1:0,cor:r?null:'#cfc3a6',brilho:r&&a<18.6&&pisca(t,8)});if(a<15.2){const z=bk(P(t,0,.25));painel(24,lerp(60,118,z),168,54,K.r,K.y);tx('ANO 1881',108,lerp(60,146,z),88,K.w)}
 det(30,252,1.7,{f:pisca(t,3)});[['+ BARRIGA',16.52,86],['+ BARBA',17.4,102],['+ VERMELHO',17.95,118]].forEach(([s,tt,y])=>{if(a>tt){const z=eo(P(a,tt,.2));painel(lerp(-90,8,z),y-7,92,14,K.g,K.w);if(z>.9)tx(s,54,y+.5,28,K.w)}})}],
[19.05,t=>{const a=t+19.05;ceu(K.t,'#2f8a83',K.g);for(let i=0;i<6;i++){const x=(i*48-t*8)%260;q(x,96+rnd(i)*40,26,6,K.a);q(x+5,92+rnd(i)*40,14,4,K.a)}q(0,250,W,H,K.g);for(let i=0;i<40;i++)q(i*6,250,3,2,K.l);q(0,258,W,H,'#6b4a3a');hud(t,'ENIGMA',900);
 det(34,252,1.6,{f:pisca(t,3)});const n=a>20.36;if(!n){painel(98,140,76,104,K.k,pisca(t,4)?K.w:K.d);tx('?',137,196,170,K.w)}else{const z=bk(P(a,20.36,.3));gar(137,250,1.35*z,{m:'bebe'});for(let i=0;i<10;i++){const u=P(a,20.36,.6);if(u<1)q(137+Math.cos(i*.63)*60*u,215+Math.sin(i*.63)*60*u,4,4,K.y)}painel(92,142,90,24,K.k,K.y);tx('1886',137,155,72,K.y)}
 painel(14,62,188,58,K.k,K.w);tx('PAPAI NOEL VERMELHO',108,74,28,K.w);tx('1881',52,92,40,K.R);q(80,90,lerp(0,60,P(a,20.4,.5)),4,K.y);if(a>20.88)tx('+5 ANOS',110,107,38,K.l);if(n)tx('1886',164,92,40,K.y)}],
[22.48,t=>{const a=t+22.48;const f=a>23.86;ceu(K.k,f?K.p:K.n,f?K.r:K.b);if(f)confete(t,70);q(0,250,W,H,K.k);for(let i=0;i<12;i++)q(i*20-(t*30)%20,250,10,3,f?K.y:K.b);hud(t,f?'VENCEU':'VEREDITO',R(lerp(900,9999,P(a,22.6,1.3))));
 const j=Math.abs(Math.sin(t*7))*12;gar(166,250-j,1.8,{m:'feliz',flip:pisca(t,3)});noel(104,250-(f?Math.abs(Math.sin(t*7+1))*10:0),1.6,{f:pisca(t,5)*2});det(36,252-(f?Math.abs(Math.sin(t*7+2))*10:0),1.6,{f:pisca(t,5)});
 if(!f){const z=bk(P(a,22.55,.25));painel(18,70,180,40*z,K.g,K.w);if(z>.8){tx('SUSPEITO',108,82,44,K.w);tx('INOCENTE!',108,98,60,K.w)}}else{painel(14,60,188,66,K.k,K.y);tx('FIM DE JOGO',108,75,56,K.y);tx('ERA LENDA!',108,94,68,K.R);if(pisca(t,3))tx('QUAL VAI SER A FASE 2?',108,114,30,K.w)}}]];
const FIM=26.2;
function fala(t){let k=-1;FALAS.forEach((f,i)=>{if(t>=f[0][1]-.03)k=i});painel(6,270,204,52,K.k,K.w);if(k<0)return;const f=FALAS[k],sz=44,max=19;let ls=[[]],n=0;f.forEach(w=>{const l=w[0].length;if(n&&n+l>max){ls.push([]);n=0}ls[ls.length-1].push(w);n+=l+1});const y0=296-(ls.length-1)*7.5;ls.forEach((l,li)=>{const tot=l.reduce((a,w)=>a+w[0].length+1,-1);let x=108-tot*sz/10;l.forEach(w=>{const i=f.indexOf(w),nx=f[i+1];if(t>=w[1]-.03)tx(w[0],x,y0+li*15,sz,!nx||t<nx[1]-.03?K.y:K.w,{a:'left'});x+=(w[0].length+1)*sz/5})});if(pisca(t,3))q(200,314,4,4,K.w)}
const MAPA=[[0, 0], [0.08, 0.08], [3.803, 3.8], [4.123, 4.0], [6.245, 6.4], [6.345, 6.48], [9.034, 9.0], [9.384, 9.16], [10.271, 10.4], [10.471, 10.44], [10.969, 11.44], [11.269, 11.56], [12.322, 12.96], [12.522, 13.08], [14.127, 15.0], [14.427, 15.28], [15.492, 16.48], [15.612, 16.52], [17.504, 19.04], [17.854, 19.08], [18.749, 20.16], [18.969, 20.2], [20.558, 22.4], [20.908, 22.52], [21.999, 23.84], [22.219, 23.88], [22.909, 24.72], [24.2, 26.2]];const wp=t=>{for(let i=1;i<MAPA.length;i++)if(t<=MAPA[i][0]){const[a,b]=MAPA[i-1],[c,d]=MAPA[i];return b+(d-b)*(t-a)/(c-a)}return 26.2};window.draw=t0=>{const t=wp(t0);TX=[];g=L.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;let k=0;CENAS.forEach((c,i)=>{if(t>=c[0])k=i});const d=t-CENAS[k][0];CENAS[k][1](d);fala(t);
 if(k&&d<.22){const n=P(d,0,.22);for(let y=0;y<24;y++)for(let x=0;x<14;x++)if(rnd(x*31+y*17)>n)q(x*16,y*16,16,16,K.k);TX=TX.filter(z=>z[2]>268)}
 G.imageSmoothingEnabled=false;G.drawImage(L,0,0,1080,1920);G.textBaseline='middle';for(const[s,x,y,sz,c,o]of TX){G.font=`${sz}px PS`;G.textAlign=o.a||'center';const p=5;if(o.s){G.fillStyle=K.k;for(const[a,b]of[[-p,0],[p,0],[0,-p],[0,p],[p,p]])G.fillText(s,x*5+a,y*5+b)}else if(c!==K.k){G.fillStyle='rgba(26,28,44,.85)';G.fillText(s,x*5+p,y*5+p)}G.fillStyle=c;G.fillText(s,x*5,y*5)}
 G.fillStyle='rgba(10,10,30,.13)';for(let y=0;y<1920;y+=5)G.fillRect(0,y+4,1080,1)};
window.ready=document.fonts.load('40px PS');
