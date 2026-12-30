# python3 corta.py pasta velocidade : raw.mp3 + falas.json [[texto com *destaque*, pausa depois]] -> voz.mp3, tempos.json, pal.json (tempo de cada palavra)
import sys,json,os,re,glob,subprocess,numpy as np,soundfile as sf
d,vel=sys.argv[1],float(sys.argv[2]);F=json.load(open(d+"/falas.json"));sr=44100
subprocess.run(["ffmpeg","-v","error","-y","-i",d+"/raw.mp3","-ac","1","-ar","44100",d+"/raw.wav"],check=True);a,_=sf.read(d+"/raw.wav")
W=json.load(open(d+"/w.json"))["media"][0].get("words")
if W:W=[(w["text"],w["start"],w["end"]) for w in W if w["type"]=="word" and not w["text"].startswith("[") and not w["text"].endswith("]")]
else:
    import librosa,sherpa_onnx as s
    A=glob.glob("asr/sherpa*/")[0];R=s.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",model_type="nemo_transducer",num_threads=2)
    q=R.create_stream();q.accept_waveform(16000,librosa.resample(a,orig_sr=sr,target_sr=16000));R.decode_stream(q);r=q.result;W=[]
    for k,t in zip(r.tokens,r.timestamps):
        if k.startswith((" ","▁")) or not W:W.append([k.strip(" ▁"),t,t+.12])
        else:
            W[-1][0]+=k
            if re.search(r"\w",k):W[-1][2]=t+.12
    W=[w for w in W if re.search(r"\w",w[0])]
T=[x.replace("*","").split() for x,_ in F];n=sum(map(len,T));print(len(W),n)
if len(W)!=n:print([w[0] for w in W]);print(sum(T,[]));sys.exit(1)
en=np.convolve(abs(a),np.ones(882)/882,"same");alto=en>.006
# limites reais: silêncio entre palavras
out=[np.zeros(int(.06*sr))];t=.06;pal=[];tp=[];i=0;N=[]
for x,g in F:
    for _ in x.split():N.append(0)
    N[-1]=g
seg=[];pos=int(max(0,np.argmax(alto)/sr-.03)*sr);cur=[]
mapa=[];o=0
for i,(w,b,e) in enumerate(W):
    prox=W[i+1][1] if i+1<len(W) else len(a)/sr
    # menor energia entre meio da palavra e o início da próxima
    i0=int((b+e)/2*sr);i1=int(min(prox+.05,len(a)/sr)*sr);z=~alto[i0:i1];
    # maior trecho de silêncio
    best=(0,0);k=0
    dz=np.diff(np.concatenate([[0],z.astype(int),[0]]));I=np.where(dz==1)[0];J=np.where(dz==-1)[0]
    if len(I):m=np.argmax(J-I);best=(I[m],J[m])
    L=(best[1]-best[0])/sr;last=i==len(W)-1
    alvo=N[i] if N[i] else (.2 if L>.3 else None)
    if alvo is not None or last:
        if L<.04 and not last:c0=c1=int(e*sr)
        else:c0=i0+best[0]+int(.03*sr) if L>=.04 else len(a);c1=i0+best[1]-int(.02*sr) if L>=.04 else len(a)
        mapa.append((pos,c0,alvo or .1));pos=max(c0,c1)
buf=[np.zeros(int(.06*sr))];tt=.06;mm=[]
for p,q,g in mapa:
    s=a[p:q].copy();f=min(200,len(s)//2);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
    mm.append((p/sr,q/sr,tt));buf+=[s,np.zeros(int(g*vel*sr))];tt+=len(s)/sr+int(g*vel*sr)/sr
def nt(x):
    for p,q,o in mm:
        if x<=q+.02:return (o+max(0,x-p))/vel
    return tt/vel
k=0
for (x,(xo,_)) in zip(T,F):
    xo=xo.split();ws=[[xo[j],round(float(nt(W[k+j][1]+.001)),3),round(float(nt(W[k+j][2])),3)] for j,w in enumerate(x)];k+=len(x);pal.append(ws);tp.append([ws[0][1],ws[-1][2]])
sf.write(d+"/v.wav",np.concatenate(buf),sr);subprocess.run(["ffmpeg","-v","error","-y","-i",d+"/v.wav","-af",f"rubberband=tempo={vel}","-b:a","192k",d+"/voz.mp3"],check=True)
json.dump(tp,open(d+"/tempos.json","w"));json.dump(pal,open(d+"/pal.json","w"),ensure_ascii=False)
print("fim",tp[-1][1]);print([x[0] for x in tp])
