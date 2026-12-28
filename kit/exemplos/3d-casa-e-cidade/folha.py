# python3 folha.py a [colunas] [t...] : um quadro por cena numa folha única
import sys,subprocess,threading,http.server,functools,os,base64,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);x=b.new_page(viewport=dict(width=1080,height=1920));er=[];x.on("pageerror",lambda e:er.append(str(e)));x.goto(f"http://127.0.0.1:{sv.server_port}/{sys.argv[1]}.html")
    x.wait_for_function("window.OK||window.ERRO",timeout=90000);e=x.evaluate("window.ERRO||''")
    if e:print(e);sys.exit(1)
    n=int(sys.argv[2]);ts=[float(t) for t in sys.argv[3:]]
    if not ts:
        c=x.evaluate("window.CORTES")+[x.evaluate("window.FIM")];ts=[0]+[round(a+(z-a)*.6,2) for a,z in zip(c,c[1:])]
    w=270 if n>5 else 360;h=w*16//9;im=Image.new("RGB",(n*w,-(-len(ts)//n)*h))
    for i,t in enumerate(ts):
        q=Image.open(io.BytesIO(base64.b64decode(x.evaluate(f"(draw({t}),C.toDataURL('image/jpeg',.9))").split(",")[1]))).resize((w,h));ImageDraw.Draw(q).text((6,4),str(t),fill="red");im.paste(q,(i%n*w,i//n*h))
    im.save("folha_%s.jpg"%sys.argv[1],quality=85);print(len(ts),im.size,x.evaluate("window.FIM"),er[:3]);b.close()
