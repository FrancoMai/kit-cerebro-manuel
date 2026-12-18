"""tablero.py - arma el TABLERO del modo gerente (sin IA, cero tokens). Franco 2026-12-09.
La verdad vive aca, no en la memoria de ningun chat. Junta: sesiones (`claude agents --json`), carpetas de
trabajo (_staging/oferta-* y trabajo-*: DUENO.txt, estado.md, trabajador.txt), registro de ordenes, memoria
de chats, alarmas del vigilante, bot Luca, tareas programadas, git. Escribe _staging/torre/tablero.json y
tablero.js (la torre.html lo lee con doble clic, sin servidor).
    py -3 tablero.py            arma y escribe
    py -3 tablero.py --ver      ademas imprime un resumen de texto (lo unico que lee el gerente)"""
import os, sys, re, json, glob, time, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import (CEREBRO, TORRE, MEMORIA, HERR, AR, INTERRUPTOR, PIEZAS, ahora, hora, leer_json, escribir_json,
                   leer_lineas, agentes, viva, MUERTA, sesiones_trabajadoras)

STG = os.path.join(CEREBRO, "_staging")
UTC = lambda: datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
TOPE = 9999
COLS = ("estado", "veredicto", "resultado", "status")
OK = re.compile(r"\b(APROBAR|APROBAD[OA]S?|LISTO|LISTA|OK|CARGAD[OA]|ACTIV[OA]|LANZAD[OA]|PUBLICAD[OA]|VERIFICAD[OA])\b")
CURSO = re.compile(r"EN CURSO|PARCIAL|HECHO|falta auditor|en auditoria|ARMAD[OA]", re.I)
MAL = re.compile(r"BLOQUE|ERROR|CORREGIR|RECHAZ|REHACER|FALL[OÓ]|MUERTO|NO LANZADA", re.I)
PEND = re.compile(r"PENDIENTE|FALTA|SIN (HACER|CORRER|VERIFICAR)", re.I)
FRANCO = re.compile(r"AVISO[- ]FRANCO|ESPERA[- ]FRANCO|ESPERA DE VOS|pendientes? (solo )?de Franco|requiere (el )?login|"
                    r"\(Franco\)|Franco (inicia|tiene que|debe|decide)|PENDIENTE-LOGIN|login .{0,40}Franco", re.I)


def edad_min(ts):
    return int((time.time() - ts) / 60) if ts else None


def leer_kv(f):
    try:
        return dict(l.strip().lstrip("﻿").split("=", 1) for l in open(f, encoding="utf-8-sig", errors="ignore") if "=" in l)
    except Exception:
        return {}


def estado_de(txt):
    if MAL.search(txt): return "problema"
    if CURSO.search(txt) and not re.match(r"\s*(APROBAR|LISTO)\b", txt): return "curso"
    if OK.search(txt): return "ok"
    if PEND.search(txt): return "pendiente"
    return "curso"


def leer_estado(carpeta):
    """Pasos (el ultimo renglon de cada paso manda), veredicto y lo que espera de Franco."""
    f = os.path.join(carpeta, "estado.md")
    if not os.path.exists(f):
        return {"titulo": "", "pasos": [], "veredicto": "", "espera": []}
    txt = open(f, encoding="utf-8-sig", errors="ignore").read()
    lineas = txt.splitlines()
    titulo = next((re.sub(r"^Estado( de)?( la)?( oferta)?:?\s*", "", l.lstrip("# "), flags=re.I).strip() for l in lineas if l.startswith("#")), "")
    col, pasos, orden = None, {}, []
    for l in lineas:
        if not l.startswith("|"):
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if all(set(x) <= set("-: ") for x in c):
            continue
        if col is None or any(x.lower() in COLS for x in c):
            idx = [i for i, x in enumerate(c) if x.lower() in COLS]
            if idx: col = idx[0]; continue
        if col is None or len(c) <= col or not c[0]:
            continue
        clave = re.sub(r"[^a-z0-9]+", " ", c[0].lower()).strip()
        clave = " ".join(clave.split()[:2])
        if clave not in pasos: orden.append(clave)
        pasos[clave] = {"nombre": c[0][:40], "estado": estado_de(c[col]), "detalle": c[col][:160]}
    ver = [l.strip() for l in lineas if l.strip().startswith("VEREDICTO-FINAL")]
    veredicto = ver[-1][len("VEREDICTO-FINAL"):].lstrip(": ").strip() if ver else ""
    espera = []
    fuente = [veredicto] if veredicto else [l for l in lineas[-25:]]
    for l in fuente + [l for l in lineas if re.match(r"\s*ESPERA[- ]FRANCO", l)]:
        if re.match(r"\s*AVISO[- ]FRANCO", l): continue      # un AVISO informa una decision ya tomada; no le pide nada a Franco
        if FRANCO.search(l):
            m = FRANCO.search(l)
            ini = max(0, m.start() - 140)
            corte = max(l.rfind("|", ini, m.start()), l.rfind(". ", ini, m.start()), l.rfind("; ", ini, m.start()), l.rfind(": ", ini, m.start() - 20))
            t = l[(corte + 1 if corte >= 0 else ini): m.end() + 220].strip(" |.;:")
            if re.match(r"\s*(AVISO|ESPERA)[- ]FRANCO", l): t = l.strip()[:340]
            if t not in espera: espera.append(t[:320])
    return {"titulo": titulo[:90], "pasos": [pasos[k] for k in orden][-14:], "veredicto": veredicto[:400], "espera": espera[:3],
            "mtime": os.path.getmtime(f)}


