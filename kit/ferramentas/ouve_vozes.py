import glob,json,sys,subprocess,os,difflib,re,unicodedata,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
sys.path.insert(0,"/home/claude/rot");from d import D
A=glob.glob("/home/claude/tts/sherpa-onnx-nemo*/")[0];R=s.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",model_type="nemo_transducer",num_threads=2)
n=lambda w:re.sub(r"\W","",unicodedata.normalize("NFD",w).encode("ascii","ignore").decode().lower())
T={d[0]:d for d in D}
for l in open("lista.txt"):
    f,k,u=l.split();os.makedirs(f,exist_ok=True);src=glob.glob(f"/mnt/user-data/uploads/{u}*")[0];subprocess.run(["cp",src,f"{f}/{k}.mp3"]);subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-ac","1","-ar","44100",f"{f}/{k}.wav"])
    a,sr=sf.read(f"{f}/{k}.wav");q=R.create_stream();q.accept_waveform(16000,np.concatenate([np.zeros(8000),librosa.resample(a,orig_sr=sr,target_sr=16000),np.zeros(8000)]).astype("float32"));R.decode_stream(q);W=[]
    for t,x in zip(q.result.tokens,q.result.timestamps):
        if t.startswith((" ","▁")) or not W:W.append([t.strip(" ▁"),round(max(0,x-.5),2)])
        else:W[-1][0]+=t
    W=[w for w in W if n(w[0])];json.dump(W,open(f"{f}/{k}.json","w"),ensure_ascii=False)
    tx=[n(w) for y in T[f][5].split("\n") if y[0]==k for w in re.sub(r"\[[^\]]*\]","",y[2:]).split() if n(w)]
    B=[n(w[0]) for w in W];m=difflib.SequenceMatcher(None,tx,B);print(f"\n{f} {k} {len(a)/sr:.1f}s igual {m.ratio():.2f}",[(tx[a:b],B[c:d]) for o,a,b,c,d in m.get_opcodes() if o!="equal"])
