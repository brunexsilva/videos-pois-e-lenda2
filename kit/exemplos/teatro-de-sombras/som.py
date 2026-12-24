import json,numpy as np,soundfile as sf
sr=44100;T=json.load(open("tempos.json"));S=[a for a,b in T];E=[b for a,b in T];D=round(E[8]+1.5,2);N=int((D+3)*sr)
mu=np.zeros(N);fx=np.zeros(N);rg=np.random.default_rng(3)
def add(b,x,t,v):
    i=int(t*sr);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*v
t_=lambda d:np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def cx(m,d=1.4):t=t_(d);f=hz(m);return(np.sin(TA*f*t)*np.exp(-t*3.2)+.45*np.sin(TA*4*f*t)*np.exp(-t*9)+.2*np.sin(TA*6.27*f*t)*np.exp(-t*22))*np.minimum(1,t*900)
TA=2*np.pi
def piz(m,d=.5):t=t_(d);f=hz(m);return sum(np.sin(TA*f*k*t)/k**1.5*np.exp(-t*(6+3*k)) for k in range(1,8))*np.minimum(1,t*500)
def cla(m,d):t=t_(d+.06);f=hz(m);e=np.minimum(1,t*30)*np.minimum(1,np.maximum(0,(d+.06-t)*18));v=1+.004*np.sin(TA*5.2*t);return sum(np.sin(TA*f*k*t*1+.02*k*np.sin(TA*5.2*t))/k**1.1 for k in(1,3,5,7))*e
def rui(d,a,b):
    x=rg.standard_normal(int(d*sr));X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);X[(f<a)|(f>b)]=0;x=np.fft.irfft(X,len(x));return x/abs(x).max()
def guizo():t=t_(.22);x=sum(np.sin(TA*f*t+rg.random()*6) for f in(5200,6100,7350,8420,9700))/5;return(x*.7+rui(.22,5000,12000)[:len(t)]*.5)*np.exp(-t*20)
G=guizo()
# melodia (dominio publico): (nota,tempo,duracao) em batidas
def seq(l):
    o=[];b=0
    for m,d in l:o.append((m,b,d));b+=d
    return o
