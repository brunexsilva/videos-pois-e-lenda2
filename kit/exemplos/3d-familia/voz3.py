import json,numpy as np,soundfile as sf,subprocess
SR=44100;V=1.1
A={k:sf.read(f"in/{k}.wav")[0] for k in("nar","mae","vo")};W={k:[w for w in json.load(open(f"in/{k}.json")) if any(c.isalnum() for c in w[0])] for k in A}
F=json.load(open("r/falas.json"))
N=[(0,2.97),(3.24,6.0),(6.18,6.9),(7.15,8.75),(9.03,10.98),(11.2,12.53),(12.72,15.75),(15.94,16.92),(17.05,19.38),(19.54,20.5),None,(21.68,23.24),(23.46,24.99),(25.36,26.9),(27.1,30.32),(30.46,33.58),(33.72,36.42),(36.52,38.85),(38.98,40.3),None]
S=[[("nar",*n)] if n else None for n in N];S[10]=[("mae",.33,1.25),("nar",20.66,21.42)];S[19]=[("vo",.22,2.15)]
r=lambda a:np.sqrt((a[abs(a)>.02]**2).mean());G={"nar":1,"mae":1.15*r(A["nar"])/r(A["mae"]),"vo":r(A["nar"])/r(A["vo"])};print(G)
buf=[np.zeros(int(.05*SR))];t=.05;pal=[];tp=[]
for i,(f,seg) in enumerate(zip(F,S)):
    ds=f[0].split();P=[];t0=t
    for j,(k,a,b) in enumerate(seg):
        x=A[k][int(a*SR):int(b*SR)].copy()*G[k];n=300;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
        ws=[w for w in W[k] if a-.25<=w[1]<b-.05] if len(seg)==1 or k=="mae" else [w for w in W[k] if a-.1<=w[1]<b-.05]
        P+=[max(t,t+w[1]-a) for w in ws];buf.append(x);t+=len(x)/SR
        if j<len(seg)-1:buf.append(np.zeros(int(.06*SR)));t+=int(.06*SR)/SR
    assert len(P)==len(ds),(i,len(P),ds)
    E=P[1:]+[t];pal.append([[d,round(p/V,3),round(max(p+.1,e-.03)/V,3)] for d,p,e in zip(ds,P,E)]);tp.append([round(t0/V,3),round((t-.03)/V,3)])
    g=int(f[1]*.7*V*SR);buf.append(np.zeros(g));t+=g/SR
a=np.concatenate(buf);a=np.tanh(a*.95/abs(A["nar"]).max());sf.write("r/v.wav",a,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i","r/v.wav","-af",f"rubberband=tempo={V}","-b:a","192k","r/voz.mp3"],check=True)
json.dump(tp,open("r/tempos.json","w"));json.dump(pal,open("r/pal.json","w"),ensure_ascii=False);print("fim",tp[-1][1],[x[0] for x in tp])
