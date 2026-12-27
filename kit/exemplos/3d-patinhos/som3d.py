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
if d=="a":
    banda(.05,s[1]-.12,150,["Am","E","Am","E"],"polca",M1);banda(s[1]-.05,s[2]-.12,120,["E"],"furtiva");banda(s[2]-.1,s[3]-.15,136,["Dm","Am","E","E"],"tensa",v=1.1)
    banda(s[3]-.1,s[4]-.15,150,["Am","Dm","E","Am"],"polca",M1);banda(s[4]-.05,s[5]-.2,96,["Am"],"furtiva");banda(s[5]+1.0,s[6]-.1,140,["C"],"alegre",M2);banda(s[6]-.1,s[7]-.2,138,["C","G","F","G"],"alegre",M2)
    banda(s[7]-.12,s[8]-.1,84,["Am","F"],"aberta");banda(s[8]-.1,D-.9,84,["Dm","E"],"aberta",v=.9)
    add(fx,des(1300,350,.42),0,.22);add(fx,spl(),.42,.9);add(fx,qua(),.12,.16);add(fx,whoosh(.9),2.3,.3)
    add(fx,tub(41,.5),s[1]+.25,.5);add(fx,tub(42,.5),s[1]+.75,.6)
    add(fx,ru(4.4,80,1600)*(.6+.4*np.sin(PI2*.4*t_(4.4)))*np.minimum(1,t_(4.4)*3)*np.minimum(1,(4.4-t_(4.4))*3),s[2]-.1,.28)
    for q in(.55,2.2):add(fx,ru(1.7,35,260)*np.exp(-t_(1.7)*2.2),s[2]+q+.05,1.0)
    add(fx,des(1100,220,1.0),s[2]+2.6,.2);add(fx,spl(1.2),s[2]+3.6,1.0);add(fx,tum(.6,60),s[2]+3.6,1.0)
    for i in range(14):add(fx,qua(),s[3]+.2+i*.22+rg.random()*.08,.05+.05*rg.random())
    add(fx,des(300,900,.95),s[5]+.05,.2)
    for i in range(12):add(fx,des(500+rg.random()*700,1300,.07),s[5]+.05+i*.075,.1)
    add(fx,spl(),s[5]+1.02,.9)
    for i,m in enumerate((72,76,79,84)):add(fx,cel(m+12,.9),s[5]+1.05+i*.07,.24)
    for i in range(26):add(fx,ch(),s[6]+.1+i*.1,.22)
    add(fx,cx(),s[6]+3.75,.8);add(fx,des(500,1200,.2),s[6]+3.75,.2);add(fx,ru(3.3,250,1500)*np.sin(np.pi*t_(3.3)/3.3),s[7]-.1,.16);add(fx,ru(3.9,300,1800)*np.minimum(1,t_(3.9)),s[8]-.1,.13)
    add(fx,tum(.8,55),s[8]+1.8,1.2);add(fx,cel(95,1),s[8]+1.8,.3);add(fx,tum(.5),s[8]+2.05,.9)
else:
    banda(.05,s[1]-.12,96,["Am","E"],"aberta");banda(s[1]-.1,s[2]-.12,112,["Am","Dm","E"],"polca",M1,.85);banda(s[2]-.1,s[3]-.12,132,["C","G"],"alegre",M2)
    banda(s[3]-.1,s[4]-.12,132,["F","G"],"alegre",M2);banda(s[4]-.1,s[4]+1.8,100,["C"],"alegre");banda(s[4]+1.85,s[5]-.1,76,["Am"],"aberta");banda(s[5]-.1,s[6]-.15,126,["F","G","C","G"],"alegre",M2)
    banda(s[6]-.1,s[7]-.15,80,["Am","Dm"],"aberta");banda(s[7]-.1,D-.8,80,["F","C"],"aberta");
    add(fx,ru(3.8,300,1800)*np.minimum(1,t_(3.8)*2)*np.minimum(1,(3.8-t_(3.8))*2),0,.16);add(fx,qua(),.08,.18);add(fx,whoosh(.6),2.3,.45)
    for i,m in enumerate((79,84,88)):add(fx,cel(m+7,.9),2.4+i*.07,.3)
    for i in range(26):add(fx,cx(),s[1]+.3+i*.12,.07)
    add(fx,tub(38,.6),s[1]+2.1,.6);add(fx,cx(),s[1]+2.2,.5)
    for i in range(6):add(fx,cx(),s[2]+i*.41,.55);add(fx,cel(84+i*2,.5),s[2]+i*.41,.14)
    for i in range(7):add(fx,des(400,900,.09),s[3]+.3+i*.33,.2);add(fx,qua(),s[3]+.38+i*.33,.1)
    add(fx,des(700,300,.5),s[4]+1.95,.16)
    for i in range(30):add(fx,ch(),s[5]+.1+i*.1,.2)
    add(fx,ru(2.6,150,1200)*np.sin(np.pi*t_(2.6)/2.6),s[6]-.1,.2);add(fx,ru(4,150,1400)*(.5+.5*np.sin(PI2*.3*t_(4))),s[7]-.1,.18)
    add(fx,tum(.7,60),s[7]+1.75,.8);add(fx,qua(),e[-1]+.2,.3)
def sala(x):
    y=x.copy()
    for q,v in((.029,.2),(.047,.15),(.079,.1)):k=int(q*sr);y[k:]+=x[:-k]*v
    return y
n=int(D*sr);f=np.minimum(1,np.arange(n)[::-1]/(.3*sr))
for x,o in((mu,"trilha"),(fx,"efeitos")):x=np.tanh(sala(x)[:n]*f*.9);sf.write(f"{d}/{o}.wav",x/abs(x).max()*.85,sr)
print(D)
