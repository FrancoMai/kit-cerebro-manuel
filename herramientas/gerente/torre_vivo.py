"""torre_vivo.py - foto EN VIVO de todo lo que hace Claude, para la vista /vivo.html de la torre. Franco 2026-12-12.
Sin IA, cero tokens: solo lee archivos locales (transcripts de Claude Code, _staging/oferta-*, cola, ofertas.json, tareas).
Cada parte va en su propio try: si una fuente falla, las demas siguen y el error se muestra en 'fallas' (nunca se cae).
    py -3 torre_vivo.py        imprime el JSON (prueba)"""
import os, re, json, glob, time, datetime, subprocess

CEREBRO = r"~\cerebro"
STG = os.path.join(CEREBRO, "_staging")
TORRE = os.path.join(STG, "torre")
PROY = os.path.join(os.path.expanduser("~"), ".claude", "projects")
COLA = os.path.join(STG, "cola-ofertas")
VENTANA_SES = 6 * 3600            # chats con actividad en las ultimas 6 h
_cache = {"tareas": (0, []), "titulos": {}}

HERR_ICONO = {"Bash": "terminal", "PowerShell": "terminal", "Read": "leer", "Write": "escribir", "Edit": "escribir",
              "Grep": "buscar", "Glob": "buscar", "Agent": "agente", "Task": "agente", "Skill": "skill", "WebSearch": "web"}


def _hoy():
    return datetime.datetime.now().strftime("%Y-%m-%d")


def _cola(path, n=200_000):
    """Ultimos n bytes de un archivo, como lineas completas."""
    with open(path, "rb") as h:
        h.seek(0, 2); tam = h.tell(); h.seek(max(0, tam - n))
        b = h.read()
    lineas = b.decode("utf8", "ignore").splitlines()
    return lineas[1:] if tam > n else lineas


def _cabeza(path, n=60_000):
    with open(path, "rb") as h:
        return h.read(n).decode("utf8", "ignore").splitlines()


def _corto(t, n=160):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t if len(t) <= n else t[:n - 1] + "…"


def _describir_herr(nombre, inp):
    inp = inp or {}
    if nombre.startswith("mcp__"):
        p = nombre.split("__")
        srv = p[1].replace("claude_ai_", "").replace("_", " ")
        return "conector", f"{srv}: {p[-1].replace('_', ' ')}"
    if nombre in ("Bash", "PowerShell"):
        return "terminal", inp.get("description") or _corto(inp.get("command"), 90)
    if nombre in ("Read", "Write", "Edit"):
        f = inp.get("file_path") or ""
        return HERR_ICONO[nombre], f"{ {'Read': 'Lee', 'Write': 'Escribe', 'Edit': 'Edita'}[nombre] } {os.path.basename(f)}"
    if nombre in ("Agent", "Task"):
        return "agente", f"Agente {inp.get('subagent_type') or ''}: {inp.get('description') or ''}".strip()
    if nombre == "Skill":
        return "skill", f"Skill {inp.get('skill')}"
    if nombre in ("Grep", "Glob"):
        return "buscar", f"Busca {_corto(inp.get('pattern'), 60)}"
    return HERR_ICONO.get(nombre, "herramienta"), nombre


