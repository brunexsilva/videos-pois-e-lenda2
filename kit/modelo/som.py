"""Trilha e efeitos do canal. Uso: python3 som.py som.json  -> trilha.wav e efeitos.wav
som.json: {"dur": 27.5, "tom": 0, "menor": [ini, fim], "efeitos": [["thud", tempo, volume], ...]}
"tom" muda o tom da musica (-4 a 4) para os videos nao soarem iguais; "menor" e o trecho de suspense.
Efeitos: thud (batida), pop, whoosh, rasgo, tique, sobe (algo crescendo), brilho, risco (lapis). O volume e opcional.
"""
import numpy as np,soundfile as sf,json,sys
from scipy.signal import butter,sosfilt,fftconvolve
C=json.load(open(sys.argv[1]));sr=44100;D=C["dur"];N=int(D*sr);R=np.random.default_rng(int(D*100));TOM=C.get("tom",0)
mus=np.zeros(N+sr*3);fx=np.zeros(N+sr*3)
def add(b,x,t,v=1):
    i=int(t*sr);n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*v
f=lambda m:440*2**((m-69+TOM)/12)
def pluck(m,d=.7,br=1):
    t=np.arange(int(d*sr))/sr;w=f(m)
    return sum(a*np.sin(2*np.pi*w*k*t)*np.exp(-t*(5+k*3.2)/br) for k,a in((1,1),(2,.45),(3,.22),(4,.1)))*np.minimum(1,t/.004)
def bell(m,d=1.6):
    t=np.arange(int(d*sr))/sr;w=f(m)
    return (np.sin(2*np.pi*w*t)*np.exp(-t*3)+.35*np.sin(2*np.pi*w*2.76*t)*np.exp(-t*7)+.2*np.sin(2*np.pi*w*5.4*t)*np.exp(-t*12))*np.minimum(1,t/.003)
def nz(d,lo,hi):
    return sosfilt(butter(2,[lo,hi],"band",fs=sr,output="sos"),R.normal(size=int(d*sr)))
bpm=132;b=60/bpm
# valsa original: baixo no 1, acordes no 2 e 3, melodia de sininhos
prog=[(48,[64,67,72]),(45,[64,69,72]),(50,[65,69,74]),(43,[65,67,71]),(48,[64,67,72]),(53,[65,69,72]),(43,[62,67,71]),(48,[64,67,72])]
menor=[(45,[64,69,72]),(50,[65,69,74]),(52,[64,68,71]),(45,[64,69,72])]
mel=[[76,None,79],[81,79,None],[77,None,81],[79,None,None],[84,None,79],[81,None,77],[74,76,77],[76,None,None]]
melm=[[81,None,76],[77,None,None],[76,74,71],[72,None,None]]
t=0;c=0
while t<D-1.2:
    m=C.get('menor',[-1,-1])[0]<t<C.get('menor',[-1,-1])[1]
    ba,ch=(menor[c%4] if m else prog[c%8]);me=(melm[c%4] if m else mel[c%8])
    q=.35 if m else 1
    add(mus,pluck(ba,.9,1.6),t,.55)
    for k in(1,2):
        for n in ch: add(mus,pluck(n,.4,.7),t+k*b,.15*q)
        add(mus,nz(.05,6000,12000)*np.exp(-np.arange(int(.05*sr))/sr*70),t+k*b,.1*q)
    if c>=1:
        for k,n in enumerate(me):
            if n: add(mus,bell(n),t+k*b,.2)
    t+=3*b;c+=1
for i,n in enumerate((60,64,67,72,76,84)): add(mus,bell(n,2.5),(D-1.15)+i*.03,.25)
# efeitos
def thud(t,v=1):
    x=np.arange(int(.35*sr))/sr;add(fx,np.sin(2*np.pi*(55*x+22*(1-np.exp(-x*22))/3))*np.exp(-x*11),t,v);add(fx,nz(.06,300,3000)*np.exp(-np.arange(int(.06*sr))/sr*60),t,v*.9)
def pop(t,v=.35,w=520):
    x=np.arange(int(.11*sr))/sr;add(fx,np.sin(2*np.pi*(w*x+w*2.2*x*x))*np.exp(-x*32),t,v)
def whoosh(t,d=.38,v=.3):
    x=nz(d,500,4500);n=len(x);add(fx,x*np.sin(np.pi*np.arange(n)/n)**2,t,v)
def rasgo(t,d=.6,v=.55):
    x=nz(d,1500,9000);n=len(x);e=np.repeat(R.random(n//260+1)**2,260)[:n];add(fx,x*e*np.linspace(.5,1,n),t,v)
def tique(t,v=.35): add(fx,nz(.02,2500,6000)*np.exp(-np.arange(int(.02*sr))/sr*220),t,v)
def sobe(t,v=.11):
    x=np.arange(int(.9*sr))/sr;add(fx,np.sin(2*np.pi*(260*x+190*x*x))*np.sin(np.pi*x/.9)**.7,t,v)
def brilho(t,v=.2):
    for i,n in enumerate((84,88,91,96)): add(fx,bell(n,1.0),t+i*.05,v)
def risco(t,v=.12):
    for i in range(5):
        x=nz(.16,1800,5200);add(fx,x*np.sin(np.pi*np.arange(len(x))/len(x)),t+i*.19,v)
for e_ in C["efeitos"]: globals()[e_[0]](*e_[1:])
ir=R.normal(size=int(1.1*sr))*np.exp(-np.arange(int(1.1*sr))/sr*5);ir/=np.sqrt((ir**2).sum())
mus=mus+.22*fftconvolve(mus,ir)[:len(mus)]
for n_,b_,pk in(("trilha",mus,.6),("efeitos",fx,.7)):
    b_=b_[:N];b_[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));sf.write(n_+".wav",b_/abs(b_).max()*pk,sr)
