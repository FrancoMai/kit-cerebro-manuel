"""colgados.py - TRABAJADOR COLGADO por jsonl quieto (Franco 2026-12-14, caso oferta-alzheimer-en-casa-ro: 26 h "working"
sin escribir nada tras disco lleno). Sin IA. Lo llama vigilante.py en cada vuelta (cada 5 min).
Regla: sesion trab-* con state working/blocked, su <sesion>.jsonl sin cambios hace >2 h y su carpeta sin VEREDICTO-FINAL
= TRABADA -> `claude stop <id>` + `lanzar-trabajador.ps1 -Carpeta <c> -Retomar -Dueno <chat= de DUENO.txt>`.
Tope 2 retomas por dia por oferta. Disco C <20 GB = antes libera %LOCALAPPDATA%\\Temp (archivos >2 dias) y lo registra.
Fuente: 02-notas/ficha-regla-forma-trabajo.md
    py -3 colgados.py --seco            detecta y muestra, no actua
    py -3 colgados.py --seco --ahora <epoch>   simula otra hora (prueba)"""
import os, re, sys, glob, json, time, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import CEREBRO, TORRE, HERR, CLAUDE, hora, leer_json, escribir_json, sumar_linea

STG = os.path.join(CEREBRO, "_staging")
LANZ = os.path.join(HERR, "lanzar-trabajador.ps1")
PROY = os.path.expanduser(r"~\.claude\projects")
REG = os.path.join(TORRE, "colgados.json")
LIMITE_S = int(os.environ.get("COLGADO_MIN", "120")) * 60
TOPE_DIA = 2
MIN_GB = 20


def jsonl_de(sid):
    """Ultima escritura del transcript de la sesion (cualquier carpeta de proyecto). None = no se encontro."""
    if not sid:
        return None
    L = glob.glob(os.path.join(PROY, "*", sid + ".jsonl"))
    return max((os.path.getmtime(p) for p in L), default=None)


def kv(f):
    try:
        return dict(l.strip().lstrip("\ufeff").split("=", 1) for l in open(f, encoding="utf-8-sig", errors="ignore") if "=" in l)
    except Exception:
        return {}


def con_veredicto(c):
    e = os.path.join(c, "estado.md")
    if not os.path.exists(e):
        return False
    return any(l.strip().startswith("VEREDICTO-FINAL") for l in open(e, encoding="utf-8-sig", errors="ignore"))


def libre_gb():
    return shutil.disk_usage("C:\\").free / 1024 ** 3


def liberar_temp(seco):
    """Libera SOLO lo seguro (Franco 2026-12-14, feedback-liberar-disco-solo-lo-seguro): Temp del usuario y C:\\Windows\\Temp
    (archivos de mas de 2 dias; los que estan en uso fallan y se saltan) + papelera. NUNCA cache/perfiles de navegador,
    Descargas, Documentos ni archivos personales."""
    corte, n, b = time.time() - 2 * 86400, 0, 0
    for tmp in (os.path.join(os.environ.get("LOCALAPPDATA", ""), "Temp"), r"C:\Windows\Temp"):
        for r, _, fs in os.walk(tmp):
            if re.search(r"chrome|edge|firefox|mozilla|brave", r, re.I):
                continue
            for f in fs:
                p = os.path.join(r, f)
                try:
                    st = os.stat(p)
                    if st.st_mtime < corte:
                        if not seco:
                            os.remove(p)
                        n += 1; b += st.st_size
                except OSError:
                    pass
    if not seco:
        subprocess.run(["powershell", "-NoProfile", "-Command", "Clear-RecycleBin -DriveLetter C -Force -ErrorAction SilentlyContinue"],
                       capture_output=True, stdin=subprocess.DEVNULL, timeout=120)
    return n, round(b / 1024 ** 3, 2)


def detectar(ag, ahora=None):
    """Lista de (carpeta, sesion_agente, min_quieto) colgadas. ag = salida de `claude agents --json --all`."""
    ahora = ahora or time.time()
    out = []
    for x in ag or []:
        nom = x.get("name", "")
        if not nom.startswith("trab-") or x.get("state") not in ("working", "blocked"):
            continue
        c = os.path.join(STG, nom[5:])
        if not os.path.isdir(c) or con_veredicto(c):
            continue
        t = jsonl_de(x.get("sessionId", ""))
        if t is None:
            continue
        q = ahora - t
        if q > LIMITE_S:
            out.append((c, x, int(q / 60)))
    return out