def huella(carpeta):
    ult = 0
    for r, ds, fs in os.walk(carpeta):
        for f in fs:
            if f not in ("vigilante.log", "trabajador.txt", "DUENO.txt"):
                try: ult = max(ult, os.path.getmtime(os.path.join(r, f)))
                except OSError: pass
    return ult


def trabajos(ag, nombres):
    """Una tarjeta por carpeta de trabajo con movimiento en las ultimas 72 h o con trabajador vivo."""
    hoy = ahora().strftime("%Y-%m-%d")
    por_nombre = {}
    for x in ag or []:
        por_nombre.setdefault(x.get("name", ""), []).append(x)
    out = []
    for c in glob.glob(os.path.join(STG, "oferta-*")) + glob.glob(os.path.join(STG, "trabajo-*")):
        if not os.path.isdir(c): continue
        nom = os.path.basename(c)
        if "prueba-gerente" in nom or "prueba-candado" in nom:
            continue                           # carpetas de la certificacion de fallas (2026-12-09): no son trabajos
        dueno_f, est_f = os.path.join(c, "DUENO.txt"), os.path.join(c, "estado.md")
        ses = por_nombre.get("trab-" + nom, [])
        vivas = [x for x in ses if viva(x)]
        mt = max([os.path.getmtime(p) for p in (dueno_f, est_f) if os.path.exists(p)] or [0])
        if not vivas and time.time() - mt > 72 * 3600:
            continue
        d = leer_kv(dueno_f); e = leer_estado(c); tr = leer_kv(os.path.join(c, "trabajador.txt"))
        if not os.path.exists(est_f) and not tr and not vivas and not (d.get("chat") or d.get("sesion")):
            continue                           # carpeta de una tarea automatica, sin pedido ni dueno: no es un trabajo
        libre = bool(d.get("liberada"))
        if libre and not os.path.exists(est_f) and not vivas:
            continue                           # candado liberado y sin estado.md: no hay trabajo (2026-12-10)
        fin = bool(e["veredicto"])
        fin_hoy = fin and datetime.datetime.fromtimestamp(e.get("mtime", 0), AR).strftime("%Y-%m-%d") == hoy
        if fin and not fin_hoy and not vivas:
            if not e["espera"]: continue     # terminado otro dia y sin nada pendiente de Franco: fuera de la torre
        h = huella(c) if (vivas and not fin) else e.get("mtime", mt)
        x = vivas[0] if vivas else (ses[-1] if ses else {})
        dueno_sid = d.get("sesion") or d.get("chat") or ""
        problema = [p for p in e["pasos"] if p["estado"] == "problema"]
        t = {"id": nom, "titulo": e["titulo"] or nom, "pedido": (d.get("link") or "")[:200],
             "dueno": nombres.get(dueno_sid, dueno_sid[:8] or "sin dueno"), "dueno_sid": dueno_sid,
             "dueno_vivo": dueno_sid in nombres and nombres.get("__vivos__", {}).get(dueno_sid, False),
             "trabajador": {"id": x.get("id", tr.get("id", "")), "estado": x.get("state", ""), "actividad": x.get("status", ""),
                            "copias_vivas": len(vivas)} if (x or tr) else None,
             "pasos": e["pasos"], "veredicto": e["veredicto"], "espera": e["espera"],
             "min_sin_avance": edad_min(h), "terminado": fin, "terminado_hoy": fin_hoy, "liberada": libre,
             "tiendas": d.get("tiendas", "")}
        hechos = sum(1 for p in e["pasos"] if p["estado"] == "ok")
        t["avance"] = f"{hechos}/{len(e['pasos'])}" if e["pasos"] else ""
        actual = next((p for p in e["pasos"] if p["estado"] != "ok"), None)
        t["paso"] = actual["nombre"] if actual and not fin else ("terminado" if fin else "")
        t["falta"] = "; ".join(p["nombre"] for p in e["pasos"] if p["estado"] in ("pendiente", "curso", "problema"))[:200] if not fin else ""
        if fin and MAL.search(e["veredicto"][:60]): t["color"] = "rojo"
        elif fin: t["color"] = "amarillo" if e["espera"] else "gris"
        elif len(vivas) > 1 or (x.get("state") == "blocked") or (not vivas and tr and not fin): t["color"] = "rojo"
        elif e["espera"] or (t["min_sin_avance"] or 0) > 45: t["color"] = "amarillo"
        else: t["color"] = "verde"
        if not fin and not vivas and not tr and not t["dueno_vivo"]:
            t["color"] = "rojo"; t["nota"] = "sin trabajador y con el chat dueno cerrado: nadie la esta haciendo"
        elif not fin and not vivas and tr:
            t["nota"] = "el trabajador no esta corriendo y no hay veredicto final"
        elif x.get("state") == "blocked":
            t["nota"] = "el trabajador quedo esperando (permiso o respuesta)"
        elif len(vivas) > 1:
            t["nota"] = f"{len(vivas)} copias vivas del mismo trabajador (duplicado)"
        out.append(t)
    return out


