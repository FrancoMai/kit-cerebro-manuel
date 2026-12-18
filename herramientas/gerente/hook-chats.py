"""hook-chats.py - Torre v3 (Franco 2026-12-10): registro automatico de chats + anti-pisarse + pendientes.
Uso en .claude/settings.json del cerebro: `py -3 hook-chats.py inicio|orden|fin` (SessionStart / UserPromptSubmit / Stop).
- Escribe _staging/torre/chats.json por session_id: titulo (1ra orden, sin IA), objetos (oferta-*, tienda, campana),
  ultima actividad, estado. Trabajadores de fondo y tareas programadas: no se registran.
- UserPromptSubmit: si otra sesion viva (<2 h) declara el mismo objeto -> aviso por additionalContext.
- Stop: si el ultimo mensaje pide algo a Franco y no hay pendiente abierto, le pide al chat UNA vez que lo registre con
  pendiente.py; si hay pendiente abierto, le recuerda cerrarlo si ya se resolvio.
Sin red, sin IA, < 1 s, falla silenciosa (sale 0)."""
import sys, os, json, time, re, glob

TORRE = r"~\cerebro\_staging\torre"
CHATS = os.path.join(TORRE, "chats.json")
PEND = os.path.join(TORRE, "pendientes-chats.json")
STG = r"~\cerebro\_staging"
VIVO = 2 * 3600
PY = r"py -3 ~\herramientas\gerente\pendiente.py"

R_OFERTA = re.compile(r"\b(oferta-[a-z0-9][a-z0-9-]{2,60})")
R_CAMP = re.compile(r"\b(120\d{12,15})\b")
R_TIENDA = re.compile(r"\b([a-z0-9][a-z0-9-]{3,40})\.(?:impultienda\.(?:ar|com)|mitienda\.digital)\b")
R_SUBDOM = re.compile(r"\b(?:tienda|subdominio)\s+([a-z0-9][a-z0-9-]{3,40}-[a-z0-9-]+)\b", re.I)
R_PIDE = re.compile(r"Necesito (esto )?de vos|necesito que (me )?|\?\s*$|tenes que|tienes que|hace falta tu|"
                    r"falta (tu|que vos)|pendiente de Franco|ESPERA[- ]FRANCO|AVISO[- ]FRANCO|OK para|confirm[aá]s", re.I | re.M)
AUTOMATICO = re.compile(r"pedido-trabajador|^Te cortaste|^Sos el trabajador|^Te quedaste quieto|^Estuviste trabado|"
                        r"^Continue from where|<<autonomous|^\[torre\]", re.I)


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


def titulo_de(t):
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    for s in ("Lee el archivo", "Leé el archivo"):
        if t.startswith(s):
            m = re.search(r"_staging\\([^\\\s]+)", t)
            if m:
                return "Trabajo " + m.group(1)
    return (t[:90] + "...") if len(t) > 90 else t


def objetos_de(t):
    o = set()
    o |= {"oferta:" + x.rstrip("-") for x in R_OFERTA.findall(t)}
    o |= {"campana:" + x for x in R_CAMP.findall(t)}
    o |= {"tienda:" + x.lower() for x in R_TIENDA.findall(t)}
    o |= {"tienda:" + x.lower() for x in R_SUBDOM.findall(t)}
    return o


def candados_de(sid):
    o = set()
    for f in glob.glob(os.path.join(STG, "*", "DUENO.txt")):
        try:
            if time.time() - os.path.getmtime(f) > 72 * 3600:
                continue
            if sid and sid in open(f, encoding="utf-8").read():
                o.add("oferta:" + os.path.basename(os.path.dirname(f)))
        except Exception:
            pass
    return o


def ultimo_texto(tp):
    """Ultimo mensaje de texto del asistente (lee solo la cola del transcript)."""
    try:
        with open(tp, "rb") as h:
            h.seek(0, 2)
            n = h.tell()
            h.seek(max(0, n - 200000))
            lin = h.read().decode("utf-8", "ignore").splitlines()
        for l in reversed(lin):
            try:
                d = json.loads(l)
            except Exception:
                continue
            if d.get("type") != "assistant":
                continue
            c = (d.get("message") or {}).get("content") or []
            tx = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text").strip()
            pregunta = any(isinstance(x, dict) and x.get("name") == "AskUserQuestion" for x in c)
            if tx or pregunta:
                return tx, pregunta
    except Exception:
        pass
    return "", False