def _texto_usuario(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        for x in c:
            if isinstance(x, dict) and x.get("type") == "text":
                return x.get("text", "")
    return ""


def _titulo(path, sid):
    """Nombre del chat: custom-title / agent-name > titulo de chats.json > primer pedido de Franco."""
    t = _cache["titulos"].get(sid)
    if t:
        return t
    t = ""
    try:
        for l in _cabeza(path, 400_000):
            if '"custom-title"' in l or '"agent-name"' in l:
                d = json.loads(l); t = d.get("customTitle") or d.get("agentName") or t
            elif not t and '"type":"user"' in l and '"toolUseResult"' not in l:
                d = json.loads(l)
                u = _texto_usuario((d.get("message") or {}).get("content"))
                if u and not u.lstrip().startswith(("<", "#")) and "tool_result" not in l:
                    t = "Pedido: " + _corto(u, 90)
    except Exception:
        pass
    if t:
        _cache["titulos"][sid] = t
    return t or sid[:8]


def sesiones():
    ahora = time.time()
    chats = {}
    try:
        chats = json.load(open(os.path.join(TORRE, "chats.json"), encoding="utf-8"))
    except Exception:
        pass
    out = []
    for f in glob.glob(os.path.join(PROY, "*", "*.jsonl")):
        try:
            mt = os.path.getmtime(f)
        except OSError:
            continue
        if ahora - mt > VENTANA_SES:
            continue
        sid = os.path.basename(f)[:-6]
        try:
            st = os.stat(f); clave = (st.st_mtime, st.st_size)
        except OSError:
            continue
        cc = _cache.setdefault("ses", {}).get(f)
        if cc and cc[0] == clave:
            acciones, ultimo_txt, pedido, nombre, modelo = cc[1]
        else:
            acciones, ultimo_txt, pedido, nombre, modelo, agentes_vivos = [], "", "", "", "", 0
            espera_permiso = False
            try:
                lineas = _cola(f)
            except Exception:
                continue
            pend = {}
            for l in lineas:
                if not l.startswith("{"):
                    continue
                if '"custom-title"' in l or '"agent-name"' in l:
                    try:
                        d = json.loads(l); nombre = d.get("customTitle") or d.get("agentName") or nombre
                    except Exception:
                        pass
                    continue
                if '"type":"assistant"' not in l and '"type":"user"' not in l:
                    continue
                try:
                    d = json.loads(l)
                except Exception:
                    continue
                msg = d.get("message") or {}
                ts = d.get("timestamp") or ""
                if d.get("type") == "assistant":
                    modelo = msg.get("model") or modelo
                    for c in msg.get("content") or []:
                        if c.get("type") == "tool_use":
                            ic, txt = _describir_herr(c.get("name", ""), c.get("input"))
                            pend[c.get("id")] = len(acciones)
                            acciones.append({"ts": ts, "icono": ic, "texto": _corto(txt, 140), "ok": None})
                        elif c.get("type") == "text" and c.get("text", "").strip():
                            ultimo_txt = c["text"]
                else:
                    cont = msg.get("content")
                    if isinstance(cont, list) and any(isinstance(x, dict) and x.get("type") == "tool_result" for x in cont):
                        for x in cont:
                            if isinstance(x, dict) and x.get("type") == "tool_result" and x.get("tool_use_id") in pend:
                                acciones[pend[x["tool_use_id"]]]["ok"] = not x.get("is_error")
                    else:
                        u = _texto_usuario(cont)
                        if u and not u.lstrip().startswith(("<", "#")) and not u.startswith("[Request interrupted"):
                            pedido = u
            _cache["ses"][f] = (clave, (acciones, ultimo_txt, pedido, nombre, modelo))
        minutos = (ahora - mt) / 60
        abierto = [a for a in acciones if a["ok"] is None]
        if abierto and minutos < 3:
            estado = "trabajando"
        elif minutos < 2:
            estado = "pensando"
        elif abierto and minutos < 30:
            estado = "esperando"      # herramienta larga en curso o permiso pendiente
        elif minutos < 15:
            estado = "quieto"
        else:
            estado = "terminado"
        tc = (chats.get(sid) or {}).get("titulo") or ""
        nombre = nombre or (tc if tc and not tc.lstrip().startswith(("#", "<")) else "") or _titulo(f, sid)
        es_trab = nombre.startswith("trab-")
        out.append({"sid": sid, "nombre": nombre, "trabajador": es_trab, "estado": estado,
                    "min": round(minutos, 1), "modelo": modelo.replace("claude-", ""),
                    "proyecto": os.path.basename(os.path.dirname(f)).replace("C--Users-franc-", "").replace("-", " ")[:40],
                    "pedido": _corto(pedido, 220), "ultimo": _corto(ultimo_txt, 320),
                    "acciones": acciones[-8:][::-1], "n_acciones": len(acciones),
                    "errores": sum(1 for a in acciones[-30:] if a["ok"] is False)})
    orden = {"trabajando": 0, "pensando": 1, "esperando": 2, "quieto": 3, "terminado": 4}
    out.sort(key=lambda s: (orden[s["estado"]], s["min"]))
    return out


def _fecha(t):
    """'13/12', '13/12/26', '2026-12-13' -> '2026-12-13'."""
    if not t:
        return ""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return t[:10]
    m = re.match(r"(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?", t)
    if not m:
        return ""
    a = m.group(3) or str(datetime.date.today().year)
    a = "20" + a if len(a) == 2 else a
    return f"{a}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"


FECHA_RX = r"(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}(?:/\d{2,4})?)"
FRANCO_RX = re.compile(r"(FRENADO|BLOQUEAD|NECESITA A FRANCO|PREGUNTA A FRANCO|ESPERA A FRANCO|ESPERA DE FRANCO|Franco (aprueba|carga|decide|tiene que|debe)|sin saldo|falta (el )?OK)", re.I)


def ofertas():
    hoy = _hoy()
    ahora = time.time()
    res = []
    for c in glob.glob(os.path.join(STG, "oferta-*")):
        est = os.path.join(c, "estado.md")
        if not os.path.isfile(est):
            continue
        mt = os.path.getmtime(est)
        if ahora - mt > 10 * 86400:
            continue
        try:
            t = open(est, encoding="utf-8-sig", errors="ignore").read()
        except Exception:
            continue
        if ahora - mt > 72 * 3600:   # 13/12: vieja pero SIN cerrar (o cerrada NO LANZADA) sigue a la vista; antes desaparecia con el problema
            fin = next((l for l in t.splitlines() if l.strip().lstrip("#* ").startswith("VEREDICTO-FINAL")), "")
            if fin and "NO LANZ" not in fin.upper():
                continue
        lin = t.splitlines()
        tit = next((l.lstrip("# ").strip() for l in lin if l.startswith("# ")), os.path.basename(c))
        tit = re.sub(r"^Estado\s*[—-]\s*", "", tit)
        filas = [l for l in lin if l.startswith("|") and not re.match(r"^\|\s*-", l) and "Etapa" not in l]
        etapa = [x.strip() for x in filas[-1].strip("|").split("|")] if filas else []
        final = next((l.strip().lstrip("#* ").strip() for l in lin if l.strip().lstrip("#* ").startswith("VEREDICTO-FINAL")), "")
        camp = re.findall(r"\b(1202\d{14})\b", t)
        inicio = (re.search(r"(?:inicio|programada|desde)[^0-9\n]{0,15}" + FECHA_RX, final, re.I) if final else None) \
            or re.search(r"inicio[^0-9\n]{0,15}" + FECHA_RX, t, re.I)
        ini = _fecha(inicio.group(1)) if inicio else ""
        ult = [l for l in lin if l.strip()][-1] if lin else ""
        vivo = os.path.exists(os.path.join(c, "trabajador.txt"))
        sid_t = ""
        if vivo:
            try:
                sid_t = next((l.split("=", 1)[1].strip() for l in open(os.path.join(c, "trabajador.txt"), encoding="utf-8-sig", errors="ignore") if l.startswith("sesion=")), "")
            except Exception:
                pass
        pide = [l.strip("-* ").strip() for l in lin if re.match(r"\s*-?\s*(NECESITO-FRANCO|PREGUNTA-FRANCO|ESPERA-FRANCO)\b", l)]
        espera = [l.split(":", 1)[1].strip() for l in lin if re.match(r"\s*-?\s*ESPERA-RECURSO\s*:", l)]
        reco = [l.split(":", 1)[1].strip() for l in lin if re.match(r"\s*-?\s*RECOMENDACION-FRANCO\s*:", l)]
        if not reco and final and "NO LANZ" in final.upper():   # respaldo sin IA: lo que el propio chat dijo que corrige
            m = re.search(r"(?:Corrige|corrige|->)\s*:?\s*(.+)", final)
            reco = ["Dale, tenes mi OK. Segui con lo que recomendas y cumpli la regla vigente: " + (m.group(1).strip() if m else "destraba lo que falta")
                    + ". Cerra con VEREDICTO-FINAL nuevo."]
        cola_tail = "\n".join([l for l in lin if l.strip()][-4:])
        if final:
            if "NO LANZ" in final.upper():
                cat = "franco"
            elif ini and ini > hoy:
                cat = "programada"
            else:
                cat = "lanzada"
        elif FRANCO_RX.search(cola_tail) and ahora - mt > 20 * 60:
            cat = "franco"
        else:
            cat = "creando"
        pasos = len(filas)
        res.append({"carpeta": os.path.basename(c), "titulo": _corto(tit, 70), "cat": cat,
                    "etapa": _corto(" · ".join(x for x in etapa[:1] + etapa[3:4] if x), 90) if etapa else "", "pasos": pasos,
                    "campana": camp[-1] if camp else "", "inicio": ini,
                    "ultimo": _corto(final or ult, 260), "min": round((ahora - mt) / 60), "hoy": datetime.datetime.fromtimestamp(mt).strftime("%Y-%m-%d") == hoy,
                    "con_trabajador": vivo, "sid": sid_t, "pide": _corto(pide[-1], 400) if pide else "", "reco": _corto(reco[-1], 600) if reco else "", "espera": espera[-1] if espera else ""})
    orden = {"franco": 0, "creando": 1, "programada": 2, "lanzada": 3}
    res.sort(key=lambda o: (orden[o["cat"]], o["min"]))
    return res


def pendientes():
    """Lo que un chat le pidio a Franco (pendiente.py / hook-chats): que, que necesita, recomendacion y el chat exacto."""
    try:  # TORRE SIEMPRE AL DIA (Franco 2026-12-14): re-verificar contra la fuente antes de mostrar
        import reconciliar_pendientes; reconciliar_pendientes.main()
    except Exception:
        pass
    try:
        d = json.load(open(os.path.join(TORRE, "pendientes-chats.json"), encoding="utf-8"))
    except Exception:
        return []
    x = d if isinstance(d, list) else [i for v in d.values() for i in (v if isinstance(v, list) else [v])]
    vistos, out = set(), []
    for p in sorted((p for p in x if isinstance(p, dict) and p.get("estado") == "abierto"), key=lambda p: -(p.get("epoch") or 0)):
        tema = " ".join(str(p.get("que", "")).lower().split())[:60]
        if tema in vistos:
            continue          # 13/12: mismo tema desde otra sesion (trabajador retomado) = una sola tarjeta, la mas nueva
        vistos.add(tema)
        out.append({"id": p.get("id"), "sid": p.get("sid", ""), "que": _corto(p.get("que"), 400), "franco": _corto(p.get("franco"), 300),
                    "recomendacion": _corto(p.get("recomendacion"), 300), "donde": p.get("donde", ""), "creado": p.get("creado", ""),
                    "verificado": p.get("verificado", ""), "fuente_cambio": p.get("fuente_cambio", "")})
    return out


def cola():
    out = []
    for sub, est in (("pendientes", "en cola"), ("lanzadas", "arrancada (ver su tarjeta de oferta)")):
        for f in sorted(glob.glob(os.path.join(COLA, sub, "*.md"))):
            try:
                t = open(f, encoding="utf-8").read()
                cab, _, prompt = t.partition("\n---\n")
                d = dict(l.split("=", 1) for l in cab.splitlines() if "=" in l)
                if est != "en cola" and time.time() - os.path.getmtime(f) > 24 * 3600:
                    continue
                out.append({"carpeta": os.path.basename(f)[:-3], "estado": est, "corre": d.get("corre", ""),
                            "inicio": d.get("inicio", ""), "prompt": _corto(prompt, 200)})
            except Exception:
                continue
    return out


def invirtiendo():
    """De ofertas.json (lo arma ofertas_datos.py cada 3 h con Meta + Impultienda): mercados activos."""
    try:
        d = json.load(open(os.path.join(TORRE, "ofertas.json"), encoding="utf-8"))
    except Exception:
        return {"generado": "", "mercados": [], "negocio": {}}
    m = []
    for o in d.get("ofertas") or []:
        for x in o.get("mercados") or []:
            if x.get("activa"):
                m.append({"oferta": o.get("nombre"), "etapa": o.get("etapa"), "inicio": o.get("inicio"), "mercado": x.get("mercado"),
                          "gasto": x.get("gasto"), "ventas": x.get("ventas"), "roas": x.get("roas"), "roas7": x.get("roas7"),
                          "dias": x.get("dias"), "estado": x.get("estado")})
    m.sort(key=lambda x: (x.get("dias") or 999, -(x.get("gasto") or 0)))
    return {"generado": d.get("generado", ""), "mercados": m, "negocio": d.get("negocio", {}), "fuente": "ofertas.json (Meta gasto + Impultienda ventas)"}


def tareas():
    """No bloquea: devuelve lo ultimo leido y relee el Programador en un hilo aparte cada 2 min."""
    import threading
    ts, val = _cache["tareas"]
    if time.time() - ts > 120 and not _cache.get("leyendo"):
        _cache["leyendo"] = True
        threading.Thread(target=_leer_tareas, daemon=True).start()
    return val


def _leer_tareas():
    ps = ("Get-ScheduledTask -TaskName 'Cerebro-*' | % { $i = $_ | Get-ScheduledTaskInfo; "
          "[pscustomobject]@{n=$_.TaskName; s=[string]$_.State; l=$i.LastRunTime.ToString('yyyy-MM-dd HH:mm'); "
          "r=$i.LastTaskResult; x=$(if($i.NextRunTime){$i.NextRunTime.ToString('yyyy-MM-dd HH:mm')}else{''})} } | ConvertTo-Json -Compress")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, timeout=40,
                           stdin=subprocess.DEVNULL, creationflags=0x08000000 if os.name == "nt" else 0)
        d = json.loads(r.stdout or "[]")
        d = d if isinstance(d, list) else [d]
        ok = {0, 267009, 267011, 267008, 267014}   # ok / corriendo / nunca corrio / listo / terminada a mano
        val = [{"nombre": x["n"].replace("Cerebro-", ""), "estado": x["s"], "ultima": x["l"] if not x["l"].startswith("1999") else "",
                "resultado": x["r"], "error": x["r"] not in ok and (x["r"] or 0) & 0xFFFFFFFF != 2147946720 and x["s"] != "Disabled", "proxima": x["x"],
                # 13/12: 0x800710E0 = Windows no la dejo correr (condiciones/PC dormida). No es error del script, pero NO corrio: se cuenta aparte
                "no_corrio": (x["r"] or 0) & 0xFFFFFFFF == 2147946720 and x["s"] not in ("Disabled", "Running")} for x in d]  # 14/12: Running = la copia anterior sigue andando (IgnoreNew), no es problema
        val.sort(key=lambda t: t["proxima"] or "9")
        _cache["tareas"] = (time.time(), val)
    except Exception:
        _cache["tareas"] = (time.time() - 60, _cache["tareas"][1])
    finally:
        _cache["leyendo"] = False