def tareas_programadas():
    ps = ("Get-ScheduledTask | ? {$_.TaskName -like 'Cerebro*'} | % { $i=$_|Get-ScheduledTaskInfo; "
          "[pscustomobject]@{n=$_.TaskName;s=[string]$_.State;r=$i.LastTaskResult;"
          "u=$(if($i.LastRunTime -and $i.LastRunTime.Year -gt 2000){$i.LastRunTime.ToString('yyyy-MM-dd HH:mm')}else{''});"
          "p=$(if($i.NextRunTime){$i.NextRunTime.ToString('yyyy-MM-dd HH:mm')}else{''})} } | ConvertTo-Json -Compress")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=60, stdin=subprocess.DEVNULL)
        j = json.loads(r.stdout or "[]")
        j = j if isinstance(j, list) else [j]
    except Exception:
        return {"error": "no se pudo leer el Programador de tareas", "lista": [], "mal": []}
    bien_cod = {0, 267009, 267011, 267014}
    lista = [{"nombre": t["n"].replace("Cerebro-", ""), "estado": t["s"], "ultima": t["u"], "proxima": t["p"],
              "ok": (t["r"] in bien_cod) or t["s"] == "Disabled"} for t in j]
    return {"lista": sorted(lista, key=lambda t: t["proxima"] or "9"), "mal": [t["nombre"] for t in lista if not t["ok"]],
            "activas": sum(1 for t in lista if t["estado"] != "Disabled")}


def bot_luca():
    f = os.path.join(HERR, "logs", "bot-luca-ultimo.md")
    if not os.path.exists(f):
        return {"ultimo": "", "resumen": "sin reporte"}
    L = open(f, encoding="utf8", errors="ignore").read().splitlines()
    acc = {}
    for l in L:
        m = re.match(r"- \*\*([A-ZÁÉÍÓÚ _]+)\*\*", l)
        if m: acc[m.group(1).strip()] = acc.get(m.group(1).strip(), 0) + 1
    imp = [re.sub(r"\*\*", "", l)[2:200] for l in L if re.match(r"- \*\*(APAG|ESCAL|REPLIC|VALE|PROTEG|SUB|ERROR)", l)][:8]
    return {"ultimo": (L[0].lstrip("# ") if L else "")[:90], "edad_h": round((time.time() - os.path.getmtime(f)) / 3600, 1),
            "acciones": acc, "importantes": imp}


def git():
    try:
        r = subprocess.run(["git", "-C", CEREBRO, "status", "--porcelain"], capture_output=True, text=True, encoding="utf8",
                           errors="replace", timeout=40, stdin=subprocess.DEVNULL)
        n = len([l for l in r.stdout.splitlines() if l.strip()])
        u = subprocess.run(["git", "-C", CEREBRO, "log", "-1", "--format=%cd|%s", "--date=format:%Y-%m-%d %H:%M"], capture_output=True,
                           text=True, encoding="utf8", errors="replace", timeout=20, stdin=subprocess.DEVNULL).stdout.strip()
        return {"sin_commit": n, "ultimo": u[:140]}
    except Exception:
        return {"sin_commit": None, "ultimo": ""}


def aprendido_hoy():
    hoy = ahora().strftime("%Y-%m-%d")
    out = []
    for f in glob.glob(os.path.join(CEREBRO, "04-lecciones", hoy + "-*.md")):
        out.append({"tipo": "leccion", "texto": os.path.basename(f)[11:-3].replace("-", " "), "enlace": "04-lecciones/" + os.path.basename(f)})
    mov = os.path.join(CEREBRO, "02-notas", "claude-md-texto-movido-2026-11-19.md")
    try:
        for l in open(mov, encoding="utf8", errors="ignore"):
            if hoy in l[:40]:
                out.append({"tipo": "regla", "texto": l.strip("- \n")[:200], "enlace": "02-notas/claude-md-texto-movido-2026-11-19.md"})
    except OSError:
        pass
    for o in leer_lineas(os.path.join(TORRE, "guardado.jsonl")):
        if o.get("ts", "")[:10] == hoy and o.get("estado") == "guardado":
            out.append({"tipo": o.get("tipo", "guardado"), "texto": o.get("texto", "")[:200], "enlace": o.get("donde", "")})
    return out[-25:]


# ---------- torre v2 (Franco 2026-12-10): casilleros con respuesta, prioridad, ofertas, ideas y mejoras ----------
import hashlib

P1 = re.compile(r"no cobra|sin pasarela|no gasta|no salen|restringid|sandbox|modo desarrollo|login|sin token|token capi|pausad[ao]|en pausa|"
                r"no entrega|rechaz|contracargo|sin sesion", re.I)
TEMA_PRIO = {1: ("tablas-fiestas", "ofertas-lanzadas", "cuenta-meta", "seguridad-meta", "forma-de-trabajar", "cobros-stripe", "impul-pay", "rechazos"),
             2: ("renovacion", "escala", "investigacion", "aov", "ampliacion", "clonar", "quiz", "ebooks", "clarity", "bot-luca", "bidcap", "atencion",
                 "landings", "postcompra", "mejoras-ia", "pixel", "contracargos"),
             4: ("limpieza",)}
