"""comun.py - piezas compartidas del MODO GERENTE (Franco 2026-12-09).
Diseno: 02-notas/diseno-modo-gerente-unico-y-torre-de-control-2026-12-09.md
Todo dato vive DENTRO del cerebro (regla 36): _staging/torre y _staging/memoria-chats.
Los scripts viven en ~/herramientas/gerente (donde vive todo lo que se ejecuta)."""
import os, re, json, time, datetime, subprocess

CEREBRO = r"~\cerebro"
TORRE = os.path.join(CEREBRO, "_staging", "torre")
MEMORIA = os.path.join(CEREBRO, "_staging", "memoria-chats")
HERR = r"~\herramientas"
GER = os.path.join(HERR, "gerente")
PROYECTOS = os.path.expanduser(r"~\.claude\projects")
CLAUDE = r"~\.local\bin\claude.exe"
AR = datetime.timezone(datetime.timedelta(hours=-3))
_run = subprocess.run


def _run_sin_ventana(*a, **k):
    """La tarea programada corre con pythonw (sin consola): que ningun hijo abra una ventana negra."""
    if os.name == "nt":
        k.setdefault("creationflags", 0x08000000)
    return _run(*a, **k)


subprocess.run = _run_sin_ventana
INTERRUPTOR = os.path.join(TORRE, "interruptor.json")
# Sin interruptor.json (o con la pieza en false) todo se comporta como antes del modo gerente.
PIEZAS = {"registro": False, "vigilante_avisa": False, "vigilante_actua": False,
          "bloqueo_trabajadores": False, "sin_duplicados": False, "cola": False,
          "guardado_auto": False, "telegram": False, "respuestas_torre": False}


def ahora():
    return datetime.datetime.now(AR)


def hora(fmt="%Y-%m-%d %H:%M:%S"):
    return ahora().strftime(fmt)


def pieza(nombre):
    """True solo si el interruptor existe y la pieza esta prendida. Error = apagado (como hoy)."""
    if os.environ.get("GERENTE_PRUEBA_" + nombre.upper()) == "1":
        return True
    try:
        return bool(json.load(open(INTERRUPTOR, encoding="utf8")).get(nombre, False))
    except Exception:
        return False


def leer_json(ruta, defecto=None):
    try:
        return json.load(open(ruta, encoding="utf8"))
    except Exception:
        return {} if defecto is None else defecto