def salud():
    s = {}
    try:
        s["tablero_min"] = round((time.time() - os.path.getmtime(os.path.join(TORRE, "tablero.js"))) / 60, 1)
    except OSError:
        s["tablero_min"] = None
    try:
        v = json.load(open(os.path.join(TORRE, "vigilante-estado.json"), encoding="utf-8"))
        s["vigilante"] = v.get("ultima_vuelta"); s["vigilante_seg"] = v.get("segundos")
    except Exception:
        pass
    try:
        s["ofertas_datos"] = json.load(open(os.path.join(TORRE, "ofertas.json"), encoding="utf-8")).get("generado")
    except Exception:
        pass
    return s


def respuestas():
    """Estado de lo que Franco respondio desde la torre, por tarjeta: enviado / en_proceso / fallo. Al resolverse, la tarjeta se va sola."""
    try:
        rv = json.load(open(os.path.join(TORRE, "respuestas-vivo.json"), encoding="utf-8"))
    except Exception:
        return {}
    out, ahora, nuevos = {}, time.time(), None
    for k, v in rv.items():
        if ahora - v.get("ts", 0) > 3 * 86400:
            continue
        est, det = "en_proceso", "El chat ya lo recibió y está trabajando."
        if v.get("modo") == "buzon":
            try:
                pend = open(os.path.join(TORRE, "buzon", v.get("sid", "") + ".jsonl"), encoding="utf-8").read()
            except Exception:
                pend = ""
            if v.get("texto") and json.dumps(v["texto"][:60], ensure_ascii=False)[1:-1] in pend:
                est, det = "enviado", "En camino: el chat lo lee en su próximo paso."
                if ahora - v.get("ts", 0) > 30 * 60:   # 13/12: quedaba "enviado" para siempre si el chat nunca leia el buzon
                    est, det = "fallo", "Hace 30+ min en el buzón y el chat no lo leyó: se reintenta por otra vía."
        else:
            try:
                ag = json.load(open(os.path.join(TORRE, "agentes-vivo.json"), encoding="utf-8"))["agentes"]
            except Exception:
                ag = []
            nom = ("trab-" + v["carpeta"]) if v.get("carpeta") else ("torre-" + v.get("sid", "")[:8])
            a = next((x for x in sorted(ag, key=lambda x: (x["state"] not in ("working", "blocked"), -x["inicio"])) if x["name"] == nom and x["inicio"] > v["ts"] - 3600), None)
            if a:   # estado real de la sesion de fondo (claude agents)
                est, det = {"working": ("en_proceso", "Trabajando ahora en tu respuesta."),
                            "blocked": ("en_proceso", "Frenado pidiendo un permiso: el resolutor lo destraba solo."),
                            "done": ("en_proceso", "Terminó su turno: si sigue trabado, el resolutor le vuelve a responder solo."),
                            "failed": ("fallo", "Se cortó: el resolutor lo reintenta solo.")}.get(a["state"], ("en_proceso", a["state"]))
                out[k] = {"estado": est, "detalle": det, "hora": v.get("hora", ""), "texto": v.get("texto", "")}
                continue
            if v.get("carpeta"):   # trabajador retomado (copia con id nuevo): se mira su estado.md
                try:
                    nuevos = [os.path.getmtime(os.path.join(STG, v["carpeta"], "estado.md"))]
                except Exception:
                    nuevos = []
            elif nuevos is None or v.get("sid"):   # el chat reabierto conserva su id (medido 12/12); si no, cualquier transcript nuevo
                nuevos = [os.path.getmtime(f) for f in glob.glob(os.path.join(os.path.expanduser("~"), ".claude", "projects", "*",
                                                                              (v.get("sid") or "*") + ".jsonl"))]
            if not any(m > v["ts"] + 2 for m in nuevos):
                est, det = ("fallo", "No arrancó: volvé a enviarlo.") if ahora - v["ts"] > 300 else ("enviado", "Abriendo el chat…")
        out[k] = {"estado": est, "detalle": det, "hora": v.get("hora", ""), "texto": v.get("texto", "")}
    return out


