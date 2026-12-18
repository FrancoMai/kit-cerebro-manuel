"""memoria-extraer.py - MEMORIA DE TODOS LOS CHATS, paso 1 (sin IA, cero tokens). Franco 2026-12-09.
Lee el historial crudo de Claude Code (~/.claude/projects/*/*.jsonl, SOLO LECTURA, regla 3) y escribe
por sesion, dentro del cerebro (_staging/memoria-chats):
  extraido/<sesion>.md   lo que dijo Franco + la respuesta final de Claude a cada pedido (sin herramientas,
                         sin avisos de hooks, con secretos, mails y telefonos tapados: regla 6 y privacidad)
  indice.json            una ficha mecanica por sesion (tipo, titulo, fechas, ultimo mensaje, guardados)
Incremental: solo vuelve a leer los archivos que cambiaron de tamano. Lo corre el vigilante en cada vuelta.
    py -3 memoria-extraer.py            (incremental)
    py -3 memoria-extraer.py --todo     (rehace todo)
    py -3 memoria-extraer.py --stats    (solo cuenta)"""
import os, sys, re, json, glob, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import PROYECTOS, MEMORIA, limpiar, leer_json, escribir_json, hora

EXT = os.path.join(MEMORIA, "extraido")
INDICE = os.path.join(MEMORIA, "indice.json")
MAX_FRANCO, MAX_CLAUDE, MAX_CLAUDE_ULT = 6000, 1500, 4000
BLOQUES = re.compile(r"<(browser_instruction|system-reminder|ide_opened_file|ide_selection|local-command-stdout|"
                     r"local-command-stderr|local-command-caveat|command-contents|user-prompt-submit-hook)>.*?</\1>", re.S)
PEGADO = re.compile(r"<pasted_content[^>]*>(.*?)</pasted_content[^>]*>", re.S)
CMD = re.compile(r"<command-name>\s*(/[\w:-]+)\s*</command-name>")
ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
NO_HUMANO = ("<task-notification", "This session is being continued", "Another Claude session", "Stop hook feedback",
             "[Request interrupted", "Caveat:", "<system-reminder", "PreToolUse:", "PostToolUse:", "<local-command",
             "**UBICACION DEL VAULT", "Base directory for this skill", "<agent-message", "<cross-session-message",
             "SessionStart", "UserPromptSubmit hook", "[SYSTEM NOTIFICATION")
TRABAJADOR = re.compile(r"pedido-trabajador|pedido-.*\.md y cumpli todo|^Te cortaste|^Sos el trabajador|^Te quedaste quieto|"
                        r"^Estuviste trabado|^Franco pidio cambios\. Lee y cumpli", re.I)
TAREA = re.compile(r"^GUARDIAN-GUARDADO|^RESOLUTOR-RESPUESTAS|^Prueba tecnica|Ejecucion desatendida|tarea programada|^Lee el archivo C:[/\\]Users[/\\]franc[/\\]herramientas[/\\]logs[/\\]prompt-", re.I)
DELEGADA = re.compile(r"^\ufeff|^(Sos|Eres) (el|la|un|una|clon|agente)\b|^Lee (el archivo|y cumpli)|^Tarea angosta|^Trabaja en C:|"
                      r"^SOLO LECTURA|sin preguntar\.|Directorio ~\\cerebro|^Sos [\w-]+ ?[+,(]|"
                      r"^Trabajas? en |^Tarea (automatica|angosta)|^Trabajador |^Actua como|^Usa (la tool|el navegador)|^Corre en Bash|"
                      r"^Orden de Franco:|^Cuenta Meta|mcp__|ToolSearch|~\\cerebro|sin preguntas|SOLO LECTURA|"
                      r"Hoy 2026-|\.claude[/\\]agents[/\\]|store_id", re.I)
SABER = re.compile(r"cerebro[\\/]+(01-diario|02-notas|03-mocs|04-lecciones)[\\/]|cerebro[\\/]+(CLAUDE|HOT)\.md|[\\/]memory[\\/]+[\w.-]+\.md", re.I)
# muchos chats guardan por Bash con un script (open("CLAUDE.md")...write): tambien cuenta como guardado
SABER_CMD = re.compile(r"CLAUDE\.md|01-diario|02-notas|04-lecciones|HOT\.md|MEMORY\.md|[\\/]memory[\\/]", re.I)
ESCRIBE_CMD = re.compile(r"\.write\(|write_text|open\([^)]*[\"'][wa]|>>|Set-Content|Add-Content|Out-File|propagar-regla\.py\s+cerrar|sintesis-cerebro", re.I)
GUARDA = re.compile(r"git\s+(-C\s+\S+\s+)?commit\b")


