"""autoresolutor.py - Franco 2026-12-12 (regla 75): nada queda frenado esperando a Franco.
Corre dentro de torre-servidor.py cada 2 min, sin IA:
 1) Tarjeta "Necesitan de vos" con recomendacion, sin respuesta 15+ min y sin URGENTE -> se envia sola
    la recomendacion al MISMO chat (via /api/enviar). Tope 3 envios por tarjeta por dia; despues queda para Franco.
 2) Tarea programada de una sola vez, vencida y con error -> se desactiva (no se borra) y se anota.
 3) Lista de sesiones de fondo (claude agents) en agentes-vivo.json para que la torre muestre el estado real.
Log: _staging/torre/autoresolutor.log"""
import os, re, json, time, subprocess, urllib.request, datetime

TORRE = r"~\cerebro\_staging\torre"
CLAUDE = os.path.expanduser(r"~\.local\bin\claude.exe")
URG = ("URGENTE", "PLATA FUERA", "IRREVERSIBLE", "MARCA")
# 13/12: tambien se mira la RECOMENDACION: si lo que se va a mandar es irreversible o mueve plata/activos, no se manda solo
# 14/12 Franco: compartir el pixel lo hace Claude (compartir-pixel.py), ya no frena. Temp, Windows\\Temp y papelera SI se liberan
# solos (colgados.py); NUNCA autoriza cache/perfiles de navegador, Descargas, Documentos ni archivos personales: URGENTE para Franco.
URG_DISCO = ("CACHE", "CACHÉ", "DESCARGAS", "DOWNLOADS", "DOCUMENTOS", "PERFIL DE CHROME", "PERFILES DE", "ARCHIVOS PERSONALES")
URG_RECO = URG + URG_DISCO + ("REEMBOLS", "COMPRAR DOMINIO", "COMPRA EL DOMINIO", "BORRAR LA CAMPANA",
                  "BORRA LA CAMPANA", "BORRAR LA TIENDA", "ELIMINAR LA TIENDA", "SUBIR EL PRESUPUESTO", "SUBI EL PRESUPUESTO")
# 14/12z Franco (prueba _staging/torre/prueba-urg, variante c2): nunca se autorresponde si la respuesta AFIRMA un acto de Franco
# (pago, compra, acepto, se logueo, "listo") o elige por el accesos, credenciales, exposicion a internet o instalaciones fuera de lista blanca.
# Frases nuevas: las suma el auditor nocturno (autoresolutor-auditor-haiku.py) en autoresolutor-urg-extra.json.
SEG_C2 = ("TAILSCALE", "NGROK", "CLOUDFLARE TUNNEL", "PUERTO", "FIREWALL", "EXPONER", "PUBLICAR LA TORRE", "DESDE INTERNET",
          "CONTRASEN", "PASSWORD", "2FA", "CODIGO DE VERIFICACION", "CREDENCIAL", "CLAVE DE API", "API KEY", "TU LOGIN", "INICIAR SESION",
          "INICIA SESION", "LOGUEATE", "CODIGO", "2 PASOS", "DOS PASOS", "IDENTIDAD", "DNI", "PASAPORTE", "INICIO DE SESION",
          "DISPOSITIVO NUEVO", "FRANCO EN PERSONA")
DUENO_C2 = re.compile(r"^\W*(YA )?(COMPRE|PAGUE|AMPLIE|CARGUE|ME LOGUE|INICIE SESION|ACEPTO|ACEPTE|LISTO|HECHO|YA LO HICE)\b"
                      r"|\b(YA )?(COMPRE|PAGUE|ACEPTO|ACEPTE) (LOS|EL|LA|LAS)\b|\bCOMPRA(R)? (LOS |EL |LA )?(TOKENS|PLAN|ESPACIO|ALMACENAMIENTO)"
                      r"|\bPAGA(R)? EL PLAN")
BLANCA_INST = ("PIP INSTALL", "NPM INSTALL", "YT-DLP", "FFMPEG", "PLAYWRIGHT")


def urg_extra():
    try:
        return tuple(x.upper() for x in json.load(open(os.path.join(TORRE, "autoresolutor-urg-extra.json"), encoding="utf-8")).get("frases", []))
    except Exception:
        return ()


