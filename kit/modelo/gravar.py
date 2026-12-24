# Quadros de teste: python3 gravar.py q 0.5 2.6   |   Video sem som: python3 gravar.py v cena.mp4 0 120  (quadros a 30 fps)
import sys,base64,subprocess,time,os
from playwright.sync_api import sync_playwright
def pg(p):
    b=p.chromium.launch(); x=b.new_page(viewport=dict(width=1080,height=1920)); er=[]
    x.on("pageerror",lambda e:er.append(str(e))); x.goto("file://"+os.path.abspath("index.html")); x.evaluate("ready"); return b,x,er
def fr(x,t,cap="true"): return base64.b64decode(x.evaluate(f"(draw({t},{cap}),C.toDataURL('image/jpeg',.92))").split(",")[1])
if __name__=="__main__":
  with sync_playwright() as p:
    b,x,er=pg(p)
    if sys.argv[1]=="q":
        t0=time.time()
        for t in sys.argv[2:]: open(f"q_{float(t):05.2f}.jpg","wb").write(fr(x,t))
        print((time.time()-t0)/len(sys.argv[2:]),er)
    else:
        o,f0,f1=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
        ff=subprocess.Popen(f"ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}".split(),stdin=subprocess.PIPE)
        for n in range(f0,f1): ff.stdin.write(fr(x,n/30))
        ff.stdin.close(); assert ff.wait()==0 and not er,er; os.rename(f"tmp_{o}",o); print(o,"ok")
    b.close()