A=seq([(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4)])
B=seq([(65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(67,1),(67,1),(65,1),(62,1),(60,4)])
V=seq([(55,1),(64,1),(62,1),(60,1),(55,3),(55,.5),(55,.5),(55,1),(64,1),(62,1),(60,1),(57,4)])
AC=[48,48,48,48];BC=[53,48,55,48];VC=[48,48,48,53]
def toca(l,ac,t0,bpm,inst,oit=12,tr=0,v=.3,ate=1e9,bx=.34,gz=0,tro=0,menor=0):
    q=60/bpm
    for m,b,d in l:
        t=t0+b*q
        if t>=ate:break
        if menor and m%12 in(4,9):m-=1
        for i in inst:
            if i=='c':add(mu,cx(m+oit+tr),t,v)
            if i=='p':add(mu,piz(m+tr+(12 if m<60 else 0)),t,v*.9)
            if i=='k':add(mu,cla(m+tr,d*q*.85),t,v*.4)
    for i,r in enumerate(ac):
        for b in range(4):
            t=t0+(i*4+b)*q
            if t>=ate:break
            if b%2==0:add(mu,piz(r+tr-(0 if b==0 else 5),.6),t,bx*1.5)
            else:
                for z in(4-(menor),7,12):add(mu,piz(r+tr+z+12,.25),t,bx*.4)
            if gz:
                add(mu,G,t,gz);add(mu,G,t+q/2,gz*.55)
            if tro:
                for z,vv in((0,1),(.33,.6),(.66,.8)):add(fx,rui(.05,500,2200)*np.exp(-t_(.05)*90)[:int(.05*sr)],t+z*q,tro*vv)
toca(A,AC,.15,60/( (S[2]-.15)/18),'c',v=.26,ate=S[2]-.1)
# que nada: nota torta
for k,m in enumerate((64,63,59)):add(mu,cla(m,.22),S[2]+.05+k*.2,.18)
q4=60/((S[4]-S[3])/16);toca(V,VC,S[3],q4,'k',v=.36,tr=0,bx=.32,ate=S[4]-.15)
toca(A,AC,S[4]-.05,60/((S[5]-S[4])/8),'p',v=.3,menor=1,bx=.26,ate=S[5]-.12)
qd=S[6]+.42;toca(A+[(m,b+16,d) for m,b,d in B],AC+BC,S[5]-.05,230,'ck',v=.24,ate=qd,gz=.13,tro=.5,bx=.3)
toca(A,AC,S[7]-.25,60/((S[8]-S[7]+.2)/8),'c',v=.3,bx=.2,oit=12,ate=S[8]-.1)
bp=60/((D-.55-S[8]+.05)/12)*1;toca([x for x in B if x[1]>=0],BC,S[8]-.05,60/((D-.75-S[8])/12),'ck',v=.28,gz=.12,tro=.25,ate=D-.7)
for m in(60,64,67,72,76):add(mu,cx(m+12,2.2),D-.72,.16)
add(mu,piz(36,.9),D-.72,.5)
# efeitos
def des(a,b,d):t=t_(d);f=a*(b/a)**(t/d);return np.sin(TA*np.cumsum(f)/sr)*np.minimum(1,t*60)*np.minimum(1,(d-t)*30)
cort=rui(.8,300,2500)*np.sin(np.pi*np.arange(int(.8*sr))/(.8*sr))
add(fx,cort,0,.3);add(fx,cort,D-.9,.3)
plim=lambda t,v=.3:[add(fx,cx(m,1.2),t+i*.05,v) for i,m in enumerate((88,93,100))]
plim(.45,.2)
for i in range(5):add(fx,G,S[0]+.2+i*.11,.35)
tum=lambda d=.3:np.sin(TA*90*t_(d)*np.exp(-t_(d)*3))*np.exp(-t_(d)*14)
for k in range(4):add(fx,tum(),S[1]+.12+k*.14,.55)
add(fx,des(900,160,.55),S[2]+.2,.16);add(fx,tum(.5),S[2]+.8,.7)
add(fx,rui(.3,400,5000)*np.exp(-t_(.3)*12),S[3]-.1,.3)
add(fx,rui(.7,200,1500)*np.sin(np.pi*t_(.7)/.7),S[3]+1.55,.28)
add(fx,tum(.5),S[3]+2.2,.6);plim(S[3]+2.7,.16);add(fx,tum(),S[3]+3.6,.6)
add(fx,rui(.3,1500,8000)*np.exp(-t_(.3)*10),S[4]-.1,.28)
add(fx,tum(.4),S[4]+1.15,1.0);add(fx,rui(.12,300,3000)*np.exp(-t_(.12)*40),S[4]+1.15,.5)
for i in range(3):add(fx,des(500,900,.09),S[5]+1.4+i*.17,.12)
add(fx,des(500,1500,.32),qd,.17);add(fx,des(1500,260,.36),qd+.32,.17)
add(fx,tum(.5),qd+.66,1.1);add(fx,rui(.7,300,6000)*np.exp(-t_(.7)*7),qd+.64,.6)
for i in range(6):add(fx,G,qd+.7+i*.07,.3*(1-i/7))
plim(S[7]+1.4,.3);add(fx,rui(1.1,500,4000)*np.sin(np.pi*t_(1.1)/1.1),S[8]-.1,.16)
# aplausos do teatro
for i in range(150):
    t=E[8]+.15+rg.random()*1.6
    if t<D-.1:add(fx,rui(.03,900,4000)*np.exp(-t_(.03)*120),t,.16*min(1,(t-E[8])*1.6))
def sala(x):
    y=x.copy()
    for d,v in((.031,.22),(.047,.17),(.071,.12),(.113,.08)):k=int(d*sr);y[k:]+=x[:-k]*v
    return y
n=int(D*sr);f=np.minimum(1,np.arange(n)[::-1]/(.35*sr))
for x,o in((mu,"trilha"),(fx,"efeitos")):x=sala(x)[:n]*f;sf.write(o+".wav",x/abs(x).max()*.85,sr)
open("D","w").write(str(D));print(D)