PRIO_NOMBRE = {1: "Frena ventas hoy", 2: "Hace ganar mas", 3: "Evita errores", 4: "Orden"}


def iid(tipo, texto):
    base = re.sub(r"\s+", " ", (texto or "").strip().lower())[:200]
    return tipo[:3] + "-" + hashlib.md5((tipo + "|" + base).encode("utf8")).hexdigest()[:8]


def prioridad(x, tipo):
    """Metodo: se ordena por lo que mas acerca a la meta (ofertas ganadoras y 100k/mes).
    1 frena ventas hoy · 2 hace ganar mas · 3 evita errores · 4 orden."""
    tema = (x.get("tema") or x.get("titulo") or "").lower().replace(" ", "-")
    txt = (x.get("texto") or "")
    if tipo == "espera" and (x.get("origen") or "").startswith(("oferta-", "trabajo-")):
        return 1
    for p in (1, 2, 4):
        if any(tema.startswith(t) or t in tema for t in TEMA_PRIO[p]):
            return 1 if (p == 2 and tipo != "incongruencia" and P1.search(txt)) else p
    return 1 if (tipo != "incongruencia" and P1.search(txt)) else 3


CEREBRO_DIR = os.path.expanduser("~/cerebro")


def hechas_diario(_c={}):
    """ids r-xxx que el diario de hoy o ayer ya da por hechos (respaldo si respuestas-estado.json perdio la marca)."""
    if "v" in _c: return _c["v"]
    ids = set()
    for dias in (0, 1):
        f = os.path.join(CEREBRO_DIR, "01-diario", (ahora() - datetime.timedelta(days=dias)).strftime("%Y-%m-%d") + ".md")
        try: ids |= set(re.findall(r"\(Claude, torre de control, (r-[0-9a-f]+), hecha\)", open(f, encoding="utf-8", errors="ignore").read()))
        except OSError: pass
    _c["v"] = ids; return ids


def respuestas_torre():
    """Lo que Franco escribio en los casilleros. Pendiente = nueva, o tomada hace 45+ min (el resolutor se corto)."""
    L = leer_lineas(os.path.join(TORRE, "respuestas.jsonl"))
    E = leer_json(os.path.join(TORRE, "respuestas-estado.json"))
    por_item, pend = {}, []
    for r in L:
        e = E.get(r.get("id"), {})
        est = e.get("estado", "nueva")
        if est in ("nueva", "tomada") and r.get("id") in hechas_diario():
            est = "hecha"                      # la marca se perdio (escritura pisada) pero el diario dice hecha: no se reprocesa (2026-12-10)
        if est == "tomada":
            try: viejo = (ahora().replace(tzinfo=None) - datetime.datetime.strptime(e.get("ts", ""), "%Y-%m-%d %H:%M:%S")).total_seconds() > 45 * 60
            except Exception: viejo = True
            if viejo: est = "nueva"
        por_item.setdefault(r.get("item_id", "libre"), []).append(
            {"id": r.get("id"), "ts": r.get("ts", ""), "respuesta": r.get("respuesta", ""), "estado": est, "resultado": e.get("resultado", ""),
             "ts_estado": e.get("ts", ""), "titulo": r.get("titulo", ""), "modelo": r.get("modelo", ""), "esfuerzo": r.get("esfuerzo", ""),
             "hilo": r.get("hilo") or r.get("id"), "tipo": r.get("tipo", "libre"), "pasos": e.get("pasos", []),
             "en_diario": bool(r.get("en_diario")), "por_gerente": bool(r.get("por"))})
        if est == "nueva":
            pend.append(r)
    escribir_json(os.path.join(TORRE, "respuestas-pendientes.json"), {"ts": hora(), "respuestas": pend})
    return por_item, pend


def conversaciones(por_item, trabajos):
    """Cada mensaje de Franco en la torre (libre o en un casillero) con todo lo que paso despues, agrupado por hilo."""
    H = {}
    for item, L in por_item.items():
        for m in L:
            m["item"] = item
            if m.get("por_gerente"): continue          # ordenes que anoto un chat, no las escribio Franco en la torre
            H.setdefault(m["hilo"], []).append(m)
    out = []
    for hid, M in H.items():
        M.sort(key=lambda m: m.get("ts", ""))
        p, u = M[0], M[-1]
        for m in M:
            c = re.search(r"_staging[\\/]+([\w.\-]+)", m.get("resultado") or "")
            if c and m.get("estado") == "en-marcha":
                t = next((x for x in trabajos if x.get("id") == c.group(1)), None)
                if t:
                    pasos = t.get("pasos") or []
                    m["trabajo"] = {"titulo": t.get("titulo", ""), "nota": t.get("nota", ""), "color": t.get("color", ""),
                                    "hechos": sum(1 for x in pasos if x.get("estado") == "ok"), "total": len(pasos),
                                    "vivo": (t.get("trabajador") or {}).get("estado") not in ("stopped", None, "")}
        titulo = p.get("titulo") if p.get("tipo") != "libre" and p.get("titulo") else " ".join((p.get("respuesta") or "").split())[:70]
        out.append({"id": hid, "titulo": titulo, "tipo": p.get("tipo", "libre"), "estado": u.get("estado", "nueva"),
                    "ts": max([m.get("ts_estado") or "" for m in M] + [u.get("ts", "")]), "mensajes": M})
    out.sort(key=lambda c: c["ts"], reverse=True)
    return out[:80]


