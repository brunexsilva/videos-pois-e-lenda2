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
if d=="a":
    MP=[(67,.5),(69,.5),(72,.5),(69,.5),(74,1),(72,.5),(69,.5),(67,.5),(69,.5),(65,.5),(67,.5),(60,2)]
    add(fx,tum(.5,85),.02,1);add(fx,cx(),W(0,6)-.02,.9);tada(W(0,6)-.02)
    banda(.03,W(1,6)-.05,138,["C","F","G","C"],"polca",MP);add(fx,cel(79,.8),W(1,0),.3)
    for i in range(5):add(fx,mar(72+i*2),W(1,6)+i*.13,.5)
    add(fx,tub(29,.8),W(1,6)+.65,.8);banda(W(2,0)-.05,W(3,0)-.1,132,["F","C","G","C"],"alegre",M2);add(fx,cel(84,1),W(2,0)+.05,.25)
    for i,k in enumerate((3,4,5,7,10)):add(fx,cel(76+i,.9),W(k,0)-.02,.35);add(fx,cx(),W(k,0)-.02,.6)
    banda(W(3,0)-.05,W(4,0)-.1,112,["Am","E"],"furtiva");lin(W(3,0)-.05,W(4,0)-.1,112,MA,.1);add(fx,des(420,150,1.1),W(3,0)+.35,.14);add(fx,des(320,120,.9),W(3,5)+.1,.16);add(fx,whoosh(),W(3,5)+1.05,.35)
    banda(W(4,0)-.05,W(5,0)-.1,138,["C","G","F","G"],"polca",MP);boing(W(4,7)-.05,.7);add(fx,des(300,1500,.7),W(4,7),.2)
    for i in range(3):boing(W(4,12)+i*.5,.35)
    banda(W(5,0)-.05,W(6,0)-.1,156,["Am","F","G","E"],"tensa",v=.8);motor(W(5,0),W(6,0)-.1,.12);passo(W(5,9),W(5,15),.21,.4)
    add(mu,pad(50,2),W(6,0)-.05,.12);add(mu,cel(81,1.5),W(6,0)+.1,.3);add(mu,cel(76,1.5),W(6,0)+.5,.3);add(mu,cel(78,1.5),W(6,0)+.9,.3)
    banda(W(7,0)-.05,W(7,13),160,["Am","Dm","E","E"],"tensa");add(fx,ru(1.4,60,500)*np.minimum(1,t_(1.4)*3)*np.minimum(1,(1.4-t_(1.4))*4),W(7,2)-.1,.6)
    for k in(6,9,12):add(fx,des(900,250,.9),W(7,k),.2);add(fx,whoosh(.8),W(7,k),.4);bat(W(7,k)+1.0,.7)
    ronco(W(8,0)+.3,.4);ronco(W(8,0)+1.3,.35)
    banda(W(9,0)-.05,W(9,10)-.1,96,["Am","F"],"aberta");add(fx,des(300,1200,.4),W(9,10)-.4,.25);tada(W(9,10),.4)
    banda(W(9,10),W(11,6)-.1,172,["Am","G","F","E"],"tensa",v=1.15);bat(W(10,0)+.35);
    for i in range(4):toc(W(10,3)+.05+i*.12,.5)
    motor(W(10,8)-.1,W(11,6),.4);add(fx,qua(),W(10,8)+.3,.4);add(fx,qua(),W(10,8)+.55,.4);add(fx,ru(.5,900,4000)*np.exp(-t_(.5)*5),W(11,6)-.1,.3)
    ondas(W(11,6),W(13,0)-.2,.16);add(mu,pad(60,2.6),W(11,6),.1);add(mu,pad(64,2.6),W(11,6),.1)
    for i in range(3):toc(W(13,i)-.02,1.3)
    banda(W(14,0)-.05,W(16,0)-.15,142,["C","F","G","C"],"polca",MP);motor(W(14,0),W(14,0)+1,.3);add(fx,qua(),W(14,0)+.1,.5);tada(W(14,0),.4)
    add(fx,des(300,900,.12),W(16,0)+.28,.4);add(fx,cx(),W(16,0)+.28,.4)
    for i,n in enumerate((72,76,79,84,88)):add(fx,cel(n,1.4),W(16,0)+.95+i*.09,.3)
    banda(W(16,4),W(19,0)-.1,84,["C","F","Am","G"],"aberta",v=1.5);lin(W(17,0),W(19,0)-.1,84,[(76,1),(79,1),(77,.5),(76,.5),(74,1)],.07)
    add(mu,pad(45,3),W(19,0)-.05,.2);add(fx,ru(.9,3000,9000)*t_(.9)**2,W(20,0)-.95,.1)
    banda(W(20,0)-.05,e[-1]+.2,150,["C","G"],"polca");tada(W(20,0)-.05,.35);fim(e[-1]+.42)