def texto_de(content):
    """(texto, hay_imagen, es_resultado_de_herramienta)"""
    if isinstance(content, str):
        return content, False, False
    t, img, res = [], False, False
    for b in content or []:
        if not isinstance(b, dict):
            continue
        k = b.get("type")
        if k == "text": t.append(b.get("text", ""))
        elif k == "image": img = True
        elif k == "tool_result": res = True
    return "\n".join(t), img, res


def limpiar_franco(t):
    t = BLOQUES.sub("", t)
    t = PEGADO.sub(lambda m: "\n[pegado]\n" + m.group(1)[:2500] + ("\n[...pegado cortado]" if len(m.group(1)) > 2500 else "") + "\n[/pegado]\n", t)
    c = CMD.search(t)
    if c:
        a = ARGS.search(t)
        t = c.group(1) + (" " + a.group(1).strip() if a and a.group(1).strip() else "")
    t = re.sub(r"<command-message>.*?</command-message>", "", t, flags=re.S)
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    if len(t) > MAX_FRANCO:
        t = t[:MAX_FRANCO - 1500] + "\n[...cortado...]\n" + t[-1500:]
    return limpiar(t)


def recorte(t, tope):
    t = re.sub(r"\n{3,}", "\n\n", t.strip())
    if len(t) > tope:
        t = t[:int(tope * 0.55)] + "\n[...]\n" + t[-int(tope * 0.45):]
    return limpiar(t)


def es_humano(o, txt):
    if o.get("isMeta") or o.get("isSidechain"):
        return False
    org = o.get("origin")
    if isinstance(org, dict):
        return org.get("kind") == "human"
    s = txt.lstrip()
    if not s or s.startswith(NO_HUMANO):
        return False
    return o.get("promptSource") in ("sdk", "typed", None) and o.get("entrypoint") in ("claude-vscode", "cli", "claude-desktop", None)


