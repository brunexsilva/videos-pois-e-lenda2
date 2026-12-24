const mix=(a,b,u)=>{const p=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),x=p(a),y=p(b);return'#'+x.map((v,i)=>Math.round(lerp(v,y[i],u)).toString(16).padStart(2,'0')).join('')};
// Papai Noel original: base nos pes. o: cor, gordo 0..1, barba 0..1, linha (traco), mood, braco
function noel(x,y,s,o={}){at(x,y,o.r||0,s,()=>{const f=o.gordo??1,bb=o.barba??1,c=o.cor||K.red,e=o.linha?{e:K.ink,lw:6,s:4,y:2}:{},w=lerp(112,190,f),wh=K.white,sk=o.linha&&!o.pinta?K.white:K.skin;
 cut(rect(-92,-70,78,74),o.linha&&!o.pinta?K.white:K.ink,{seed:3,...e});cut(rect(14,-70,78,74),o.linha&&!o.pinta?K.white:K.ink,{seed:4,...e});
 if(o.atras)o.atras();
 cut(ell(0,-230,w,190,34),c,{seed:5,...e});cut(rect(-w*.86,-104,w*1.72,44),wh,{seed:6,...e,s:6});
 cut(rect(-26,-400,52,300),wh,{seed:7,...e,s:0});
 cut(rect(-w*.985,-250,w*1.97,46),o.linha&&!o.pinta?K.white:K.ink,{seed:8,...e,s:6});cut(rect(-40,-262,80,70),K.gold,{seed:9,s:5,...(o.linha?{e:K.ink,lw:5}:{})});cut(rect(-20,-245,40,36),o.linha&&!o.pinta?K.white:K.ink,{seed:2,s:0});
 if(o.bracos!==false)for(const q of[-1,1]){const h=o.mao&&q>0?o.mao:[q*(w+30),-190+Math.sin(T*3+q)*8];limb(q*w*.72,-335,h[0],h[1],q*(w+48),-280,62,o.linha&&!o.pinta?K.ink:c);if(o.linha&&!o.pinta)limb(q*w*.72,-335,h[0],h[1],q*(w+48),-280,50,K.white);cut(ell(h[0],h[1],38,38,16),o.linha&&!o.pinta?K.white:K.dgreen,{seed:3,s:8,...(o.linha?{e:K.ink,lw:5}:{})})}
 at(0,-476+wob(4,1.5),0,1,()=>{cut(ell(0,0,104,108),sk,{seed:6,...e});
  if(bb>0)at(0,24,0,bb,()=>{cut([[-108,-40],[-70,-14],[-30,-4],[0,-10],[30,-4],[70,-14],[108,-40],[112,40],[84,110],[46,140],[0,172],[-46,140],[-84,110],[-112,40]],wh,{seed:8,r:5,...e});},bb);
  cut([[-110,-46],[-86,-150],[20,-206],[132,-128],[112,-46]],c,{seed:4,...e});cut(rect(-122,-74,244,50),wh,{seed:6,s:8,...e});cut(ell(142,-116+wob(3,2),32,32,14),wh,{seed:7,s:8,...e});
  // rosto
  const bl=(T%2.9)<.12;for(const q of[-1,1]){g.fillStyle=K.ink;g.strokeStyle=K.ink;g.lineWidth=8;g.lineCap='round';g.beginPath();if(bl||o.mood==='happy'){g.arc(q*40,2,14,Math.PI*1.1,Math.PI*1.9);g.stroke()}else{g.arc(q*40+(o.mood==='side'?7:0),-2,11,0,7);g.fill()}}
  cut(ell(0,24,20,17,14),mix(K.skin,K.red,.35),{seed:2,s:3,y:2});
  if(bb>.5){cut([[0,40],[34,30],[76,44],[40,62],[0,52],[-40,62],[-76,44],[-34,30]],wh,{seed:9,s:5,y:3});g.fillStyle=K.dred;g.beginPath();o.mood==='sad'?g.ellipse(0,78,15,10,0,0,7):g.arc(0,66,20,0,Math.PI);g.fill()}
  else{g.lineWidth=8;g.beginPath();g.arc(0,54,20,.2,Math.PI-.2);g.stroke()}})})}
