# python3 som.py a|b|c  -> trilha.wav e efeitos.wav na pasta
import sys,json,numpy as np,soundfile as sf
d=sys.argv[1];sr=44100;T=json.load(open(d+"/tempos.json"));PL=json.load(open(d+"/pal.json"));W=lambda s,i=0:PL[s][i][1];s=[a for a,b in T];e=[b for a,b in T];D=round(e[-1]+(.95 if d=="a" else .9),2);N=int((D+3)*sr);mu=np.zeros(N);fx=np.zeros(N);rg=np.random.default_rng(5);PI2=2*np.pi
def add(b,x,t,v):
    i=max(0,int(t*sr));x=x[:max(0,N-i)];b[i:i+len(x)]+=x*v
t_=lambda q:np.arange(int(q*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def ru(q,a,b):
    n=int(q*sr);X=np.fft.rfft(rg.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);X[(f<a)|(f>b)]=0;x=np.fft.irfft(X,n);return x/(abs(x).max()+1e-9)
def mar(m,q=.5):t=t_(q);f=hz(m);return(np.sin(PI2*f*t)*np.exp(-t*8)+.35*np.sin(PI2*4*f*t)*np.exp(-t*24))*np.minimum(1,t*900)
def piz(m,q=.45):t=t_(q);f=hz(m);return sum(np.sin(PI2*f*k*t)/k**1.4*np.exp(-t*(7+3*k)) for k in range(1,8))*np.minimum(1,t*600)
def aco(m,q):t=t_(q);f=hz(m)*(1+.003*np.sin(PI2*5.5*t));en=np.minimum(1,t*14)*np.minimum(1,(q-t)*12);ph=PI2*np.cumsum(f)/sr;return sum((np.sin(k*ph)+np.sin(k*ph*1.004))/k**1.2 for k in(1,2,3,4,6))*en
def tub(m,q=.32):t=t_(q);f=hz(m);return sum(np.sin(PI2*f*k*t)/k**1.5 for k in(1,2,3,4))*np.minimum(1,t*60)*np.exp(-t*5)
def cel(m,q=1.5):t=t_(q);f=hz(m);return(np.sin(PI2*f*t)*np.exp(-t*3)+.4*np.sin(PI2*3*f*t)*np.exp(-t*8)+.2*np.sin(PI2*5.4*f*t)*np.exp(-t*15))*np.minimum(1,t*900)
def pad(m,q):t=t_(q);f=hz(m);return sum(np.sin(PI2*f*c*t+k) for k,c in enumerate((1,1.003,.997,2.001)))*np.minimum(1,t*1.4)*np.minimum(1,(q-t)*2.5)
tum=lambda q=.35,f=95:np.sin(PI2*f*t_(q)*np.exp(-t_(q)*3))*np.exp(-t_(q)*12)
cx=lambda:ru(.13,900,8000)*np.exp(-t_(.13)*32);ch=lambda:ru(.05,6000,14000)*np.exp(-t_(.05)*70)
def des(a,b,q):t=t_(q);return np.sin(PI2*np.cumsum(a*(b/a)**(t/q))/sr)*np.minimum(1,t*80)*np.minimum(1,(q-t)*30)
def spl(q=.9):return ru(q,250,7000)*np.exp(-t_(q)*6)+.6*ru(q,80,400)*np.exp(-t_(q)*5)
def whoosh(q=.45):return ru(q,400,5000)*np.sin(np.pi*t_(q)/q)**2
def qua(v=1):t=t_(.17);f=420*(1-.35*t/.17);ph=PI2*np.cumsum(f)/sr;return np.tanh(3*np.sin(ph)+2*np.sin(2*ph))*np.sin(np.pi*t/.17)**.6
AC={"Am":(57,60,64),"Dm":(50,53,57),"E":(52,56,59),"F":(53,57,60),"C":(48,52,55),"G":(55,59,62),"Em":(52,55,59),"Bb":(58,62,65)}
def banda(a,b,bpm,seq,modo,mel=None,v=1):
    q=60/bpm;i=0
    while a+i*q<b-.05:
        t=a+i*q;c=AC[seq[(i//4)%len(seq)]];k=i%4
        if modo=="polca":
            if k%2==0:add(mu,tub(c[0]-24+(7 if k==2 else 0)+(12 if c[0]<53 else 0)),t,.5*v);add(fx,tum(),t,.2*v)
            else:
                for n in c:add(mu,aco(n,q*.42),t,.06*v)
                add(mu,cx(),t,.12*v)
            for j in(0,.5):add(mu,ch(),t+j*q,.08*v)
        if modo=="tensa":
            add(mu,tub(c[0]-24,.3),t,.5*v)
            for j,n in enumerate((c[0],c[1],c[2],c[1])):add(mu,piz(n+12,.2),t+j*q/4,.16*v)
            if k==0:add(mu,tum(.6,70),t,.7*v)
        if modo=="furtiva":
            if k%2==0:add(mu,piz(c[0]),t,.32*v)
            else:add(mu,piz(c[1]+12,.2),t+q/2,.2*v)
        if modo=="aberta":
            if k==0:
                for n in c:add(mu,pad(n,min(4*q,b-t)),t,.07*v)
            add(mu,cel(c[(i*2)%3]+12+12*(k==3)),t,.13*v)
        if modo=="alegre":
            for j,n in enumerate((c[0]+12,c[2]+12,c[1]+12,c[2]+12)):add(mu,mar(n),t+j*q/4*(1 if j%2==0 else 1.1),.2*v)
            if k%2==0:add(mu,tub(c[0]-12),t,.42*v);add(mu,tum(),t,.3*v)
            else:add(mu,cx(),t,.16*v)
        if modo=="funk":
            for j in range(4):
                st=k*4+j;tt=t+j*q/4;b2=(i//4)%2
                if st in(0,8,11):add(mu,tum(.42,58),tt,1.05*v)
                if st in(3,6,12)or(b2 and st==14):add(mu,cx()+.5*np.pad(ru(.09,1500,6000)*np.exp(-t_(.09)*30),(0,len(cx())-len(t_(.09)))),tt,.34*v)
                if st in(3,6,10,13):add(mu,des(330 if st%2 else 250,150,.13),tt,.34*v)
                if j%2==0:add(mu,ch(),tt,.1*v)
                m={0:12,3:12,6:15,10:19,12:17}if not b2 else{0:15,3:15,6:12,10:10,12:12,14:7}
                if st in m:add(mu,cel(c[0]+m[st]+(12 if c[0]<56 else 0),.35),tt,.24*v)
            if k in(0,2):add(mu,tub(c[0]-24+(12 if c[0]<53 else 0),.3),t,.55*v)
        i+=1
    if mel:
        t=a
        for m,l in mel*4:
            if t>=b-.1:break
            if m:add(mu,(mar if modo in("alegre","polca") else cel)(m,.6 if modo in("alegre","polca") else 1.5),t,.24*v)
            t+=l*q
M1=[(76,.5),(72,.5),(69,1),(74,.5),(72,.5),(71,1),(69,.5),(71,.5),(72,.5),(74,.5),(76,2)];M2=[(72,.5),(76,.5),(79,1),(77,.5),(76,.5),(74,1),(72,.5),(74,.5),(76,.5),(72,.5),(79,2)]
MA=[(69,.5),(72,.5),(71,.5),(68,.5),(69,1),(0,1),(69,.5),(72,.5),(74,.5),(75,.5),(76,1),(0,1)]
def clar(m,q):t=t_(q);f=hz(m)*(1+.004*np.sin(PI2*5*t));ph=PI2*np.cumsum(f)/sr;return sum(np.sin(k*ph)/k**1.1 for k in(1,3,5,7))*np.minimum(1,t*25)*np.minimum(1,(q-t)*15)
def lin(a,b,bpm,mel,v=.13,o=0):
    q=60/bpm;t=a
    while t<b-.1:
        for m,l in mel:
            if t>=b-.1:break
            if m:add(mu,clar(m+o,min(l*q*.85,b-t)),t,v)
            t+=l*q
def bols(t0,q,v=.12):
    for i in range(int(q*13)):add(fx,des(260+rg.random()*380,700+rg.random()*700,.07),t0+i/13+rg.random()*.05,v)
def got(t0,v=.16):add(fx,des(1500,700,.05),t0,v);add(fx,des(900,1500,.06),t0+.05,v*.7)

def ding(t0,v=.55):add(fx,cel(88,1.2),t0,v);add(fx,cel(84,1.6),t0+.28,v)
def toc(t0,v=1.):add(fx,ru(.09,120,1400)*np.exp(-t_(.09)*45),t0,v);add(fx,tum(.14,170),t0,v)
def boing(t0,v=.5):t=t_(.7);add(fx,np.sin(PI2*np.cumsum(170+260*np.exp(-t*3)*(1+.5*np.sin(PI2*11*t)))/sr)*np.exp(-t*4)*np.minimum(1,t*200),t0,v)
def tada(t0,v=.3):
    for n in(60,64,67,72):add(fx,aco(n,.75),t0,v*.35)
def fim(t0):add(mu,mar(69,.7),t0,.5);add(mu,mar(57,.7),t0,.5);add(fx,tub(33,.6),t0,.6)
def passo(a,b,q=.2,v=.35):
    t0=a
    while t0<b:add(fx,tum(.1,140),t0,v);t0+=q
def motor(a,b,v=.3):t=t_(b-a);add(fx,np.tanh(3*np.sin(PI2*np.cumsum(62+10*np.sin(PI2*.8*t))/sr))*(.7+.3*np.sin(PI2*13*t))*np.minimum(1,t*4)*np.minimum(1,(b-a-t)*4),a,v)
def ronco(t0,v=.35):t=t_(.8);add(fx,ru(.8,70,500)*np.sin(np.pi*t/.8)**2*(.5+.5*np.sign(np.sin(PI2*24*t))),t0,v);add(fx,des(500,900,.3),t0+.85,v*.25)
def bat(t0,v=1.2):add(fx,tum(.35,75),t0,v);add(fx,ru(.1,300,5000)*np.exp(-t_(.1)*40),t0,v*.7)
def ondas(a,b,v=.12):t=t_(b-a);add(fx,ru(b-a,200,3000)*(.55+.45*np.sin(PI2*.35*t))*np.minimum(1,t*2)*np.minimum(1,(b-a-t)*2),a,v)

FX=json.load(open(d+"/fx.json"))
R=lambda x:float(eval(x,{"W":W,"E":lambda k:e[k],"F":e[-1]})) if isinstance(x,str) else x
for x in FX["mus"]:
    a,b=R(x[0]),R(x[1]);banda(a,b,x[2],x[3].split(),x[4],{"1":M1,"2":M2,"A":MA,"P":[(67,.5),(69,.5),(72,.5),(69,.5),(74,1),(72,.5),(69,.5),(67,.5),(69,.5),(65,.5),(67,.5),(60,2)]}.get(x[5]) if len(x)>5 else None)
    if x[4]=="furtiva":lin(a,b,x[2],MA,.1)
sobe=lambda t,q=.5,v=.2:add(fx,des(300,1500,q),t,v);cai=lambda t,q=.6,v=.2:add(fx,des(1300,300,q),t,v)
def crac(t,v=1):add(fx,ru(.5,200,7000)*np.exp(-t_(.5)*7),t,.9*v);bat(t,1.2*v);[toc(t+.12+i*.09,.5*v) for i in range(5)]
def freio(t,q=.7,v=.18):x=t_(q);add(fx,np.sin(PI2*np.cumsum(1500-500*x/q+60*np.sin(PI2*31*x))/sr)*np.minimum(1,x*20)*np.minimum(1,(q-x)*8),t,v)
def agua(a,b,v=.14):x=t_(b-a);add(fx,ru(b-a,900,9000)*np.minimum(1,x*6)*np.minimum(1,(b-a-x)*6),a,v)
def grilo(t,q=1.6,v=.06):x=t_(q);add(fx,np.sin(PI2*4300*x)*(np.sin(PI2*28*x)>0)*(np.sin(PI2*1.9*x)>.1),t,v)
def brilho(t,v=.28):[add(fx,cel(n,1.4),t+i*.07,v) for i,n in enumerate((72,76,79,84,88))]
def au(t,v=.35):[add(fx,des(700,260,.12)+.4*ru(.12,300,2500)*np.exp(-t_(.12)*20),t+j,v) for j in(0,.22)]
def fone(t,n=2,v=.25):[add(fx,cel(m,.3),t+k*.5+j*.09,v) for k in range(n) for j,m in enumerate((84,88,84,91))]
def vento(a,b,v=.12):x=t_(b-a);add(fx,ru(b-a,300,1800)*(.6+.4*np.sin(PI2*.9*x))*np.minimum(1,x*3)*np.minimum(1,(b-a-x)*3),a,v)
def escuro(t,q=2,v=.25):add(mu,pad(33,q),t,v);add(mu,pad(39,q),t,v*.55)
FN=dict(tada=tada,boing=boing,toc=toc,bat=bat,ding=ding,passo=passo,motor=motor,ronco=ronco,sobe=sobe,cai=cai,crac=crac,freio=freio,agua=agua,grilo=grilo,brilho=brilho,au=au,fone=fone,vento=vento,escuro=escuro,bols=bols,got=got,fim=fim,whoosh=lambda t,v=.5:add(fx,whoosh(),t,v),cx=lambda t,v=.8:add(fx,cx(),t,v),grave=lambda t,v=1.:add(fx,tub(28,.9),t,v),spl=lambda t,v=.4:add(fx,spl(),t,v))
for x in FX["fx"]:FN[x[0]](*[R(z) for z in x[1:]])
def sala(x):
    y=x.copy()
    for q,v in((.029,.2),(.047,.15),(.079,.1)):k=int(q*sr);y[k:]+=x[:-k]*v
    return y
n=int(D*sr);f=np.minimum(1,np.arange(n)[::-1]/(.3*sr))
for x,o in((mu,"trilha"),(fx,"efeitos")):x=np.tanh(sala(x)[:n]*f*.9);sf.write(f"{d}/{o}.wav",x/abs(x).max()*.85,sr)
print(D)
