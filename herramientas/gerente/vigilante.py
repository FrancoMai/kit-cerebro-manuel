"""vigilante.py - VIGILANTE UNICO del modo gerente (script sin IA, cero tokens). Franco 2026-12-09.
Lo corre la tarea de Windows Cerebro-Gerente-Vigilante cada 5 minutos, todo el dia (excepcion a la regla 72
aprobada por Franco 2026-12-09) y al iniciar sesion en la PC.
Cada vuelta: (1) memoria incremental de todos los chats; (2) mira cada trabajo y cada sesion; (3) detecta
  CAIDA, QUIETA, TRABADA, DUPLICADA, ORDEN SIN DUENO, DOS EN LA MISMA TIENDA, CUENTA EQUIVOCADA,
  TRABAJADOR TOCANDO REGLAS, SIN GUARDAR, COLA, TAREA AUTOMATICA CON ERROR, TABLERO SIN LEER SESIONES;
(4) avisa por torre + Telegram + gerente; (5) con la pieza vigilante_actua prendida, RESUELVE SOLO con la misma
logica de vigilar-trabajador.py (retomar con su memoria, frenar duplicados, lanzar el siguiente de la cola,
lanzar el guardian de guardado); (6) arma el tablero. Tope: 4 destrabes sin avance = MUERTO -> pasa al gerente.
Si un chat ya vigila esa carpeta con vigilar-trabajador.py (modo viejo), aca solo se observa: nunca dos manos.
Paso 0 (Franco 2026-12-14): guardia_duplicados.py = todo proceso de larga vida instancia unica + guardia (deja 1 copia por script,
  mata el resto, _staging/torre/duplicados.log, aviso si se repite en 24 h). Regla en ficha-regla-forma-trabajo.
    py -3 vigilante.py            una vuelta
    py -3 vigilante.py --seco     una vuelta sin actuar ni mandar Telegram (solo detecta y escribe)"""
import os, sys, re, json, glob, time, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import AUTOMATICO
from comun import (CEREBRO, TORRE, MEMORIA, HERR, GER, CLAUDE, pieza, ahora, hora, leer_json, escribir_json, leer_lineas,
                   sumar_linea, agentes, viva, telegram)

STG = os.path.join(CEREBRO, "_staging")
LANZ = os.path.join(HERR, "lanzar-trabajador.ps1")
EST = os.path.join(TORRE, "vigilante-estado.json")
ALA = os.path.join(TORRE, "alarmas.json")
# Franco 2026-12-18: CP CEREBRO y CP CEREBRO 2 DESHABILITADAS por Meta. Se crea solo en las 3 cuentas nuevas
# (TESTEOS GLOBAL = testeos, max 10/dia; ESCALA Winners = escalas/replicas/idioma/renovaciones/BIDCAP; ESCALA GLOBAL S/O = solo S/O).
CUENTAS_OK = {"<ID>", "<ID>", "<ID>"}
CUENTAS_CREAR = set(CUENTAS_OK)
CUENTAS_VIEJAS = {"<ID>", "<ID>", "<ID>", "<ID>"}    # francia, CP CEREBRO, CP2: solo historial (lectura)
QUIETO, TRABADO, MAX_DESTRABES, SIN_DUENO_MIN, SIN_GUARDAR_MIN = 480, 2700, 4, 15, 30
QUIETO = int(os.environ.get("GERENTE_QUIETO", QUIETO)); TRABADO = int(os.environ.get("GERENTE_TRABADO", TRABADO))   # solo para las pruebas a proposito
SOLO = os.environ.get("GERENTE_SOLO", "") or str(leer_json(os.path.join(TORRE, "interruptor.json")).get("solo", "") or "")       # pruebas: actuar unicamente en las carpetas que contengan este texto (el resto, solo observar)
SECO = "--seco" in sys.argv
ACTUA = pieza("vigilante_actua") and not SECO


ALCANCE = str(leer_json(os.path.join(TORRE, "interruptor.json")).get("alcance", "gerente") or "gerente")   # "gerente" = solo actua en lo que lanzo gerente.py; "todos" = en todo trabajador
LANZADOS = {o.get("carpeta", "") for o in leer_lineas(os.path.join(TORRE, "lanzados.jsonl"))}