def escribir_json(ruta, dato):
    """Escritura atomica: nunca deja un archivo a medias (la torre lo lee mientras tanto)."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    tmp = ruta + ".tmp%d" % os.getpid()
    try:
        with open(tmp, "w", encoding="utf8") as h:
            json.dump(dato, h, ensure_ascii=False, indent=1)
    except Exception:
        try: os.remove(tmp)      # 13/12: con disco lleno quedaba el .tmp huerfano
        except OSError: pass
        raise
    for _ in range(5):
        try:
            os.replace(tmp, ruta); return
        except PermissionError:
            time.sleep(0.3)
    os.replace(tmp, ruta)


def sumar_linea(ruta, dato):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "a", encoding="utf8") as h:
        h.write(json.dumps(dato, ensure_ascii=False) + "\n")


def leer_lineas(ruta):
    out = []
    try:
        for l in open(ruta, encoding="utf8", errors="ignore"):
            l = l.strip()
            if l:
                try: out.append(json.loads(l))
                except Exception: pass
    except OSError:
        pass
    return out


# ---- regla 6: cero secretos; privacidad de terceros: sin mails ni telefonos ----
SECRETOS = [
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b"), "<secreto>"),                 # bot de Telegram
    (re.compile(r"\bEAA[A-Za-z0-9]{30,}\b"), "<secreto>"),                         # Meta
    (re.compile(r"\b(sk|pk|rk|fc|whsec|shpat|shpss|ghp|gho|github_pat|xox[abprs]|AIza|ya29)[-_][A-Za-z0-9_\-\.]{16,}"), "<secreto>"),
    (re.compile(r"\bAIza[A-Za-z0-9_-]{30,}"), "<secreto>"),
    (re.compile(r"\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}"), "<secreto>"),  # JWT
    (re.compile(r"(?i)\b(bearer|basic)\s+[A-Za-z0-9_\-\.=+/]{16,}"), r"\1 <secreto>"),
    (re.compile(r"(?i)\b(pass(?:word)?|contrase(?:n|ñ)a|api[_-]?key|secret|client[_-]?secret|access[_-]?token|authorization|cookie)\b(\s*[:=]\s*)[\"']?[^\s\"'<>,;]{6,}"), r"\1\2<secreto>"),
    (re.compile(r"(?i)\b(token|clave|key)\b(\s*[:=]\s*)[\"']?(?=[^\s\"'<>,;]*\d)[^\s\"'<>,;]{16,}"), r"\1\2<secreto>"),
    (re.compile(r"(?i)([?&](token|key|sig|signature|access_token|api_key|apikey|code|secret|auth|password|X-Amz-Signature|X-Amz-Credential)=)[^&\s\"'>)]+"), r"\1<secreto>"),
    (re.compile(r"\b[A-Fa-f0-9]{40,}\b"), "<secreto>"),
    (re.compile(r"\b[A-Za-z0-9+/_-]{64,}={0,2}"), "<secreto>"),
    (re.compile(r"\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b"), "<mail>"),
    (re.compile(r"(?<![\w/.-])\+?\d[\d ().-]{9,16}\d(?![\w/-])"), "<tel>"),
]
FECHA_O_ID = re.compile(r"^\+?\d{4}[-/ ]\d{1,2}[-/ ]\d{1,2}|^\d{12,}$")


def limpiar(t):
    """Tapa tokens, claves, cookies, URLs con token, mails y telefonos antes de escribir nada."""
    if not t:
        return ""
    for rx, rep in SECRETOS[:-1]:
        t = rx.sub(rep, t)
    # telefonos: no tapar fechas ni IDs largos de Meta/tiendas (son numeros corridos sin separadores)
    def tel(m):
        s = m.group(0)
        if FECHA_O_ID.match(s.strip()) or re.fullmatch(r"\d+", s) or re.search(r"\d{4}-\d{2}-\d{2}", s):
            return s
        return "<tel>"
    return SECRETOS[-1][0].sub(tel, t)


def agentes():
    """Sesiones segun `claude agents --json --all`. None = no se pudo leer (ante la duda no se toca nada)."""
    try:
        out = subprocess.run([CLAUDE, "agents", "--json", "--all"], capture_output=True, stdin=subprocess.DEVNULL,
                             text=True, encoding="utf8", errors="replace", timeout=90).stdout
        j = json.loads(out or "null")
        return j if isinstance(j, list) else None
    except Exception:
        return None


MUERTA = ("done", "stopped", "exited", "failed")


def viva(x):
    """Sesion de fondo viva = no terminada. Interactiva = siempre viva mientras figure."""
    return x.get("state") not in MUERTA


def telegram(texto):
    """Alarma inmediata. Solo sale si la pieza telegram esta prendida; siempre queda en avisos-enviados."""
    sumar_linea(os.path.join(TORRE, "telegram-enviados.jsonl"), {"ts": hora(), "texto": texto, "real": pieza("telegram")})
    if not pieza("telegram"):
        return False
    try:
        r = subprocess.run(["py", "-3", os.path.join(HERR, "telegram.py"), texto], capture_output=True,
                           stdin=subprocess.DEVNULL, timeout=60)
        return r.returncode == 0
    except Exception:
        return False


# ---- quien es quien: trabajador de fondo vs chat donde habla Franco ----
def sesiones_trabajadoras():
    """Ids de sesion de los trabajadores de fondo (trabajador.txt y ayudantes de DUENO.txt)."""
    import glob
    ids = set()
    base = os.path.join(CEREBRO, "_staging")
    for patron in ("oferta-*", "trabajo-*"):
        for c in glob.glob(os.path.join(base, patron)):
            for n in ("trabajador.txt", "DUENO.txt"):
                try:
                    for l in open(os.path.join(c, n), encoding="utf-8-sig", errors="ignore"):
                        l = l.strip()
                        if l.startswith("sesion=") and n == "trabajador.txt":
                            ids.add(l[7:].strip())
                        elif l.startswith("ayudantes="):
                            ids |= {x for x in l[10:].split(",") if x.strip()}
                except OSError:
                    pass
    return ids


AUTOMATICO = re.compile(r"pedido-trabajador|^Te cortaste|^Sos el trabajador|^Te quedaste quieto|^Estuviste trabado|"
                        r"Ejecucion desatendida|tarea programada|^Tarea autom[aá]tica|^Lee el archivo C:[/\\]Users[/\\]franc[/\\]herramientas[/\\]logs[/\\]prompt-|"
                        r"^<task-notification|^\[SYSTEM NOTIFICATION|^Another Claude session|^This session is being continued|"
                        r"^Stop hook feedback|^<system-reminder|^<agent-message|^<cross-session-message|^GUARDIAN-GUARDADO|^RESOLUTOR-RESPUESTAS", re.I)


def es_trabajador(sid):
    """Trabajador de fondo de una carpeta con candado (lanzado por lanzar-trabajador / gerente / vigilante).
    OJO: las tareas de madrugada (entrada sdk-cli) NO son trabajadores: ellas si guardan, commitean y tocan HOT/lecciones."""
    if os.environ.get("CEREBRO_DUENO"):
        return True
    return bool(sid) and sid in sesiones_trabajadoras()


def es_automatica(sid):
    """Sesion donde NO escribe Franco: trabajador de fondo o tarea programada (entrada sdk-cli). Para no anotar sus prompts como ordenes."""
    return os.environ.get("CLAUDE_CODE_ENTRYPOINT") == "sdk-cli" or es_trabajador(sid)


def gerente_sid():
    return leer_json(os.path.join(TORRE, "gerente.json")).get("sid", "")


def al_diario(quien, rid, texto, extra=""):
    """Enlace torre -> cerebro SIN IA: cada mensaje de Franco en la torre y cada resultado de Claude queda
    como linea en 01-diario/<hoy>.md (se ve en Obsidian). Devuelve True si quedo escrito."""
    try:
        t = " ".join(str(limpiar(texto)).split())
        t = re.sub(r"[A-Za-z0-9_\-]{36,}", "[dato largo quitado]", t)[:1500]   # regla 6: cero secretos en markdown
        dia = hora("%Y-%m-%d"); f = os.path.join(CEREBRO, "01-diario", dia + ".md")
        nuevo = not os.path.exists(f)
        with open(f, "a", encoding="utf-8", newline="\n") as h:
            if nuevo:
                h.write("---\ntype: diario\ncreated: %s\ntags: [diario]\nstatus: activo\nmoc: pendiente\n---\n# %s\n\n## Punto clave\nDiario del dia.\n" % (dia, dia))
            h.write("\n- %s (%s, torre de control, %s%s): %s" % (hora("%H:%M"), quien, rid, (", " + extra) if extra else "", t))
        return True
    except Exception:
        return False