def extraer(ruta):
    sid = os.path.basename(ruta)[:-6]
    proyecto = os.path.basename(os.path.dirname(ruta))
    turnos = []          # [ts, quien, texto]
    titulo, entry, inicio, fin = "", "", "", ""
    pend = None          # ultima respuesta de Claude con texto, a la espera del proximo pedido
    primer_prompt, guardados, n_h = "", [], 0
    with open(ruta, encoding="utf8", errors="ignore") as h:
        for l in h:
            if l.startswith('{"type":"ai-title"') or l.startswith('{"type":"custom-title"'):
                try:
                    o = json.loads(l); titulo = o.get("customTitle") or o.get("aiTitle") or titulo
                except Exception: pass
                continue
            if not l.startswith('{"parentUuid"'):
                continue
            try:
                o = json.loads(l)
            except Exception:
                continue
            k = o.get("type")
            if k not in ("user", "assistant") or o.get("isSidechain"):
                continue
            ts = (o.get("timestamp") or "")[:19].replace("T", " ")
            if ts:
                inicio = inicio or ts; fin = ts
            entry = entry or o.get("entrypoint", "")
            m = o.get("message") or {}
            if k == "assistant":
                for b in m.get("content") or []:
                    if isinstance(b, dict):
                        if b.get("type") == "text" and b.get("text", "").strip():
                            pend = [ts, b["text"]]
                        elif b.get("type") == "tool_use":
                            inp = b.get("input") or {}
                            cmd, fp = str(inp.get("command", "")), str(inp.get("file_path", ""))
                            # guardado = commit, o escritura posterior en el saber del cerebro (diario, notas, lecciones, reglas, memoria)
                            if (cmd and (GUARDA.search(cmd) or (SABER_CMD.search(cmd) and ESCRIBE_CMD.search(cmd)))) or (fp and SABER.search(fp)):
                                guardados.append(ts)
                continue
            txt, img, res = texto_de(m.get("content"))
            if res and not txt.strip():
                continue
            if not primer_prompt and txt.strip() and not txt.lstrip().startswith(NO_HUMANO):
                primer_prompt = BLOQUES.sub("", txt).strip()[:3000]
            if not es_humano(o, txt):
                continue
            f = limpiar_franco(txt)
            if img:
                f = (f + "\n[imagen adjunta]").strip()
            if not f:
                continue
            if pend:
                turnos.append([pend[0], "CLAUDE", pend[1]]); pend = None
            turnos.append([ts, "FRANCO", f]); n_h += 1
            if f.startswith(("/orden", "/aprende", "/jardin")):
                guardados.append(ts)
    if pend:
        turnos.append([pend[0], "CLAUDE", pend[1]])
    # tipo de sesion
    pp = primer_prompt
    if TRABAJADOR.search(pp): tipo = "trabajador"
    elif TAREA.search(pp) or entry == "sdk-cli": tipo = "tarea"
    elif n_h == 0: tipo = "automatica"
    elif n_h == 1 and DELEGADA.search(pp): tipo = "delegada"   # prompt escrito por otro chat de Claude, no por Franco
    else: tipo = "chat"
    franco = [t for t in turnos if t[1] == "FRANCO"]
    if tipo != "chat":
        franco = []
    ult_c = [t for t in turnos if t[1] == "CLAUDE"]
    sin_guardar = [t for t in franco if not guardados or t[0] > max(guardados)]
    ficha = {"sid": sid, "proyecto": proyecto, "tipo": tipo, "titulo": limpiar(titulo)[:120], "entrada": entry, "inicio": inicio, "fin": fin,
             "mensajes_franco": len(franco), "primer_pedido": limpiar(pp)[:240],
             "ultimo_franco": (franco[-1][2][:400] if franco else ""), "ultimo_franco_ts": (franco[-1][0] if franco else ""),
             "ultima_respuesta": (recorte(ult_c[-1][2], 600) if ult_c else ""), "ultima_respuesta_ts": (ult_c[-1][0] if ult_c else ""),
             "guardados": guardados[-5:], "sin_guardar": [[t[0], t[2][:300]] for t in sin_guardar][-20:],
             "bytes": os.path.getsize(ruta)}
    # archivo extraido (solo chats con Franco; lo automatico queda con su ficha mecanica)
    out = os.path.join(EXT, sid + ".md")
    if tipo == "chat":
        L = [f"# Chat {sid}", f"titulo: {ficha['titulo']}", f"proyecto: {proyecto}", f"de {inicio} a {fin} (UTC)", ""]
        for i, (ts, q, t) in enumerate(turnos):
            if q == "CLAUDE":
                t = recorte(t, MAX_CLAUDE_ULT if i == len(turnos) - 1 else MAX_CLAUDE)
            L += [f"## [{ts}] {q}", t, ""]
        cuerpo = "\n".join(L)
        os.makedirs(EXT, exist_ok=True)
        with open(out, "w", encoding="utf8") as h:
            h.write(cuerpo)
        ficha["extraido_bytes"] = len(cuerpo.encode("utf8"))
    return ficha


def main():
    todo = "--todo" in sys.argv
    idx = {} if todo else leer_json(INDICE)
    ses = idx.get("sesiones", {})
    vistos = idx.get("archivos", {})
    cambiadas, t0 = [], time.time()
    for ruta in glob.glob(os.path.join(PROYECTOS, "*", "*.jsonl")):
        try:
            tam = os.path.getsize(ruta)
        except OSError:
            continue
        if vistos.get(ruta) == tam:
            continue
        if time.time() - t0 > 300:   # tope 5 min por vuelta: guarda lo hecho, el resto sigue en la proxima (alarma timeout 600 s, 2026-12-12)
            break
        if "--stats" in sys.argv:
            cambiadas.append(ruta); continue
        try:
            f = extraer(ruta)
        except Exception as e:
            f = {"sid": os.path.basename(ruta)[:-6], "tipo": "error", "error": str(e)[:200], "proyecto": os.path.basename(os.path.dirname(ruta))}
        ses[f["sid"]] = f; vistos[ruta] = tam; cambiadas.append(f["sid"])
    if "--stats" not in sys.argv:
        escribir_json(INDICE, {"actualizado": hora(), "sesiones": ses, "archivos": vistos})
        if cambiadas:
            escribir_json(os.path.join(MEMORIA, "cambiadas-ultima-vuelta.json"), {"ts": hora(), "sids": cambiadas})
    tipos = {}
    for f in ses.values():
        tipos[f.get("tipo")] = tipos.get(f.get("tipo"), 0) + 1
    ext = sum(f.get("extraido_bytes", 0) for f in ses.values())
    print(f"sesiones={len(ses)} cambiadas={len(cambiadas)} tipos={tipos} texto_util={ext/1048576:.1f}MB en {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