def indicador(r):
    """13/12: salud honesta de la torre: tareas que fallaron o no corrieron, ofertas trabadas 2+ h sin trabajador vivo,
    respuestas que no llegaron. Lo que cuenta aca es lo que Franco no ve si todo 'parece' bien."""
    try:
        ag = json.load(open(os.path.join(TORRE, "agentes-vivo.json"), encoding="utf-8"))
    except Exception:
        ag = {}
    vivos = {x["name"] for x in ag.get("agentes", []) if x.get("state") == "working"}
    trab = [o["carpeta"] for o in r.get("ofertas", []) if o["cat"] in ("franco", "creando") and o["min"] >= 120
            and "trab-" + o["carpeta"] not in vivos and not o.get("espera")]
    ta = r.get("tareas", [])
    vigentes = {p["id"] for p in r.get("pendientes", [])} | {o["carpeta"] for o in r.get("ofertas", []) if o["cat"] == "franco"}
    rf = [k for k, v in (r.get("respuestas") or {}).items() if v.get("estado") == "fallo" and k in vigentes]
    return {"tareas_error": [t["nombre"] for t in ta if t.get("error")], "tareas_no_corrio": [t["nombre"] for t in ta if t.get("no_corrio")],
            "trabadas": trab, "respuestas_fallo": rf, "agentes_ts": round((time.time() - ag.get("ts", 0)) / 60) if ag.get("ts") else None,
            "ok": not (trab or rf or any(t.get("error") for t in ta))}


