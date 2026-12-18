"""torre-servidor.py - sirve la torre en http://127.0.0.1:8787 y recibe lo que Franco responde ahi (sin IA, sin nube). Franco 2026-12-10.
Solo escucha en esta PC (127.0.0.1). Lo que Franco escribe en un casillero queda en _staging/torre/respuestas.jsonl; el
vigilante lo ve y lanza al RESOLUTOR (sesion de fondo) que lo guarda en el cerebro y lo ejecuta.
    pythonw torre-servidor.py          arranca (si el puerto ya esta tomado, sale sin hacer nada)
    GET  /                    torre.html          GET /<archivo de _staging/torre>.json|.js
    POST /api/responder       {item_id, tipo, titulo, contexto, respuesta}
    POST /api/refrescar       rearma el tablero ya (sin esperar al vigilante)
Seguridad: solo 127.0.0.1; los POST exigen el encabezado X-Torre (un sitio web ajeno no puede mandarlo) y origen local."""
import os, sys, re, json, time, uuid, threading, subprocess
CEREBRO_STG = r"~\cerebro\_staging"
HERR_DIR = r"~\herramientas"
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import TORRE, GER, hora, sumar_linea, limpiar, al_diario

PUERTO = 8787
TIPOS = {".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8", ".json": "application/json; charset=utf-8",
         ".css": "text/css; charset=utf-8", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".ico": "image/x-icon"}
ORIGENES = {f"http://127.0.0.1:{PUERTO}", f"http://localhost:{PUERTO}"}
_refresco = {"ts": 0.0}
MODELOS = ("fable", "opus", "sonnet", "haiku")
ESFUERZOS = ("low", "medium", "high", "xhigh", "max")
PREF = os.path.join(TORRE, "preferencias.json")
# --- CELULAR (Franco 2026-12-14): escucha en la red de la casa, pero desde otro aparato SOLO con el token largo ---
# El token vive en %USERPROFILE%\.torre-token (fuera del cerebro y del markdown). Desde esta PC (127.0.0.1) no hace falta.
TOKEN_F = os.path.join(os.path.expanduser("~"), ".torre-token")
def _token():
    try:
        t = open(TOKEN_F, encoding="utf-8").read().strip()
        if len(t) >= 32: return t
    except Exception:
        pass
    import secrets
    t = secrets.token_urlsafe(32)
    with open(TOKEN_F, "w", encoding="utf-8") as h: h.write(t)
    return t
TOKEN = _token()
GLOBO = ("127.0.0.1", 8765)


def preferencias():
    """Modelo y potencia que eligio Franco: para lo que manda desde la torre y para los trabajadores de ofertas ("" = el de siempre)."""
    try:
        d = json.load(open(PREF, encoding="utf-8"))
    except Exception:
        d = {}
    return {"modelo": d.get("modelo") if d.get("modelo") in MODELOS else "opus",
            "esfuerzo": d.get("esfuerzo") if d.get("esfuerzo") in ESFUERZOS else "low",
            "trabajador_modelo": d.get("trabajador_modelo") if d.get("trabajador_modelo") in MODELOS else "opus",
            "trabajador_esfuerzo": d.get("trabajador_esfuerzo") if d.get("trabajador_esfuerzo") in ESFUERZOS else "low"}


# --- EN VIVO (Franco 2026-12-12): la torre ya no depende del vigilante para estar al dia ---
# Hilo 1: foto en vivo (torre_vivo.foto) cada 4 s en memoria -> GET /api/vivo (sin IA, cero tokens).
# Hilo 2: rearma el tablero (tablero.py) cada 2 min, con tope de 150 s, aunque el vigilante este trabado.
_vivo = {"d": {"hora": "", "cargando": True}, "ts": 0.0}


def _bucle_vivo():
    import torre_vivo
    while True:
        if time.time() - _vivo.get("visto", 0) > 90 and _vivo["ts"]:
            time.sleep(2); continue                 # nadie mirando la torre: no gasta PC
        try:
            mt = os.path.getmtime(torre_vivo.__file__)          # 14/12: recarga sola si cambia torre_vivo.py (sin reiniciar)
            if _vivo.get("mt") and mt != _vivo["mt"]:
                import importlib; torre_vivo = importlib.reload(torre_vivo)
            _vivo["mt"] = mt
            _vivo["d"] = torre_vivo.foto(); _vivo["ts"] = time.time()
        except Exception as e:
            _vivo["d"] = dict(_vivo["d"], fallas=[f"foto: {type(e).__name__}: {e}"[:200]])
        time.sleep(4)