def enlace_cerebro(convs):
    """La garantia que pidio Franco (2026-12-10): la torre vive dentro del cerebro y todo lo que escribe queda en el diario."""
    hoy = hora("%Y-%m-%d"); f = os.path.join(CEREBRO, "01-diario", hoy + ".md")
    try: txt = open(f, encoding="utf-8", errors="replace").read()
    except Exception: txt = ""
    de_hoy = [m for c in convs for m in c["mensajes"] if (m.get("ts") or "").startswith(hoy) and m.get("en_diario")]
    marca = lambda i: "(Franco, torre de control, " + i
    faltan = [m["id"] for m in de_hoy if marca(m["id"]) not in txt]
    if faltan:                                   # se arregla solo (regla 75): se vuelve a escribir lo que falte
        from comun import al_diario
        for m in de_hoy:
            if m["id"] in faltan: al_diario("Franco", m["id"], m.get("respuesta", ""), "repuesto por la torre")
        try: txt = open(f, encoding="utf-8", errors="replace").read()
        except Exception: txt = ""
        faltan = [x for x in faltan if marca(x) not in txt]
    return {"carpeta": CEREBRO, "dentro_del_cerebro": os.path.abspath(TORRE).lower().startswith(os.path.abspath(CEREBRO).lower()),
            "diario": "01-diario/" + hoy + ".md", "diario_existe": bool(txt), "mensajes_hoy": len(de_hoy), "faltan_en_diario": faltan,
            "ok": bool(os.path.isdir(os.path.join(CEREBRO, ".obsidian")) and not faltan)}


def decorar(tipo, lista, por_item, sobre):
    """Le pone a cada casillero su id estable, su prioridad y lo que Franco ya respondio."""
    out = []
    for x in lista:
        x = dict(x)
        x["id"] = iid(tipo, x.get("texto") or x.get("idea") or x.get("nombre") or "")
        x["tipo_item"] = tipo
        x["respuestas"] = por_item.get(x["id"], [])
        ult = x["respuestas"][-1] if x["respuestas"] else None
        x["resuelto"] = bool(ult and ult["estado"] == "hecha")
        if tipo in ("espera", "pendiente", "incongruencia", "mejora"):
            x["prioridad"] = int(sobre.get(x["id"]) or prioridad(x, tipo))
            x["prioridad_nombre"] = PRIO_NOMBRE[x["prioridad"]]
        out.append(x)
    return out


def banco_ideas():
    """Lee la tabla de 02-notas/banco-de-ideas-de-ofertas.md (la nota es la fuente; la torre solo la muestra)."""
    f = os.path.join(CEREBRO, "02-notas", "banco-de-ideas-de-ofertas.md")
    try:
        L = open(f, encoding="utf-8-sig", errors="ignore").read().splitlines()
    except OSError:
        return []
    cab, out = None, []
    claves = {"#": "n", "idea": "idea", "nicho": "nicho", "estado": "estado", "puntaje": "puntaje", "semaforo": "semaforo",
              "dato que la respalda": "dato", "que dijo franco": "franco", "mercados": "mercados", "origen": "origen", "fecha": "fecha", "fuente": "fuente"}
    for l in L:
        if not l.startswith("|"):
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if all(set(x) <= set("-: ") for x in c):
            continue
        if cab is None:
            if "idea" in [x.lower() for x in c]: cab = [claves.get(x.lower(), x.lower()) for x in c]
            continue
        if len(c) != len(cab):
            continue
        d = dict(zip(cab, c))
        try: d["puntaje"] = int(re.sub(r"[^\d]", "", d.get("puntaje", "")) or 0)
        except ValueError: d["puntaje"] = 0
        d["fuente"] = re.sub(r"[\[\]]", "", d.get("fuente", ""))
        out.append(d)
    out.sort(key=lambda d: -d["puntaje"])
    return out