if d=="b":
    ding(.02,.7);add(fx,tub(31,.9),.02,.9);add(fx,ru(.5,40,160),.02,.5)
    banda(.05,W(2,0)-.1,120,["Am","E"],"furtiva",v=1.1);lin(W(0,3),W(2,0)-.1,120,MA,.11);ding(W(0,7),.5)
    for i in range(4):toc(W(1,0)+.35+i*.3,.45);add(fx,des(900,500,.05),W(1,0)+.35+i*.3,.3)
    passo(W(1,6),W(1,7)+.3,.1,.4)
    add(mu,pad(33,1.6),W(2,0)-.05,.3);ding(W(2,0),.35);banda(W(2,4)-.05,W(2,11)-.1,168,["Am","E"],"polca");passo(W(2,4),W(2,11),.18,.35);add(fx,des(1300,350,.6),W(2,11)-.05,.2);add(fx,tub(36,.6),W(2,11)+.5,.6)
    ding(W(3,0)-.02,.6);add(mu,pad(45,2.4),W(3,0),.15);ronco(W(3,7)-.1,.3);add(fx,tub(28,.8),W(3,9)-.02,1.1);add(fx,cx(),W(3,9)-.02,.8)
    ding(W(4,0)-.05,.6);ding(W(4,3)-.05,.6)
    for i in range(6):ding(W(4,4)-.05+i*.17,.4)
    banda(W(5,0)-.05,W(6,4)-.1,132,["Am","Dm","E","E"],"tensa");passo(W(5,0),W(5,8),.35,.4);tada(W(5,8)-.02,.45);add(fx,des(500,1800,.35),W(5,8)-.3,.2);passo(W(6,0),W(6,4),.3,.45)
    bat(W(6,4)+.05,1.1);add(fx,whoosh(),W(6,4)-.1,.5);add(fx,ru(1.6,2500,6000)*(np.sin(PI2*17*t_(1.6))>.3),W(6,7),.05)
    add(mu,cel(76,1.5),W(7,0),.3);add(mu,cel(79,1.5),W(7,0)+.18,.3);add(mu,cel(75,1.5),W(7,0)+.7,.3);banda(W(7,7)-.05,W(8,0)-.1,100,["Am","E"],"furtiva",v=1.2);passo(W(7,7)+.1,W(8,0)-.1,.35,.3)
    banda(W(8,0)-.05,W(8,6)+.9,126,["C","G"],"alegre");bat(W(8,2)+.3,.9);toc(W(8,2)+.55,.5)
    R0=e[8]+.38;ding(R0,.8);add(fx,tub(26,1.2),R0,1.2)
    add(mu,pad(33,e[-1]-W(9,0)+1.2),W(9,0)-.05,.3);add(mu,pad(39,e[-1]-W(9,0)+1.2),W(9,0)-.05,.16)
    for i in range(int((e[-1]-W(9,0))/.62)):add(fx,tum(.3,58),W(9,0)+i*.62,.9);add(fx,tum(.3,52),W(9,0)+i*.62+.17,.6)
    ding(e[-1]-.08,.9);add(fx,tub(25,.9),e[-1]-.08,1.1)
