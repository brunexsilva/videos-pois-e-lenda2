# python3 gera.py pasta : falas.json [[texto com *destaque*, pausa, voz, velocidade, tom, texto_falado?]] -> voz.mp3, tempos.json, pal.json (vozes gratuitas, tempo de cada palavra)
import sys,json,glob,subprocess,re,difflib,unicodedata,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
d=sys.argv[1];F=json.load(open(d+"/falas.json"));SR=44100
D=glob.glob("sherpa-onnx-supertonic-3*/")[0]
T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(D+"duration_predictor.int8.onnx",D+"text_encoder.int8.onnx",D+"vector_estimator.int8.onnx",D+"vocoder.int8.onnx",D+"tts.json",D+"unicode_indexer.bin",D+"voice.bin"),num_threads=2)))
A=glob.glob("asr/sherpa*/")[0];R=s.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",model_type="nemo_transducer",num_threads=2)
lim=lambda w:re.sub(r"\W","",unicodedata.normalize("NFD",w).encode("ascii","ignore").decode().lower())
def ouve(a):
    q=R.create_stream();q.accept_waveform(16000,np.concatenate([np.zeros(8000),librosa.resample(a,orig_sr=SR,target_sr=16000),np.zeros(8000)]).astype(np.float32));R.decode_stream(q);r=q.result;W=[]
    for k,t in zip(r.tokens,r.timestamps):
        if k.startswith((" ","▁")) or not W:W.append([k.strip(" ▁"),t-.5])
        else:W[-1][0]+=k
    return r.text,[w for w in W if lim(w[0])]
out=[np.zeros(int(.06*SR))];t=.06;pal=[];tp=[]
for f in F:
    x,g,v,vel,tom=f[:5];txt=f[5] if len(f)>5 else x.replace("*","")
    melhor=None
    for tent in range(4):
        c=s.GenerationConfig();c.sid=v;c.speed=vel;c.num_steps=24+tent*2;c.extra={"lang":"pt"};r=T.generate(txt,c);a=np.array(r.samples)
        sf.write("g.wav",a,r.sample_rate);subprocess.run(["ffmpeg","-v","error","-y","-i","g.wav"]+(["-af",f"rubberband=pitch={tom}:formant=shifted"] if tom!=1 else [])+["-ar",str(SR),"-ac","1","g2.wav"],check=True);a=sf.read("g2.wav")[0]
        z=np.where(abs(a)>.012)[0];a=a[max(0,z[0]-400):z[-1]+1500];a=a/abs(a).max()*.8
        o,W=ouve(a);m=difflib.SequenceMatcher(None," ".join(map(lim,txt.split()))," ".join(lim(w[0]) for w in W)).ratio()
        if not melhor or m>melhor[0]:melhor=(m,a,o,W)
        if m>.93:break
    m,a,o,W=melhor;n=len(a)/SR;ws=x.split();ini=[None]*len(ws);A1=[lim(w) for w in ws];B1=[lim(w[0]) for w in W]
    for i,j,k in difflib.SequenceMatcher(None,A1,B1).get_matching_blocks():
        for q in range(k):ini[i+q]=max(0,W[j+q][1]-.02)
    ini[0]=0;kn=[i for i in range(len(ws)) if ini[i] is not None]+[len(ws)];ini.append(n)
    for a0,b0 in zip(kn,kn[1:]):
        L=[len(w)+1 for w in ws[a0:b0]];S=0
        for q in range(1,b0-a0):S+=L[q-1];ini[a0+q]=ini[a0]+(ini[b0]-ini[a0])*S/sum(L)
    pal.append([[w,round(t+ini[i],3),round(t+max(ini[i]+.08,ini[i+1]-.03),3)] for i,w in enumerate(ws)]);tp.append([round(t,3),round(t+n,3)])
    print(round(m,2),round(t,2),"|",txt,"|",o);out+=[a,np.zeros(int(g*SR))];t+=n+int(g*SR)/SR
sf.write(d+"/v.wav",np.concatenate(out),SR);subprocess.run(["ffmpeg","-v","error","-y","-i",d+"/v.wav","-b:a","192k",d+"/voz.mp3"],check=True)
json.dump(tp,open(d+"/tempos.json","w"));json.dump(pal,open(d+"/pal.json","w"),ensure_ascii=False);print("fim",tp[-1][1])
