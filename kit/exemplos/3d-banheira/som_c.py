# python3 som3d.py a|b  -> trilha.wav e efeitos.wav na pasta
import sys,json,numpy as np,soundfile as sf
d=sys.argv[1];sr=44100;T=json.load(open(d+"/tempos.json"));s=[a for a,b in T];e=[b for a,b in T];D=round(e[-1]+.9,2);N=int((D+3)*sr);mu=np.zeros(N);fx=np.zeros(N);rg=np.random.default_rng(5);PI2=2*np.pi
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
# 1 comedia misteriosa
banda(.03,s[2]-.12,126,["Am","E"],"furtiva");lin(.03,s[2]-.12,126,MA,.12)
add(fx,tum(.5,80),.03,1.0);add(fx,spl(.6),.05,.45);add(fx,tum(.6,60),1.45,.9);add(fx,whoosh(.35),1.3,.3)
add(fx,cx(),s[1]-.08,.7);add(fx,tub(33,1.0),s[1]-.05,.9);add(fx,cel(56,1.4),s[1]+1.1,.3)
banda(s[2]-.1,s[3]+.95,132,["C","F","G"],"alegre",M2);add(fx,des(400,1100,.25),s[2]+1.0,.25)
add(fx,ru(.95,500,5000)*np.minimum(1,t_(.95)*8)*np.minimum(1,(.95-t_(.95))*8),s[3]+1.0,.12);add(fx,qua(),s[3]+1.02,.5);add(fx,qua(),s[3]+1.35,.5)
add(fx,cx(),s[3]+2.35,.8);add(fx,cel(88,.8),s[3]+2.37,.3);banda(s[3]+2.4,s[4]-.15,132,["C","G"],"alegre")
# 2 noite
add(mu,pad(33,4.6),s[4]-.1,.32);add(mu,pad(40,4.6),s[4]-.1,.16)
for i in range(4):got(s[4]+.15+i*.62)
bols(s[4]+1.2,1.0,.08);add(fx,ru(e[5]-s[5]+.3,40,160),s[5]-.05,.8);bols(s[5],.9,.2)
add(mu,pad(45,1.2),s[6]-.05,.2);add(fx,tub(28,.7),s[6]-.03,1.0)
banda(s[7]-.05,s[8]-.15,150,["Am","E"],"furtiva",v=1.2);add(fx,cx(),s[7]+.05,.4);add(fx,des(700,300,.18),s[7]+1.3,.2)
add(fx,ru(2.1,40,170)*(.6+.4*np.sin(PI2*9*t_(2.1))),s[8]-.05,1.0);bols(s[8],2.0,.22);add(mu,pad(34,2.2),s[8]-.05,.34)
for i in range(9):add(fx,cx(),s[8]+.05+i*.115,.28)
# 3 redemoinho
add(fx,tum(.7,70),s[9]+.45,1.3);add(fx,des(140,900,.16),s[9]+.42,.5);add(fx,spl(1.0),s[9]+.5,.8)
q=s[10]-s[9]-.6;t=t_(q);add(fx,ru(q,200,2600)*(.55+.45*np.sin(PI2*(2.2*t+.5*t*t)))*np.minimum(1,t*3),s[9]+.65,.55)
banda(s[9]+.5,s[10]-.1,168,["Am","Dm","E","E"],"tensa",v=1.15)
for i in range(6):add(fx,qua(),s[9]+1.0+i*.33,.22)
add(fx,des(180,1300,.4),s[10]-.05,.45);add(fx,spl(1.1),s[10]+.1,1.0);add(fx,spl(.8),s[10]+.98,.8);add(fx,tum(),s[10]+.98,.7)
add(mu,cel(72,1.5),s[10]+1.2,.3);add(mu,cel(76,1.5),s[10]+1.35,.3);add(mu,cel(79,1.5),s[10]+1.5,.3)
# 4 virada e final
banda(s[11]-.05,s[11]+1.4,90,["F"],"aberta");add(fx,tum(.5,85),s[11]+1.45,.8);banda(s[11]+1.5,s[12]-.15,96,["F","G"],"aberta",v=1.2)
banda(s[12]-.1,s[12]+1.72,150,["C","F","G","C"],"polca",M2);add(fx,ru(.12,1500,9000)*np.exp(-t_(.12)*20),s[12]+1.73,.5);add(fx,tub(36,.5),s[12]+1.9,.6)
for i in range(4):add(fx,spl(.4),s[12]+.1+i*.42,.25)
banda(s[13]-.05,e[13]-.1,126,["Am","E"],"furtiva");lin(s[13]-.05,e[13]-.1,126,MA,.12);bols(s[13],1.4,.1);add(fx,spl(.5),s[13]+.1,.4);add(fx,qua(),s[13]+.6,.2)
add(fx,qua(),e[13]+.18,.55);add(mu,mar(69,.7),e[13]+.2,.4);add(mu,mar(57,.7),e[13]+.2,.4)
def sala(x):
    y=x.copy()
    for q,v in((.029,.2),(.047,.15),(.079,.1)):k=int(q*sr);y[k:]+=x[:-k]*v
    return y
n=int(D*sr);f=np.minimum(1,np.arange(n)[::-1]/(.3*sr))
for x,o in((mu,"trilha"),(fx,"efeitos")):x=np.tanh(sala(x)[:n]*f*.9);sf.write(f"{d}/{o}.wav",x/abs(x).max()*.85,sr)
print(D)
