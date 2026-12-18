#!/usr/bin/env python3
"""visor.py - Mira y MANEJA un Chrome headless (sin ventana) desde una pestana de tu navegador normal.
Sin dependencias (solo Python 3.8+). Pensado para automatizar con Chrome sin que se te cambie la pantalla.

  Atajo: python3 visor.py --chrome   (lanza el Chrome sin ventana si no esta, perfil --perfil=DIR, por defecto ~/chrome-bot)
  Con contrasena (usuario cualquiera): --clave=SECRETA
  Servicio al iniciar sesion (macOS): python3 visor.py --chrome --instalar-servicio
  A mano, 1) Lanza Chrome sin ventana:  "<ruta a Chrome>" --headless=new --remote-debugging-port=9222 --user-data-dir=<tu carpeta de usuario>/chrome-bot about:blank
  2) python3 visor.py            (o: python3 visor.py 9222 8765  = puerto de Chrome, puerto del visor)
  3) Abre http://127.0.0.1:8765/ en tu navegador. Ves la pestana, haces clic, escribis, pegas, arrastras, scroll, copias.
Seguridad: solo escucha en 127.0.0.1 y rechaza peticiones de otras webs (Host/Origin + cabecera propia)."""
import base64, hashlib, json, secrets, os, platform, shutil, socket, struct, subprocess, sys, tempfile, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

_pos = [a for a in sys.argv[1:] if not a.startswith("--")]
_flags = [a for a in sys.argv[1:] if a.startswith("--")]
CHROME_PORT = int(_pos[0]) if len(_pos) > 0 else 9222
PORT = int(_pos[1]) if len(_pos) > 1 else 8765
CLAVE = next((a.split("=", 1)[1] for a in _flags if a.startswith("--clave=")), None)
TOKEN = <SECRETO>(12)
PERFIL = next((a.split("=", 1)[1] for a in _flags if a.startswith("--perfil=")), os.path.expanduser("~/chrome-bot"))

def http_json(ruta):
    with urllib.request.urlopen(f"http://127.0.0.1:{CHROME_PORT}{ruta}", timeout=5) as r:
        return json.loads(r.read().decode())

# ---------------------------------------------------------------- WebSocket --
class WS:
    """Cliente WebSocket minimo, solo lo que CDP necesita. Sin TLS: es loopback."""

    def __init__(self, url, timeout=30):
        if not url.startswith("ws://"):
            raise ValueError(f"esperaba ws://, vino {url[:40]}")
        host_port, _, ruta = url[5:].partition("/")
        ruta = "/" + ruta
        host, _, puerto = host_port.partition(":")
        puerto = int(puerto or 80)

        self.s = socket.create_connection((host, puerto), timeout=timeout)
        self.s.settimeout(timeout)
        clave = <SECRETO>(os.urandom(16)).decode()
        self.s.sendall(
            (
                f"GET {ruta} HTTP/1.1\r\n"
                f"Host: {host}:{puerto}\r\n"
                "Upgrade: websocket\r\n"
                "Connection: Upgrade\r\n"
                f"Sec-WebSocket-Key: {clave}\r\n"
                "Sec-WebSocket-Version: 13\r\n\r\n"
            ).encode()
        )

        cab = b""
        while b"\r\n\r\n" not in cab:
            trozo = self.s.recv(4096)
            if not trozo:
                raise RuntimeError("el navegador corto la conexion durante el handshake")
            cab += trozo
        primera = cab.split(b"\r\n", 1)[0]
        if b" 101 " not in primera:
            raise RuntimeError(f"el navegador rechazo el websocket: {primera.decode(errors='replace')}")
        self.resto = cab.split(b"\r\n\r\n", 1)[1]

    def _leer(self, n):
        while len(self.resto) < n:
            trozo = self.s.recv(1 << 16)
            if not trozo:
                raise RuntimeError("el navegador cerro la conexion")
            self.resto += trozo
        salida, self.resto = self.resto[:n], self.resto[n:]
        return salida

    def _marco(self, opcode, datos):
        m = bytearray([0x80 | opcode])
        n = len(datos)
        mask = os.urandom(4)
        if n < 126:
            m.append(0x80 | n)
        elif n < (1 << 16):
            m.append(0x80 | 126)
            m += struct.pack(">H", n)
        else:
            m.append(0x80 | 127)
            m += struct.pack(">Q", n)
        m += mask
        m += bytes(b ^ mask[i % 4] for i, b in enumerate(datos))
        return bytes(m)

    def enviar(self, texto):
        self.s.sendall(self._marco(0x1, texto.encode()))

    def recibir(self):
        partes = []
        while True:
            b1, b2 = self._leer(2)
            fin, opcode = b1 & 0x80, b1 & 0x0F
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._leer(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._leer(8))[0]
            carga = self._leer(n) if n else b""

            if opcode == 0x9:                      # ping -> pong
                self.s.sendall(self._marco(0xA, carga))
                continue
            if opcode == 0xA:                      # pong suelto
                continue
            if opcode == 0x8:
                raise RuntimeError("el navegador cerro el websocket")
            partes.append(carga)                   # 0x1 texto / 0x0 continuacion
            if fin:
                return b"".join(partes).decode("utf-8", "replace")

    def cerrar(self):
        try:
            self.s.close()
        except OSError:
            pass


