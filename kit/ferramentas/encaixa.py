# python3 encaixa.py pasta [velocidade] : junta as vozes gravadas pelo dono. Na pasta: linhas.json [[letra, fala]], X.mp3 e X.json (palavras com o tempo, [[palavra, início]]) por letra.
# Sai: voz.mp3, tempos.json, pal.json e falas.json, no mesmo formato de corta.py e gera.py.
import sys,json,re,difflib,unicodedata,subprocess,numpy as np,soundfile as sf
d=sys.argv[1];V=float(sys.argv[2]) if len(sys.argv)>2 else 1.08;SR=44100
n=lambda w:re.sub(r"\W","",unicodedata.normalize("NFD",w).encode("ascii","ignore").decode().lower())
L=json.load(open(d+"/linhas.json"));T=[re.sub(r"\[[^\]]*\]\s*","",x).split() for _,x in L];S=[None]*len(L);A={}
for k in dict.fromkeys(a for a,_ in L):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{d}/{k}.mp3","-ac","1","-ar",str(SR),f"{d}/{k}.wav"],check=True);a=sf.read(f"{d}/{k}.wav")[0];W=json.load(open(f"{d}/{k}.json"));A[k]=a
    ix=[(i,j) for i,(q,_) in enumerate(L) if q==k for j in range(len(T[i]))];X=[n(T[i][j]) for i,j in ix];B=[n(w[0]) for w in W];ini=[None]*len(X)
    for o,p,q,r,s in difflib.SequenceMatcher(None,X,B,False).get_opcodes():
        if o=="equal":
            for z in range(q-p):ini[p+z]=W[r+z][1]
        elif q>p and s>r:
            t0=W[r][1];t1=W[s][1] if s<len(W) else W[s-1][1]+.4;le=[len(x)+1 for x in X[p:q]]
            for z in range(q-p):ini[p+z]=t0+(t1-t0)*sum(le[:z])/sum(le)
    for z in range(len(ini)):
        if ini[z] is None:
            c=next((ini[y] for y in range(z+1,len(ini)) if ini[y] is not None),len(a)/SR-.1);b=ini[z-1] if z else 0;ini[z]=b+(c-b)/2
    en=np.convolve(abs(a),np.ones(1323)/1323,"same");viv=np.flatnonzero(en>.006);seg=[]
    P=[z for z in range(len(ix)) if ix[z][1]==0]
    cort=[max(0,viv[0]/SR-.12)]
    for z in P[1:]:
        i0=int((ini[z-1]+.12)*SR);i1=int((ini[z]+.12)*SR);i1=max(i1,i0+1000);e=en[i0:i1];b=np.flatnonzero(e<max(.004,e.min()*1.5));g=np.split(b,np.flatnonzero(np.diff(b)>1)+1);g=max(g,key=len);cort.append(((i0+g[0])/SR,(i0+g[-1])/SR))
    fim=viv[-1]/SR+.06
    for q,z in enumerate(P):
        i=ix[z][0];a0=cort[q] if q==0 else max(cort[q][0],cort[q][1]-.05);a1=min(cort[q+1][1],cort[q+1][0]+.06) if q+1<len(P) else fim
        S[i]=(k,a0,a1,[ini[z+j] for j in range(len(T[i]))])
r=lambda a:np.sqrt((a[abs(a)>.02]**2).mean());k0=L[0][0];G={k:float(np.clip(r(A[k0])/r(A[k]),.25,3)) for k in A};print({k:round(v,2) for k,v in G.items()})
buf=[np.zeros(int(.05*SR))];t=.05;pal=[];tp=[];F=[]
for i,(k,a,b,I) in enumerate(S):
    x=A[k][int(a*SR):int(b*SR)].copy()*G[k];m=300;x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
    P=[];u=t
    for w in I:u=max(u,min(t+w-a,t+b-a-.08));P.append(u);u+=.04
    E=P[1:]+[t+b-a];mark=[re.sub(r"^(\W*)(.*?)(\W*)$",r"\1*\2\3*",w) if n(w) and w.upper()==w and len(n(w))>1 else w for w in T[i]]
    pal.append([[z,round(p/V,3),round(max(p+.1,e-.03)/V,3)] for z,p,e in zip(mark,P,E)]);tp.append([round(t/V,3),round((t+b-a-.03)/V,3)])
    buf.append(x);t+=len(x)/SR;ult=T[i][-1];g=.3 if ult.endswith("...") else .26 if i+1<len(S) and S[i+1][0]!=k else .16;g=int(g*V*SR);buf.append(np.zeros(g));t+=g/SR;F.append([" ".join(mark),round(g/SR/V,2),k])
a=np.concatenate(buf);a=np.tanh(a*.95/abs(A[k0]).max());sf.write(d+"/v.wav",a,SR);subprocess.run(["ffmpeg","-v","error","-y","-i",d+"/v.wav","-af",f"rubberband=tempo={V}","-b:a","192k",d+"/voz.mp3"],check=True)
for k,v in(("tempos",tp),("pal",pal),("falas",F)):json.dump(v,open(f"{d}/{k}.json","w"),ensure_ascii=False)
print("fim",tp[-1][1],min(b-a for a,b in tp))
