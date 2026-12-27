import {T,PI,TAU,R,M,mesh,G,S,RB,cap,pato,amigo,gente,globo,estrelas,palco,contorno} from './mundo.js';
const C=document.getElementById('c'),g=C.getContext('2d');
// mascote original: bolinha roxa de queixo caído
function mascote(){const c=M('#8a4dff',.35,{cc:.8,em:'#6a2be0',ei:.25}),w=M('#fff',.2,{em:'#fff',ei:.12}),e=M('#15131c',.12),k=new T.Group();k.add(S(c,0,0,0,[1.5,1.62,1.35]));
 for(const s of[-1,1]){const o=G(S(w,0,0,0,[.56,.64,.36]),S(e,-s*.08,0,.27,[.25,.29,.14]),S(M('#fff',.1,{em:'#fff'}),-s*.08+.1,.14,.4,.09));o.position.set(s*.56,.5,1.08);o.rotation.y=s*.3;k.add(o);const b=mesh(cap(.09,.52),M('#3a1a80',.5),s*.66,1.36,1.02);b.rotation.set(-.25,0,PI/2-s*.28);k.add(b);const m=S(c,s*1.45,-.35,.62,[.34,.34,.34]);k.add(m)}
 k.add(S(M('#3b0d2e',.6),0,-.62,1.13,[.56,.62,.3]),S(M('#ff5f7a',.5,{em:'#ff3f60',ei:.2}),0,-.95,1.27,[.36,.25,.18]),mesh(RB(.62,.2,.14,.06),w,0,-.17,1.36));
 for(const s of[-1,1])k.add(S(M('#ff8ad0',.7),s*1.05,-.2,1.03,[.2,.13,.09]));for(let i=0;i<3;i++){const f=mesh(cap(.1,.5),c,(i-1)*.22,1.85+(i==1?.12:0),0);f.rotation.z=-(i-1)*.5;k.add(f)}return k}
function foto(){C.width=C.height=1000;const p=palco(1000,1000,1),k=mascote();p.luz('#ffc814','#ff9a1f',{pos:[4,7,8],si:3.1,ai:2,fog:[50,90]});p.s.add(k);k.rotation.y=-.08;p.cam([0,.1,8.2],[0,.02,0],34);
 g.fillStyle='#ffc814';g.fillRect(0,0,1000,1000);const f=p.render();g.drawImage(f,0,0,1000,1000)}
function capa(){C.width=2560;C.height=1440;const p=palco(2560,1440,1);p.luz('#2b1b6b','#6a35c9',{pos:[4,8,9],si:3,ai:1.9,fog:[60,120],box:12});p.cam([0,0,20],[0,0,0],38);
 const m=mascote();m.position.set(-5.05,.0,0);m.scale.setScalar(.88);m.position.y=-.1;m.rotation.y=.28;p.s.add(m);
 const d=pato();d.scale.setScalar(1.35);d.position.set(-10.1,-1.7,-1);d.rotation.y=.6;d.pose({boca:1,susto:1,asa:.8});p.s.add(d);
 const h=gente({roupa:'#ff7a2f',gorro:'#2f9df0'});h.scale.setScalar(1.05);h.position.set(9.9,-2.6,-1);h.rotation.y=-.5;h.pose({susto:1,boca:1});h.br.forEach((a,i)=>a.rotation.z=(i?1:-1)*2.5);p.s.add(h);
 const gl=globo(2);gl.position.set(10.6,4.9,-6);gl.rotation.set(.3,2.3,0);p.s.add(gl);const s1=amigo(3);s1.position.set(-9.6,4.2,-5);s1.scale.setScalar(1.2);s1.rotation.set(.3,.5,.3);p.s.add(s1);const s2=amigo(1);s2.position.set(0,-6.1,-2);s2.scale.setScalar(1.1);s2.rotation.y=.1;p.s.add(s2);const st=estrelas();st.children.forEach(q=>{q.position.setLength(20);q.position.z=-12-Math.abs(q.position.z)*.3;q.scale.multiplyScalar(1.6)});p.s.add(st);
 g.drawImage(p.render(),0,0);
 const tx=(s,x,y,z,c,r)=>{g.save();g.translate(x,y);g.rotate(r);contorno(g,s,0,0,z,c,z*.24);g.restore()};
 tx('PIOR QUE É',1475,636,140,'#ffffff',-.02);g.save();g.translate(1475,772);g.rotate(-.02);g.fillStyle='#ffd21f';g.strokeStyle='#1a1330';g.lineWidth=16;g.beginPath();g.roundRect(-455,-78,910,152,40);g.stroke();g.fill();g.font='700 146px FR';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#1a1330';g.fillText('VERDADE',0,6);g.restore();contorno(g,'Histórias reais que parecem mentira',1475,888,46,'#ffffff',14)}
window.ready=(async()=>{await document.fonts.load('700 60px FR');await document.fonts.ready})();window.draw=t=>t<1?foto():capa();window.OK=1;