if d=="c":
    ding(.02,.7);add(fx,tub(29,.9),.02,1);ding(1.0,.45);ding(W(0,6),.6);banda(.05,W(1,4)+.25,140,["Am","Dm","E","E"],"tensa")
    toc(W(1,4)+.3,.8);add(fx,cel(88,.8),W(1,4)+.32,.4);tada(W(1,9)-.05,.5);bat(W(1,9)-.05,.8)
    banda(W(2,0)-.05,W(3,0)-.1,104,["C","G"],"alegre");add(fx,qua(),W(2,2)+.1,.3);ronco(W(2,6)-.05,.45)
    banda(W(3,0)-.05,W(4,0)-.1,116,["Am","E"],"furtiva",v=1.2);lin(W(3,0),W(4,0)-.1,116,MA,.1);bat(W(3,0)+.75,.9);boing(W(3,0)+.8,.3)
    for i in range(2):ding(W(3,7)+i*.75,.35)
    ronco(W(3,11)-.05,.5);bat(W(4,0),.8);banda(W(4,0),W(5,0)-.1,132,["F","C","G","C"],"polca",M2);add(fx,des(700,250,.5),W(4,8),.25)
    add(fx,tub(28,.9),W(5,2)-.05,1);banda(W(5,3)-.05,W(6,5)-.1,120,["Am","E"],"furtiva",v=1.2);passo(W(5,3),W(5,8),.4,.4);bat(W(5,8)+.2,.5);add(fx,whoosh(.3),W(5,12),.4);bat(W(5,12)+1.0,.6)
    for i in range(3):bat(W(6,0)+.82+i*1.142,.6) if W(6,0)+.82+i*1.142<W(6,5)-.1 else 0
    bat(W(6,5)+.9,1.4);add(fx,des(300,1100,.5),W(7,0)+.3,.2)
    for i,n in enumerate((69,72,76,81)):add(fx,cel(n,1.4),W(7,0)+.7+i*.07,.35)
    banda(W(7,5)-.05,W(8,0)-.1,150,["Am","F","G","E"],"tensa",v=1.1)
    for i in range(7):add(fx,whoosh(.35),W(7,5)+i*.35,.22)
    ronco(W(7,11)+.1,.35);banda(W(8,0)-.05,W(9,5)-.35,108,["Am","Dm","E"],"furtiva",v=1.1);bat(W(9,5)+.09,1.5)
    banda(W(10,0)-.05,W(11,0)-.05,160,["C","F"],"polca",M2);tada(W(10,0)-.05,.6);add(fx,ru(.9,800,6000)*np.minimum(1,t_(.9)*8)*np.minimum(1,(.9-t_(.9))*4),W(10,0)-.05,.18)
    banda(W(11,0)-.02,W(11,6),104,["Am","E"],"furtiva",v=1.2);bat(W(11,6)+.44,1.4);add(fx,des(1200,200,.7),W(11,6)+.5,.25)
    add(mu,pad(33,2),W(12,0)-.05,.35);bat(W(12,4)+.2,1.5);add(fx,cel(52,1.3),W(12,4)+.22,.7);add(fx,cel(59,1.3),W(12,4)+.22,.5);fim(e[-1]+.35)
