"""hook-hechos.py - Libro de HECHOS DE FRANCO compartido por todos los chats (2026-12-14).
Problema: Franco le dice a un chat "ya pague Impultienda" / una decision / una correccion y los otros chats,
trabajadores y la torre siguen con el dato viejo.
Uso (.claude/settings.json del cerebro):  py -3 hook-hechos.py orden   (UserPromptSubmit)
                                          py -3 hook-hechos.py inicio  (SessionStart)
- orden: si el mensaje es de Franco (no automatico, no trabajador) y afirma un hecho/decision (regex barata),
  lo agrega a _staging/torre/hechos-franco.jsonl. Si es "ya resuelto" (pague, me logue, acepte...), cierra las
  tarjetas abiertas de la torre del mismo tema y avisa al chat dueno por /api/enviar (en segundo plano).
- inicio y orden: inyecta a ESTE chat (tambien trabajadores de fondo) los hechos de las ultimas 48 h de OTROS chats
  que todavia no vio (offset por session_id en hechos-vistos.json), max 8 lineas.
Sin IA, sin red en el camino caliente, falla abierta (sale 0 siempre)."""
import sys, os, json, time, re

TORRE = r"~\cerebro\_staging\torre"
LIBRO = os.path.join(TORRE, "hechos-franco.jsonl")
VISTOS = os.path.join(TORRE, "hechos-vistos.json")
CHATS = os.path.join(TORRE, "chats.json")
PEND = os.path.join(TORRE, "pendientes-chats.json")
VENTANA = 48 * 3600
MAX_LINEAS = 8

AUTOMATICO = re.compile(r"pedido-trabajador|^Te cortaste|^Sos el trabajador|^Te quedaste quieto|^Estuviste trabado|"
                        r"^Continue from where|<<autonomous|^\[torre\]|^\[AUTO\]|RESPUESTA AUTOMATICA|<task-notification|"
                        r"^Lee el archivo|^Le[eé] el archivo|<command-name>|^Caveat:", re.I)
# hecho/decision afirmado por Franco
R_HECHO = re.compile(r"\b(ya\s+(pagu[eé]|pag[oó]|est[aá]|hice|lo\s+hice|compr[eé]|cargu[eé]|me\s+logu?e[eé]|acept[eé]|"
                     r"activ[eé]|renov[eé]|verifiqu[eé]|conect[eé]|aprob[eé]|lo\s+arregl[eé]|qued[oó])|pagu[eé]|compr[eé]|"
                     r"decid[ií]|desde\s+ahora|a\s+partir\s+de\s+(hoy|ahora|ma[nñ]ana)|no\s+quiero|nunca\s+m[aá]s|"
                     r"cambi[eé]|aprobado|est[aá]\s+pago|est[aá]\s+pagado|me\s+logu?e[eé]|acept[eé]|renov[eé]|"
                     r"ya\s+no\s+(hace\s+falta|va|se\s+usa)|olvidate\s+de|corrijo|correcci[oó]n|en\s+realidad)\b", re.I)
# "resuelto": cierra tarjetas que esperaban a Franco
R_RESUELTO = re.compile(r"\b(ya\s+)?(pagu[eé]|pag[oó]|est[aá]\s+pag[oa]d?o?|compr[eé]|me\s+logu?e[eé]|acept[eé]|renov[eé]|"
                        r"cargu[eé]|activ[eé]|verifiqu[eé]|conect[eé])\b|\bya\s+(est[aá]|lo\s+hice|hice)\b", re.I)
TEMAS = ["impultienda", "stripe", "impul pay", "impulpay", "meta", "facebook", "firecrawl", "apimart", "gemini", "telegram",
         "clarity", "utmiflow", "dominio", "llc", "tarjeta", "plan", "login", "token", "chrome", "drive", "gmail",
         "whop", "paypal", "mercadopago", "tiktok", "creditos", "cuota", "suscripcion", "cp cerebro"]


def leer(r, d):
    try:
        with open(r, encoding="utf-8") as h:
            return json.load(h)
    except Exception:
        return d


def escribir(r, dato):
    tmp = r + ".tmp%d" % os.getpid()
    with open(tmp, "w", encoding="utf-8") as h:
        json.dump(dato, h, ensure_ascii=False, indent=1)
    for _ in range(5):
        try:
            os.replace(tmp, r)
            return
        except PermissionError:
            time.sleep(0.05)


def temas_de(t):
    t = t.lower()
    return [x for x in TEMAS if x in t]


def leer_libro(desde):
    """Solo la cola del libro (ultimos 200 KB): rapido aunque crezca."""
    out = []
    try:
        with open(LIBRO, "rb") as h:
            h.seek(0, 2)
            n = h.tell()
            h.seek(max(0, n - 200000))
            for l in h.read().decode("utf-8", "ignore").splitlines():
                try:
                    e = json.loads(l)
                except Exception:
                    continue
                if e.get("ts", 0) >= desde:
                    out.append(e)
    except Exception:
        pass
    return out