// garrafa generica, sem marca
function garrafa(x,y,s,r=0,o={}){at(x,y,r,s,()=>{const p=[[-30,-330],[30,-330],[30,-250],[62,-170],[56,-120],[70,-60],[62,0],[-62,0],[-70,-60],[-56,-120],[-62,-170],[-30,-250]];if(o.fantasma){g.save();g.setLineDash([22,16]);g.lineWidth=9;g.strokeStyle=K.cream;path(p);g.stroke();g.restore();txt('?',0,-105,130,K.cream);return}cut(p,'#4A2417',{seed:4,s:20});cut(rect(-34,-362,68,38),K.gold,{seed:6,s:6});cut([[-61,-165],[61,-165],[60,-85],[-60,-85]],K.cream,{seed:7,s:5,r:2});for(let i=0;i<5;i++){const u=(T*.6+i/5)%1;g.globalAlpha=.5*(1-u);g.fillStyle=K.cream;g.beginPath();g.arc(-26+i*13,-14-u*60,5,0,7);g.fill()}g.globalAlpha=1;g.fillStyle='rgba(255,255,255,.22)';g.fillRect(-46,-150,11,130)})}
function chao(c,y=1300){cut(rect(-20,y,1120,700),c,{seed:5})}
const SEG=[
[0,t=>{rays(540,900,K.green,'#28644F',t*.06);bunting(110);chao(K.dgreen);const u=back(P(t,0,.45));noel(400,lerp(1700,1310,u),1.28,{mood:t<1.9?'ok':'side',cor:mix('#B9A78A',K.red,P(t,1.9,.35))});
  const v=back(P(t,2.95,.35));if(v>.01)garrafa(850,1305,1.25*v,Math.sin(t*5)*.05);
  label('POR QUE VERMELHO?',540,370,98,{k:back(P(t,.5,.35)),r:-.03+wob(3,.004)});burst(400,900,t-1.95)}],
[3.92,t=>{const a=t+3.92;rays(540,900,K.red,'#AF2B2B',t*.1);balao(540,1010,1.32*back(P(t,.1,.35)),wob(1,.008));if(a>4.72){const v=P(a,4.72,.18);g.globalAlpha=cl(v*2);carimbo('LENDA!',540,480,-.1,lerp(2.6,1.42,ei(v)),590,142);g.globalAlpha=1;burst(540,480,a-4.9)}}],
[5.62,t=>{const a=t+5.62;bg('#C99A5B');for(let i=0;i<9;i++){g.fillStyle=i%2?'rgba(43,21,18,.05)':'rgba(255,240,210,.07)';g.fillRect(i*120,0,120,H)}
  chao('#6B3A22',1330);
  // cavalete e papel
  limb(300,1420,430,300,360,860,26,'#5A2F1A');limb(780,1420,650,300,720,860,26,'#5A2F1A');
  cut(rect(170,470,740,850),K.white,{seed:4,s:34,y:18,r:4});cut(rect(140,1310,800,40),'#7A4526',{seed:8});
  const gd=eo(P(a,10.35,.5)),bb=back(P(a,11.45,.35)),cr=eo(P(a,12.25,.55));
  g.save();path(rect(176,476,728,830));g.clip();const d=P(a,7.9,1.6);g.beginPath();g.rect(176,476,728,830*d);g.clip();noel(540,1290,1.1,{linha:1,pinta:cr>.05,cor:mix(K.white,K.red,cr),gordo:gd,barba:cl(bb,0,1.15),mood:cr>.5?'happy':'ok'});g.restore();
  // lapis
  if(a>7.7&&a<13.3){const k=a<9.6?[540+Math.sin(a*17)*210,520+d*720]:a<11.3?[720+Math.sin(a*15)*50,1010]:a<12.2?[560+Math.sin(a*17)*80,850]:[745+Math.sin(a*19)*70,1120+Math.cos(a*8)*110];at(k[0],k[1],.6,1.1,()=>{cut([[0,0],[-24,-56],[24,-56]],K.crumb,{seed:3,s:10});cut([[0,0],[-9,-20],[9,-20]],K.ink,{s:0});cut(rect(-24,-300,48,246),a>12.2?K.red:K.gold,{seed:5,s:14});cut(rect(-24,-340,48,42),K.crust,{seed:6,s:4})})}
  label('1881',540,330,190,{k:back(P(a,5.95,.35)),bg:K.dred,c:K.cream,r:-.03+wob(2,.003)});}],
[13.38,t=>{const a=t+13.38;rays(540,900,K.teal,'#387C82',-t*.08);chao(K.dred);
  noel(300,1310,1.02*back(P(t,.05,.35)),{mood:'side'});label('1881',300,560,96,{k:back(P(t,.1,.3)),bg:K.cream,c:K.red});
  garrafa(780,1300,1.55*back(P(a,13.65,.35)),Math.sin(t*4)*.03,{fantasma:1});
  if(a>14.66){const v=P(a,14.66,.18);carimbo('NEM EXISTIA!',540,370,-.06,lerp(2.2,1.1,ei(v)),850,112)}label('SÓ NASCEU EM 1886',735,700,50,{k:back(P(a,15.2,.3)),bg:K.gold,r:.03})}],
[16.12,t=>{const a=t+16.12;bg(K.dgreen);for(let i=0;i<8;i++)for(let j=0;j<13;j++){g.fillStyle='rgba(247,232,202,.07)';g.beginPath();g.arc(i*160+(j%2)*80,j*160,14,0,7);g.fill()}
  at(540,860,-.02+wob(4,.003),back(P(t,.05,.4)),()=>{cut(rect(-390,-520,780,1000),K.cream,{seed:4,r:5,s:36,y:18});cut(rect(-350,-480,700,740),K.gold,{seed:6,s:0});g.save();path(rect(-348,-478,696,736));g.clip();noel(-60,250,1.12,{mood:'happy',mao:[250,-330+Math.sin(T*6)*10],});garrafa(222,-60+Math.sin(T*6)*11,.62,.12);g.restore();txt('BEBA GELADO!',0,335,92,K.red);g.fillStyle='rgba(43,21,18,.2)';g.fillRect(-250,410,500,10);g.fillRect(-180,434,360,10)});
  label('1931',800,310,150,{k:back(P(a,18.2,.3)),bg:K.red,c:K.cream,r:.06})}],
[20.18,t=>{const a=t+20.18;rays(540,880,K.gold,'#EDB955',t*.12);at(540,900,Math.sin(t*1.2)*.08,back(P(t,.05,.4)),()=>{cut(ell(0,0,330,330,44),K.teal,{seed:4,s:36,y:18});g.save();path(ell(0,0,326,326,44));g.clip();const dx=(t*90)%760;for(const k of[-760,0])at(dx+k,0,0,1,()=>{cut([[-250,-190],[-90,-240],[-20,-140],[-90,-50],[-60,60],[-130,220],[-190,90],[-230,-40]],K.green,{seed:3,s:6});cut([[90,-210],[280,-240],[380,-120],[290,-30],[320,120],[210,230],[140,70],[60,-60]],K.green,{seed:8,s:6})});g.restore()});
  [[180,560],[880,520],[150,1130],[910,1160],[540,430]].forEach((p,i)=>{const k=back(P(a,20.5+i*.27,.3));if(k>.01)at(p[0],p[1],Math.sin(t*4+i)*.08,k,()=>{cut(rect(-105,-125,210,250),K.white,{seed:i+3,s:20,y:10});g.save();path(rect(-92,-112,184,224));g.clip();g.fillStyle=[K.dgreen,K.cream2,K.teal,K.gold,K.green][i];g.fillRect(-95,-115,190,230);noel(0,190,.52,{mood:'happy',bracos:false});g.restore()})})}],
[22.78,t=>{const a=t+22.78;bg('#7E3B22');for(let i=0;i<10;i++){g.fillStyle='rgba(255,220,160,.05)';g.fillRect(i*120,0,60,H)}chao('#4A2115',1330);
  cut(rect(170,420,740,930),'#5A2F1A',{seed:4,s:36});cut(rect(205,460,670,850),K.ink,{seed:5,s:0});
  // cabide e roupa
  g.strokeStyle=K.gold;g.lineWidth=16;g.beginPath();g.moveTo(210,540);g.lineTo(870,540);g.stroke();
  at(540,540,Math.sin(t*2.5)*.035,1,()=>{g.strokeStyle=K.cream;g.lineWidth=9;g.beginPath();g.moveTo(0,0);g.lineTo(0,50);g.stroke();cut([[-60,50],[60,50],[190,130],[250,380],[180,400],[150,250],[170,560],[-170,560],[-150,250],[-180,400],[-250,380],[-190,130]],K.red,{seed:6,s:20});cut(rect(-172,520,344,54),K.white,{seed:7,s:6});cut(rect(-26,60,52,470),K.white,{seed:8,s:4});cut(rect(-158,300,316,46),K.ink,{seed:9,s:5});cut(rect(-38,288,76,70),K.gold,{seed:3,s:4});for(const q of[-1,1])cut([[q*176,372],[q*256,352],[q*262,400],[q*182,420]],K.white,{seed:4,s:4});});
  cut([[430,1240],[450,1120],[540,1080],[640,1140],[650,1240]],K.red,{seed:3,s:14});cut(rect(410,1225,260,56),K.white,{seed:5,s:8});
  // teias
  g.strokeStyle='rgba(247,232,202,.55)';g.lineWidth=4;for(let i=0;i<4;i++){g.beginPath();g.moveTo(208,464);g.lineTo(208+150*Math.cos(i*.5),464+150*Math.sin(i*.5));g.stroke()}for(let k=1;k<4;k++){g.beginPath();for(let i=0;i<4;i++){const r=k*42;g.lineTo(208+r*Math.cos(i*.5),464+r*Math.sin(i*.5))}g.stroke()}
  // portas
  const o=io(P(a,23.95,.55)),w=Math.max(.06,1-o*.94);for(const q of[-1,1])at(540+q*335,460,0,1,()=>{cut([[0,0],[-q*335*w,0-(o*26)],[-q*335*w,850+o*26],[0,850]],'#8A4E2A',{seed:q+6,s:18});if(w>.3)cut(ell(-q*300*w,430,18,18,12),K.gold,{seed:3,s:6})},1);
  if(o>.3)for(let i=0;i<16;i++){const u=P(a,24.1+rnd(i)*.4,1.1);if(u>0&&u<1){g.globalAlpha=(1-u)*.6;cut(ell(540+(rnd(i+4)-.5)*(500+u*500),900+(rnd(i+8)-.5)*700-u*90,18+u*34,16+u*28,14),K.cream2,{seed:i,s:0})}}g.globalAlpha=1;
  label('DESDE O SÉCULO 19!',540,300,92,{k:back(P(a,25.1,.3)),bg:K.gold,c:K.dred,r:-.03});balao(905,1190,.52*back(P(a,25.55,.35)),.06)}]];
