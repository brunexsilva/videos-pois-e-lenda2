// arte do perfil Exagerei 3D
import {T,PI,TAU,L,R,M,mesh,G,S,B,K,F,at,cria,voce,pai,tio,tia,cao,pinguim} from './cena.js';
const X=await cria('s1'),{p,Q,add,pessoa}=X;const MODO=new URLSearchParams(location.search).get('m')||'foto';
const eu=pessoa(voce('#ff3b3b','#2f6fe0')),PA=pessoa(pai()),MA=pessoa(F.mae()),AV=pessoa(F.avo()),TI=pessoa(tio()),TA=pessoa(tia()),AD=pessoa(F.adilson()),pg=add(pinguim()),dg=add(cao());
const raios=add(new T.Group());for(let i=0;i<20;i++){const s=new T.Shape();s.moveTo(0,0);s.lineTo(-3.2,40);s.lineTo(3.2,40);const q=new T.Mesh(new T.ShapeGeometry(s),new T.MeshBasicMaterial({color:i%2?'#ffd21f':'#ffb400',side:2}));q.rotation.z=i/20*TAU;q.position.z=-(i%2)*.02;raios.add(q)}
const chao=add(mesh(new T.PlaneGeometry(200,60),M('#ff8a1f',.9,{cc:0}),0,0,0));chao.rotation.x=-PI/2;
const ex=add(G());for(const s of[-1,1]){const g=G(mesh(new T.CylinderGeometry(.34,.2,1.5,28),M('#ff2f4a',.25,{cc:1}),0,.95,0),S(M('#ff2f4a',.25,{cc:1}),0,-.1,0,.27));g.position.set(s*1.55,4.1,-.3);g.rotation.z=-s*.28;ex.add(g)}
window.FOTO=(w,h)=>{p.r.setSize(w,h,false);p.c.aspect=w/h;POSE();p.c.updateProjectionMatrix();return p.render().toDataURL('image/png')};
window.POSE=()=>{X.lim();raios.visible=true;
 if(MODO=='foto'){p.luz('#ffb400','#ffd21f',{sc:'#fff4d8',si:3.2,ai:2,fog:[60,160],pos:[3,9,10],box:7});raios.position.set(0,2.8,-4);ex.visible=true;Q(eu,0,.05,0,0,{susto:1,boca:1.7,bE:[-2.45,.42],bD:[-2.45,-.42],cz:.05});ex.children.forEach((g,i)=>{g.scale.setScalar(.56);g.position.set((i?1:-1)*1.07,2.95,.1);g.rotation.z=(i?-1:1)*.2});p.cam([0,2.75,3.75],[0,2.66,0],46)}
 else{p.luz('#ffb400','#ffd21f',{sc:'#fff4d8',si:3.2,ai:2,fog:[60,160],pos:[3,12,14],box:18});raios.position.set(0,4,-14);chao.visible=true;const A=[[AD,-7.6,-.2],[PA,-5.85,.2],[eu,-4.05,.6],[MA,4.05,.6],[AV,5.85,.2],[TI,7.6,-.2]];A.forEach(([h,x,z],i)=>Q(h,x,0,z,-x*.03,{susto:h==eu?1:.4,feliz:h==eu?0:1,boca:h==eu?1.5:.8,bE:i%2?[-2.6,-.4]:[-.5,-.5],bD:i%2?[-.6,.5]:[-2.7,.4],cz:(i%2?1:-1)*.08}));pg.visible=true;at(pg,1.25,0,2.2,-.15);pg.scale.setScalar(.8);dg.visible=true;at(dg,-1.2,0,2.4,.2);p.cam([0,3.2,18.5],[0,2.5,0],30)}
};
X.roda([[0,()=>POSE()]],()=>{},()=>X.lim());