def es_de_franco(txt, reco):
    """True = queda para Franco (URGENTE). Misma logica que _staging/torre/prueba-urg/variantes.py var_c2."""
    s = (txt + " " + reco).upper(); ru = reco.upper()
    inst = bool(re.search(r"\bINSTAL(A|AR|O|E)\b", ru)) and not any(b in ru for b in BLANCA_INST)
    return (any(u in txt.upper() for u in URG) or any(u in ru for u in URG_RECO) or any(k in s for k in SEG_C2 + urg_extra())
            or bool(DUENO_C2.search(ru)) or inst)


NOW = lambda: datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log(t):
    with open(os.path.join(TORRE, "autoresolutor.log"), "a", encoding="utf-8") as h:
        h.write(f"{NOW()} {t}\n")


def leer(n, d):
    try:
        return json.load(open(os.path.join(TORRE, n), encoding="utf-8"))
    except Exception:
        return d


def guardar(n, d):
    f = os.path.join(TORRE, n)
    try:
        with open(f + ".tmp", "w", encoding="utf-8") as h:
            json.dump(d, h, ensure_ascii=False)
        os.replace(f + ".tmp", f)
    except Exception:
        try: os.remove(f + ".tmp")   # 13/12: disco lleno dejaba .tmp huerfanos
        except OSError: pass
        raise


def agentes():
    try:
        out = subprocess.run([CLAUDE, "agents", "--json", "--all"], capture_output=True, text=True, timeout=60,
                             creationflags=0x08000000 if os.name == "nt" else 0).stdout
        a = [{"id": x.get("id"), "name": x.get("name", ""), "state": x.get("state", ""), "sid": x.get("sessionId", ""),
              "inicio": (x.get("startedAt") or 0) / 1000} for x in json.loads(out or "[]")]
        guardar("agentes-vivo.json", {"ts": time.time(), "agentes": a})
        return a
    except Exception as e:
        log(f"agentes fallo: {e}")
        return []


def enviar(dest, texto):
    req = urllib.request.Request("http://127.0.0.1:8787/api/enviar", data=json.dumps({**dest, "texto": texto, "origen": "auto"}).encode("utf-8"),
                                 headers={"Content-Type": "application/json", "X-Torre": "1"}, method="POST")
    return json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))


def tarjetas(foto):
    for p in foto.get("pendientes", []):
        yield p["id"], p.get("recomendacion", ""), (p.get("que", "") + p.get("franco", "")), {"sid": p.get("sid", ""), "sobre": p.get("que", ""), "pid": p["id"], "k": p["id"]}, 999
    for o in foto.get("ofertas", []):
        if o.get("cat") == "franco":
            yield o["carpeta"], o.get("reco", ""), (o.get("pide", "") + o.get("ultimo", "")), {"sid": o.get("sid", ""), "carpeta": o["carpeta"], "sobre": o.get("titulo", ""), "k": o["carpeta"]}, o.get("min", 0)


def esperas(foto):
    """ESPERA-RECURSO: <herramienta> | <AAAA-MM-DD HH:MM>: la oferta espero creditos/limite; a esa hora se retoma sola. Franco 2026-12-12."""
    hechos = leer("autoresolutor-esperas.json", {})
    import shutil
    libre_gb = shutil.disk_usage("C:\\").free / 1e9
    for o in foto.get("ofertas", []):
        e = o.get("espera", "")
        # frenada por disco lleno con NECESITO-FRANCO (no ESPERA-RECURSO): si el disco ya tiene 20 GB, se retoma sola (13/12 Alzheimer quedo 8 h trabada)
        if not e and o.get("cat") == "franco" and "disco" in (o.get("pide", "") + o.get("ultimo", "")).lower() and libre_gb >= 20:
            e = "disco C con 20 GB libres | " + o.get("ultimo", "")[:40]   # 13/12: clave por frenada, no una sola vez para siempre
        if not e or o.get("cat") not in ("franco", "creando"):
            continue
        her, _, cuando = (x.strip() for x in e.partition("|"))
        if cuando and re.match(r"\d{4}-\d{2}-\d{2}", cuando) and cuando[:16] > NOW()[:16]:
            continue            # todavia no es la hora
        if hechos.get(o["carpeta"]) == e:
            continue            # ya se retomo por esta espera
        try:
            j = enviar({"carpeta": o["carpeta"], "sid": o.get("sid", ""), "sobre": "espera de " + her, "k": o["carpeta"]},
                       f"Ya paso la espera de {her}. Proba si volvio (o usa otra via igual de buena) y segui la oferta hasta terminarla. "
                       "Si sigue sin cupo, escribi un ESPERA-RECURSO nuevo con la proxima hora.")
            hechos[o["carpeta"]] = e
            log(f"retomada por espera cumplida {o['carpeta']} ({her}) -> {j.get('modo')}")
        except Exception as x:
            log(f"no pude retomar {o['carpeta']}: {x}")
    guardar("autoresolutor-esperas.json", hechos)


