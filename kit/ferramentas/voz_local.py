"""Vozes gratuitas, sem crédito de marca. Uso: python3 voz_local.py falas.json VOZ [velocidade]
falas.json: [["texto como se fala", pausa_depois], ...]  (escreva os anos por extenso)
VOZ: st0 a st9 (Supertonic 3: st0-st4 femininas, st5-st9 masculinas) ou pf_dora, pm_alex, pm_santa (Kokoro)
Gera voz.wav, voz.mp3 e tempos.json ([inicio, fim] de cada fala). Confere a fala com um transcritor.
Preparo (uma vez por execução):
  pip install --break-system-packages sherpa-onnx kokoro-onnx soundfile librosa
  B=https://github.com/k2-fsa/sherpa-onnx/releases/download
  curl -sSLO $B/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2   (sha256 82fa96f91c4ef8abaae3a14a3f4153facf88bed821d1f7331cec2700f432c427)
  curl -sSLO $B/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2
  tar xf cada um. Para Kokoro: kokoro-v1.0.onnx e voices-v1.0.bin em
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/
"""
import sys,json,glob,subprocess,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
F=json.load(open(sys.argv[1]));V=sys.argv[2];SP=float(sys.argv[3]) if len(sys.argv)>3 else 1.05
if V.startswith("st"):
    D=glob.glob("sherpa-onnx-supertonic-3*/")[0]
    T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(D+"duration_predictor.int8.onnx",D+"text_encoder.int8.onnx",D+"vector_estimator.int8.onnx",D+"vocoder.int8.onnx",D+"tts.json",D+"unicode_indexer.bin",D+"voice.bin"),num_threads=2)))
    def fala(x):
        c=s.GenerationConfig();c.sid=int(V[2:]);c.speed=SP;c.num_steps=24;c.extra={"lang":"pt"};g=T.generate(x,c);return np.array(g.samples),g.sample_rate
else:
    from kokoro_onnx import Kokoro
    K=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin");fala=lambda x:K.create(x,voice=V,speed=SP,lang="pt-br")
o=[];t=.08;an=[]
for x,g in F:
    a,sr=fala(x);z=np.where(abs(a)>.012)[0];a=a[max(0,z[0]-500):z[-1]+1800];a=a/abs(a).max()*.8;d=len(a)/sr;an.append([round(t,3),round(t+d,3)]);o+=[a,np.zeros(int(g*sr))];t+=d+g
a=np.concatenate([np.zeros(int(.08*sr))]+o).astype(np.float32);sf.write("voz.wav",a,sr);json.dump(an,open("tempos.json","w"))
subprocess.run("ffmpeg -v error -y -i voz.wav -ar 44100 -b:a 192k voz.mp3".split(),check=True)
A=glob.glob("sherpa-onnx-nemo-parakeet*/")[0];R=s.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",model_type="nemo_transducer",num_threads=2)
q=R.create_stream();q.accept_waveform(16000,librosa.resample(a,orig_sr=sr,target_sr=16000));R.decode_stream(q)
print("duracao",round(len(a)/sr,2));print("tempos",an);print("ouvido:",q.result.text)