def registrar(sid, txt, ahora):
    t = re.sub(r"\s+", " ", txt).strip()
    if len(t) < 6 or len(t) > 1500 or not R_HECHO.search(t):
        return None
    titulo = (leer(CHATS, {}).get(sid) or {}).get("titulo", "") or sid[:8]
    e = {"ts": ahora, "hora": time.strftime("%Y-%m-%d %H:%M", time.localtime(ahora)), "sid": sid,
         "chat": titulo[:70], "texto": t[:240], "temas": temas_de(t), "resuelto": bool(R_RESUELTO.search(t))}
    with open(LIBRO, "a", encoding="utf-8") as h:
        h.write(json.dumps(e, ensure_ascii=False) + "\n")
    return e


def cerrar_tarjetas(e):
    """Cierra pendientes abiertos de la torre del mismo tema y avisa a su chat. Corre en segundo plano."""
    if not e.get("resuelto") or not e.get("temas"):
        return
    P = leer(PEND, {"pendientes": []})
    tocados = []
    for p in P.get("pendientes", []):
        if p.get("estado") != "abierto" or p.get("sid") == e["sid"]:
            continue
        cuerpo = (p.get("que", "") + " " + p.get("franco", "")).lower()
        if any(x in cuerpo for x in e["temas"]) and re.search(r"pag|compr|logu|login|acept|renov|activ|verific|conect|plan|cuota|credit", cuerpo):
            p["estado"] = "cerrado"
            p["cerrado"] = time.strftime("%Y-%m-%d %H:%M")
            p["como"] = "hechos-franco: Franco aviso en el chat \"%s\": %s" % (e["chat"], e["texto"][:160])
            tocados.append(p)
    if not tocados:
        return
    escribir(PEND, P)
    import urllib.request
    for p in tocados:
        msg = ("[torre] Franco aviso en otro chat (%s, texto literal): \"%s\". Tu tarjeta \"%s\" se cerro por eso. "
               "Re-verifica EN VIVO (ej. impultienda_ver_plan / ver_cobros_plan) y retoma lo que esperaba; "
               "si en vivo sigue faltando, abri la tarjeta de nuevo con el dato real." % (e["chat"], e["texto"][:200], p.get("que", "")[:100]))
        try:
            req = urllib.request.Request("http://127.0.0.1:8787/api/enviar",
                                         data=json.dumps({"sid": p.get("sid", ""), "texto": msg, "origen": "auto",
                                                          "sobre": p.get("que", "")[:150]}).encode("utf-8"),
                                         headers={"Content-Type": "application/json", "X-Torre": "1"}, method="POST")
            urllib.request.urlopen(req, timeout=60).read()
        except Exception:
            pass


def inyectar(sid, ahora, evento):
    V = leer(VISTOS, {})
    visto = V.get(sid, 0)
    nuevos = [e for e in leer_libro(max(visto, ahora - VENTANA)) if e.get("ts", 0) > visto and e.get("sid") != sid]
    V[sid] = ahora
    # limpia offsets de sesiones viejas (> 7 dias)
    for k in [k for k, v in V.items() if ahora - v > 7 * 86400]:
        V.pop(k, None)
    escribir(VISTOS, V)
    if not nuevos:
        return None
    lin = ["HECHOS DE FRANCO dichos en otros chats (manda lo mas nuevo; antes de decirle que algo depende de el, re-verificar en vivo):"]
    for e in nuevos[-MAX_LINEAS:]:
        lin.append("- %s [%s]: %s" % (e.get("hora", "")[5:], e.get("chat", "")[:40], e.get("texto", "")[:200]))
    return {"hookSpecificOutput": {"hookEventName": evento, "additionalContext": "\n".join(lin)}}


def main():
    ev = sys.argv[1] if len(sys.argv) > 1 else ""
    if ev == "cerrar":  # segundo plano
        cerrar_tarjetas(json.loads(sys.argv[2]))
        return
    d = json.loads(sys.stdin.buffer.read().decode("utf-8-sig") or "{}")
    sid = str(d.get("session_id") or "")
    if not sid:
        return
    ahora = time.time()
    evento = "SessionStart" if ev == "inicio" else "UserPromptSubmit"
    if ev == "orden":
        txt = str(d.get("prompt") or "")
        trabajador = os.environ.get("CEREBRO_TRABAJADOR") or os.environ.get("CEREBRO_DUENO")
        if not trabajador and not AUTOMATICO.search(txt.strip()):
            e = registrar(sid, txt, ahora)
            if e and e["resuelto"] and e["temas"]:
                import subprocess
                subprocess.Popen(["py", "-3", os.path.abspath(__file__), "cerrar", json.dumps(e, ensure_ascii=False)],
                                 creationflags=0x00000008 | 0x08000000 if os.name == "nt" else 0,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    salida = inyectar(sid, ahora, evento)
    if salida:
        sys.stdout.write(json.dumps(salida, ensure_ascii=False))


try:
    main()
except Exception:
    pass
sys.exit(0)