def torre_v3(OF):
    """Torre v3 (Franco 2026-12-10): numeros arriba + chats (hook-chats.py) + pendientes de los chats. Sin IA."""
    import urllib.parse
    hoy = ahora()
    mes = hoy.strftime("%Y-%m")
    n = (OF or {}).get("negocio", {}) or {}
    g = sum(d.get("gasto", 0) for d in n.get("serie", []) if d.get("dia", "")[:7] == mes)
    i = sum(d.get("ingresos", 0) for d in n.get("serie", []) if d.get("dia", "")[:7] == mes)
    ult = ((OF or {}).get("acierto", {}) or {}).get("ultimas", [])[:10]
    camp = [c for o in (OF or {}).get("ofertas", []) for c in (o.get("campanas") or []) if c.get("estado") == "ACTIVE"]
    num = {"ganadoras": sum(1 for x in ult if x.get("ganadora")), "probadas": len(ult),
           "ganancia_mes": n.get("mes_ganancia"), "meta_mes": n.get("meta_mes", 100000),
           "proyeccion_mes": n.get("mes_proyeccion"), "roas_mes": round(i / g, 2) if g else None,
           "campanas_activas": len(camp), "datos_de": (OF or {}).get("generado", "")}
    def url(sid, prompt):
        q = {}
        if sid:
            q["session"] = sid
        if prompt:
            q["prompt"] = prompt
        return "vscode://anthropic.claude-code/open" + ("?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote) if q else "")
    C = leer_json(os.path.join(TORRE, "chats.json")) or {}
    P = (leer_json(os.path.join(TORRE, "pendientes-chats.json")) or {}).get("pendientes", [])
    t = time.time()
    chats = []
    for sid, c in C.items():
        if c.get("automatico") or not c.get("titulo") and not c.get("ultimo_mensaje"):
            continue
        est = c.get("estado", "")
        if est != "terminado" and t - c.get("ultima", 0) > 2 * 3600:
            est = "quieto"
        if est == "terminado" and t - c.get("ultima", 0) > 24 * 3600:
            continue
        chats.append({"sid": sid, "titulo": c.get("titulo") or "(chat sin orden registrada)", "estado": est,
                      "min": int((t - c.get("ultima", 0)) // 60), "objetos": c.get("objetos", []),
                      "ultima_orden": c.get("ultima_orden", ""), "ultimo_mensaje": c.get("ultimo_mensaje", "")[-220:],
                      "url": url(sid, "")})
    chats.sort(key=lambda x: ({"activo": 0, "quieto": 1}.get(x["estado"], 2), x["min"]))
    pend = []
    for p in P:
        if p.get("estado") != "abierto":
            continue
        pend.append(dict(p, url=url(p.get("sid", ""), p.get("recomendacion", "")),
                         chat=p.get("chat") or (C.get(p.get("sid", "")) or {}).get("titulo", "")))
    return num, chats, pend


def main():
    try:  # TORRE SIEMPRE AL DIA (Franco 2026-12-14): re-verificar pendientes contra su fuente
        import reconciliar_pendientes; reconciliar_pendientes.main()
    except Exception:
        pass
    ag = agentes()
    idx = leer_json(os.path.join(MEMORIA, "indice.json")).get("sesiones", {})
    fichas = leer_json(os.path.join(MEMORIA, "fichas.json")).get("fichas", {})
    nombres, vivos = {}, {}
    for x in ag or []:
        nombres[x.get("sessionId", "")] = x.get("name", "")
        vivos[x.get("sessionId", "")] = viva(x)
    nombres["__vivos__"] = vivos
    tj = trabajos(ag, nombres)
    nombres.pop("__vivos__")
    # --- chats abiertos (interactivos) ---
    duenos = {}
    for t in tj:
        if not t["terminado"] and not t["liberada"]:
            duenos.setdefault(t["dueno_sid"], []).append(t["titulo"])
    guard = {(o.get("sid"), o.get("msg_ts")) for o in leer_lineas(os.path.join(TORRE, "guardado.jsonl"))}
    chats, sin_guardar = [], []
    for x in ag or []:
        if x.get("kind") != "interactive": continue
        s = x.get("sessionId", ""); i = idx.get(s, {}); f = fichas.get(s, {})
        uf = i.get("ultimo_franco_ts", ""); ur = i.get("ultima_respuesta_ts", "")
        try: quieto = int((UTC() - datetime.datetime.strptime(i.get("fin", ""), "%Y-%m-%d %H:%M:%S")).total_seconds() / 60)
        except Exception: quieto = None
        sg = [m for m in i.get("sin_guardar", []) if (s, m[0]) not in guard and len(m[1]) > 25]
        leido = bool(f) and f.get("leida", "") >= i.get("fin", "")
        motivo, cerrar = "", False
        if x.get("status") == "busy": motivo = "esta trabajando"
        elif duenos.get(s): motivo = "es dueno de un trabajo en curso: " + duenos[s][0][:50]
        elif uf and ur and uf > ur: motivo = "tiene un mensaje tuyo sin responder"
        elif sg: motivo = f"tiene {len(sg)} mensaje(s) tuyos sin guardar en el cerebro"
        elif quieto is not None and quieto < 180: motivo = "se uso hace menos de 3 horas"
        elif f and f.get("terminado") == "no": motivo = "quedo a medias: " + (f.get("quedo", "")[:90])
        elif not i: motivo = "todavia sin leer por la memoria"
        else: cerrar, motivo = True, "quieto, sin trabajo vivo y todo guardado"
        chats.append({"nombre": x.get("name", ""), "sid": s, "estado": x.get("status", ""), "titulo": i.get("titulo", ""),
                      "tema": f.get("tema", ""), "quedo": f.get("quedo", "") or i.get("ultima_respuesta", "")[:220],
                      "ultimo_franco": i.get("ultimo_franco", "")[:160], "min_quieto": quieto, "leido": leido,
                      "se_puede_cerrar": cerrar, "motivo": motivo, "es_gerente": x.get("name", "").lower() == "gerente"})
    # --- SIN GUARDAR: mensajes de Franco (cualquier chat, abierto o cerrado) sin guardado posterior, 10+ min (le da tiempo al propio chat a guardar) ---
    limite = (UTC() - datetime.timedelta(minutes=10)).strftime("%Y-%m-%d %H:%M:%S")
    desde = (UTC() - datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")
    trabajadoras = sesiones_trabajadoras()
    abiertos = {c["sid"] for c in chats}                               # chat abierto = se guarda TODO lo suyo, tenga la edad que tenga (asi se puede cerrar)
    for s, i in idx.items():
        if i.get("tipo") != "chat" or s in trabajadoras: continue      # lo que le escribe un chat a su trabajador no es Franco
        for ts, txt in i.get("sin_guardar", []):
            if (desde < ts or s in abiertos) and ts < limite and (s, ts) not in guard and len(txt) > 25:
                sin_guardar.append({"sid": s, "chat": nombres.get(s) or i.get("titulo", "")[:40] or s[:8], "msg_ts": ts, "texto": txt[:240]})
    # --- ordenes recibidas (registro por hook) ---
    ordenes = leer_lineas(os.path.join(TORRE, "ordenes.jsonl"))[-400:]
    recibidas = []
    corte = time.time() - 24 * 3600
    for o in ordenes:
        if o.get("epoch", 0) < corte: continue
        i = idx.get(o.get("sid", ""), {})
        ts_utc = datetime.datetime.fromtimestamp(o["epoch"], datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        x = next((a for a in ag or [] if a.get("sessionId") == o.get("sid")), None)
        atendida = bool(i.get("ultima_respuesta_ts", "") > ts_utc) or bool(o.get("trabajo"))
        en_curso = bool(x and x.get("status") == "busy")
        if not atendida:
            recibidas.append({"ts": o.get("ts"), "chat": (x or {}).get("name") or o.get("chat", ""), "sid": o.get("sid"), "texto": o.get("texto", "")[:240],
                              "min": edad_min(o["epoch"]), "en_curso": en_curso, "chat_vivo": bool(x),
                              "sin_dueno": (not en_curso) and edad_min(o["epoch"]) >= 15})
    alarmas = leer_json(os.path.join(TORRE, "alarmas.json")).get("alarmas", [])
    activas = [a for a in alarmas if a.get("estado") == "activa"]
    mapa = leer_json(os.path.join(MEMORIA, "mapa.json"))
    fondo_vivos = [x for x in ag or [] if x.get("kind") == "background" and viva(x)]
    def _sin_veredicto(nom):
        try:
            return not any(l.strip().startswith("VEREDICTO-FINAL") for l in open(os.path.join(CEREBRO, "_staging", nom[5:], "estado.md"), encoding="utf-8-sig", errors="ignore"))
        except OSError:
            return True
    ocupan = [x for x in fondo_vivos if x.get("name", "").startswith("trab-") and _sin_veredicto(x.get("name", ""))]   # igual que gerente.py: los que ocupan lugar del tope
    espera = []
    for t in tj:
        for e in t["espera"]:
            espera.append({"titulo": t["titulo"], "texto": e, "origen": t["id"]})
    for o in leer_lineas(os.path.join(TORRE, "avisos.jsonl"))[-200:]:
        if o.get("tipo") == "espera-franco" and not o.get("resuelto"):
            espera.append({"titulo": o.get("de", ""), "texto": o.get("texto", "")[:320], "origen": o.get("carpeta", ""), "ts": o.get("ts")})
    for e in mapa.get("espera_de_franco", []):
        espera.append({"titulo": e.get("tema", "").replace("-", " "), "texto": e.get("texto", "")[:700], "origen": "memoria de chats"})
    # --- torre v2: respuestas de Franco, prioridad, ofertas, ideas, mejoras ---
    por_item, resp_pend = respuestas_torre()
    sobre = leer_json(os.path.join(TORRE, "prioridades.json"))
    espera_d = decorar("espera", espera, por_item, sobre)
    incong_d = decorar("incongruencia", mapa.get("incongruencias", []), por_item, sobre)
    pend_d = decorar("pendiente", mapa.get("pendientes", []), por_item, sobre)
    mejoras_d = decorar("mejora", leer_json(os.path.join(TORRE, "mejoras.json")).get("mejoras", []), por_item, sobre)
    ideas_d = decorar("idea", banco_ideas(), por_item, sobre)
    OF = leer_json(os.path.join(TORRE, "ofertas.json"))
    OF["ofertas"] = decorar("oferta", OF.get("ofertas", []), por_item, sobre)
    orden_p = lambda L: sorted(L, key=lambda x: (x.get("prioridad", 3), x.get("desde", "") or ""))
    resueltos = sorted([x for x in espera_d + incong_d + pend_d + mejoras_d if x["resuelto"]],
                       key=lambda x: x["respuestas"][-1].get("ts_estado", ""), reverse=True)[:40]
    CONV = conversaciones(por_item, list(tj))
    T = {
        "version": 2,
        "espera_abiertas": orden_p([x for x in espera_d if not x["resuelto"]]),
        "incongruencias_abiertas": orden_p([x for x in incong_d if not x["resuelto"]]),
        "pendientes_abiertos": orden_p([x for x in pend_d if not x["resuelto"]]),
        "mejoras": orden_p([x for x in mejoras_d if not x["resuelto"]]),
        "resueltos": resueltos, "ideas": ideas_d, "ofertas_datos": OF,
        "ordenes_torre": por_item.get("libre", [])[-12:],
        "conversaciones": CONV, "enlace": enlace_cerebro(CONV),
        "respuestas_pendientes": len(resp_pend),
        "resolutor_vivo": any(x.get("name") == "resolutor-respuestas" and viva(x) for x in ag or []),
        "prioridades": PRIO_NOMBRE,
        "preferencias": leer_json(os.path.join(TORRE, "preferencias.json")),
        "respaldo_impul": leer_json(os.path.join(CEREBRO, "_adjuntos", "respaldo-impultienda", "ultimo.json")),
        "respaldo_cp": leer_json(os.path.join(CEREBRO, "_adjuntos", "respaldo-cp", "ultimo.json")),
        "actualizado": hora(), "epoch": time.time(),
        "interruptor": {k: bool(leer_json(INTERRUPTOR).get(k, False)) for k in PIEZAS},
        "arriba": {"bot": bot_luca(), "tareas": tareas_programadas(), "git": git(),
                   "trabajadores_vivos": len(ocupan), "sesiones_fondo": len(fondo_vivos), "tope": leer_json(os.path.join(TORRE, "cola.json")).get("tope", TOPE),
                   "cola": len(leer_json(os.path.join(TORRE, "cola.json")).get("espera", [])),
                   "chats_abiertos": len(chats), "agentes_ok": ag is not None,
                   "vigilante": leer_json(os.path.join(TORRE, "vigilante-estado.json"))},
        "espera_de_vos": espera,
        "trabajando": [t for t in tj if not t["terminado"]],
        "problemas": activas,
        "incongruencias": mapa.get("incongruencias", []),
        "recibidas": recibidas,
        "pendientes_viejos": mapa.get("pendientes", []),
        "terminado_hoy": [t for t in tj if t["terminado_hoy"]],
        "terminado_con_pendiente": [t for t in tj if t["terminado"] and not t["terminado_hoy"]],
        "chats": sorted(chats, key=lambda c: (not c["es_gerente"], c["se_puede_cerrar"], c["min_quieto"] or 0)),
        "fondo": [{"nombre": x.get("name", ""), "id": x.get("id", ""), "estado": x.get("state", ""), "actividad": x.get("status", "")}
                  for x in ag or [] if x.get("kind") == "background" and viva(x)],
        "aprendido_hoy": aprendido_hoy(), "sin_guardar": sin_guardar,
        "resueltas_hoy": [a for a in alarmas if a.get("estado") == "resuelta" and a.get("fin", "")[:10] == ahora().strftime("%Y-%m-%d")][-15:],
        "temas": mapa.get("temas", []), "memoria": {"sesiones": len(idx), "con_ficha": len(fichas), "mapa": mapa.get("actualizado", "")},
        "cola": leer_json(os.path.join(TORRE, "cola.json")).get("espera", []),
    }
    T["numeros"], T["chats_v3"], T["pendientes_chats"] = torre_v3(OF)
    escribir_json(os.path.join(TORRE, "tablero.json"), T)
    tmp = os.path.join(TORRE, "tablero.js.tmp")
    with open(tmp, "w", encoding="utf8") as h:
        h.write("window.TABLERO = " + json.dumps(T, ensure_ascii=False) + ";")
    os.replace(tmp, os.path.join(TORRE, "tablero.js"))
    if "--ver" in sys.argv:
        a = T["arriba"]
        print(f"TABLERO {T['actualizado']} | trabajadores {a['trabajadores_vivos']}/{a['tope']} | cola {a['cola']} | chats {a['chats_abiertos']} | "
              f"alarmas {len(activas)} | sin guardar {len(sin_guardar)} | cambios sin commit {a['git']['sin_commit']}")
        for n, L in (("ESPERA DE VOS", T["espera_de_vos"]), ("PROBLEMAS", activas), ("RECIBIDAS SIN ATENDER", recibidas)):
            print(f"{n}: {len(L)}")
            for e in L[:8]: print("  -", (e.get("titulo") or e.get("tipo") or e.get("chat") or "")[:40], "|", (e.get("texto") or "")[:150])
        print(f"TRABAJANDO: {len(T['trabajando'])}")
        for t in T["trabajando"]:
            print(f"  - [{t['color']}] {t['titulo'][:50]} | {t['avance']} | paso: {t['paso'][:30]} | {t['min_sin_avance']} min sin avance | dueno {t['dueno']} | {t.get('nota','')}")
        print(f"TERMINADO HOY: {len(T['terminado_hoy'])}")
        for t in T["terminado_hoy"]: print("  -", t["titulo"][:50], "|", t["veredicto"][:120])
        cer = [c["nombre"] for c in chats if c["se_puede_cerrar"]]
        print(f"CHATS QUE SE PUEDEN CERRAR ({len(cer)}): " + ", ".join(cer))
    return T


if __name__ == "__main__":
    main()