def vivos_trab():
    """Estado mas nuevo de cada sesion trab-* (agentes-vivo.json; la lista trae repetidas, vale la ultima)."""
    try:
        ag = json.load(open(os.path.join(TORRE, "agentes-vivo.json"), encoding="utf-8"))
    except Exception:
        return {}
    return {x.get("name", ""): x.get("state", "") for x in ag.get("agentes", [])}


def en_curso():
    """OFERTAS en curso (Franco 2026-12-14): oferta-* de los ultimos 7 dias sin VEREDICTO-FINAL LANZADA/LISTO.
    Minutos = desde la ultima escritura (estado.md o transcript del trabajador). Trabada = >120 min."""
    ahora, res = time.time(), []
    for c in glob.glob(os.path.join(STG, "oferta-*")):
        est = os.path.join(c, "estado.md")
        if not os.path.isfile(est) or ahora - os.path.getmtime(est) > 7 * 86400:
            continue
        t = open(est, encoding="utf-8-sig", errors="ignore").read()
        lin = t.splitlines()
        # 14/12: vale el ULTIMO veredicto (FINAL o ANTERIOR); HACCP figuraba trabada con "VEREDICTO-ANTERIOR: LANZADA" + vigia aprobado
        vi = [i for i, l in enumerate(lin) if re.match(r"^VEREDICTO-(FINAL|ANTERIOR)\b", l.strip().lstrip("#* "))]
        fin = lin[vi[-1]].strip().lstrip("#* ") if vi else ""
        despues = lin[vi[-1] + 1:] if vi else lin
        # 14/12 23:30 (Franco): un veredicto viejo seguido de una seccion nueva (## RETOMA...) ya no vale: la oferta se retomo
        negativo = bool(fin) and ("NO LANZ" in fin.upper() or "ESPERA" in fin.upper()[:40])
        if fin and not negativo:
            continue                     # cerrada (LANZADA, LISTO, CORRECCIONES APLICADAS...): lo que siga no la reabre
        if negativo and any(l.startswith("## ") for l in despues):
            fin = ""
        est_trab = vivos_trab().get("trab-" + os.path.basename(c), "")
        if fin.startswith("VEREDICTO-ANTERIOR") and "LANZADA" in fin.upper() and "NO LANZ" not in fin.upper():
            continue                     # ya lanzada; lo que sigue (vigia) no la reabre
        espera = bool(fin and ("ESPERA" in fin.upper()[:40] or "SE RETOMA SOLO" in fin.upper()
                               or any(l.startswith("ESPERA-RECURSO") and not l.startswith("ESPERA-RECURSO-ANTERIOR") for l in despues)))
        if est_trab == "working":       # trabajador vivo manda: esta trabajando, no frenada
            fin, espera = "", False
        ult = os.path.getmtime(est)
        try:
            sid = next((l.split("=", 1)[1].strip() for l in open(os.path.join(c, "trabajador.txt"), encoding="utf-8-sig", errors="ignore") if l.startswith("sesion=")), "")
            ult = max([ult] + [os.path.getmtime(p) for p in glob.glob(os.path.join(PROY, "*", sid + ".jsonl"))]) if sid else ult
        except Exception:
            pass
        if not vi or not fin:   # en curso: etapa = ultima linea util escrita
            utiles = [l.strip("-#* ").strip() for l in despues if l.strip() and not l.startswith("|")]
            if utiles and any(l.startswith("## ") for l in despues):
                lin = despues
        filas = [l for l in lin if l.startswith("|") and not re.match(r"^\|\s*-", l) and "Etapa" not in l]
        etapa = filas[-1].strip("|").split("|")[0].strip() if filas else ([l for l in lin if l.strip()] or [""])[-1]
        if fin:
            etapa = ("esperando recurso: " if espera else "cerro sin lanzar: ") + fin
        mins = round((ahora - ult) / 60)
        res.append({"carpeta": os.path.basename(c), "oferta": os.path.basename(c).replace("oferta-", "").replace("-", " "),
                    "etapa": _corto(etapa, 120), "min": mins, "trabada": mins > 120 and not espera and est_trab != "working", "espera": espera,
                    "trabajador": est_trab})
    res.sort(key=lambda o: (not o["trabada"], o["min"]))
    return res