def gestionado(nom):
    """Trabajo que este vigilante cuida y arregla: lo lanzo el circuito del gerente (o alcance 'todos').
    Los trabajadores que lanzo un chat suelto por su cuenta se MIRAN en la torre pero no se tocan ni disparan Telegram: los cuida su chat."""
    return ALCANCE == "todos" or nom in LANZADOS


def actua_en(nom):
    return ACTUA and (not SOLO or SOLO in nom) and gestionado(nom)
ORDEN = ("Sos el trabajador de {base}. Nadie te va a responder: no esperes a Franco ni a nadie. Lee {base}\\estado.md y segui desde el "
         "primer paso sin APROBAR; no rehagas lo sellado. Si algo te frena, resolvelo solo con otra via (regla 54/67). Lo que SOLO "
         "Franco puede hacer anotalo con: py -3 ~\\herramientas\\gerente\\aviso.py espera-franco \"<que necesitas>\" "
         "--carpeta {base} y segui con el resto. Termina SOLO con VEREDICTO-FINAL en estado.md.")


def log(t):
    sumar_linea(os.path.join(TORRE, "vigilante.log.jsonl"), {"ts": hora(), "t": t})


def kv(f):
    try:
        return dict(l.strip().lstrip("\ufeff").split("=", 1) for l in open(f, encoding="utf-8-sig", errors="ignore") if "=" in l)
    except Exception:
        return {}


def huella(c):
    ult = 0
    for r, _, fs in os.walk(c):
        for f in fs:
            if f not in ("vigilante.log", "trabajador.txt", "DUENO.txt"):
                try: ult = max(ult, os.path.getmtime(os.path.join(r, f)))
                except OSError: pass
    return ult


def vigilantes_viejos():
    """Carpetas que YA vigila un chat con vigilar-trabajador.py: ahi no se actua (nunca dos manos)."""
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "Get-CimInstance Win32_Process -Filter \"Name like 'py%'\" | % { $_.CommandLine }"],
                           capture_output=True, text=True, encoding="utf8", errors="replace", timeout=40, stdin=subprocess.DEVNULL)
        return {os.path.basename(m.rstrip("/\\\"' ")) for l in r.stdout.splitlines() if "vigilar-trabajador" in l
                for m in re.findall(r"(?:oferta|trabajo)-[\w.-]+", l)}
    except Exception:
        return set()


def pantalla(s):
    try:
        out = subprocess.run([CLAUDE, "logs", s[:8]], capture_output=True, stdin=subprocess.DEVNULL, text=True, timeout=60, errors="ignore").stdout
    except Exception:
        return ""
    out = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", out)
    L = [re.sub(r"\s{3,}", " ", l).strip() for l in out.splitlines()]
    return "\n".join([l for l in L if re.search(r"\w{3}", l) and not l.startswith(("─", "⏵"))][-25:])[-1800:]