const FIM=27.5;
window.draw=(t,cap=true)=>{T=t;let k=0;SEG.forEach((q,i)=>{if(t>=q[0])k=i});g.setTransform(1,0,0,1,0,0);const one=i=>{const q=SEG[i],en=SEG[i+1]?.[0]??FIM,z=1+.02*(t-q[0])/(en-q[0]);g.save();g.translate(540,960);g.scale(z,z);g.translate(-540,-960);q[1](t-q[0]);g.restore()};
 const u=k?P(t,SEG[k][0],.3):1;if(u<1){one(k-1);const y=lerp(H+60,0,io(u)),e=[];for(let i=0;i<=22;i++)e.push([i*52-20,y-30-(i%2)*22-rnd(i+k)*18]);e.push([1130,H+40],[-40,H+40]);if(y<H+50){g.save();sh(40,-14,.55);path(e);g.fillStyle=K.white;g.fill();g.restore();g.save();path(e.map(([a,b],i)=>i<23?[a,b+16]:[a,b]));g.clip();g.translate(0,Math.max(0,y*.35));one(k);g.restore()}}else one(k);
 if(t>26.4){g.globalAlpha=P(t,26.4,.2);txt('Voz: elevenlabs.io',540,1500,46,K.cream);g.globalAlpha=1}g.drawImage(N,0,0);if(cap)caps(t)};