def resuelto_hoy():
    """Lo que Claude resolvio solo hoy (vigilante/colgados + autoresolutor): solo se informa."""
    hoy, out = _hoy(), []
    try:
        for l in _cola(os.path.join(TORRE, "resuelto-solo.jsonl"), 100_000):
            try: j = json.loads(l)
            except Exception: continue
            if str(j.get("ts", "")).startswith(hoy) and not j.get("seco"):
                out.append({"hora": j["ts"][11:16], "texto": _corto(f"{j.get('oferta','')}: {j.get('texto','')}", 200)})
    except FileNotFoundError:
        pass
    try:
        for l in _cola(os.path.join(TORRE, "autoresolutor.log"), 60_000):
            if l.startswith(hoy) and re.search(r"respond|resolv|envi|relanz|retom", l, re.I):
                out.append({"hora": l[11:16], "texto": _corto(l[20:], 200)})
    except FileNotFoundError:
        pass
    return out[-30:][::-1]


def foto():
    t0 = time.time()
    r = {"hora": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "hoy": _hoy(), "fallas": []}
    for k, fn in (("sesiones", sesiones), ("ofertas", ofertas), ("pendientes", pendientes), ("cola", cola), ("invirtiendo", invirtiendo), ("tareas", tareas), ("salud", salud), ("respuestas", respuestas), ("en_curso", en_curso), ("resuelto_hoy", resuelto_hoy)):
        try:
            r[k] = fn()
        except Exception as e:
            r[k] = [] if k not in ("invirtiendo", "salud", "respuestas") else {}
            r["fallas"].append(f"{k}: {type(e).__name__}: {e}"[:200])
    try:
        r["salud"]["indicador"] = indicador(r)
    except Exception as e:
        r["fallas"].append(f"indicador: {type(e).__name__}: {e}"[:200])
    r["ms"] = int((time.time() - t0) * 1000)
    return r


if __name__ == "__main__":
    import sys
    _leer_tareas()
    d = foto()
    if "--resumen" in sys.argv:
        print(d["ms"], "ms |", len(d["sesiones"]), "sesiones |", len(d["ofertas"]), "ofertas |", len(d["cola"]), "cola |",
              len(d["invirtiendo"].get("mercados", [])), "mercados |", len(d["tareas"]), "tareas | fallas:", d["fallas"])
        for s in d["sesiones"][:12]:
            print(" ", s["estado"], s["min"], s["nombre"][:50], "|", (s["acciones"][0]["texto"] if s["acciones"] else ""))
        for o in d["ofertas"][:20]:
            print(" ", o["cat"], o["titulo"][:45], "|", o["inicio"], "|", o["ultimo"][:80])
    else:
        print(json.dumps(d, ensure_ascii=False, indent=1))
