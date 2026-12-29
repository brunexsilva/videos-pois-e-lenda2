import subprocess,numpy as np,soundfile as sf
def ld(f):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-ac","1","-ar","44100","t.wav"],check=True);return sf.read("t.wav")[0]
n,m,m2=ld("m/nar.mp3"),ld("m/mae.mp3"),ld("m/mae2.mp3");sr=44100
def q(a,x,y):
    e=np.convolve(a*a,np.ones(1764)/1764,"same");i=int(x*sr);j=i+np.argmin(e[i:int(y*sr)]);print(round(j/sr,2),round(e[j]**.5,4));return j
rms=lambda a:np.sqrt((a[abs(a)>.02]**2).mean())
m=m*rms(n)/rms(m)*1.1
m2=m2*rms(n)/rms(m2)*1.1
a,b=q(n,33.0,33.5),q(n,35.0,35.5);c=q(m,1.75,2.5);z=np.zeros(int(.12*sr))
sf.write("m/junto.wav",np.clip(np.concatenate([n[:a],z,m2,z,n[a:b],z,m[c:],z,n[b:],z]),-1,1),sr)
subprocess.run("ffmpeg -v error -y -i m/junto.wav -b:a 256k m/raw.mp3".split());open("m/w.json","w").write('{"media":[{}]}')
