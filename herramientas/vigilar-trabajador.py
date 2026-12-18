"""Vigilante del trabajador hibrido v2 (Franco 2026-12-02): nada queda a medias y NADA depende de Franco.
Lo corre el chat duenio en segundo plano despues de lanzar-trabajador.ps1:
    py -3 vigilar-trabajador.py _staging/oferta-xx [--cada 180] [--quieto 300] [--trabado 2700]
Cada --cada segundos mira y DESTRABA SOLO:
 (1) VEREDICTO-FINAL en estado.md -> lo imprime y sale 0.
 (2) CAIDA: la sesion ya no corre y no hay veredicto -> la retoma con su memoria.
 (3) QUIETA: la sesion corre pero esta idle (termino su turno o espera algo) --quieto s seguidos
     sin veredicto -> la frena y la retoma con "segui, no esperes a nadie" + su ultima pantalla.
 (4) TRABADA: ocupada pero estado.md y su pantalla sin cambios --trabado s -> la frena y la retoma
     con su ultima pantalla y la orden de CAMBIAR DE ENFOQUE (nunca el mismo intento).
 Tope: 4 destrabes seguidos sin avance -> imprime MUERTO y sale 2: el chat duenio termina la
 oferta el mismo desde estado.md (sin preguntarle a Franco). Avance real reinicia el contador.
 Tope total 14 h."""
import sys, os, time, json, re, subprocess, argparse, hashlib

CLAUDE = r"~\.local\bin\claude.exe"
LANZ = r"~\herramientas\lanzar-trabajador.ps1"
a = argparse.ArgumentParser()
a.add_argument("carpeta"); a.add_argument("--cada", type=int, default=180)
a.add_argument("--quieto", type=int, default=300); a.add_argument("--trabado", type=int, default=2700)
a.add_argument("--max", type=int, default=4)
o = a.parse_args()
base = o.carpeta if os.path.isabs(o.carpeta) else os.path.join(r"~\cerebro", o.carpeta)
estado, ficha, bitacora = (os.path.join(base, f) for f in ("estado.md", "trabajador.txt", "vigilante.log"))


def log(t):
    line = time.strftime("%H:%M ") + t
    print(line, flush=True)
    open(bitacora, "a", encoding="utf8").write(line + "\n")


def sid():
    try:
        return dict(l.strip().split("=", 1) for l in open(ficha, encoding="utf-8-sig") if "=" in l).get("sesion", "")
    except Exception:
        return ""


def sesion(s):
    try:
        out = subprocess.run([CLAUDE, "agents", "--json", "--all"], capture_output=True, stdin=subprocess.DEVNULL, text=True, timeout=60).stdout
        for x in json.loads(out or "[]"):
            if x.get("sessionId") == s:
                return x
    except Exception:
        return {"state": "?", "status": "?"}  # ante la duda no se toca (evita dos copias)
    return {}


def pantalla(s):
    try:
        out = subprocess.run([CLAUDE, "logs", s[:8]], capture_output=True, stdin=subprocess.DEVNULL, text=True, timeout=60, errors="ignore").stdout
    except Exception:
        return ""
    out = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", out)
    lines = [re.sub(r"\s{3,}", " ", l).strip() for l in out.splitlines()]
    lines = [l for l in lines if re.search(r"\w{3}", l) and not l.startswith(("─", "⏵"))]
    return "\n".join(lines[-25:])[-1800:]


def retomar(msg):
    s = sid()
    subprocess.run([CLAUDE, "stop", s[:8]], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
    time.sleep(5)
    subprocess.run(["powershell", "-NoProfile", "-File", LANZ, "-Carpeta", o.carpeta, "-Retomar", "-Mensaje", msg],
                   capture_output=True, stdin=subprocess.DEVNULL, timeout=180)
    time.sleep(45)  # gracia: la copia retomada tarda en figurar viva (medido: sin esto se duplicaba)


def huella():
    # avance = algun archivo de la oferta cambio (la pantalla no sirve: el reloj que gira la cambia siempre, medido)
    ult = 0
    for r, _, fs in os.walk(base):
        for f in fs:
            if f not in ("vigilante.log", "trabajador.txt", "DUENO.txt"):
                try: ult = max(ult, os.path.getmtime(os.path.join(r, f)))
                except OSError: pass
    return ult


ORDEN = (f"Sos el trabajador de {base}. Nadie te va a responder: no esperes a Franco ni a nadie. "
         f"Lee {base}\\estado.md y segui desde el primer paso sin APROBAR; no rehagas lo sellado. "
         f"Si algo te frena, resolvelo solo con otra via (regla 54/67). Termina SOLO con VEREDICTO-FINAL en estado.md.")
destrabes, t0 = 0, time.time()
ult, desde_cambio, quieto_desde = huella(), time.time(), None
while time.time() - t0 < 14 * 3600:
    time.sleep(o.cada)
    txt = open(estado, encoding="utf8", errors="ignore").read() if os.path.exists(estado) else ""
    v = [l for l in txt.splitlines() if l.strip().startswith("VEREDICTO-FINAL")]
    if v:
        log("FIN " + v[-1]); sys.exit(0)
    s = sid(); x = sesion(s)
    if x.get("state") == "?":
        continue
    h = huella()
    if h != ult:  # avance real
        ult, desde_cambio, destrabes = h, time.time(), 0
    if destrabes >= o.max:
        log(f"MUERTO tras {destrabes} destrabes sin avance: el chat duenio termina la oferta desde estado.md"); sys.exit(2)
    viva = x and x.get("state") not in ("done", "stopped", "exited", "failed")
    if not viva:
        destrabes += 1; log(f"CAIDA -> retomo ({destrabes})")
        retomar("Te cortaste. " + ORDEN); quieto_desde = None; ult = huella(); continue
    if x.get("status") != "busy":
        quieto_desde = quieto_desde or time.time()
        if time.time() - quieto_desde >= o.quieto:
            destrabes += 1; log(f"QUIETA sin veredicto -> retomo ({destrabes})")
            retomar("Te quedaste quieto sin terminar. Tu ultima pantalla fue:\n" + pantalla(s) + "\n\n" + ORDEN)
            quieto_desde = None; ult = huella()
        continue
    quieto_desde = None
    if time.time() - desde_cambio >= o.trabado:
        destrabes += 1; log(f"TRABADA {int((time.time()-desde_cambio)/60)} min sin avance -> retomo con otro enfoque ({destrabes})")
        retomar("Estuviste trabado sin avanzar. Tu ultima pantalla fue:\n" + pantalla(s) +
                "\n\nNO repitas lo mismo: CAMBIA DE ENFOQUE (otra herramienta, otra via, prompt angosto). " + ORDEN)
        desde_cambio = time.time(); ult = huella()
log("TOPE 14 h sin VEREDICTO-FINAL: el chat duenio termina la oferta"); sys.exit(3)