def _bucle_auto():   # Franco 2026-12-12 regla 75: lo que espera a Franco y tiene recomendacion se responde solo; tareas con error al reparador
    import torre_vivo, autoresolutor
    time.sleep(30)
    while True:
        try:
            mt_a = os.path.getmtime(autoresolutor.__file__)   # 14/12z: recarga sola si cambia autoresolutor.py (sin reiniciar)
            if _vivo.get("mt_auto") and mt_a != _vivo["mt_auto"]:
                import importlib; autoresolutor = importlib.reload(autoresolutor)
            _vivo["mt_auto"] = mt_a
            f = _vivo["d"] if time.time() - _vivo["ts"] < 60 else torre_vivo.foto()
            autoresolutor.vuelta(f)
        except Exception as e:   # 13/12: antes se tragaba en silencio
            try: autoresolutor.log(f"vuelta fallo: {type(e).__name__}: {e}")
            except Exception: pass
        time.sleep(120)


def _vivo_agente(nombre):
    """Sesion de fondo viva (working/blocked) con ese nombre, de agentes-vivo.json (lo refresca el autoresolutor)."""
    try:
        a = json.load(open(os.path.join(TORRE, "agentes-vivo.json"), encoding="utf-8"))["agentes"]
        return next((x for x in sorted(a, key=lambda x: -x["inicio"]) if x["name"] == nombre and x["state"] in ("working", "blocked")), None)
    except Exception:
        return None


def _bucle_tablero():
    while True:
        try:
            subprocess.run([sys.executable, os.path.join(GER, "tablero.py")], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=150, creationflags=0x08000000 if os.name == "nt" else 0)
        except Exception:
            pass
        try:   # 14/12: logs/paises-ranking.json (paises nuevos por oferta, mismo orden que replica_auto) para quien lo use
            import torre_app; torre_app.exportar_ranking()
        except Exception:
            pass
        time.sleep(120)


def refrescar():
    """Rearma el tablero en segundo plano (como mucho una vez cada 20 s)."""
    if time.time() - _refresco["ts"] < 20:
        return
    _refresco["ts"] = time.time()
    subprocess.Popen([sys.executable, os.path.join(GER, "tablero.py")], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, creationflags=0x08000000 if os.name == "nt" else 0)