# --------------------------------------------------------------------- CDP --
class CDP:
    def __init__(self, ws_url):
        self.ws = WS(ws_url)
        self.n = 0

    def cmd(self, metodo, params=None, sesion=None, espera=30):
        self.n += 1
        mio = self.n
        msg = {"id": mio, "method": metodo, "params": params or {}}
        if sesion:
            msg["sessionId"] = sesion
        self.ws.enviar(json.dumps(msg))

        limite = time.time() + espera
        while time.time() < limite:
            r = json.loads(self.ws.recibir())
            if r.get("id") == mio:
                if "error" in r:
                    raise RuntimeError(f"{metodo}: {r['error'].get('message', r['error'])}")
                return r.get("result", {})
            # cualquier otra cosa es un evento; lo ignoramos
        raise TimeoutError(f"{metodo} no contesto en {espera}s")

    def cerrar(self):
        self.ws.cerrar()


def _targets():
    c = CDP(http_json("/json/version")["webSocketDebuggerUrl"])
    try: return c.cmd("Target.getTargets")["targetInfos"]
    finally: c.cerrar()

def buscar_chrome():
    cand = [os.environ.get("VISOR_CHROME", ""), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]
    cand += [shutil.which(n) or "" for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")]
    return next((c for c in cand if c and os.path.exists(c)), None)

def chrome_vivo():
    try: http_json("/json/version"); return True
    except Exception: return False

def asegurar_chrome():
    if chrome_vivo(): return
    exe = buscar_chrome()
    if not exe: sys.exit("No encuentro Chrome. Indica la ruta con la variable VISOR_CHROME.")
    os.makedirs(PERFIL, exist_ok=True)
    for f in ("SingletonLock", "SingletonSocket", "SingletonCookie"):
        try: os.remove(os.path.join(PERFIL, f))
        except OSError: pass
    subprocess.Popen([exe, "--headless=new", f"--remote-debugging-port={CHROME_PORT}", f"--user-data-dir={PERFIL}",
                      "--remote-allow-origins=http://127.0.0.1", "--no-first-run", "--no-default-browser-check",
                      "--window-size=1440,900", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(30):
        time.sleep(1)
        if chrome_vivo(): return
    sys.exit("Chrome no levanto el puerto de depuracion.")

def instalar_servicio():
    if platform.system() != "Darwin": sys.exit("--instalar-servicio solo existe para macOS (launchd).")
    ruta = os.path.expanduser("~/Library/LaunchAgents/com.visor.chrome-headless.plist")
    args = [sys.executable, os.path.abspath(__file__), "--chrome", f"--perfil={PERFIL}", str(CHROME_PORT), str(PORT)]
    xml = ("<?xml version=\"1.0\" encoding=\"UTF-8\"?><plist version=\"1.0\"><dict><key>Label</key><string>com.visor.chrome-headless</string>"
           "<key>ProgramArguments</key><array>" + "".join(f"<string>{a}</string>" for a in args) + "</array>"
           "<key>RunAtLoad</key><true/><key>KeepAlive</key><true/><key>AbandonProcessGroup</key><true/></dict></plist>")
    open(ruta, "w").write(xml)
    subprocess.run(["launchctl", "unload", ruta], stderr=subprocess.DEVNULL); subprocess.run(["launchctl", "load", ruta])
    print("Servicio instalado:", ruta, "\nSe desinstala con: launchctl unload", ruta, "&& rm", ruta); sys.exit(0)

L = threading.Lock(); ST = {"c": None, "tid": None, "s": None, "dn": None, "h": None, "known": set()}
SC = {"wl": threading.Lock(), "tx": None, "seq": 0, "data": None, "w": 0, "h": 0, "dialog": None, "ws": None, "cv": threading.Condition()}

def _stream_hilo():
    """Un hilo propio recibe los fotogramas que Chrome EMPUJA (Page.startScreencast): video real, sin sondeo."""
    while True:
        ws = None
        try:
            if not chrome_vivo():
                if "--chrome" in _flags: asegurar_chrome()
                else: time.sleep(1); continue
            pg = pages()
            if not pg: time.sleep(0.5); continue
            ids = [t["targetId"] for t in pg]
            tid = ST["tid"] if ST["tid"] in ids else ids[-1]
            ws = WS(http_json("/json/version")["webSocketDebuggerUrl"], timeout=45); SC["ws"] = ws
            n = [0]
            def send(m, p=None, ses_=None):
                n[0] += 1; msg = {"id": n[0], "method": m, "params": p or {}}
                if ses_: msg["sessionId"] = ses_
                with SC["wl"]: ws.enviar(json.dumps(msg))
                return n[0]
            def evento(r):
                m = r.get("method")
                if m == "Page.screencastFrame":
                    p = r["params"]; send("Page.screencastFrameAck", {"sessionId": p["sessionId"]}, sess[0])
                    with SC["cv"]:
                        SC["data"] = base64.b64decode(p["data"]); SC["w"] = p["metadata"].get("deviceWidth", 0); SC["h"] = p["metadata"].get("deviceHeight", 0)
                        SC["seq"] += 1; SC["cv"].notify_all()
                elif m == "Page.javascriptDialogOpening": SC["dialog"] = r["params"]
                elif m == "Page.javascriptDialogClosed": SC["dialog"] = None
            def rpc(m, p=None, ses_=None):
                i = send(m, p, ses_)
                while True:
                    r = json.loads(ws.recibir())
                    if r.get("id") == i:
                        if "error" in r: raise RuntimeError(r["error"].get("message", "error"))
                        return r.get("result", {})
                    evento(r)
            sess = [rpc("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]]
            SC["tx"] = lambda m, p=None: send(m, p, sess[0])
            rpc("Page.enable", None, sess[0]); rpc("Emulation.setFocusEmulationEnabled", {"enabled": True}, sess[0])
            rpc("Page.startScreencast", {"format": "jpeg", "quality": 70, "everyNthFrame": 1}, sess[0])
            ST["tid"] = tid if ST["tid"] is None else ST["tid"]
            while True: evento(json.loads(ws.recibir()))
        except Exception:
            time.sleep(0.4)
        finally:
            if ws:
                try: ws.cerrar()
                except Exception: pass
            SC["ws"] = None

def reiniciar_stream():
    w = SC.get("ws")
    if w:
        try: w.s.shutdown(socket.SHUT_RDWR)
        except Exception: pass

def conn():
    if ST["c"] is None:
        ST["c"] = CDP(http_json("/json/version")["webSocketDebuggerUrl"]); ST["tid"] = None; ST["s"] = None
    return ST["c"]
def pages(): return [t for t in _targets() if t["type"] == "page"]
def ses(tid=None):
    c = conn(); pg = pages()
    if not pg: return None
    ids = [t["targetId"] for t in pg]
    tid = tid or (ST["tid"] if ST["tid"] in ids else ids[-1])
    if tid != ST["tid"] or not ST["s"]:
        ST["s"] = c.cmd("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]; ST["tid"] = tid; ST["h"] = None
        c.cmd("Emulation.setFocusEmulationEnabled", {"enabled": True}, sesion=ST["s"]); reiniciar_stream()
    return ST["s"]
def cmd(m, p=None, **k):
    try: return conn().cmd(m, p or {}, sesion=ses(), **k)
    except Exception:
        ST["c"] = None; ST["s"] = None
        if "--chrome" in _flags and not chrome_vivo(): asegurar_chrome()
        return conn().cmd(m, p or {}, sesion=ses(), **k)
def ev(expr):
    return cmd("Runtime.evaluate", {"expression": expr, "returnByValue": True})["result"].get("value")

TECLAS = {"Enter": (13, "\r"), "Backspace": (8, ""), "Tab": (9, ""), "Escape": (27, ""), "Delete": (46, ""),
          "ArrowLeft": (37, ""), "ArrowUp": (38, ""), "ArrowRight": (39, ""), "ArrowDown": (40, ""),
          "Home": (36, ""), "End": (35, ""), "PageUp": (33, ""), "PageDown": (34, "")}
def mods(d): return (1 if d.get("alt") else 0) | (2 if d.get("ctrl") else 0) | (4 if d.get("meta") else 0) | (8 if d.get("shift") else 0)
def tecla(d):
    k = d["key"]; m = mods(d)
    if (d.get("meta") or d.get("ctrl")) and k.lower() in ("a", "c", "x"):
        nombre = {"a": "selectAll", "c": "copy", "x": "cut"}[k.lower()]
        cmd("Input.dispatchKeyEvent", {"type": "rawKeyDown", "key": k, "windowsVirtualKeyCode": ord(k.upper()), "modifiers": m, "commands": [nombre]})
        cmd("Input.dispatchKeyEvent", {"type": "keyUp", "key": k, "windowsVirtualKeyCode": ord(k.upper()), "modifiers": m}); return
    if k in TECLAS:
        v, t = TECLAS[k]
        cmd("Input.dispatchKeyEvent", {"type": "rawKeyDown", "key": k, "windowsVirtualKeyCode": v, "nativeVirtualKeyCode": v, "modifiers": m, **({"text": t} if t else {})})
        cmd("Input.dispatchKeyEvent", {"type": "keyUp", "key": k, "windowsVirtualKeyCode": v, "nativeVirtualKeyCode": v, "modifiers": m})
    elif len(k) == 1 and not (d.get("ctrl") or d.get("meta")):
        cmd("Input.insertText", {"text": k})

def raton(tipo, d, boton="left", n=1):
    cmd("Input.dispatchMouseEvent", {"type": tipo, "x": d["x"], "y": d["y"], "button": boton, "clickCount": n,
                                     "buttons": 0 if tipo == "mouseReleased" or (tipo == "mouseMoved" and not d.get("drag")) else {"left": 1, "right": 2}.get(boton, 0)})

JS_PICK = """(function(x,y){document.querySelectorAll('[data-visor]').forEach(e=>e.removeAttribute('data-visor'));
var e=document.elementFromPoint(x,y);if(!e)return null;var s=e.closest('select');
if(s){s.setAttribute('data-visor','sel');return{k:'select',o:[].map.call(s.options,(o,i)=>({t:o.text,i:i,s:o.selected})),m:s.multiple}}
var f=e.closest('input[type=file]')||(e.closest('label')&&e.closest('label').control&&e.closest('label').control.type=='file'?e.closest('label').control:null);
if(f){f.setAttribute('data-visor','file');return{k:'file',a:f.accept||''}}return null})(%s,%s)"""

def api(path, d):
    if path == "/meta":
        return {"w": SC["w"], "h": SC["h"], "seq": SC["seq"], "dialog": SC["dialog"] and {"type": SC["dialog"].get("type"), "msg": SC["dialog"].get("message", "")[:300], "prompt": SC["dialog"].get("defaultPrompt", "")}}
    if SC["dialog"] and path != "/dialog": raise RuntimeError("hay un dialogo abierto en la pagina: aceptalo o cancelalo")
    if path == "/tabs":
        pg = pages(); ses()
        ids = {t["targetId"] for t in pg}
        if ST["known"]:
            for t in pg:
                if t["targetId"] not in ST["known"] and t.get("openerId"): ST["s"] = None; ses(t["targetId"]); break   # pestana abierta por la pagina: la sigo
        ST["known"] = ids
        return {"tabs": [{"id": t["targetId"], "url": t["url"][:120], "title": t["title"][:50]} for t in pg], "cur": ST["tid"]}
    if path == "/ctx":
        return {"c": ev("(function(x,y){var e=document.elementFromPoint(x,y),a=e&&e.closest('a[href]');return{href:a?a.href:'',sel:String(getSelection())}})(%s,%s)" % (d["x"], d["y"]))}
    if path == "/tab": ST["s"] = None; ses(d["id"]); return {}
    if path == "/down": ST["dn"] = (d["x"], d["y"]); raton("mouseMoved", d); raton("mousePressed", d, d.get("b", "left"), d.get("n", 1)); return {}
    if path == "/move": raton("mouseMoved", d, d.get("b", "left")); return {}
    if path == "/up":
        raton("mouseReleased", d, d.get("b", "left"), d.get("n", 1))
        a = ST.get("dn")
        if a and abs(a[0] - d["x"]) + abs(a[1] - d["y"]) > 4:   # arrastre: el headless no selecciona solo, lo hacemos por JS
            ev("(function(a,b,c,e){var ae=document.activeElement;if(ae&&/^(INPUT|TEXTAREA)$/.test(ae.tagName))return;"
               "var r1=document.caretRangeFromPoint(a,b),r2=document.caretRangeFromPoint(c,e);if(r1&&r2)getSelection().setBaseAndExtent(r1.startContainer,r1.startOffset,r2.startContainer,r2.startOffset)})(%s,%s,%s,%s)" % (a[0], a[1], d["x"], d["y"]))
        ST["dn"] = None; return {}
    if path == "/pick": return {"p": ev(JS_PICK % (d["x"], d["y"]))}
    if path == "/setsel":
        ev("(function(i){var s=document.querySelector('[data-visor=sel]');if(!s)return;s.selectedIndex=i;s.dispatchEvent(new Event('input',{bubbles:true}));s.dispatchEvent(new Event('change',{bubbles:true}))})(%d)" % int(d["i"])); return {}
    if path == "/upload":
        carpeta = tempfile.mkdtemp(prefix="visor-"); ruta = os.path.join(carpeta, os.path.basename(d["name"]) or "archivo")
        open(ruta, "wb").write(base64.b64decode(d["b64"]))
        doc = cmd("DOM.getDocument", {"depth": 0})["root"]["nodeId"]
        nid = cmd("DOM.querySelector", {"nodeId": doc, "selector": "[data-visor=file]"})["nodeId"] or cmd("DOM.querySelector", {"nodeId": doc, "selector": "input[type=file]"})["nodeId"]
        if not nid: raise RuntimeError("no hay campo de archivo en la pagina")
        cmd("DOM.setFileInputFiles", {"files": [ruta], "nodeId": nid}); return {"ok": 1}
    if path == "/wheel":
        cmd("Input.dispatchMouseEvent", {"type": "mouseWheel", "x": d["x"], "y": d["y"], "deltaX": d.get("dx", 0), "deltaY": d["dy"]}); return {}
    if path == "/key": tecla(d); return {}
    if path == "/text": cmd("Input.insertText", {"text": d["text"]}); return {}
    if path == "/sel": return {"text": ev("String(getSelection())") or ""}
    if path == "/dialog":
        tx = SC.get("tx")        # lo contesta la misma sesion que lo vio abrirse (Chrome no deja a otra)
        if not tx: raise RuntimeError("sin conexion con la pagina")
        tx("Page.handleJavaScriptDialog", {"accept": bool(d.get("accept")), "promptText": d.get("text", "")})
        for _ in range(40):
            if not SC["dialog"]: break
            time.sleep(0.1)
        return {}
    if path == "/go": cmd("Page.navigate", {"url": d["url"]}); return {}
    if path == "/nav":
        a = d["a"]
        if a == "reload": cmd("Page.reload")
        else:
            h = cmd("Page.getNavigationHistory"); i = h["currentIndex"] + (-1 if a == "back" else 1)
            if 0 <= i < len(h["entries"]): cmd("Page.navigateToHistoryEntry", {"entryId": h["entries"][i]["id"]})
        return {}
    if path == "/close":
        conn().cmd("Target.closeTarget", {"targetId": ST["tid"]}); ST["s"] = None; ST["tid"] = None; return {}
    if path == "/new":
        conn().cmd("Target.createTarget", {"url": d.get("url", "about:blank"), "background": True, "focus": False}); ST["s"] = None; ST["tid"] = None; return {}
    return {}

PAGE = r"""<!doctype html><meta charset=utf-8><title>Chrome headless en vivo</title>
<style>body{margin:0;background:#161616;color:#ddd;font:13px system-ui}#b{display:flex;gap:6px;padding:6px;align-items:center;flex-wrap:wrap}
#b select,#b input,#b button{background:#262626;color:#eee;border:1px solid #444;border-radius:6px;padding:5px 8px}#u{flex:1;min-width:200px}
#st{padding:2px 8px;color:#8a8}#v{position:relative;display:inline-block;outline:none}img{display:block;max-width:100%;cursor:crosshair;user-select:none}
.mn{position:absolute;z-index:5;background:#262626;border:1px solid #666;border-radius:6px;max-height:260px;overflow:auto;box-shadow:0 6px 20px #000a}
.mn div{padding:6px 14px;cursor:pointer;white-space:nowrap}.mn div:hover,.mn .s{background:#0b7a5a}
.bn{display:none;padding:6px 10px;align-items:center;gap:8px}#f{background:#5a4a00}#dg{background:#6b2230}</style>
<div id=b><button id=bk title=Atras>&#8592;</button><button id=fw title=Adelante>&#8594;</button><button id=rl title=Recargar>&#8635;</button>
<select id=t></select><input id=u placeholder="URL y Enter"><button id=n>+ pestana</button><button id=x title="Cerrar pestana">&times;</button><span id=st>conectando...</span></div>
<div id=f class=bn>Esta pagina pide un archivo: <button id=fb>Elegir archivo</button><input id=fi type=file hidden></div>
<div id=dg class=bn><b id=dt></b><span id=dm></span><input id=dp hidden><button id=da>Aceptar</button><button id=dc>Cancelar</button></div>
<div id=v tabindex=0><img id=i draggable=false><div id=m class=mn hidden></div></div>
<script>
const $=id=>document.getElementById(id),HD={'X-Visor':'__TOKEN__'};let W=1,H_=1,down=false,last=0,selpos=null;
async function P(p,d){return (await fetch(p,{method:'POST',headers:HD,body:JSON.stringify(d||{})})).json()}
function stream(){$('i').src='/stream?t=__TOKEN__&r='+Date.now()}
$('i').onerror=()=>{$('st').textContent='sin conexion';setTimeout(stream,1000)};$('i').onload=()=>{$('st').textContent='en vivo'};
async function meta(){try{let r=await P('/meta');if(r.w){W=r.w;H_=r.h}
 let d=r.dialog;$('dg').style.display=d?'flex':'none';if(d){$('dt').textContent=d.type+':';$('dm').textContent=d.msg;$('dp').hidden=d.type!='prompt';if(d.type=='prompt'&&!$('dp').value)$('dp').value=d.prompt||''}}catch(e){}setTimeout(meta,400)}
async function tabs(){try{let r=await P('/tabs');$('t').innerHTML=r.tabs.map(x=>`<option value="${x.id}" ${x.id==r.cur?'selected':''}>${(x.title||x.url).replace(/</g,'&lt;')}</option>`).join('');
 let c=r.tabs.find(x=>x.id==r.cur);if(c&&document.activeElement!=$('u'))$('u').value=c.url}catch(e){}}
$('da').onclick=()=>P('/dialog',{accept:1,text:$('dp').value});$('dc').onclick=()=>P('/dialog',{accept:0});
$('t').onchange=async e=>{await P('/tab',{id:e.target.value});tabs()};
$('u').onkeydown=async e=>{if(e.key=='Enter'){let u=$('u').value;if(!/^[a-z]+:/.test(u))u='https://'+u;await P('/go',{url:u});$('v').focus()}};
$('n').onclick=async()=>{await P('/new');setTimeout(tabs,800)};
$('x').onclick=async()=>{await P('/close');setTimeout(tabs,500)};
for(const [id,a] of [['bk','back'],['fw','fwd'],['rl','reload']])$(id).onclick=()=>P('/nav',{a});
function xy(e){let r=$('i').getBoundingClientRect();return{x:(e.clientX-r.left)/r.width*W,y:(e.clientY-r.top)/r.height*H_}}
function menu(items,at){let m=$('m');m.innerHTML='';items.forEach(o=>{let d=document.createElement('div');d.textContent=o.t;if(o.s)d.className='s';
 d.onmousedown=ev=>{ev.stopPropagation();ev.preventDefault();m.hidden=true;o.f();$('v').focus()};m.appendChild(d)});
 let r=$('i').getBoundingClientRect();m.style.left=(at.x/W*r.width)+'px';m.style.top=(at.y/H_*r.height)+'px';m.hidden=false}
function copiar(t){if(t&&navigator.clipboard)navigator.clipboard.writeText(t).catch(()=>{})}
$('i').onmousedown=async e=>{$('m').hidden=true;e.preventDefault();$('v').focus();
 if(e.button==2){let p=xy(e),r=(await P('/ctx',p)).c||{},it=[{t:'Atras',f:()=>P('/nav',{a:'back'})},{t:'Adelante',f:()=>P('/nav',{a:'fwd'})},{t:'Recargar',f:()=>P('/nav',{a:'reload'})}];
  if(r.sel)it.push({t:'Copiar seleccion',f:()=>copiar(r.sel)});if(r.href){it.push({t:'Copiar enlace',f:()=>copiar(r.href)});it.push({t:'Abrir enlace en pestana nueva',f:async()=>{await P('/new',{url:r.href});setTimeout(tabs,800)}})}
  menu(it,p);return}
 down=true;P('/down',{...xy(e),b:'left',n:e.detail||1})};
$('i').oncontextmenu=e=>e.preventDefault();
$('i').onmousemove=e=>{if(down&&Date.now()-last>40){last=Date.now();P('/move',{...xy(e),drag:1})}};
window.onmouseup=async e=>{if(down){down=false;let p=xy(e);await P('/up',{...p,b:'left',n:e.detail||1});
 let r=await P('/pick',p);if(r.p&&r.p.k=='select')menu(r.p.o.map(o=>({t:o.t,s:o.s,f:()=>P('/setsel',{i:o.i})})),p);$('f').style.display=(r.p&&r.p.k=='file')?'flex':'none';setTimeout(tabs,600)}};
$('fb').onclick=()=>$('fi').click();
$('fi').onchange=()=>{let f=$('fi').files[0];if(!f)return;let rd=new FileReader();rd.onload=async()=>{let b=rd.result.split(',')[1];
 try{await P('/upload',{name:f.name,b64:b});$('f').style.display='none';$('st').textContent='archivo enviado'}catch(e){$('st').textContent='fallo la subida'}$('fi').value=''};rd.readAsDataURL(f)};
$('v').onwheel=e=>{e.preventDefault();let p=xy(e);P('/wheel',{x:p.x,y:p.y,dx:e.deltaX,dy:e.deltaY})};
$('v').onkeydown=e=>{if((e.ctrlKey||e.metaKey)&&e.key=='v')return;
 if((e.ctrlKey||e.metaKey)&&(e.key=='c'||e.key=='x')){P('/key',{key:e.key,ctrl:e.ctrlKey,meta:e.metaKey}).then(()=>P('/sel')).then(r=>copiar(r.text));e.preventDefault();return}
 e.preventDefault();P('/key',{key:e.key,shift:e.shiftKey,ctrl:e.ctrlKey,alt:e.altKey,meta:e.metaKey})};
$('v').onpaste=e=>{e.preventDefault();P('/text',{text:e.clipboardData.getData('text')})};
stream();meta();tabs();setInterval(tabs,3000);$('v').focus();
</script>"""
OK_HOSTS = {f"127.0.0.1:{PORT}", f"localhost:{PORT}"}
class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def _ok(self):
        o = self.headers.get("Origin")
        if not (self.headers.get("Host") in OK_HOSTS and (o is None or o.split("//", 1)[-1] in OK_HOSTS)): return False
        if CLAVE:
            try: cred = base64.b64decode((self.headers.get("Authorization") or "Basic ")[6:]).decode().split(":", 1)[-1]
            except Exception: cred = ""
            if not secrets.compare_digest(cred, CLAVE):
                self.send_response(401); self.send_header("WWW-Authenticate", 'Basic realm="visor"'); self.send_header("Content-Length", "0"); self.end_headers(); return None
        return True
    def _corto(self, code):
        self.send_response(code); self.send_header("Content-Length", "0"); self.end_headers()
    def do_GET(self):
        ok = self._ok()
        if ok is None: return
        if not ok: return self._corto(403)
        if self.path.startswith("/stream"):
            if ("t=" + TOKEN) not in self.path: return self._corto(403)
            self.send_response(200); self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=f"); self.send_header("Cache-Control", "no-store"); self.end_headers()
            last = -1
            try:
                while True:
                    with SC["cv"]:
                        SC["cv"].wait_for(lambda: SC["seq"] != last and SC["data"] is not None, 10)
                        data = SC["data"]; last = SC["seq"]
                    if data is None: continue
                    self.wfile.write(b"--f\r\nContent-Type: image/jpeg\r\nContent-Length: %d\r\n\r\n" % len(data) + data + b"\r\n"); self.wfile.flush()
            except Exception: pass
            return
        b = PAGE.replace("__TOKEN__", TOKEN).encode()
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        ok = self._ok()
        if ok is None: return
        if not ok or self.headers.get("X-Visor") != TOKEN: return self._corto(403)
        n = int(self.headers.get("Content-Length") or 0); d = json.loads(self.rfile.read(n) or b"{}")
        def correr():
            if self.path in ("/dialog", "/meta"): return api(self.path, d)      # no esperan al cerrojo: la pagina puede estar bloqueada por un dialogo
            with L: return api(self.path, d)
        try:
            try: out = correr()
            except Exception:       # conexion vieja (Chrome se reinicio): suelto lo cacheado, levanto Chrome si hace falta y reintento una vez
                ST["c"] = None; ST["s"] = None
                if "--chrome" in _flags and not chrome_vivo(): asegurar_chrome()
                out = correr()
            code = 200
        except Exception as e:
            out, code = {"error": str(e)[:200]}, 500
        b = json.dumps(out).encode(); self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
if __name__ == "__main__":
    if "--chrome" in _flags: asegurar_chrome()
    if "--instalar-servicio" in _flags: instalar_servicio()
    threading.Thread(target=_stream_hilo, daemon=True).start()
    print(f"Visor listo: abre http://127.0.0.1:{PORT}/ (no se abre solo). Ctrl+C para cerrar.", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
