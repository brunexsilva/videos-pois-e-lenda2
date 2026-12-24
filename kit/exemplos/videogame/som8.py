import numpy as np,soundfile as sf
sr=44100;D=24.2;N=int(D*sr);R=np.random.default_rng(5);mu=np.zeros(N+sr);fx=np.zeros(N+sr)
X=np.array([[0, 0], [0.08, 0.08], [3.803, 3.8], [4.123, 4.0], [6.245, 6.4], [6.345, 6.48], [9.034, 9.0], [9.384, 9.16], [10.271, 10.4], [10.471, 10.44], [10.969, 11.44], [11.269, 11.56], [12.322, 12.96], [12.522, 13.08], [14.127, 15.0], [14.427, 15.28], [15.492, 16.48], [15.612, 16.52], [17.504, 19.04], [17.854, 19.08], [18.749, 20.16], [18.969, 20.2], [20.558, 22.4], [20.908, 22.52], [21.999, 23.84], [22.219, 23.88], [22.909, 24.72], [24.2, 26.2]])
wp=lambda t:np.interp(t,X[:,0],X[:,1])
def add(b,x,t,v):
    if b is fx: t=np.interp(t,X[:,1],X[:,0])
    i=int(t*sr);n=min(len(x),len(b)-i);b[i:i+n]+=x[:n]*v
f=lambda m:440*2**((m-69)/12)
def sq(m,d,duty=.5,dec=6):
    t=np.arange(int(d*sr))/sr;p=(t*f(m))%1;x=np.where(p<duty,1.,-1.)*np.exp(-t*dec);x[-200:]*=np.linspace(1,0,200);return x
def tri(m,d):
    t=np.arange(int(d*sr))/sr;x=2*abs(2*((t*f(m))%1)-1)-1;x[-300:]*=np.linspace(1,0,300);return x
def nz(d,dec,k=1): x=np.repeat(R.uniform(-1,1,int(d*sr)//k+1),k)[:int(d*sr)];return x*np.exp(-np.arange(len(x))/sr*dec)
b=60/150/2
P={'A':[(57,[69,72,76]),(53,[69,72,77]),(48,[67,72,76]),(55,[67,71,74])],'B':[(45,[64,69,72]),(46,[65,70,74]),(45,[64,69,73]),(44,[64,68,71])],'C':[(48,[72,76,79]),(53,[72,77,81]),(55,[71,74,79]),(48,[72,76,79])]}
mel={'A':[81,0,79,76,0,74,76,0],'B':[69,0,0,70,0,0,69,68],'C':[84,0,83,84,88,0,86,84]}
t=0;i=0
while t<D-1.4:
    u=wp(t);s='A' if u<3.9 else 'B' if u<11.4 else None if u<13 else 'A' if u<22.4 else 'C'
    if s:
        ba,ch=P[s][(i//8)%4];k=i%8
        add(mu,tri(ba-12 if k%4==0 else ba,b*.9),t,.5)
        add(mu,sq(ch[k%3],b*.9,.25,9),t,.13)
        if (i//8)%2 and mel[s][k]: add(mu,sq(mel[s][k],b*1.5,.5,5),t,.15)
        if k%4==0: add(mu,nz(.08,45,14),t,.4)
        if k%4==2: add(mu,nz(.09,32,3),t,.24)
        add(mu,nz(.025,120),t,.09)
    t+=b;i+=1
def coin(t,v=.3): add(fx,sq(83,.08,.5,0),t,v);add(fx,sq(88,.3,.5,9),t+.08,v)
def blip(t,m=76,v=.22): add(fx,sq(m,.06,.5,8),t,v)
def boom(t,v=.7): add(fx,nz(.5,7,22),t,v)
def slide(t,a,c,d,v=.25):
    x=np.arange(int(d*sr))/sr;ph=np.cumsum(np.geomspace(a,c,len(x)))/sr;add(fx,np.where(ph%1<.5,1.,-1.)*np.linspace(1,.2,len(x)),t,v)
slide(.05,200,800,.25);coin(2.96)
for k in range(3): blip(4.0+k*.33,64);blip(4.16+k*.33,58)
boom(4.95);slide(5.1,300,900,.6,.12);coin(6.75,.18);boom(7.38,.4)
for k in range(9): blip(9.3+k*.09,66+k,.15)
slide(10.44,700,90,.5,.3);slide(11.5,120,1300,1.4,.2);boom(13.05,.6)
coin(16.52);coin(17.4);coin(17.95,.34);blip(19.3,60);blip(19.6,57);slide(20.36,250,1000,.22);coin(20.9,.22)
for k,m in enumerate((72,76,79,84)): blip(22.55+k*.08,m,.25)
for k,m in enumerate((72,72,72,76,79,84)): add(fx,sq(m,.16 if k<5 else .7,.5,4),23.88+[0,.1,.2,.32,.44,.56][k],.24)
for n,x,p in(("trilha",mu,.55),("efeitos",fx,.6)): x=x[:N];x[-9000:]*=np.linspace(1,0,9000);sf.write(n+".wav",x/abs(x).max()*p,sr)