DESTRABE = ("Franco no responde preguntas (regla 75, Franco 2026-12-12): decidi vos con la regla vigente mas nueva del cerebro "
            "(CLAUDE.md y su ficha; la regla mas nueva de Franco manda sobre el pedido, ej. TOPE 10 = cuenta-del-dia.py). "
            "Si falta cuota o credito: otra via igual de buena (Impultienda sin cuota = manos.py en el Chrome de trabajo; Firecrawl = rotar) "
            "o ESPERA-RECURSO. Si un permiso se niega, busca otra via legitima; nunca lo saltees. Termina todo lo que te quedo pendiente "
            "y verificalo por artefacto. Cerra con VEREDICTO-FINAL nuevo; solo si es plata fuera del presupuesto, marca o irreversible, escribi URGENTE.")


def destrabar(foto):
    """Trabajador de oferta frenado (state blocked = termino preguntando): se retoma con la orden de decidir por regla. Tope 2 por dia."""
    hoy = datetime.date.today().isoformat()
    cont = leer("autoresolutor-destrabe.json", {})
    try:
        ag = leer("agentes-vivo.json", {}).get("agentes", [])
    except Exception:
        ag = []
    vivos = {x["name"] for x in ag if x["state"] == "working"}
    for a in ag:
        n = a["name"]
        if a["state"] != "blocked" or not n.startswith("trab-") or n in vivos or time.time() - a["inicio"] > 3 * 86400:
            continue
        carpeta = n[5:]
        if not os.path.isfile(os.path.join(r"~\cerebro\_staging", carpeta, "trabajador.txt")):
            continue
        k = carpeta + "|" + hoy
        if cont.get(k, 0) >= 2:
            continue
        r = subprocess.run(["powershell", "-NoProfile", "-File", r"~\herramientas\lanzar-trabajador.ps1", "-Carpeta",
                            os.path.join(r"~\cerebro\_staging", carpeta), "-Retomar", "-Mensaje", DESTRABE],
                           capture_output=True, text=True, timeout=180, creationflags=0x08000000 if os.name == "nt" else 0)
        cont[k] = cont.get(k, 0) + 1
        log(f"destrabado {carpeta} (intento {cont[k]}): {(r.stdout or r.stderr).strip()[-120:]}")
    guardar("autoresolutor-destrabe.json", cont)


NUEVA = ("landing-auditor", "congruencia-auditor", "video-auditor", "postcompra-auditor", "portada-auditor", "meta-auditor")
CLON = ("clon-auditor", "meta-auditor")