def frenar(idc, nom=""):
    if actua_en(nom):
        subprocess.run([CLAUDE, "stop", idc[:8]], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
    return actua_en(nom)


def retomar(carpeta, sid, msg):
    """Misma receta que vigilar-trabajador.py: frenar, esperar, retomar con su memoria."""
    if not actua_en(os.path.basename(carpeta)):
        return False
    if sid:
        subprocess.run([CLAUDE, "stop", sid[:8]], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        time.sleep(5)
    # El vigilante no es un chat: retoma EN NOMBRE del chat dueno del candado (si no, `candado ayudante` falla callado
    # y la sesion retomada queda sin llave de su propia carpeta; medido en la prueba del 2026-12-09).
    du = kv(os.path.join(carpeta, "DUENO.txt"))
    env = dict(os.environ); env.pop("CLAUDE_CODE_SESSION_ID", None)
    env["CEREBRO_DUENO"] = du.get("sesion") or du.get("chat") or ""
    r = subprocess.run(["powershell", "-NoProfile", "-File", LANZ, "-Carpeta", carpeta, "-Retomar", "-Mensaje", msg],
                       capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=240, env=env)
    log(f"retomar {os.path.basename(carpeta)}: {(r.stdout or '').strip()[-120:]}")
    nuevo = kv(os.path.join(carpeta, "trabajador.txt")).get("sesion", "")
    if nuevo and nuevo not in kv(os.path.join(carpeta, "DUENO.txt")).get("ayudantes", ""):
        log(f"OJO {os.path.basename(carpeta)}: la sesion retomada {nuevo[:8]} no quedo como ayudante del candado")
    return "RETOMADO" in (r.stdout or "") or "YA HAY UNA VIVA" in (r.stdout or "")


class Alarmas:
    """Alarma nueva = Telegram una vez + torre + gerente. Condicion que desaparece = resuelta (queda en 'resolvio solo')."""
    def __init__(self):
        self.viejas = {a["id"]: a for a in leer_json(ALA).get("alarmas", [])}
        self.vistas = {}

    def alta(self, tipo, objeto, titulo, texto, accion="", urgente=True):
        i = f"{tipo}:{objeto}"
        a = self.viejas.get(i)
        if a and a.get("estado") == "activa":
            a.update({"texto": texto, "accion": accion or a.get("accion", ""), "veces": a.get("veces", 1) + 1})
        else:
            a = {"id": i, "tipo": tipo, "objeto": objeto, "titulo": titulo, "texto": texto, "accion": accion, "desde": hora(),
                 "estado": "activa", "veces": 1}
            log(f"ALARMA {i}: {texto[:160]}")
            if urgente and not SECO:
                telegram(f"TORRE - {titulo}: {texto[:400]}" + (f"\nQue hice: {accion}" if accion else ""))
            sumar_linea(os.path.join(TORRE, "avisos.jsonl"), {"ts": hora(), "epoch": time.time(), "tipo": "alarma", "texto": f"{titulo}: {texto}"[:500], "de": "vigilante"})
        self.vistas[i] = a
        return a

    def cerrar(self):
        out = list(self.vistas.values())
        for i, a in self.viejas.items():
            if i in self.vistas:
                continue
            if a.get("estado") == "activa":
                a["estado"], a["fin"] = "resuelta", hora()
                log(f"RESUELTA {i}")
            if a.get("fin", "") >= (ahora() - datetime.timedelta(days=2)).strftime("%Y-%m-%d"):
                out.append(a)
        escribir_json(ALA, {"actualizado": hora(), "alarmas": out})
        return [a for a in out if a["estado"] == "activa"]


def main():
    t0 = time.time()
    # 0) guardia de duplicados sin IA (Franco 2026-12-14: todo proceso de larga vida = instancia unica + guardia)
    try:
        subprocess.run([sys.executable, os.path.join(GER, "guardia_duplicados.py")] + (["--seco"] if SECO else []),
                       capture_output=True, stdin=subprocess.DEVNULL, timeout=90)
    except Exception as e:
        log(f"guardia_duplicados: {e}")
    E = leer_json(EST)
    mem = E.setdefault("trabajos", {})
    A = Alarmas()
    # 1) memoria incremental (sin IA)
    try:
        subprocess.run([sys.executable, os.path.join(GER, "memoria-extraer.py")], capture_output=True, stdin=subprocess.DEVNULL, timeout=600)
    except Exception as e:
        A.alta("memoria", "extraer", "Memoria de chats", f"no pude leer los chats nuevos: {e}", urgente=False)
    # 1b) tareas programadas cuyo programa el Programador no encuentra ("py" pelado = no arrancan, codigo 2147942402).
    #     tareas-ejecutable.py les pone la ruta completa si todavia no corrieron; las que no pudo, van a la torre (2026-12-10).
    try:
        r = subprocess.run([sys.executable, os.path.join(HERR, "tareas-ejecutable.py"), "--json"] + ([] if SECO else ["--arreglar"]),
                           capture_output=True, text=True, encoding="utf8", errors="replace", stdin=subprocess.DEVNULL, timeout=150)
        sal = (r.stdout or "").strip()
        for nom, msg in (json.loads(sal.splitlines()[-1]) if r.returncode == 0 and sal else {}).items():
            A.alta("tarea_sin_programa", nom, "Tarea programada que no va a arrancar", f"{nom}: {msg}",
                   "si todavia no corrio se arregla sola; si ya paso su hora la toma el reparador de las 04:00", urgente=False)
    except Exception as e:
        log(f"tareas-ejecutable: {type(e).__name__}: {e}")
    ag = agentes()
    if ag is None:
        E["sin_agentes"] = E.get("sin_agentes", 0) + 1
        if E["sin_agentes"] >= 2:
            A.alta("sistema", "agentes", "No puedo ver las sesiones", "`claude agents --json` no responde hace 2 vueltas; no toco nada hasta verlas.")
        ag_ok = False; ag = []
    else:
        E["sin_agentes"] = 0; ag_ok = True
    por_nombre = {}
    for x in ag:
        por_nombre.setdefault(x.get("name", ""), []).append(x)
    viejos = vigilantes_viejos() if ag_ok else set()
    # 1c) COLGADO por jsonl quieto >2 h (Franco 2026-12-14, caso alzheimer RO 26 h): toda trab-*, sin importar el alcance
    try:
        import colgados
        for nom_c, mins_c, que_c in colgados.actuar(colgados.detectar(ag), seco=not ACTUA, log=log):
            A.alta("trabada", nom_c, "Trabajador colgado", f"{nom_c}: {mins_c} min sin escribir nada en su sesion.", que_c, urgente=False)
        colgados.cerrar_auxiliares_trabadas(ag, seco=not ACTUA)
        if ag_ok:
            for nom_h, mins_h, que_h in colgados.actuar_huerfanas(colgados.huerfanas(ag), seco=not ACTUA, log=log):
                A.alta("trabada", nom_h, "Oferta a medias", f"{nom_h}: {mins_h} min sin trabajador vivo.", que_h, urgente=False)
    except Exception as e:
        log(f"colgados: {type(e).__name__}: {e}")
    idx = leer_json(os.path.join(MEMORIA, "indice.json")).get("sesiones", {})
    vivos_sid = {x.get("sessionId") for x in ag if viva(x)}
    tiendas = {}
    # 2) cada carpeta de trabajo
    for c in glob.glob(os.path.join(STG, "oferta-*")) + glob.glob(os.path.join(STG, "trabajo-*")):
        nom = os.path.basename(c)
        if SOLO and SOLO not in nom:
            continue                                   # corrida de prueba: solo las carpetas de prueba
        est_f, fic_f, du_f = (os.path.join(c, n) for n in ("estado.md", "trabajador.txt", "DUENO.txt"))
        du, tr = kv(du_f), kv(fic_f)
        ses = por_nombre.get("trab-" + nom, [])
        vivas = [x for x in ses if viva(x)]
        mt = max([os.path.getmtime(p) for p in (du_f, est_f, fic_f) if os.path.exists(p)] or [0])
        if not vivas and time.time() - mt > 72 * 3600:
            mem.pop(nom, None); continue
        txt = open(est_f, encoding="utf-8-sig", errors="ignore").read() if os.path.exists(est_f) else ""
        fin = any(l.strip().startswith("VEREDICTO-FINAL") for l in txt.splitlines())
        libre = bool(du.get("liberada"))
        # DUPLICADA (aunque ya haya veredicto: dos copias pisan los mismos archivos)
        if ag_ok and len(vivas) > 1:
            vivas.sort(key=lambda x: (x.get("sessionId") != tr.get("sesion"), -x.get("startedAt", 0)))
            sobran = vivas[1:]
            hecho = all(frenar(x.get("id") or x.get("sessionId", ""), nom) for x in sobran) if actua_en(nom) and nom not in viejos else False
            A.alta("duplicada", nom, "Trabajador duplicado", f"{nom} tiene {len(vivas)} copias vivas del mismo trabajador.",
                   f"frene {len(sobran)} copia(s) y deje la que figura en trabajador.txt" if hecho else "solo aviso (sin actuar)")
            vivas = vivas[:1]
        # CUENTA EQUIVOCADA
        if not libre and txt and time.time() - mt < 48 * 3600:
            ctas = set(re.findall(r"act_(\d{12,})", txt)) - CUENTAS_OK - CUENTAS_VIEJAS
            lanz = re.search(r"VEREDICTO-FINAL[^\n]*act_(\d{12,})", txt)
            if ctas or (lanz and lanz.group(1) not in CUENTAS_CREAR):
                A.alta("cuenta", nom, "Campana en cuenta equivocada", f"{nom} nombra la cuenta act_{', act_'.join(sorted(ctas) or [lanz.group(1)])}, "
                       f"donde no se crea (Franco 2026-12-18: solo TESTEOS GLOBAL, ESCALA Winners o ESCALA GLOBAL S/O; CP CEREBRO y CP2 deshabilitadas).", "aviso al gerente: revisar antes de que gaste")
        # DOS EN LA MISMA TIENDA
        if not libre and not fin and (du.get("sesion") or du.get("chat")):
            for t in [x for x in du.get("tiendas", "").split(",") if x]:
                tiendas.setdefault(t, []).append((nom, du.get("sesion") or du.get("chat")))
        if fin or libre or not tr or not ag_ok:
            mem.pop(nom, None); continue
        # --- trabajador sin veredicto: CAIDA / QUIETA / TRABADA ---
        m = mem.setdefault(nom, {"huella": 0, "desde_cambio": time.time(), "quieto_desde": None, "destrabes": 0})
        h = huella(c)
        if h != m["huella"]:
            if m["huella"]: m["destrabes"] = 0
            m["huella"], m["desde_cambio"] = h, max(h, m["desde_cambio"]) if h > time.time() - 60 else h
        x = vivas[0] if vivas else {}
        sid = tr.get("sesion", "")
        base = c
        if nom in viejos:
            m["nota"] = "lo vigila su chat (modo viejo)"; continue
        m.pop("nota", None)
        if m["destrabes"] >= MAX_DESTRABES:
            A.alta("muerto", nom, "Trabajador que no arranca", f"{nom}: {m['destrabes']} destrabes seguidos sin avance.",
                   "pasa al gerente: termina el trabajo desde estado.md con otro enfoque", urgente=gestionado(nom)); continue
        if time.time() - m.get("ultimo_retomo", 0) < 240:
            continue                                         # gracia tras retomar (la copia tarda en figurar viva)
        orden = ORDEN.format(base=base)
        if not vivas:
            ok = retomar(c, "", "Te cortaste. " + orden)
            if ok: m["destrabes"] += 1; m["ultimo_retomo"] = time.time()      # solo cuenta si de verdad actuo (en modo aviso la alarma queda fija, sin repetirse)
            A.alta("caida", nom, "Trabajador caido", f"{nom}: la sesion no corre y no hay VEREDICTO-FINAL.",
                   f"la retome con su memoria (intento {m['destrabes']})" if ok else "solo aviso (sin actuar)", urgente=gestionado(nom))
            continue
        if x.get("status") != "busy" or x.get("state") == "blocked":
            m["quieto_desde"] = m["quieto_desde"] or time.time()
            q = time.time() - m["quieto_desde"]
            if q >= QUIETO:
                ok = retomar(c, sid, ("Quedaste esperando un permiso o una respuesta que nadie va a dar. " if x.get("state") == "blocked" else
                                      "Te quedaste quieto sin terminar. ") + "Tu ultima pantalla fue:\n" + pantalla(sid) + "\n\n" + orden)
                if ok: m["destrabes"] += 1; m["ultimo_retomo"] = time.time(); m["quieto_desde"] = None
                A.alta("quieta", nom, "Trabajador quieto", f"{nom}: {int(q/60)} min quieto ({x.get('state','')}) sin VEREDICTO-FINAL.",
                       f"lo frene y lo retome con su memoria (intento {m['destrabes']})" if ok else "solo aviso (sin actuar)", urgente=gestionado(nom))
            continue
        m["quieto_desde"] = None
        sin = time.time() - m["desde_cambio"]
        if sin >= TRABADO:
            ok = retomar(c, sid, "Estuviste trabado sin avanzar. Tu ultima pantalla fue:\n" + pantalla(sid) +
                         "\n\nNO repitas lo mismo: CAMBIA DE ENFOQUE (otra herramienta, otra via, prompt angosto). " + orden)
            if ok: m["destrabes"] += 1; m["ultimo_retomo"] = time.time(); m["desde_cambio"] = time.time()
            A.alta("trabada", nom, "Trabajador trabado", f"{nom}: ocupado pero {int(sin/60)} min sin cambiar ningun archivo.",
                   f"lo retome con la orden de cambiar de enfoque (intento {m['destrabes']})" if ok else "solo aviso (sin actuar)", urgente=gestionado(nom))
    for t, L in tiendas.items():
        if len({d for _, d in L}) > 1:
            A.alta("tienda", t[:8], "Dos chats en la misma tienda", "La tienda " + t[:8] + " figura en " + " y ".join(n for n, _ in L) +
                   ", de chats distintos.", "el candado de oferta frena al segundo; aviso al gerente para ordenar")
    # 3) ORDEN SIN DUENO
    corte = time.time() - 24 * 3600
    sin_dueno_vivas = set()
    for o in leer_lineas(os.path.join(TORRE, "ordenes.jsonl"))[-300:]:
        ep = o.get("epoch", 0)
        if ep < corte or time.time() - ep < SIN_DUENO_MIN * 60 or o.get("trabajo") or AUTOMATICO.search(o.get("texto", "")):  # 14/12: prompt de tarea automatica != orden de Franco
            continue
        i = idx.get(o.get("sid", ""), {})
        ts_utc = datetime.datetime.fromtimestamp(ep, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        x = next((a for a in ag if a.get("sessionId") == o.get("sid")), None)
        if i.get("ultima_respuesta_ts", "") > ts_utc or (x and x.get("status") == "busy") or not ag_ok:
            continue
        clave = f"{o.get('sid','')[:8]}-{int(ep)}"
        sin_dueno_vivas.add(clave)
        pg = leer_json(os.path.join(TORRE, "para-gerente.json")); P = pg.setdefault("pendientes", [])
        if not any(p.get("id") == clave for p in P):
            P.append({"id": clave, "ts": hora(), "texto": f"orden sin dueno del chat {(x or {}).get('name', o.get('sid','')[:8])} "
                      f"({'abierto pero quieto' if x else 'CERRADO'}): {o.get('texto','')[:300]}"})
            escribir_json(os.path.join(TORRE, "para-gerente.json"), pg)
        A.alta("orden", clave, "Orden sin dueno", f"Hace {int((time.time()-ep)/60)} min dijiste en el chat {(x or {}).get('name', o.get('sid','')[:8])}: "
               f"\"{o.get('texto','')[:200]}\" y nadie la tomo ({'el chat esta quieto' if x else 'el chat se cerro'}).",
               "pasada al gerente (la ve en su proximo mensaje)")
    # 14/12 (Franco: nada pendiente sin atender): la orden que ya se atendio (el chat respondio) o vencio sale de para-gerente
    if ag_ok:
        pg = leer_json(os.path.join(TORRE, "para-gerente.json")); P = pg.get("pendientes", [])
        Q = [p for p in P if not (re.fullmatch(r"[0-9a-f]{8}-\d{9,}", p.get("id", "")) and p["id"] not in sin_dueno_vivas)]
        if len(Q) != len(P):
            pg["pendientes"] = Q; escribir_json(os.path.join(TORRE, "para-gerente.json"), pg); log(f"para-gerente: {len(P) - len(Q)} ordenes ya atendidas sacadas")
    # 4) TRABAJADOR TOCANDO REGLAS (lo freno el hook; aca se avisa)
    por_sid = {}
    for b in leer_lineas(os.path.join(TORRE, "bloqueos.jsonl"))[-80:]:
        if time.time() - b.get("epoch", 0) < 30 * 60:          # el hook ya lo freno: el aviso dura 30 min y se cierra solo
            por_sid.setdefault(b.get("sid", ""), []).append(b)
    for sidb, L in por_sid.items():                           # UNA alarma por trabajador, aunque lo intente varias veces
        nomb = next((x.get("name", "") for x in ag if x.get("sessionId") == sidb), sidb[:8])
        A.alta("reglas", sidb[:8], "Trabajador quiso tocar reglas", f"{nomb} intento {len(L)} vez/veces; lo ultimo: {L[-1].get('motivo','')[:160]}",
               "el hook lo freno; el trabajador propone en _staging/aprendiz-propuestas y sigue")
    # 5) TAREAS AUTOMATICAS + SIN GUARDAR + COLA (via tablero)
    T = {}
    try:
        sys.argv = [a for a in sys.argv if a != "--ver"]
        import importlib.util
        sp = importlib.util.spec_from_file_location("tablero", os.path.join(GER, "tablero.py")); tb = importlib.util.module_from_spec(sp); sp.loader.exec_module(tb)
        # las alarmas de esta vuelta tienen que estar escritas antes de armar el tablero
        activas = A.cerrar(); T = tb.main()
    except Exception as e:
        activas = A.cerrar(); log(f"ERROR tablero: {e}")
    sg = T.get("sin_guardar", [])
    if sg:
        escribir_json(os.path.join(TORRE, "sin-guardar.json"), {"ts": hora(), "mensajes": sg})
        viejo = min(m["msg_ts"] for m in sg)
        guard_vivo = any(viva(x) for x in por_nombre.get("guardian-guardado", []))
        if pieza("guardado_auto") and ACTUA and not guard_vivo and time.time() - E.get("ultimo_guardian", 0) > 10 * 60:
            r = subprocess.run([sys.executable, os.path.join(GER, "gerente.py"), "guardian"], capture_output=True, text=True, errors="replace",
                               stdin=subprocess.DEVNULL, timeout=180)
            E["ultimo_guardian"] = time.time(); log("guardian: " + (r.stdout or r.stderr or "").strip()[-160:])
        try:
            atraso = (datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.datetime.strptime(viejo, "%Y-%m-%d %H:%M:%S")).total_seconds() / 60
        except Exception:
            atraso = 0
        if pieza("guardado_auto") and atraso > 120 and atraso < 3 * 1440:
            A2 = Alarmas(); A2.vistas = {a["id"]: a for a in activas}
            A2.alta("guardado", "atrasado", "Hay cosas tuyas sin guardar", f"{len(sg)} mensaje(s) tuyos llevan mas de 2 horas sin guardarse en el cerebro.",
                    "el guardian de guardado se relanza en la proxima vuelta")
            activas = A2.cerrar()
    # 5b) RESPUESTAS de Franco en los casilleros de la torre -> resolutor (sesion de fondo que guarda y ejecuta). 2026-12-10
    try:
        rp = leer_json(os.path.join(TORRE, "respuestas-pendientes.json")).get("respuestas", [])
        if rp and pieza("respuestas_torre"):
            viejo = min(r.get("epoch", 0) for r in rp)
            res_vivo = any(viva(x) for x in por_nombre.get("resolutor-respuestas", []))
            if ACTUA and ag_ok:   # 2026-12-10: una sesion por conversacion, sin esperas (el servidor ya lanza al enviar; esto es respaldo)
                r = subprocess.run([sys.executable, os.path.join(GER, "gerente.py"), "resolutor"], capture_output=True, text=True, errors="replace",
                                   stdin=subprocess.DEVNULL, timeout=180)
                E["ultimo_resolutor"] = time.time(); log("resolutor: " + (r.stdout or r.stderr or "").strip()[-160:])
            if time.time() - viejo > 90 * 60:
                A3 = Alarmas(); A3.vistas = {a["id"]: a for a in activas}
                A3.alta("respuestas", "atrasadas", "Respuestas tuyas sin procesar", f"{len(rp)} respuesta(s) que escribiste en la torre llevan mas de 90 minutos sin procesarse.",
                        "el resolutor se relanza en la proxima vuelta")
                activas = A3.cerrar()
    except Exception as e:
        log(f"respuestas: {type(e).__name__}: {e}")
    # 5c) servidor de la torre siempre vivo (es lo que deja responder) y numeros de ofertas frescos (cada 3 h, solo lectura de Meta)
    try:
        suelto = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x08000008 if os.name == "nt" else 0)
        if not SECO:
            subprocess.Popen([sys.executable, os.path.join(GER, "torre-abrir.pyw"), "--solo-servidor"], **suelto)
            fo = os.path.join(TORRE, "ofertas.json")
            edad_of = time.time() - os.path.getmtime(fo) if os.path.exists(fo) else 1e9
            if edad_of > 3 * 3600 and time.time() - E.get("ultimo_ofertas", 0) > 30 * 60:
                subprocess.Popen([sys.executable, os.path.join(GER, "ofertas_datos.py")], **suelto)
                E["ultimo_ofertas"] = time.time(); log("ofertas_datos: lanzado (datos de %d min)" % (edad_of / 60))
            # respaldo de las cuentas publicitarias dentro del cerebro: una vez por dia, despues de las 02:45 AR (regla 72); si la PC estaba apagada, apenas prende
            hoy_ar = hora("%Y-%m-%d")
            if E.get("respaldo_cp_dia") != hoy_ar and hora("%H:%M") >= "02:45":
                subprocess.Popen([sys.executable, os.path.join(GER, "respaldo_cp.py")], **suelto)
                E["respaldo_cp_dia"] = hoy_ar; log("respaldo_cp: lanzado")
            # respaldo de lo NO publico de Impultienda por el conector (opus potencia baja, solo lectura): domingos 03:50 AR (regla 72, semanales); si se perdio, el lunes
            sem = hora("%Y-%U")   # semana que arranca el domingo: domingo y lunes cuentan igual
            if E.get("respaldo_conector_sem") != sem and (hora("%a") == "Mon" or (hora("%a") == "Sun" and hora("%H:%M") >= "03:50")):
                subprocess.Popen([sys.executable, os.path.join(GER, "respaldo_impul_conector.py")], **suelto)
                E["respaldo_conector_sem"] = sem; log("respaldo_impul_conector: lanzado")
            fr = os.path.join(CEREBRO, "_adjuntos", "respaldo-cp", "ultimo.json")
            if os.path.exists(fr) and time.time() - os.path.getmtime(fr) > 36 * 3600:
                A4 = Alarmas(); A4.vistas = {a["id"]: a for a in activas}
                A4.alta("respaldo", "cp", "El respaldo de las cuentas publicitarias esta atrasado", "Hace mas de 36 horas que no se copia el estado de las cuentas de Meta al cerebro.",
                        "se relanza solo manana 02:45; si sigue, mirar herramientas/logs y _adjuntos/respaldo-cp/RESUMEN.md", urgente=False)
                activas = A4.cerrar()
    except Exception as e:
        log(f"servidor/ofertas: {type(e).__name__}: {e}")
    cola = leer_json(os.path.join(TORRE, "cola.json"))
    if cola.get("espera") and pieza("cola") and ACTUA and ag_ok:
        r = subprocess.run([sys.executable, os.path.join(GER, "gerente.py"), "siguiente"], capture_output=True, text=True, errors="replace",
                           stdin=subprocess.DEVNULL, timeout=300)
        log("cola: " + (r.stdout or "").strip()[-160:])
    E.update({"ultima_vuelta": hora(), "epoch": time.time(), "segundos": round(time.time() - t0, 1), "actua": ACTUA,
              "alarmas_activas": len(activas), "vigilantes_viejos": sorted(viejos)})
    escribir_json(EST, E)
    if T:
        try: tb.main()                                    # segunda pasada: tablero con el latido y las alarmas finales
        except Exception: pass
    print(f"vuelta {hora()} en {E['segundos']} s | actua={ACTUA} | alarmas activas {len(activas)}: " + "; ".join(a["id"] for a in activas))


if __name__ == "__main__":
    sys.path.insert(0, HERR)
    import instancia_unica; instancia_unica.tomar("vigilante")   # 14/12: nunca dos vueltas a la vez
    try:
        main()
    except Exception as e:
        import traceback
        sumar_linea(os.path.join(TORRE, "vigilante.log.jsonl"), {"ts": hora(), "t": "ERROR " + traceback.format_exc()[-800:]})
        print("ERROR", e); sys.exit(1)
