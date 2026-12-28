import sys,glob,librosa,sherpa_onnx as s
A=glob.glob("asr/sherpa*/")[0];R=s.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",model_type="nemo_transducer",num_threads=2)
for f in sys.argv[1:]:
    a,_=librosa.load(f,sr=16000);o=''
    q=R.create_stream();q.accept_waveform(16000,a);R.decode_stream(q);print(f,round(len(a)/16000,1),q.result.text)
