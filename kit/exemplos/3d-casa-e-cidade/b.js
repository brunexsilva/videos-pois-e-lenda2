import {T,PI,TAU,cl,P,io,out,L,back,M,B,G} from './mundo.js';import * as K from './elenco.js';import {mundo} from './cidade.js';const {at}=K;
await document.fonts.load('700 60px FR');
const m=await K.motor('b'),{W,E,fala,p,sc,pis}=m,c=mundo(m),{ci,pf,sil,v1,v2,v3,v4,cp,pan,poe,deita,toca,NOI,QN,QD,IN}=c;
const mala=G(K.caixa(M('#ff5a3c',.5),1,.8,.35,.1),K.aro(M('#7a2a1a',.5),.16,.04,0,.45,0));sc.add(mala);
const lim=()=>{c.pt.visible=c.co.children[1].visible=c.co.children[2].visible=true;c.cas.forEach(h=>h.jan.color.set('#ffe58a'));c.cam.position.y=0;c.lim();mala.visible=false};
const cabecas=(vs,y,z,o)=>vs.forEach((v,i)=>{v.visible=true;at(v,(i-1)*.92,y-2*.66,z,-(i-1)*.12);v.scale.setScalar(.66);v.ato({susto:.8,...o(i)});v.children.forEach(k=>k.visible=k===v.cab)});
const fach=(sino=1)=>{NOI();c.fa.visible=true;if(sino){cp.visible=true;at(cp,1.42,1.95,.1)}else{c.fios.visible=true;c.co.visible=true;c.pt.visible=c.co.children[1].visible=c.co.children[2].visible=false;c.fios.position.set(1.42,1.95,.05)}};
const vapor=(x,y,z,t)=>c.vap.forEach((s,i)=>{const v=(t*.8+i/4)%1;s.visible=true;s.position.set(x+Math.sin(v*6+i)*.12+(i-1.5)*.12,y+v*.9,z);s.scale.setScalar(.04+.09*Math.sin(v*PI))});
const C=[
[0,(u,k,t)=>{IN();c.co.visible=true;c.big.visible=true;at(c.big,-.8,2.75,.6);c.big.scale.setScalar(1.7);const q=toca(c.big,t);c.verm.position.set(-1,2.6,2);c.verm.intensity=q*6;poe(v1,.62,Math.abs(Math.sin(t*20))*.04,1.2,-.3,{susto:1.3,boca:1.4,bE:[-2.5,.35],bD:[-2.5,-.35],cz:Math.sin(t*24)*.05});p.cam([.05,2.5,L(6.7,5.9,k)],[-.02,2.05,.8],40)}],
[W(0,3),(u,k,t)=>{NOI();c.rua.visible=c.plq.visible=true;at(c.plq,-.55,4.1,2.6,.08);c.plq.scale.setScalar(1.05);poe(v2,.95,0,3.6,-.35,{susto:.8,boca:.3,bE:[-.3,-.2],bD:[-2.2,.4],cy:-.4});p.cam([L(.5,.1,k),2.6,L(11.4,10.4,k)],[.05,2.9,2.5],40)}],
[W(0,7),(u,k,t)=>{fach();cp.scale.setScalar(1);toca(cp,t);c.verm.position.set(1.4,2,1.5);c.verm.intensity=3;p.cam([L(.6,1.2,k),2.1,L(5,2.6,io(k))],[L(.9,1.42,k),1.95,0],40)}],
[W(1,0),(u,k,t)=>{NOI();c.rua.visible=true;c.cas.forEach((h,i)=>{h.jan.emissiveIntensity=u>.35+Math.abs(i-3)*.3?.0:1.6;h.jan.color.set(u>.35+Math.abs(i-3)*.3?'#2a3570':'#ffe58a')});p.cam([L(-1.5,1.5,k),5,L(19,17.5,k)],[0,2.7,-2],46)}],
[W(1,7),(u,k,t)=>{QD();c.lz.intensity=12;c.cam.position.y=1.5;cabecas([v1,v2,v3],.45,1.25,i=>({cy:Math.sin(t*3+i*2)*.35,cz:Math.sin(t*22+i)*.04,pisca:((t+i*.7)%2.1)<.1,boca:.3}));p.cam([L(-.3,.3,k),1.3,L(6,5.4,k)],[0,1.1,.6],40)}],
[W(2,0),(u,k,t)=>{fach();toca(cp,t);sil.visible=true;at(sil,L(2.9,2.15,out(cl(u/.6))),0,1.0,-2.3);sil.ato({bE:[-1.5,0],bD:[-1.4,0]});p.cam([L(.3,.7,k),2.2,L(6.4,5.4,k)],[L(1,1.35,k),2.0,0],42)}],
[W(2,4),(u,k,t)=>{const x=-3+u*3.6;NOI(x);c.rua.visible=mala.visible=true;const r=Math.sin(t*17);poe(v4,x,Math.abs(r)*.22,3.6,PI/2-.55,{pe:r*1.2,susto:1,boca:1.4,bE:[-2.6,-.3],bD:[-1.2*r-.3,.2]});at(mala,x+.1,3.75+Math.abs(r)*.22,4.1,-.5);mala.rotation.z=r*.15;p.cam([x+.5,2.6,10.4],[x+.15,2.2,3],42)}],
[W(2,11),(u,k,t)=>{NOI();c.rua.visible=true;const r=Math.sin(t*5);poe(v4,0,0,3.5,0,{susto:.4,boca:.4,bE:[-.9,-.7],bD:[-.9,.7],cy:r*.25,cx:.25});p.cam([0,2.3,L(8.3,7.7,k)],[0,1.7,3.4],38)}],
[W(3,0),(u,k,t)=>{fach();toca(cp,t);c.verm.position.set(1.4,2,1.5);c.verm.intensity=3;p.cam([L(-1.2,.2,k),2.8,L(9.4,8,k)],[.1,2.1,0],42)}],
[W(3,7),(u,k,t)=>{QN();c.lz.intensity=10;deita({dorme:1,boca:.4+.4*Math.sin(t*4)});p.cam([L(.8,.3,k),4.6,L(3.6,3,k)],[0,1.75,-1.2],40)}],
[W(3,9),(u,k,t)=>{QN();c.lz.intensity=26;const v=back(cl(u/.25));deita({bravo:1.4,boca:.15,cy:Math.sin(t*30)*.03,bE:[-.9,.3],bD:[-.9,-.3]},v);p.cam([0,2.9,L(4.3,3.4,k)],[0,2.8,-1],40)}],
[W(4,0),(u,k,t)=>{QN();c.lz.intensity=20;deita({bravo:1.2,cx:.1,pisca:0},1);p.cam([-1.9,2.9,L(4,3.6,k)],[-.1,2.75,-1],38,.05)}],
[W(4,3),(u,k,t)=>{QN();c.lz.intensity=20;deita({bravo:1.6,susto:.2,bE:[-2.6,.5],bD:[-2.6,-.5]},1);p.cam([1.9,2.9,L(3.7,3.4,k)],[.1,2.75,-1],38,-.05)}],
[W(4,4),(u,k,t)=>{QN();c.lz.intensity=22;deita({bravo:2,boca:2,bE:[-2.9,-.4],bD:[-2.9,.4],cz:Math.sin(t*34)*.09},1);ci.position.y+=Math.abs(Math.sin(t*20))*.12;p.cam([Math.sin(t*40)*.05,2.8,L(3.6,2.9,k)],[0,2.85,-1],42)}],
[W(5,0),(u,k,t)=>{QD();const r=Math.sin(t*9);poe(ci,L(-.9,.3,k)+1.6,Math.abs(r)*.08,1.7,.15,{pe:r*.5,bravo:1.4,bE:[r*.5,-.15],bD:[-r*.5,.15]});p.cam([1.2,2.4,L(7,6.4,k)],[1.25,1.85,1],40)}],
[W(5,8),(u,k,t)=>{QD();ci.chin.visible=true;poe(ci,0,0,2,0,{bravo:1.5,boca:.2,bE:[0,-.3],bD:[-2.85,.25+Math.sin(t*12)*.06]});ci.chin.rotation.x=PI;ci.chin.position.y=-1.05;ci.chin.scale.setScalar(1.3);p.cam([.2,1.7,L(6.6,5.6,k)],[.2,2.75,1.6],44)}],
[W(6,0),(u,k,t)=>{IN();c.co.visible=true;ci.chin.visible=true;const r=Math.sin(t*10);poe(ci,-.15,Math.abs(r)*.08,L(4.2,2,k),PI-.35,{pe:r*.5,bravo:1,bE:[r*.5,-.15],bD:[-2.9,.75]});ci.chin.rotation.x=PI;ci.chin.position.y=-1;p.cam([1.0,2.9,L(8.6,7.4,k)],[0,1.9,.6],42)}],
[W(6,4),(u,k,t)=>{fach(0);c.pf2.folha.rotation.y=1.9*back(cl(u/.22));ci.chin.visible=true;poe(ci,0,0,L(-1.2,.55,out(cl(u/.35))),0,{bravo:1.5,boca:1.6,bE:[-1.2,-.4],bD:[-2.8,.3]});ci.chin.rotation.x=PI;ci.chin.position.y=-1;p.cam([.1,2.4,L(7.6,6.9,k)],[.1,2.1,.2],42)}],
[W(6,7),(u,k,t)=>{fach(0);c.pf2.folha.rotation.y=1.9;poe(ci,0,0,.8,Math.sin(u*4.2)*.7,{susto:.5,bE:[0,-.25],bD:[0,.2],cy:Math.sin(u*4.2)*.3});ci.chin.visible=true;p.cam([L(-.4,.3,k),2.5,L(5.6,5,k)],[.1,2.3,.6],40)}],
[W(7,0),(u,k,t)=>{fach(0);c.pf2.folha.rotation.y=1.9;pan.visible=true;at(pan,0,.02,1.2,-.35+k*.25);pan.scale.setScalar(1.5);vapor(0,.9,1.2,t);p.cam([L(.3,0,k),L(1.8,1.5,k),L(5.2,4.1,k)],[0,.55,1],40)}],
[W(7,7),(u,k,t)=>{fach(0);c.pf2.folha.rotation.y=1.9;pan.visible=true;poe(ci,-.62,0,2.1,.25,{susto:.2,feliz:1,boca:.3,bE:[-1.35,.35],bD:[-1.35,-.35],cx:.12});at(pan,-.35,1.32,3.05,-.3+Math.sin(t*2)*.2);pan.scale.setScalar(1);vapor(-.35,2,3,t);sil.visible=true;const s=io(cl((u-.1)/1.1));at(sil,L(1.9,.25,s),Math.abs(Math.sin(t*9))*.07,L(.9,-1.5,s),PI+.7);sil.ato({pe:Math.sin(t*9)*.6,bE:[-1.4,0],bD:[-1.4,0]});p.cam([.2,2.5,L(7.6,7.1,k)],[0,1.95,1],42)}],
[W(8,0),(u,k,t)=>{fach(0);c.pf2.folha.rotation.y=1.9;poe(ci,0,Math.abs(Math.sin(t*14))*.05,1,0,{dorme:1,feliz:1,boca:1.8,bE:[-1,.5],bD:[-1,-.5],cx:-.2});p.cam([0,2.4,L(5,4.7,k)],[0,2.3,.8],40)}],
[W(8,2),(u,k,t)=>{IN();c.co.visible=true;c.pt.folha.rotation.y=-1.2*(1-io(cl(u/.35)));const v=Math.sin(u*9);poe(ci,.15,0,1.2,2.6,{feliz:1,bE:[-1.4,0],bD:[-1.5,.1*v],cy:-.6});p.cam([L(1.6,1.3,k),2.5,L(6.6,6,k)],[.1,1.9,.4],42)}],
[W(8,6),(u,k,t)=>{QN();c.lz.intensity=u<.7?18:3;deita({feliz:1,dorme:u>.45,boca:.1});p.cam([L(.4,.2,k),4.5,L(3.8,3.2,k)],[0,1.75,-1.2],40)}],
[E(8)+.38,(u,k,t)=>{QN();c.verm.position.set(-2.4,2.4,.6);c.verm.intensity=26*(.5+.5*Math.sin(t*16));deita({susto:1.6,boca:.05});p.cam([0,4.1,L(2.2,1.7,k)],[0,1.8,-1.35],40)}],
[W(9,0),(u,k,t)=>{QN();const q=.5+.5*Math.sin(t*14);c.verm.position.set(-2.6,2.4,1);c.verm.intensity=10+24*q;deita({susto:1.3,boca:.5,bE:[-1.7,.45],bD:[-1.7,-.45],cy:Math.sin(t*2.2)*.5,cz:Math.sin(t*26)*.03},1);p.cam([.2,2.8,L(4.6,3.9,k)],[0,2.65,-1],40)}],
[W(10,0),(u,k,t)=>{QN();c.lz.intensity=0;const v=io(cl(u/1.5));sil.visible=cp.visible=true;at(sil,-2.05,0,-1.7,.4);sil.ato({bE:[-1.4,.1],bD:[-1.5,-.35]});at(cp,-1.45,1.75,-.8,.35);const q=toca(cp,t);c.verm.position.set(-1.2,2.6,.6);c.verm.intensity=8+20*q;deita({susto:1.5,boca:.3,bE:[-1.6,.4],bD:[-1.6,-.4],cy:-.1-.75*cl((u-1.3)/.3)},1);ci.position.x=.5;p.cam([L(1.2,-.3,v),3,L(3.6,7.2,v)],[L(.5,-.72,v),2.3,-1.1],42)}]];

m.roda(C,(t,g)=>{const X=(s,a,z,...r)=>{if(t>=a&&t<z)m.grito(s,...r,t,t-a+.02)};
 if(t<W(0,3)){m.etiqueta('NESSA CIDADE','3 DA MANHÃ','#9fd4ff',9);m.grito('DING DONG!',540,470,120,'#ff6a4a',t,1)}
 X('?',W(2,1),W(2,4),300,560,360,'#ffe14a');
 X('DING DONG!',W(3,0),W(3,7),540,330,150,'#ff6a4a');
 if(t>=W(4,0)&&t<W(5,0)){const n=t<W(4,3)?1:t<W(4,4)?2:Math.min(20,3+Math.floor((t-W(4,4))/.035));m.etiqueta('A CAMPAINHA TOCOU',n+(n==1?' VEZ':' VEZES'),'#ff6a4a',9)}
 X('TCHARAM!',W(5,8),W(6,0),540,330,130,'#ffe14a');
 X('DING DONG!',E(8)+.38,W(9,0),540,360,165,'#ff4a3a');X('DING DONG!',E(10)-.1,99,540,420,165,'#ff4a3a')},lim);
