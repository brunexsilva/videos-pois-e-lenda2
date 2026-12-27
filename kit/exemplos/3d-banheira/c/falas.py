# pato (st7) e voz do ralo (st9)
import json,subprocess,os,numpy as np,soundfile as sf
F=[("d","Nesta banheira, é proibido puxar a tampa do ralo!",.12,1.05),
("d","O último que puxou, nunca mais voltou.",.16,1.0),
("d","Eu sou novo aqui. Me acharam na praia, e perguntaram o meu nome.",.1,1.1),
("d","Eu só sabia gritar: socorro! Pronto. Agora eu me chamo Socorro.",.18,1.08),
("d","Aí, de madrugada, uma voz saiu do ralo.",.25,.98),
("v","Socorro!",.3,.8),
("d","Ela sabe o meu nome?",.14,1.05),
("d","Eu tampei os ouvidos! E eu nem tenho ouvido!",.15,1.12),
("v","Socorro! Puxa a tampa!",.22,.88),
("d","Eu puxei! A água virou um redemoinho, e todo mundo fugiu!",.15,1.12),
("d","E lá de dentro, saiu o patinho que tinha sumido.",.2,1.02),
("d","Ele não estava me chamando. Ele estava pedindo socorro!",.22,1.05),
("d","Hoje ninguém mais tem medo do ralo. Só que ficou um problema.",.15,1.08),
("d","Quando alguém grita socorro, ninguém sabe se é comigo!",.1,1.05)]
os.chdir('c');out=[];tp=[];t=.08;sr=44100
for i,(q,x,g,v) in enumerate(F):
    f=f"f{i}.wav";json.dump([[x,.05]],open("um.json","w"))
    r=subprocess.run(["python3","../voz_local.py","um.json","st7" if q=="d" else "st9",str(v)],capture_output=True,text=True).stdout
    a="rubberband=pitch=1.26:formant=shifted" if q=="d" else "rubberband=pitch=0.92,aecho=0.8:0.7:70|140:0.35|0.22,lowpass=f=3800"
    subprocess.run(["ffmpeg","-v","error","-y","-i","voz.wav","-af",a+",aresample=44100",f],check=True)
    s,_=sf.read(f);z=np.where(abs(s)>.012)[0];s=s[max(0,z[0]-300):z[-1]+1500];s=s/np.sqrt((s**2).mean())*.12;s=np.clip(s,-.95,.95)
    d=len(s)/sr;tp.append([round(t,3),round(t+d,3)]);out+=[s,np.zeros(int(g*sr))];t+=d+g;print(i,tp[-1],r.split("ouvido:")[-1].strip())
a=np.concatenate([np.zeros(int(.08*sr))]+out);sf.write("voz.wav",a.astype(np.float32),sr);json.dump(tp,open("tempos.json","w"));subprocess.run("ffmpeg -v error -y -i voz.wav -b:a 192k voz.mp3".split());print(round(len(a)/sr,2))
