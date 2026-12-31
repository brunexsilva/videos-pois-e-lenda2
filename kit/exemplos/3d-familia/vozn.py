import json,numpy as np,soundfile as sf,subprocess
SR=44100;V=1.1;d="n"
A={k:sf.read(f"in/{k}.wav")[0] for k in("nar","mae","vo")};W={k:[w for w in json.load(open(f"in/{k}.json")) if any(c.isalnum() for c in w[0])] for k in A}
F=json.load(open(d+"/falas.json"))
en=np.convolve(abs(A["nar"]),np.ones(1323)/1323,"same")
def m(t,j=.13):i=int((t-j)*SR);return (i+np.argmin(en[i:int((t+j)*SR)]))/SR
c=[m(x) for x in(13.12,14.47,15.66,22.85,24.0,29.36)];print(c)
S=[("nar",0,3.02),("nar",3.38,5.45),("nar",5.7,7.6),("nar",7.88,9.5),("nar",9.68,11.28),("nar",11.44,c[0]),("nar",c[0],c[1]),("nar",c[1],c[2]),("nar",c[2],17.83),("nar",17.84,20.7),("nar",20.8,c[3]),("nar",c[3],c[4]),("nar",c[4],25.25),("nar",25.45,27.78),("mae",.2,2.75),("mae",3.18,5.42),("nar",27.94,c[5]),("nar",c[5],31.12),("nar",31.14,32.0),("nar",32.36,34.4),("vo",.08,2.1),("vo",2.58,3.9)]
r=lambda a:np.sqrt((a[abs(a)>.02]**2).mean());G={k:r(A["nar"])/r(A[k]) for k in A};print(G)
buf=[np.zeros(int(.05*SR))];t=.05;pal=[];tp=[];o={"nar":0,"mae":0,"vo":0}
for f,(k,a,b) in zip(F,S):
    ds=f[0].split();x=A[k][int(a*SR):int(b*SR)].copy()*G[k];n=300;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    ws=W[k][o[k]:o[k]+len(ds)];o[k]+=len(ds);print(ds,[w[0] for w in ws]);P=[max(t,min(t+w[1]-a,t+b-a-.1)) for w in ws];t0=t;buf.append(x);t+=len(x)/SR
    E=P[1:]+[t];pal.append([[z,round(p/V,3),round(max(p+.1,e-.03)/V,3)] for z,p,e in zip(ds,P,E)]);tp.append([round(t0/V,3),round((t-.03)/V,3)])
    g=int(f[1]*.7*V*SR);buf.append(np.zeros(g));t+=g/SR
assert all(o[k]==len(W[k]) for k in o),o
a=np.concatenate(buf);a=np.tanh(a*.95/abs(A["nar"]).max());sf.write(d+"/v.wav",a,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",d+"/v.wav","-af",f"rubberband=tempo={V}","-b:a","192k",d+"/voz.mp3"],check=True)
json.dump(tp,open(d+"/tempos.json","w"));json.dump(pal,open(d+"/pal.json","w"),ensure_ascii=False);print("fim",tp[-1][1],[x[0] for x in tp])