class H(BaseHTTPRequestHandler):
    server_version = "Torre/1"

    def log_message(self, *a):
        pass

    def _fin(self, cod, cuerpo, tipo="application/json; charset=utf-8"):
        b = cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo, ensure_ascii=False).encode("utf8")
        self.send_response(cod)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(b)

    def _local(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        return self.client_address[0] == "127.0.0.1" and host in ("127.0.0.1", "localhost")

    def _con_token(self):
        """Otro aparato de la casa (celu): token en la URL (?t=) la primera vez, despues en cookie."""
        import hmac
        q = self.path.split("?", 1)[1] if "?" in self.path else ""
        t = next((x[2:] for x in q.split("&") if x.startswith("t=")), "")
        ck = next((x.strip()[8:] for x in (self.headers.get("Cookie") or "").split(";") if x.strip().startswith("torre_t=")), "")
        return any(v and hmac.compare_digest(v, TOKEN) for v in (t, ck)), bool(t)

    def _permitido(self):
        if self._local():
            return True, False
        return self._con_token()

    def _globo(self, ruta):
        import http.client
        for intento in (1, 2):
            try:
                c = http.client.HTTPConnection(*GLOBO, timeout=60)
                c.request("GET", "/" + ruta + (("?" + self.path.split("?", 1)[1]) if "?" in self.path else ""))
                r = c.getresponse(); b = r.read()
                return self._fin(r.status, b, r.getheader("Content-Type") or "application/octet-stream")
            except OSError:
                import socket as _s
                k = _s.socket(); k.settimeout(0.5)
                escucha = k.connect_ex(GLOBO) == 0; k.close()
                if intento == 1 and not escucha and time.time() - _vivo.get("globo_ts", 0) > 90:   # 14/12: solo si NADIE escucha y 1 vez cada 90 s (antes se juntaron 31)
                    _vivo["globo_ts"] = time.time()
                    py = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
                    subprocess.Popen([py if os.path.exists(py) else sys.executable, os.path.join(HERR_DIR, "globo", "globo.py"), "servir"],
                                     cwd=os.path.join(HERR_DIR, "globo"), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL, creationflags=0x09000008 if os.name == "nt" else 0)
                    time.sleep(6)
        return self._fin(503, b"<p style='font-family:sans-serif'>El globo esta arrancando. Toca de nuevo en 20 segundos.</p>", "text/html; charset=utf-8")

    def handle_one_request(self):
        try:
            super().handle_one_request()
        except Exception:
            self.close_connection = True            # un pedido roto se cierra; nunca tira ni traba el servidor

    def do_GET(self):
        ok, vino_t = self._permitido()
        if not ok:
            return self._fin(403, "<p style='font-family:sans-serif'>Falta la llave de la torre. Abri el link completo (con ?t=...) que esta en la PC.</p>".encode(), "text/html; charset=utf-8")
        if vino_t:   # guarda la llave en el celu (1 ano) y limpia la URL
            self.send_response(302)
            self.send_header("Set-Cookie", f"torre_t={TOKEN}; Max-Age=31536000; Path=/; HttpOnly; SameSite=Strict")
            self.send_header("Location", self.path.split("?")[0] or "/"); self.send_header("Content-Length", "0"); self.end_headers()
            return
        ruta = self.path.split("?")[0].lstrip("/") or "app.html"
        if ruta in ("vivo", "vivo/", "vivo.html", "campanas.html", "torre.html", "clasico"):   # 14/12: una sola app
            self.send_response(302); self.send_header("Location", "/"); self.send_header("Content-Length", "0"); self.end_headers(); return
        if ruta == "globo" or ruta.startswith("globo/"):
            return self._globo(ruta[6:])
        if ruta.startswith("api/app/"):
            try:
                import importlib, torre_app
                if _vivo.get("app_mt") != os.path.getmtime(torre_app.__file__):
                    torre_app = importlib.reload(torre_app); _vivo["app_mt"] = os.path.getmtime(torre_app.__file__)
                q = self.path.split("?", 1)[1] if "?" in self.path else ""
                import urllib.parse as up
                qs = dict(up.parse_qsl(q))
                que = ruta[8:]
                if que == "ofertas": return self._fin(200, torre_app.ofertas_ventas())
                if que == "paises": return self._fin(200, torre_app.paises(qs.get("oferta", "")))
                if que == "ideas": return self._fin(200, torre_app.ideas())
                if que == "mes": return self._fin(200, torre_app.mes())
                if que == "periodo":
                    dd, hh = re.sub(r"[^0-9-]", "", qs.get("desde", ""))[:10], re.sub(r"[^0-9-]", "", qs.get("hasta", ""))[:10]
                    if len(dd) != 10 or len(hh) != 10 or dd > hh: return self._fin(400, {"error": "fechas invalidas"})
                    return self._fin(200, torre_app.periodo(dd, hh))
                if que == "grupos": return self._fin(200, {"grupos": torre_app.grupos(_vivo["d"])})
                if que == "celu":
                    return self._fin(200, {"urls": _urls_celu()} if self._local() else {"urls": []})
            except Exception as e:
                return self._fin(500, {"error": f"{type(e).__name__}: {e}"[:300]})
            return self._fin(404, {"error": "no existe"})
        if ruta == "api/ping":
            return self._fin(200, {"ok": True, "hora": hora(), "vivo_hace": round(time.time() - _vivo["ts"], 1)})
        if ruta == "api/vivo":
            _vivo["visto"] = time.time()
            return self._fin(200, _vivo["d"])
        if ruta in ("vivo", "vivo/"):
            ruta = "vivo.html"
        nombre = os.path.basename(ruta)
        ext = os.path.splitext(nombre)[1].lower()
        f = os.path.join(TORRE, nombre)
        if nombre != ruta or ext not in TIPOS or nombre.startswith("_") or not os.path.isfile(f):
            return self._fin(404, {"error": "no existe"})
        with open(f, "rb") as h:
            return self._fin(200, h.read(), TIPOS[ext])

    def do_POST(self):
        origen = self.headers.get("Origin") or ""
        propio = "http://" + (self.headers.get("Host") or "")
        if not self._permitido()[0] or self.headers.get("X-Torre") != "1" or (origen and origen not in ORIGENES and origen != propio):
            return self._fin(403, {"error": "no permitido"})
        if self.path.startswith("/api/adjunto"):  # capturas pegadas en la torre -> _staging/torre/adjuntos. 2026-12-10
            n = int(self.headers.get("Content-Length") or 0)
            ext = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp", "image/gif": ".gif"}.get((self.headers.get("Content-Type") or "").split(";")[0])
            if not ext or n < 100 or n > 20_000_000:
                return self._fin(400, {"error": "solo imagenes de hasta 20 MB"})
            carp = os.path.join(TORRE, "adjuntos"); os.makedirs(carp, exist_ok=True)
            f = os.path.join(carp, time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6] + ext)
            with open(f, "wb") as h:
                h.write(self.rfile.read(n))
            return self._fin(200, {"ok": True, "ruta": f})
        if self.path.startswith("/api/voz"):      # mic de la torre -> texto fiel (Gemini). 2026-12-10
            try:
                n = int(self.headers.get("Content-Length") or 0)
                if n < 500 or n > 15_000_000:
                    return self._fin(400, {"error": "audio vacio o muy largo"})
                sys.path.insert(0, GER)
                import voz_texto
                txt = voz_texto.transcribir(self.rfile.read(n), self.headers.get("Content-Type") or "audio/webm")
                return self._fin(200, {"ok": True, "texto": txt})
            except Exception as e:
                return self._fin(500, {"error": str(e)[:200]})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            d = json.loads(self.rfile.read(min(n, 200000)).decode("utf8") or "{}")
        except Exception:
            return self._fin(400, {"error": "json invalido"})
        if self.path.startswith("/api/vocab"):    # vocabulario propio de Franco para el dictado; aprende de sus correcciones. 2026-12-10
            fv = os.path.join(TORRE, "vocabulario.json")
            try: v = json.load(open(fv, encoding="utf-8"))
            except Exception: v = {}
            for par in (d.get("pares") or [])[:20]:
                mal, bien = str(par[0]).strip().lower()[:60], str(par[1]).strip()[:60]
                if mal and bien and mal != bien.lower() and len(mal.split()) <= 4:
                    e = v.get(mal) or {"bien": bien, "veces": 0}
                    e["veces"] = e["veces"] + 1 if e["bien"] == bien else 1; e["bien"] = bien; v[mal] = e
            with open(fv + ".tmp", "w", encoding="utf-8") as h: json.dump(v, h, ensure_ascii=False, indent=1)
            os.replace(fv + ".tmp", fv)
            return self._fin(200, {"ok": True, "vocab": v})
        if self.path.startswith("/api/enviar"):   # torre EN VIVO -> el MISMO chat que lleva la tarea. Franco 2026-12-12
            import glob as _g
            texto = limpiar(str(d.get("texto") or "").strip())[:4000]
            sid = re.sub(r"[^0-9a-zA-Z-]", "", str(d.get("sid") or ""))[:60]
            carpeta = re.sub(r"[^0-9a-z-]", "", str(d.get("carpeta") or ""))[:90]
            sobre = str(d.get("sobre") or "")[:200]
            # 14/12z Franco: lo automatico llega marcado distinto de lo que escribe Franco (prueba-urg)
            es_auto = str(d.get("origen") or "") == "auto"
            QUIEN = ("RESPUESTA AUTOMATICA DE LA TORRE (NO la escribio Franco; nunca significa que Franco pago, compro, acepto o se logueo)"
                     if es_auto else "MENSAJE DE FRANCO (escrito por el en la torre)")
            if es_auto and texto and not texto.startswith("[AUTO]"):
                texto = "[AUTO] " + texto
            if len(texto) < 2 or not (sid or carpeta):
                return self._fin(400, {"error": "falta el texto o a que chat va"})
            tr = _g.glob(os.path.join(os.path.expanduser("~"), ".claude", "projects", "*", sid + ".jsonl")) if sid else []
            quieto = (time.time() - os.path.getmtime(tr[0])) / 60 if tr else 9999
            r = {"ts": hora(), "sobre": sobre, "texto": texto, "sid": sid, "carpeta": carpeta, "origen": "auto" if es_auto else "franco"}
            viva = _vivo_agente("trab-" + carpeta) if carpeta else _vivo_agente("torre-" + sid[:8]) if sid else None
            # 14/12 despertar: chat ABIERTO (idle u ocupado) -> mensaje oficial entre sesiones (SendMessage via despertar.py);
            # idle arranca turno ya. Si la entrega falla -> buzon (lo lee en su proximo paso) + log. Nunca otra copia del chat.
            sys.path.insert(0, GER)
            import despertar as _desp
            def _entregar(sid_d, linea_buzon, carpeta_d):
                def _run():
                    m = f"{QUIEN} sobre '{sobre}': {texto}  -- Es una orden directa para ESTA tarea: cumplila ahora y contestale en tu mensaje final."
                    ok = False
                    try: ok = _desp.despertar(sid_d, m)
                    except Exception: ok = False
                    if not ok:
                        os.makedirs(os.path.join(TORRE, "buzon"), exist_ok=True)
                        sumar_linea(os.path.join(TORRE, "buzon", sid_d + ".jsonl"), linea_buzon)
                    sumar_linea(os.path.join(TORRE, "enviados-vivo.jsonl"), {"ts": hora(), "sobre": sobre, "texto": texto, "sid": sid_d,
                                "carpeta": carpeta_d, "modo": "despertado" if ok else "buzon-fallo-despertar"})
                threading.Thread(target=_run, daemon=True).start()
            if viva and viva["state"] == "working":   # ya hay una copia trabajando: NUNCA otra (se duplicaban campanas). Le llega por mensaje (o buzon si falla).
                if _desp.sesion_viva(viva["sid"]):
                    _entregar(viva["sid"], {"ts": hora(), "sobre": sobre, "texto": texto, "sid": viva["sid"]}, carpeta)
                else:
                    os.makedirs(os.path.join(TORRE, "buzon"), exist_ok=True)
                    sumar_linea(os.path.join(TORRE, "buzon", viva["sid"] + ".jsonl"), {"ts": hora(), "sobre": sobre, "texto": texto, "sid": viva["sid"]})
                sumar_linea(os.path.join(TORRE, "enviados-vivo.jsonl"), {"ts": hora(), "sobre": sobre, "texto": texto, "sid": viva["sid"], "carpeta": carpeta, "modo": "buzon-viva"})
                k = re.sub(r"[^0-9a-zA-Z_-]", "", str(d.get("k") or ""))[:90]
                if k:   # 13/12: sin esto la tarjeta seguia "sin respuesta" y el autoresolutor gastaba sus 3 envios en 4 min
                    fr_ = os.path.join(TORRE, "respuestas-vivo.json")
                    try: rv = json.load(open(fr_, encoding="utf-8"))
                    except Exception: rv = {}
                    rv[k] = {"ts": time.time(), "hora": hora(), "texto": texto[:300], "modo": "buzon", "sid": viva["sid"], "carpeta": carpeta}
                    with open(fr_ + ".tmp", "w", encoding="utf-8") as h: json.dump(rv, h, ensure_ascii=False)
                    os.replace(fr_ + ".tmp", fr_)
                return self._fin(200, {"ok": True, "modo": "buzon", "aviso": "Ese chat ya está trabajando en esto: le sumé tu mensaje, no abrí otro."})
            al_diario("Claude-auto" if es_auto else "Franco", "torre-vivo", texto, "para el chat " + (carpeta or sid[:8]) + (": " + sobre[:80] if sobre else ""))
            sid_abierto = sid or (viva or {}).get("sid") or ""
            abierto = _desp.sesion_viva(sid_abierto) if sid_abierto else None
            if abierto:   # chat abierto (VS Code, terminal o bg): se lo despierta; jamas --resume encima (seria una 2da copia)
                _entregar(sid_abierto, dict(r, sid=sid_abierto), carpeta)
                r["modo"] = "despertado"; aviso = "Ese chat está abierto: le mandé tu mensaje y arranca ya (si no llega, queda en su buzón)."
            elif carpeta and (quieto > 10 or not viva) and os.path.isfile(os.path.join(CEREBRO_STG, carpeta, "trabajador.txt")):
                msg = f"{QUIEN} sobre '{sobre}': {texto}  -- Cumplilo, segui la tarea y termina con VEREDICTO-FINAL en estado.md."
                subprocess.Popen(["powershell", "-NoProfile", "-File", os.path.join(HERR_DIR, "lanzar-trabajador.ps1"), "-Carpeta",
                                  os.path.join(CEREBRO_STG, carpeta), "-Retomar", "-Mensaje", msg], stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x08000000 if os.name == "nt" else 0)
                r["modo"] = "retomado"; aviso = "El trabajador estaba quieto: lo retomé con tu mensaje, con su misma memoria."
            elif sid and tr and quieto > 30:   # chat cerrado/dormido: se reabre ESA conversacion (misma memoria) con el mensaje. 2026-12-12
                pid = re.sub(r"[^0-9a-zA-Z-]", "", str(d.get("pid") or ""))[:20]
                cierre = (f" Al terminar, cerra el pendiente: py -3 ~\\herramientas\\gerente\\pendiente.py cerrar --sid {sid}"
                          + (f" --id {pid}" if pid else "") + " --como \"<que hiciste>\"")
                msg = f"{QUIEN} sobre '{sobre}': {texto}  -- Es una orden directa para ESTA tarea: cumplila ahora.{cierre}"
                subprocess.Popen([os.path.expanduser(r"~\.local\bin\claude.exe"), "--bg", "-n", "torre-" + sid[:8], "--resume", sid, "--", msg],
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                 cwd=os.path.dirname(CEREBRO_STG), creationflags=0x08000000 if os.name == "nt" else 0)
                r["modo"] = "retomado"; aviso = "Ese chat estaba cerrado: lo reabrí con tu mensaje y su misma memoria."
            elif sid:
                os.makedirs(os.path.join(TORRE, "buzon"), exist_ok=True)
                sumar_linea(os.path.join(TORRE, "buzon", sid + ".jsonl"), r)
                r["modo"] = "buzon"
                aviso = "Enviado a su chat: lo lee en su próximo paso."
            else:
                return self._fin(400, {"error": "esa tarea no tiene chat ni trabajador para retomar"})
            k = re.sub(r"[^0-9a-zA-Z_-]", "", str(d.get("k") or ""))[:90]
            if k:   # estado del envio por tarjeta (lo muestra la torre hasta que se resuelve)
                fr_ = os.path.join(TORRE, "respuestas-vivo.json")
                try: rv = json.load(open(fr_, encoding="utf-8"))
                except Exception: rv = {}
                rv[k] = {"ts": time.time(), "hora": r["ts"], "texto": texto[:300], "modo": r["modo"], "sid": sid, "carpeta": carpeta}
                with open(fr_ + ".tmp", "w", encoding="utf-8") as h: json.dump(rv, h, ensure_ascii=False)
                os.replace(fr_ + ".tmp", fr_)
            sumar_linea(os.path.join(TORRE, "enviados-vivo.jsonl"), r)
            return self._fin(200, {"ok": True, "modo": r["modo"], "aviso": aviso})
        if self.path.startswith("/api/idea-accion"):   # 14/12: Ideas -> resolutor (Claude) via respuestas.jsonl, nunca directo
            import torre_app
            iid = str(d.get("idea_id") or "")[:80]; acc = str(d.get("accion") or "")
            if acc not in ("lanzar", "cola", "descartar") or not iid:
                return self._fin(400, {"error": "falta idea o accion"})
            todas = torre_app.ideas().get("ideas", [])
            idea = next((i for i in todas if i.get("id") == iid), None)
            if not idea:
                return self._fin(404, {"error": "idea no encontrada"})
            vids = [str(x)[:80] for x in (d.get("variantes") or [])][:10]
            vs = [v for v in idea.get("variantes", []) if v.get("id") in vids]
            if acc != "descartar" and not vs:
                return self._fin(400, {"error": "elegi al menos una variante"})
            dia = re.sub(r"[^0-9-]", "", str(d.get("dia") or ""))[:10]
            if acc == "lanzar":
                dia = time.strftime("%Y-%m-%d", time.localtime(time.time() + 86400))
            txt = {"lanzar": f"Lanzar para manana ({dia})", "cola": f"Poner en cola para el {dia or 'proximo dia libre'}", "descartar": "Descartar"}[acc]
            ctx = json.dumps({"idea": {k: idea.get(k) for k in ("id", "origen", "categoria", "nicho", "mercados_sugeridos", "oferta_base")},
                              "variantes_elegidas": vs, "accion": acc, "dia": dia}, ensure_ascii=False)[:3000]
            r = {"id": "r-" + uuid.uuid4().hex[:10], "ts": hora(), "epoch": time.time(), "item_id": "idea:" + iid, "tipo": "idea-accion",
                 "titulo": f"Idea: {(idea.get('oferta_base') or {}).get('nombre') or iid} -> {txt}"[:200], "contexto": ctx,
                 "origen": "torre ideas (_staging/torre/ideas.json)", "respuesta": txt + ": " + "; ".join(f"{v.get('nombre')} - {v.get('promesa')}" for v in vs)[:3500] if vs else txt,
                 "modelo": preferencias()["modelo"], "esfuerzo": preferencias()["esfuerzo"]}
            r["en_diario"] = al_diario("Franco", r["id"], r["respuesta"], "sobre: idea " + iid)
            sumar_linea(os.path.join(TORRE, "respuestas.jsonl"), r)
            torre_app.idea_estado(iid, {"lanzar": "elegida", "cola": "en_cola", "descartar": "descartada"}[acc])
            if acc != "descartar":
                subprocess.Popen([sys.executable, os.path.join(GER, "gerente.py"), "resolutor"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL, cwd=GER, creationflags=0x08000000 if os.name == "nt" else 0)
            return self._fin(200, {"ok": True, "id": r["id"], "aviso": "Se lo pase a Claude: lo arma con las reglas del cerebro y lo encola."})
        if self.path.startswith("/api/grupo-resuelto"):   # 14/12: "Ya lo solucione" -> resolutor (Claude) retoma a TODOS los afectados
            import torre_app
            k = str(d.get("clave") or "")[:80]
            g = next((x for x in torre_app.grupos(_vivo["d"]) if x["clave"] == k), None)
            if not g:
                return self._fin(404, {"error": "ese problema ya no esta abierto"})
            nota = limpiar(str(d.get("nota") or ""))[:1000]
            ctx = json.dumps({"clave": k, "problema": g["titulo"], "lo_que_hizo_franco": g["hacer"], "afectados": g["afectados"]}, ensure_ascii=False)[:3000]
            r = {"id": "r-" + uuid.uuid4().hex[:10], "ts": hora(), "epoch": time.time(), "item_id": "grupo:" + k, "tipo": "grupo-resuelto",
                 "titulo": ("Ya lo solucione: " + g["titulo"])[:200], "contexto": ctx, "origen": "torre inicio (tarjeta agrupada)",
                 "respuesta": "Ya lo solucione: " + g["hacer"] + (". Nota: " + nota if nota else "") + ". Verificalo y retoma a todos los afectados donde quedaron.",
                 "modelo": preferencias()["modelo"], "esfuerzo": preferencias()["esfuerzo"]}
            r["en_diario"] = al_diario("Franco", r["id"], r["respuesta"], "sobre: " + g["titulo"][:80])
            sumar_linea(os.path.join(TORRE, "respuestas.jsonl"), r)
            subprocess.Popen([sys.executable, os.path.join(GER, "gerente.py"), "resolutor"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, cwd=GER, creationflags=0x08000000 if os.name == "nt" else 0)
            return self._fin(200, {"ok": True, "id": r["id"], "aviso": f"Se lo pase a Claude: verifica y retoma {len(g['afectados'])} afectados donde quedaron."})
        if self.path.startswith("/api/refrescar"):
            refrescar(); return self._fin(200, {"ok": True})
        if self.path.startswith("/api/pausa"):
            fi = os.path.join(TORRE, "interruptor.json")
            try:
                it = json.load(open(fi, encoding="utf-8"))
            except Exception:
                return self._fin(500, {"error": "sin interruptor"})
            it["respuestas_torre"] = not bool(d.get("pausar"))
            with open(fi + ".tmp", "w", encoding="utf-8") as h:
                json.dump(it, h, ensure_ascii=False, indent=1)
            os.replace(fi + ".tmp", fi)
            _refresco["ts"] = 0; refrescar()
            return self._fin(200, {"ok": True, "respuestas_torre": it["respuestas_torre"]})
        if self.path.startswith("/api/preferencias"):
            pr = preferencias()
            for k, validos in (("modelo", MODELOS), ("esfuerzo", ESFUERZOS), ("trabajador_modelo", MODELOS), ("trabajador_esfuerzo", ESFUERZOS)):
                if k in d and d[k] in validos: pr[k] = d[k]
            pr["ts"] = hora()
            with open(PREF + ".tmp", "w", encoding="utf-8") as h:
                json.dump(pr, h, ensure_ascii=False, indent=1)
            os.replace(PREF + ".tmp", PREF)
            _refresco["ts"] = 0; refrescar()
            return self._fin(200, {"ok": True, "preferencias": pr})
        if self.path.startswith("/api/responder"):
            texto = str(d.get("respuesta") or "").strip()
            if len(texto) < 2:
                return self._fin(400, {"error": "respuesta vacia"})
            r = {"id": "r-" + uuid.uuid4().hex[:10], "ts": hora(), "epoch": time.time(),
                 "item_id": str(d.get("item_id") or "libre")[:60], "tipo": str(d.get("tipo") or "libre")[:30],
                 "titulo": str(d.get("titulo") or "")[:200], "contexto": str(d.get("contexto") or "")[:3000],
                 "origen": str(d.get("origen") or "")[:200], "respuesta": limpiar(texto)[:4000],
                 "modelo": d.get("modelo") if d.get("modelo") in MODELOS else preferencias()["modelo"],
                 "esfuerzo": d.get("esfuerzo") if d.get("esfuerzo") in ESFUERZOS else preferencias()["esfuerzo"]}
            hilo = str(d.get("hilo") or "")[:20]
            if hilo.startswith("r-"): r["hilo"] = hilo
            # enlace al cerebro, sin IA: el mensaje queda en el diario (Obsidian) antes de que Claude lo tome
            r["en_diario"] = al_diario("Franco", r["id"], r["respuesta"], ("sobre: " + r["titulo"][:80]) if r["tipo"] != "libre" and r["titulo"] else "")
            sumar_linea(os.path.join(TORRE, "respuestas.jsonl"), r)
            # 2026-12-10: arranca YA su propia sesion (una por conversacion, en paralelo), sin esperar al vigilante
            subprocess.Popen([sys.executable, os.path.join(GER, "gerente.py"), "resolutor"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, cwd=GER, creationflags=0x08000000 if os.name == "nt" else 0)
            _refresco["ts"] = 0; refrescar()
            return self._fin(200, {"ok": True, "id": r["id"], "en_diario": r["en_diario"]})
        return self._fin(404, {"error": "no existe"})


def _urls_celu():
    import socket
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("<IP>", 80)); ips.add(s.getsockname()[0]); s.close()
    except Exception:
        pass
    try:
        for x in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(x[4][0])
    except Exception:
        pass
    return [f"<URL>" for ip in sorted(ips) if not ip.startswith("127.")]


def main():
    try:
        # 2026-12-12: en Windows SO_REUSEADDR deja que VARIOS servidores tomen el mismo puerto y los pedidos caen al azar
        # en uno trabado (por eso "se caia"). Puerto exclusivo: si ya hay uno, este sale.
        class Srv(ThreadingHTTPServer):
            allow_reuse_address = False
            def server_bind(self):
                import socket
                if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                    self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
                super().server_bind()
        srv = Srv(("<IP>", PUERTO), H)   # 14/12: red de la casa; afuera de esta PC exige token
    except OSError:
        return 0                                    # ya hay uno corriendo
    srv.daemon_threads = True
    threading.Thread(target=_bucle_vivo, daemon=True).start()
    threading.Thread(target=_bucle_tablero, daemon=True).start()
    threading.Thread(target=_bucle_auto, daemon=True).start()
    with open(os.path.join(TORRE, "servidor.pid"), "w") as h:
        h.write(str(os.getpid()))
    srv.serve_forever()


if __name__ == "__main__":
    sys.exit(main())