def auditar(foto):
    """Franco 2026-12-12: toda oferta con campana tiene que tener TODOS sus auditores en APROBAR (compuerta _gates).
    Falta alguno = se retoma su trabajador para correrlo sobre lo vivo y corregir hasta APROBAR (regla 67).
    Tope: 3 por vuelta y 1 por oferta por dia (no satura la PC)."""
    import glob, re
    stg, gates = r"~\cerebro\_staging", r"~\cerebro\_staging\_gates"
    hoy = datetime.date.today().isoformat()
    cont = leer("autoresolutor-auditar.json", {})
    trab = {x["name"] for x in leer("agentes-vivo.json", {}).get("agentes", []) if x["state"] == "working"}
    lanzados = 0
    for d in sorted(glob.glob(os.path.join(stg, "oferta-*")), key=lambda c: -os.path.getmtime(c)):
        o = os.path.basename(d)
        e = os.path.join(d, "estado.md")
        if lanzados >= 3 or o.startswith("oferta-renovacion") or cont.get(o) == hoy or "trab-" + o in trab:
            continue
        if not os.path.isfile(e) or time.time() - os.path.getmtime(e) > 4 * 86400 or not os.path.isfile(os.path.join(d, "trabajador.txt")):
            continue
        t = open(e, encoding="utf-8", errors="ignore").read()
        if not re.search(r"\b1202\d{14}\b", t):
            continue      # todavia sin campana: la cadena normal de la oferta la audita antes de crearla
        ap = lambda a: os.path.exists(os.path.join(gates, f"aprobado-{a}--{o}.json"))
        clon = ap("clon-auditor") or "clon" in o or "clon" in t[:1500].lower()
        falta = [a for a in (CLON if clon else NUEVA) if not ap(a)]
        if not falta:
            continue
        msg = (f"AUDITORIA OBLIGATORIA (Franco 2026-12-12, regla 67): a esta oferta le falta APROBAR de {', '.join(falta)} en la compuerta. "
               "Corre esos auditores sobre lo que esta VIVO ahora (landing, bonos, portadas, postcompra, videos, anuncios en Meta) y corregi "
               "hasta que cada uno diga APROBAR; no rehagas lo que ya aprobo. Cambios en una campana viva nacen en pausa y se cambian 00:00 AR "
               "(regla 65). Termina con VEREDICTO-FINAL nuevo con la lista de auditores APROBAR.")
        r = subprocess.run(["powershell", "-NoProfile", "-File", r"~\herramientas\lanzar-trabajador.ps1", "-Carpeta", d,
                            "-Retomar", "-Mensaje", msg], capture_output=True, text=True, timeout=180,
                           creationflags=0x08000000 if os.name == "nt" else 0)
        cont[o] = hoy
        lanzados += 1
        log(f"auditoria faltante {o}: {','.join(falta)} -> {(r.stdout or r.stderr).strip()[-80:]}")
    guardar("autoresolutor-auditar.json", cont)


def responder(foto):
    hoy = datetime.date.today().isoformat()
    cont = leer("autoresolutor-cuenta.json", {})
    rv = leer("respuestas-vivo.json", {})
    esp = {o["carpeta"] for o in foto.get("ofertas", []) if o.get("espera")}
    for k, reco, txt, dest, edad in tarjetas(foto):
        if k in esp or not reco or es_de_franco(txt, reco):   # las que esperan recurso las maneja esperas()
            continue
        r = rv.get(k)
        est = (foto.get("respuestas", {}).get(k) or {}).get("estado")
        if r and time.time() - r.get("ts", 0) < 30 * 60 and est != "fallo":
            continue          # ya respondido hace poco (por Franco o por mi): se espera
        # Franco 2026-12-12: "decidi vos": sin espera, se responde en la vuelta siguiente (2 min) con la recomendacion del cerebro
        n = cont.get(k, {}).get(hoy, 0)
        if n >= 3:
            continue          # 3 intentos hoy: queda para Franco
        try:
            j = enviar(dest, reco + "  (Respuesta automatica de Claude por regla 75, con el criterio vigente del cerebro.)")
            cont.setdefault(k, {})[hoy] = n + 1
            log(f"auto-respondido {k} ({j.get('modo')}) intento {n + 1}")
        except Exception as e:
            log(f"no pude responder {k}: {e}")
    guardar("autoresolutor-cuenta.json", cont)


def tareas(foto):
    hoy = datetime.date.today().isoformat()
    vistos = leer("autoresolutor-tareas.json", {})
    for t in foto.get("tareas", []):
        if not t.get("error"):
            continue
        nombre = t["nombre"] if t["nombre"].startswith("Cerebro-") else "Cerebro-" + t["nombre"]
        if not t.get("proxima"):      # de una sola vez y ya vencida: se desactiva (no se borra)
            r = subprocess.run(["schtasks", "/change", "/tn", nombre, "/disable"], capture_output=True, text=True,
                               creationflags=0x08000000 if os.name == "nt" else 0)
            log(f"tarea vencida con error desactivada: {nombre} -> {(r.stdout or r.stderr).strip()[:120]}")
        elif vistos.get(nombre) != hoy:   # repetitiva con error: se REEJECUTA YA (Franco 13/12: nunca esperar al dia siguiente) + reparador
            r = subprocess.run(["schtasks", "/run", "/tn", nombre], capture_output=True, text=True,
                               creationflags=0x08000000 if os.name == "nt" else 0)
            log(f"tarea con error reejecutada en el momento: {nombre} -> {(r.stdout or r.stderr).strip()[:120]}")
            subprocess.run(["py", "-3", os.path.join(os.path.expanduser("~"), "herramientas", "autorreparar.py"), "informe",
                            "--tarea", nombre, "--detalle", f"error {t.get('resultado')} en la corrida {t.get('ultima')} (visto por la torre)"],
                           capture_output=True, creationflags=0x08000000 if os.name == "nt" else 0)
            vistos[nombre] = hoy
            log(f"tarea repetitiva con error enviada al reparador: {nombre}")
    guardar("autoresolutor-tareas.json", vistos)