def actuar(colg, seco, log=print):
    R = leer_json(REG); hoy = hora()[:10]
    hechos = []
    if colg and libre_gb() < MIN_GB:
        n, gb = liberar_temp(seco)
        log(f"disco C {libre_gb():.1f} GB <{MIN_GB}: Temp+Windows\\Temp >2 dias y papelera = {n} archivos, {gb} GB {'(seco: no borre)' if seco else 'liberados'}")
        if libre_gb() < MIN_GB:
            sumar_linea(os.path.join(TORRE, "avisos.jsonl"), {"ts": hora(), "epoch": time.time(), "tipo": "alarma", "urgente": True, "de": "colgados",
                        "texto": f"URGENTE disco C con {libre_gb():.1f} GB (<{MIN_GB}) tras limpiar Temp y papelera: Franco decide que mas liberar"})
    for c, x, mins in colg:
        nom = os.path.basename(c)
        r = R.setdefault(nom, {})
        cuenta = r.get(hoy, 0)
        if cuenta >= TOPE_DIA:
            hechos.append((nom, mins, "tope 2 retomas hoy: queda para el gerente")); continue
        dueno = kv(os.path.join(c, "DUENO.txt")).get("chat", "")
        if seco:
            hechos.append((nom, mins, f"(seco) haria: claude stop {x.get('id')} + lanzar -Retomar -Dueno {dueno}")); continue
        subprocess.run([CLAUDE, "stop", x.get("id") or x.get("sessionId", "")[:8]], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        time.sleep(5)
        env = dict(os.environ); env.pop("CLAUDE_CODE_SESSION_ID", None)
        msg = (f"Te colgaste {mins} min sin escribir nada (sesion quieta). Lee {c}\\estado.md y segui desde el primer paso sin APROBAR; "
               "no rehagas lo sellado; si algo te frena, otra via. Nadie te va a responder. Termina SOLO con VEREDICTO-FINAL en estado.md.")
        p = subprocess.run(["powershell", "-NoProfile", "-File", LANZ, "-Carpeta", c, "-Retomar", "-Dueno", dueno, "-Mensaje", msg],
                           capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=300, env=env)
        r[hoy] = cuenta + 1
        hechos.append((nom, mins, "frenada y retomada: " + (p.stdout or "").strip()[-100:]))
    if not seco:
        escribir_json(REG, R)
    for nom, mins, que in hechos:
        sumar_linea(os.path.join(TORRE, "resuelto-solo.jsonl"), {"ts": hora(), "epoch": time.time(), "oferta": nom,
                    "texto": f"Trabajador colgado {mins} min: {que}", "seco": seco})
    return hechos


def cerrar_auxiliares_trabadas(ag, seco, ahora=None, log=print):
    """Franco 2026-12-14: sesiones NO trab-* (torre-*, resolutor-*, guardian-*, --resume) en state blocked
    con su jsonl quieto >60 min = esperan un permiso que nadie aprueba y ensucian la torre: claude stop."""
    ahora = ahora or time.time(); hechos = []
    for x in ag or []:
        nom = x.get("name", "")
        if nom.startswith("trab-") or x.get("state") != "blocked":
            continue
        t = jsonl_de(x.get("sessionId", ""))
        if t is None or ahora - t < 3600:
            continue
        mins = int((ahora - t) / 60)
        if not seco:
            subprocess.run([CLAUDE, "stop", x.get("id") or x.get("sessionId", "")[:8]], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        hechos.append((nom, mins, "(seco) haria stop" if seco else "frenada (trabada esperando permiso)"))
        sumar_linea(os.path.join(TORRE, "resuelto-solo.jsonl"), {"ts": hora(), "epoch": time.time(), "oferta": nom,
                    "texto": f"Sesion auxiliar trabada {mins} min esperando permiso: {'(seco)' if seco else 'cerrada'}", "seco": seco})
    return hechos


if __name__ == "__main__":
    from comun import agentes
    seco = "--seco" in sys.argv
    ah = float(sys.argv[sys.argv.index("--ahora") + 1]) if "--ahora" in sys.argv else None
    ag = agentes() or []
    for h in actuar(detectar(ag, ah), seco):
        print(h)
    for h in cerrar_auxiliares_trabadas(ag, seco, ah):
        print(h)


# --- OFERTA A MEDIAS / HUERFANA (Franco 2026-12-14, caso Pesebre Crochet FR: trabajador retomado murio
# por error de cobro de Claude y la carpeta quedo sin nadie, sin VEREDICTO-FINAL). Sin IA.
# Carpeta oferta-* tocada en los ultimos 3 dias, cuyo ultimo marcador NO es VEREDICTO-FINAL LANZADA/LISTO
# ni espera de Franco/recurso, sin sesion trab-<carpeta> viva y estado.md quieto >40 min = se retoma sola.
# Tope 2 retomas/dia (compartido). Pasado el tope = alarma al gerente (no a Franco: no es algo que solo el haga).
HUERF_S = int(os.environ.get("HUERFANA_MIN", "40")) * 60
MARCA = re.compile(r"(VEREDICTO-FINAL|RETOMAR|RETOMADO|ESPERA-RECURSO|NECESITO-FRANCO|PASO-FRANCO)", re.I)


def ultimo_marcador(c):
    try:
        L = open(os.path.join(c, "estado.md"), encoding="utf-8", errors="ignore").read().splitlines()
    except Exception:
        return ""
    for l in reversed(L):
        if MARCA.search(l):
            return l.strip()
    return ""


def huerfanas(ag, ahora=None):
    ahora = ahora or time.time()
    vivas = {x.get("name", "")[5:] for x in ag or [] if x.get("name", "").startswith("trab-")
             and x.get("state") in ("working", "blocked", "starting", "running")}
    out = []
    for c in glob.glob(os.path.join(STG, "oferta-*")):
        e = os.path.join(c, "estado.md"); nom = os.path.basename(c)
        if not os.path.exists(e) or nom in vivas or not os.path.exists(os.path.join(c, "DUENO.txt")):
            continue
        q = ahora - os.path.getmtime(e)
        if q < HUERF_S or q > 3 * 86400:
            continue
        m = ultimo_marcador(c).upper()
        espera = ("ESPERA-RECURSO" in m or "NECESITO-FRANCO" in m or "PASO-FRANCO" in m) and not re.search(r"FRANCO:\s*(NADA|NINGUN|-|NO\b)", m)
        if not m or espera:
            continue
        if "VEREDICTO-FINAL" in m and not any(k in m for k in ("NO LANZAD", "EN CURSO", "PARCIAL", "INCOMPLET")):
            continue
        out.append((c, {"id": "", "sessionId": ""}, int(q / 60)))
    return out


def actuar_huerfanas(lista, seco, log=print):
    R = leer_json(REG); hoy = hora()[:10]; hechos = []
    for c, _x, mins in lista:
        nom = os.path.basename(c); r = R.setdefault(nom, {}); cuenta = r.get(hoy, 0)
        if cuenta >= TOPE_DIA:
            if not r.get(hoy + "-alarma"):
                sumar_linea(os.path.join(TORRE, "avisos.jsonl"), {"ts": hora(), "epoch": time.time(), "tipo": "alarma", "de": "colgados",
                            "texto": f"Oferta a medias {nom}: 2 retomas hoy sin terminar; el gerente elige otra via (no es de Franco)."})
                r[hoy + "-alarma"] = 1
            hechos.append((nom, mins, "a medias, tope de retomas: alarma al gerente")); continue
        dueno = kv(os.path.join(c, "DUENO.txt")).get("chat", "")
        if seco:
            hechos.append((nom, mins, f"(seco) haria: lanzar -Retomar -Dueno {dueno}")); continue
        env = dict(os.environ); env.pop("CLAUDE_CODE_SESSION_ID", None)
        msg = (f"La oferta quedo a medias {mins} min sin trabajador vivo. Lee {c}\\estado.md y segui desde el primer paso sin APROBAR; "
               "no rehagas lo sellado; si algo te frena, otra via. Termina SOLO con VEREDICTO-FINAL en estado.md.")
        p = subprocess.run(["powershell", "-NoProfile", "-File", LANZ, "-Carpeta", c, "-Retomar", "-Dueno", dueno, "-Mensaje", msg],
                           capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=300, env=env)
        r[hoy] = cuenta + 1
        hechos.append((nom, mins, "a medias sin trabajador: retomada " + (p.stdout or "").strip()[-80:]))
    if not seco:
        escribir_json(REG, R)
    for nom, mins, que in hechos:
        sumar_linea(os.path.join(TORRE, "resuelto-solo.jsonl"), {"ts": hora(), "epoch": time.time(), "oferta": nom, "texto": que, "seco": seco})
    return hechos
