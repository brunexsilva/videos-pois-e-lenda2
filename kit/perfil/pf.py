import sys,threading,http.server,functools,os,base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for m,w,h in(("foto",1600,1600),("capa",2560,1440)):
        x=b.new_page();x.goto(f"http://127.0.0.1:{sv.server_port}/pf.html?m={m}");x.wait_for_function("window.OK||window.ERRO",timeout=90000);e=x.evaluate("window.ERRO||''")
        if e:print(e);sys.exit(1)
        im=Image.open(io.BytesIO(base64.b64decode(x.evaluate(f"FOTO({w},{h})").split(",")[1]))).convert("RGB");im.save(f"perfil/{m}0.png")
    # letreiro com a mesma fonte
    x=b.new_page(viewport=dict(width=2560,height=1440));css=open("fontes.css").read()
    x.set_content(f"""<style>{css}body{{margin:0;width:2560px;height:1440px;position:relative;font-family:FR;font-weight:700;background:transparent}}
.t{{position:absolute;left:50%;top:528px;transform:translateX(-50%) rotate(-2.5deg);white-space:nowrap;font-size:158px;line-height:1;color:#fff;-webkit-text-stroke:26px #1a1330;paint-order:stroke fill;letter-spacing:2px}}.t b{{color:#ffd21f}}
.s{{position:absolute;left:50%;top:706px;transform:translateX(-50%);white-space:nowrap;font-size:36px;color:#fff;background:#1a1330;border-radius:60px;padding:12px 34px}}</style><svg style='position:absolute;left:0;top:0' width=2560 height=1440><g transform='translate(1280 660) rotate(-2.5)' font-family=FR font-weight=700 font-size=158 text-anchor=middle stroke='#1a1330' stroke-width=28 stroke-linejoin=round paint-order=stroke><text letter-spacing=2 fill='#fff'>EXAGEREI <tspan fill='#ffd21f'>3D</tspan></text></g></svg><div class=s>a história é simples, a gente é que exagera</div>""");x.wait_for_timeout(500);x.screenshot(path="perfil/letra.png",omit_background=True);b.close()