if d=="m":
    MP=[(67,.5),(69,.5),(72,.5),(69,.5),(74,1),(72,.5),(69,.5),(67,.5),(69,.5),(65,.5),(67,.5),(60,2)]
    LX=[(76,1),(79,.5),(81,.5),(79,1),(76,1),(74,1),(77,.5),(79,.5),(76,2)]
    def tl(t0,v=.3):
        for i in range(9):add(fx,cel(84+(0,4,7,12)[i%4]+(i//4)*2,.8),t0+i*.055,v)
    def quebra(t0):add(fx,des(700,180,.45),t0,.2);add(fx,tum(.3,80),t0+.02,.7)
    tada(.02,.5);add(fx,tum(.5,85),.02,1);tl(.1,.3);banda(.03,W(1,0)-.08,150,["C","F","G","C"],"alegre",M2,1.1);tada(W(0,8)-.03,.4)
    for i in range(16):add(fx,cel(88+rg.integers(0,9),.4),.7+i*.13,.12)
    for a_,b_,c_ in((1,2,3),(3,4,6),(6,8,9),(9,10,11),(11,12,13)):
        x,y,z=W(a_,0)-.05,W(b_,0)-.06,W(c_,0)-.1
        tl(x,.3);tada(x,.3);banda(x,y,116,["F","G","C","Am"],"alegre",v=.9);lin(x,y,116,LX,.09,-12 if a_%2 else 0);quebra(y);banda(y+.1,z,104,["Am","E"] if a_!=6 else ["C","G"],"furtiva",v=1.25)
    motor(W(3,0),W(4,0)+.7,.4);bat(W(4,0)+.72,1.2);boing(W(4,0)+.8,.6);boing(W(4,4)-.05,.4);motor(W(4,4),W(5,0)-.1,.16);add(fx,qua(),W(5,0)+.25,.3)
    q=W(9,0)-W(6,0)-.1;t=t_(q);add(fx,ru(q,500,3500)*(.6+.4*np.sin(PI2*.5*t))*np.minimum(1,t*3)*np.minimum(1,(q-t)*4),W(6,0),.16)
    for i in range(12):toc(W(7,0)+i*.075,.22)
    for k in range(int((W(11,0)-W(9,0))*4)):add(fx,ru(.03,3000,9000)*np.exp(-t_(.03)*90),W(9,0)+k*.25,.4)
    passo(W(10,0),W(10,5)-.1,.19,.4);add(fx,ru(W(10,5)-W(10,0),300,2500),W(10,0),.05);add(fx,cel(88,1),W(10,5),.5);add(fx,cel(88,1),W(10,5)+.2,.5)
    ondas(W(11,0)-.05,W(13,0)-.05,.2);add(fx,des(900,250,.9),W(12,0),.14);add(fx,tub(33,.8),W(12,4),.8)
    x=W(13,0)-.05;tl(x,.25);banda(x,W(15,0)-.1,92,["C","Am","F","G"],"aberta",v=1.7);lin(x,W(15,0)-.1,92,LX,.07);passo(W(13,0),W(14,0)-.1,.35,.3)
    add(fx,cel(91,1.4),W(15,0)-.02,.5);add(mu,pad(60,.75),W(15,0)-.02,.14);add(mu,pad(64,.75),W(15,0)-.02,.14);add(mu,pad(67,.75),W(15,0)-.02,.14)
    h=W(16,0)-.05;bat(h,1.7);add(fx,ru(.35,1200,9000)*np.exp(-t_(.35)*9),h,.9);add(fx,des(1400,120,.5),h,.3)
    for i in range(9):add(fx,cel(95+rg.integers(0,8),.25),W(16,3)+i*.09+rg.random()*.04,.3)
    banda(W(17,0)-.05,W(18,0)-.1,140,["Am","E"],"tensa",v=.8);add(mu,tub(33,.6),W(18,0),.7);toc(W(18,5)-.03,.8)
    t0=e[18]+.1;[add(fx,ru(.03,3000,8000)*np.exp(-t_(.03)*90),t0+i*.35,.3) for i in range(2)]
    fim(e[-1]+.12);add(fx,qua(),e[-1]+.42,.55)
def gota(t0,v=.3):
    for i in range(3):add(fx,des(500+rg.random()*500,1100+rg.random()*600,.06),t0+i*.07,v)
def sal_(a,b,v=.12):
    t0=a
    while t0<b:add(fx,ru(.03,5000,14000)*np.exp(-t_(.03)*90),t0,v);t0+=.045
def batida(a,b,v=1,q=60/129):
    # batida original do vizinho: bumbo, palma, baixo e sanfoninha
    i=0;BX=[45,45,48,45,43,43,48,50];RF=[69,72,76,72,74,72,69,67]
    while a+i*q<b-.04:
        t0=a+i*q;add(mu,tum(.32,88),t0,1.0*v)
        if i%2:add(mu,cx(),t0,.35*v)
        for j in(0,.5):
            if t0+j*q<b-.04:add(mu,ch(),t0+j*q,.12*v);add(mu,tub(BX[i%8]-12+(12 if j else 0),.22),t0+j*q,.45*v);add(mu,aco(RF[(i*2+int(j*2))%8],q*.42),t0+j*q,.075*v)
        i+=1
def longe(a,b,q=60/129):
    t0=a
    while t0<b-.05:add(fx,tum(.3,62),t0,.7);t0+=q
if d=="r":
    MP=[(67,.5),(69,.5),(72,.5),(69,.5),(74,1),(72,.5),(69,.5),(67,.5),(69,.5),(65,.5),(67,.5),(60,2)]
    add(fx,tum(.5,85),.02,1);boing(.03,.4);banda(.03,W(3,0)-.1,146,["C","F","G","C"],"polca",MP);tada(W(0,4)-.03,.4);bat(W(0,4)-.03,.7)
    ding(W(1,0),.45);add(fx,whoosh(),W(1,4)+.25,.5);toc(W(1,4)+.8,.9)
    for k in range(6):toc(W(2,0)+k*.09,.4)
    add(fx,cel(76,1),W(2,0),.4);motor(W(3,0),W(3,3)-.05,.3);add(fx,des(200,900,W(3,3)-W(3,0)),W(3,0),.2)
    bat(W(3,3)-.04,1.9);add(fx,ru(.8,300,7000)*np.exp(-t_(.8)*5),W(3,3)-.04,.7)
    banda(W(4,0)-.05,W(7,0)-.1,128,["C","G","F","G"],"alegre",M2);[toc(W(4,0)+.15+i*.13,.45) for i in range(8)]
    for i in range(3):add(fx,cel(84+i*3,.6),W(6,0)+i*.22,.4)
    for i in range(6):add(fx,des(700+rg.random()*300,1000,.07),W(6,4)+i*.16,.18)
    add(fx,spl(),W(7,0),.9);bols(W(7,0)+.2,1.2,.14);banda(W(7,0)-.05,W(10,0)-.1,132,["F","C","G","C"],"alegre",M2);boing(W(8,0)+.4,.5);add(fx,cel(88,1),W(9,0),.4);bat(W(10,0)-.03,1.3)
    add(mu,pad(45,2.6),W(11,0)-.05,.16)
    for i in range(3):bat(W(11,0)+.35+i*.45,.8)
    toc(W(12,0)+.5,.35);toc(W(12,0)+1,.35);add(fx,des(300,900,.4),W(13,0),.2);add(mu,cel(69,1.5),W(13,0),.3);add(fx,cel(93,1),W(13,0)+.4,.4)
    tada(W(13,3)-.04,.6);bat(W(13,3)-.04,.9);sal_(W(13,3),W(14,0),.3)
    banda(W(14,0)-.05,W(16,0)-.1,140,["F","G","C","Am"],"polca",MP);add(fx,des(1400,250,1.1),W(14,0)+.15,.2);passo(W(14,7),W(15,0)-.05,.09,.35)
    for i in range(3):toc(W(15,0)+i*.2,.4)
    add(fx,ru(W(15,6)-W(15,3),900,6000),W(15,3),.12);gota(W(15,4));add(fx,cel(91,1.4),W(15,6),.5);add(fx,cel(96,1.2),W(15,6)+.12,.4)
    banda(W(16,0)-.05,W(18,0)-.1,150,["C","F","G","C"],"polca",M2);sal_(W(16,6),W(17,0),.3)
    for i in range(12):add(fx,spl(.4),W(17,0)+.12+i*.05,.3)
    for i in range(26):toc(W(17,0)+.5+i*.045,.16)
    banda(W(18,0)-.05,e[-1]+.2,96,["C","G"],"aberta",v=1.6);tada(W(19,0)-.03,.3);fim(e[-1]+.35)
if d=="v":
    Q=60/129
    batida(.02,W(1,0)-.08,1.1);bat(.02,1);boing(.1,.4);batida(W(1,0)-.05,W(2,1)-.1,.45);boing(W(2,2)-.05,.6);batida(W(2,2)-.05,W(3,0)-.1,.9)
    batida(W(3,0)-.05,W(4,0)-.1,.35)
    for i in range(12):add(fx,tum(.09,200),W(3,2)+i*.1,.35)
    add(mu,pad(60,1.2),W(4,0),.08);boing(W(5,0)-.02,.6);add(fx,des(700,200,.5),W(5,0),.2)
    x=W(6,0)-.05;batida(x,W(10,0)-.1,.5)
    for k in(6,8):
        for i in range(5):toc(W(k,1)+i*.09,.7)
    for k in(7,9):add(fx,des(200,700,.35),W(k,1),.3);bat(W(k,3),1)
    motor(W(10,0),W(10,4)+.5,.45);bat(W(10,5)-.02,1.1);add(fx,ru(1.1,60,700)*np.minimum(1,t_(1.1)*4)*np.minimum(1,(1.1-t_(1.1))*4),W(10,2),.7)
    add(mu,cel(76,1.5),W(11,1),.25);add(fx,qua(),W(11,0)+.2,.12)
    for i in range(3):bat(W(12,1+i)-.03,1.2)
    batida(W(13,0)-.05,W(14,0)-.1,.8)
    banda(W(14,0)-.05,W(15,0)-.1,140,["C","F","G","C"],"alegre",M2);[add(fx,des(300,900,.12),W(14,2)+i*.13,.25) for i in range(8)];add(fx,des(250,1100,1.1),W(14,5),.25)
    n_=W(17,2)-W(15,0);add(fx,ru(n_,200,900)*(.5+.5*np.sin(PI2*.4*t_(n_)))*np.minimum(1,t_(n_)*2)*np.minimum(1,(n_-t_(n_))*3),W(15,0),.12);add(mu,cel(76,1.6),W(16,0),.3);add(mu,cel(79,1.6),W(16,2),.3)
    batida(W(17,2)-.03,W(18,0)-.1,.55)
    [add(fx,cx(),W(18,0)+i*.13,.9) for i in range(5)];add(fx,des(1300,150,1.3),W(18,3),.35);bat(W(18,4)+.55,1.8);add(fx,ru(.6,100,3000)*np.exp(-t_(.6)*6),W(18,4)+.55,.6)
    x=W(19,1)-.02;tada(x,.5);batida(x,W(20,0)-.08,1.25);add(fx,ru(.9,800,6000)*np.minimum(1,t_(.9)*8)*np.minimum(1,(.9-t_(.9))*4),x,.2)
    add(fx,des(400,1500,.25),W(20,0),.15);batida(W(20,4)-.04,D-.02,1.1);bat(W(20,4)-.04,1.3)
if d=="n":
    MP=[(67,.5),(69,.5),(72,.5),(69,.5),(74,1),(72,.5),(69,.5),(67,.5),(69,.5),(65,.5),(67,.5),(60,2)]
    tada(.02,.45);bat(.02,.9);banda(.03,W(5,0)-.1,138,["C","F","G","C"],"polca",MP)
    for q in(W(2,2),W(4,1)):add(fx,spl(.5),q,.5);boing(q,.4)
    add(fx,ru(.1,300,3000)*np.exp(-t_(.1)*30),W(3,1),.8)
    banda(W(5,0)-.05,W(8,3)-.05,120,["Am","Dm","E","E"],"tensa",v=.9);add(fx,des(160,900,W(8,3)-W(5,0)),W(5,0),.2)
    for k in(6,7):add(fx,cel(76+k*2,1),W(k,0),.35)
    for i in range(5):add(fx,cel(94+i,.6),W(7,2)+i*.06,.2)
    bat(W(8,3)-.03,1.9);add(fx,ru(.9,100,4000)*np.exp(-t_(.9)*5),W(8,3)-.03,.8)
    banda(W(9,0)-.05,W(10,0)-.1,112,["F","C"],"alegre",M2);add(fx,cel(96,1),W(9,8),.45)
    banda(W(10,0)-.05,W(13,0)-.1,164,["C","G","F","G"],"polca",MP);[add(fx,qua(),W(10,2)+i*.17,.16) for i in range(6)];[ding(W(k,0)-.05,.4) for k in(11,12,13)];add(fx,des(1100,300,1),W(10,4),.15)
    banda(W(13,0)-.05,W(15,1)-.1,104,["Am","E"],"furtiva",v=1.2);add(fx,cel(52,1.2),W(15,1),.6);add(fx,tub(28,.8),W(15,1),.8)
    banda(W(16,0)-.05,W(18,0)-.1,160,["F","G","C","G"],"alegre",M2,1.1);[add(fx,qua(),W(16,0)+i*.13,.16) for i in range(9)];bat(W(17,0)+.3,.9)
    tada(W(18,0)-.03,.7);[add(fx,cel(84+i*3,1),W(18,0)+i*.06,.3) for i in range(6)]
    add(mu,pad(45,2.2),W(19,0)-.05,.2);add(fx,tum(.6,60),W(19,4)-.03,1.6);add(fx,cel(57,1.4),W(19,4)-.03,.6)
    banda(W(20,0)-.05,e[-1]+.2,120,["F","C"],"furtiva",v=1.2);bat(W(20,2)+.1,1.7);boing(W(20,2)+.2,.5);tada(W(20,2)+.1,.4);fim(e[-1]+.35)
def sala(x):
    y=x.copy()
    for q,v in((.029,.2),(.047,.15),(.079,.1)):k=int(q*sr);y[k:]+=x[:-k]*v
    return y
n=int(D*sr);f=np.minimum(1,np.arange(n)[::-1]/(.3*sr))
for x,o in((mu,"trilha"),(fx,"efeitos")):x=np.tanh(sala(x)[:n]*f*.9);sf.write(f"{d}/{o}.wav",x/abs(x).max()*.85,sr)
print(D)