def main():
    ev = sys.argv[1] if len(sys.argv) > 1 else ""
    d = json.loads(sys.stdin.buffer.read().decode("utf-8-sig") or "{}")
    sid = d.get("session_id", "")
    if not sid or os.environ.get("CEREBRO_DUENO") or os.environ.get("CEREBRO_TRABAJADOR"):
        return
    ahora = time.time()
    C = leer(CHATS, {})
    c = C.get(sid) or {"sid": sid, "creado": ahora, "titulo": "", "objetos": [], "ordenes": 0}
    if c.get("automatico"):
        return
    c["ultima"] = ahora
    c["cwd"] = d.get("cwd", c.get("cwd", ""))
    salida = None
    if ev == "inicio":
        c["estado"] = "activo"
        c["origen"] = d.get("source", "")
    elif ev == "orden":
        txt = (d.get("prompt") or "").strip()
        if AUTOMATICO.search(txt) and not c.get("titulo"):
            c["automatico"] = True
            C[sid] = c
            escribir(CHATS, C)
            return
        c["estado"] = "activo"
        c["ordenes"] = c.get("ordenes", 0) + 1
        if not c.get("titulo") and txt:
            c["titulo"] = titulo_de(txt)
        c["ultima_orden"] = titulo_de(txt)
        nuevos = objetos_de(txt) | candados_de(sid)
        c["objetos"] = sorted(set(c.get("objetos", [])) | nuevos)[-12:]
        if nuevos:
            choques = []
            for osid, oc in C.items():
                if osid == sid or oc.get("automatico") or oc.get("estado") == "terminado":
                    continue
                if ahora - oc.get("ultima", 0) > VIVO:
                    continue
                com = nuevos & set(oc.get("objetos", []))
                if com:
                    choques.append("OJO: el chat \"%s\" ya trabaja %s (hace %d min); no lo toques sin confirmar con Franco."
                                   % (oc.get("titulo") or osid[:8], ", ".join(sorted(com)), (ahora - oc.get("ultima", 0)) // 60))
            if choques:
                salida = {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": "\n".join(choques[:3])}}
    elif ev == "fin":
        c["estado"] = "quieto"
        tx, preg = ultimo_texto(d.get("transcript_path", ""))
        c["ultimo_mensaje"] = re.sub(r"\s+", " ", tx)[-300:]
        c["objetos"] = sorted(set(c.get("objetos", [])) | objetos_de(tx[-3000:]) | candados_de(sid))[-12:]
        if not d.get("stop_hook_active"):
            P = leer(PEND, {"pendientes": []})
            abiertos = [p for p in P.get("pendientes", []) if p.get("sid") == sid and p.get("estado") == "abierto"]
            pide = preg or bool(R_PIDE.search(tx[-1500:]))
            if pide and not abiertos:
                salida = {"decision": "block", "reason":
                          "[torre] Tu ultimo mensaje le pide algo a Franco. ANTES re-verifica en vivo (ej. impultienda_ver_plan) y mira _staging/torre/hechos-franco.jsonl: si ya lo hizo, corregi tu mensaje y no registres nada. Si sigue faltando, registralo en la torre con UNA linea y termina:\n"
                          f"{PY} alta --sid {sid} --que \"<que paso, 1-2 frases simples>\" --donde \"<oferta/paso/archivo>\" "
                          "--franco \"<que tiene que hacer Franco>\" --recomendacion \"<mensaje exacto que mandarias en este chat para resolverlo; nunca en primera persona de Franco ni diciendo que el pago, compro, acepto o se logueo>\"\n"
                          "Si en realidad no necesitas nada de Franco, no hagas nada y termina."}
            elif abiertos and not pide:
                salida = {"decision": "block", "reason":
                          f"[torre] Este chat tiene un pendiente abierto en la torre ({abiertos[0].get('que','')[:120]}). "
                          f"Si ya se resolvio, cerralo: {PY} cerrar --sid {sid} . Si sigue pendiente, no hagas nada y termina."}
    C[sid] = c
    # chats sin actividad 12 h = terminados (no se borran)
    for oc in C.values():
        if oc.get("estado") != "terminado" and ahora - oc.get("ultima", 0) > 12 * 3600:
            oc["estado"] = "terminado"
    escribir(CHATS, C)
    if salida:
        print(json.dumps(salida, ensure_ascii=False))


try:
    main()
except Exception:
    pass
sys.exit(0)
