# Quadros: python3 gravar3d.py a.html q 0.5 2 ...  | Vídeo: python3 gravar3d.py a.html v saida.mp4 q0 q1
import sys,base64,subprocess,os,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);x=b.new_page(viewport=dict(width=1080,height=1920));er=[]
    x.on("pageerror",lambda e:er.append(str(e)));x.goto(f"http://127.0.0.1:{sv.server_port}/{sys.argv[1]}")
    x.wait_for_function("window.OK||window.ERRO",timeout=90000);e=x.evaluate("window.ERRO||''")
    if e:print(e);sys.exit(1)
    x.evaluate("ready");fr=lambda t:base64.b64decode(x.evaluate(f"(draw({t}),C.toDataURL('image/jpeg',.92))").split(",")[1])
    if sys.argv[2]=="q":
        t0=time.time()
        for t in sys.argv[3:]:open(f"q_{float(t):05.2f}.jpg","wb").write(fr(float(t)))
        print("s/quadro",round((time.time()-t0)/len(sys.argv[3:]),2),"fim",x.evaluate("window.FIM"),er)
    else:
        o,a,z=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);tmp="tmp_"+os.path.basename(o)
        ff=subprocess.Popen(f"ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 {tmp}".split(),stdin=subprocess.PIPE)
        for n in range(a,z):ff.stdin.write(fr(n/30))
        ff.stdin.close();assert ff.wait()==0 and not er,er;os.rename(tmp,o);print(o,"ok",flush=True)
    b.close()