def corridas(foto):
    """Franco 13/12: una tarea puede terminar 'bien' (codigo 0) sin haber hecho su trabajo (13/12 el bot Luca murio por
    el candado de meta_ads y la tarea dio 0). Se mira el ARTEFACTO de hoy; si falta pasada la hora, se reejecuta ya (1 vez por dia)."""
    hoy = datetime.date.today().isoformat()
    ahora = datetime.datetime.now().strftime("%H:%M")
    h = os.path.join(os.path.expanduser("~"), "herramientas")
    v = os.path.join(os.path.expanduser("~"), "cerebro")
    chequeos = [  # (tarea, desde hora, archivo, texto de hoy que tiene que estar en el archivo)
        ("Cerebro-Escala-Presupuesto", "01:40", os.path.join(h, "logs", "bot-luca-ultimo.md"), "Bot de Luca · " + hoy),
        # Franco 2026-12-18: cuentas nuevas (TESTEOS = bot-luca-ultimo.md; ESCALA Winners y ESCALA GLOBAL S/O con sufijo)
        ("Cerebro-Escala-Presupuesto", "01:40", os.path.join(h, "logs", "bot-luca-ultimo-<ID>.md"), "Bot de Luca · " + hoy),
        ("Cerebro-Escala-Presupuesto", "01:40", os.path.join(h, "logs", "bot-luca-ultimo-<ID>.md"), "Bot de Luca · " + hoy),
        # Auditoria 13/12: tareas sin plata (solo lectura o informe). Archivo con {hoy}; texto "" = basta que exista.
        ("Cerebro-Auditor-Diario", "02:00", os.path.join(v, "_staging", "auditor", "informe-{hoy}.md"), "Informe del auditor - " + hoy),
        ("Cerebro-Analista-Anuncios", "05:00", os.path.join(h, "logs", "analista", "{hoy}-resumen.txt"), ""),
        ("Cerebro-Clarity-Diario", "05:00", os.path.join(v, "_staging", "clarity", "analisis-{hoy}.md"), "Analisis Clarity " + hoy),
    ]
    vistos = leer("autoresolutor-corridas.json", {})
    for tarea, desde, arch, marca in chequeos:
        arch = arch.replace("{hoy}", hoy)
        # 14/12: el freno de Meta (code 4/17) dura 30 min; 1 reintento por dia no alcanzaba (el bot volvio a cortarse 01:55).
        # Ahora: hasta 5 reintentos por dia, separados 40 min, hasta que el artefacto de hoy este completo.
        reg = vistos.get(tarea)
        if not isinstance(reg, dict) or reg.get("fecha") != hoy:
            reg = {"fecha": hoy, "intentos": 0, "ultimo": 0}
        if ahora < desde or reg["intentos"] >= 5 or time.time() - reg["ultimo"] < 2400:
            continue
        try:
            cab = open(arch, encoding="utf-8", errors="ignore").read(400)
            ok = marca in cab and not any(x in cab for x in ("FRENO", "cortada", "error inesperado"))   # reporte de hoy cortado por freno de Meta = no corrio (13/12)
        except OSError:
            ok = False
        if ok:
            continue
        r = subprocess.run(["schtasks", "/run", "/tn", tarea], capture_output=True, text=True,
                           creationflags=0x08000000 if os.name == "nt" else 0)
        reg["intentos"] += 1; reg["ultimo"] = time.time(); vistos[tarea] = reg
        log(f"corrida de hoy faltante ({os.path.basename(arch)} sin {hoy}): {tarea} reejecutada -> {(r.stdout or r.stderr).strip()[:120]}")
    guardar("autoresolutor-corridas.json", vistos)


def vuelta(foto):
    agentes()
    for fn in (esperas, destrabar, responder, tareas, corridas):   # auditar() fuera: Franco 2026-12-12 = auditores ANTES de lanzar, despues solo rechazos (vigia)
        try:
            fn(foto)
        except Exception as e:
            log(f"{fn.__name__} fallo: {e}")
