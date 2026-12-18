#!/usr/bin/env python3
"""hook-garantias-agentes.py — compuertas que ejecuta el harness, no la memoria de Claude.

Uso (un solo script, un modo por evento):
  prompt         UserPromptSubmit : detecta correccion de Franco y orden de lanzar
  stop           Stop             : no deja cerrar el turno si hay correccion sin aprendiz
  subagent-stop  SubagentStop     : guarda el veredicto APROBAR de cada auditor
  pre-meta       PreToolUse Meta  : bloquea ACTIVAR sin orden de Franco + auditores APROBAR

Marcas en ~/cerebro/_staging/_gates/ (JSON con ts).
Falla ABIERTA en lo que no entiende (nunca traba a Franco por un error del hook), salvo
la activacion de Meta, que es plata: ahi, si hay duda, pide la marca.
"""
import glob
import json
import os
import re
import sys
import time

for _f in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

G = "~/cerebro/_staging/_gates/"
HORA = 3600
CORRECCION = re.compile(
    r"(est[aá] mal|no,? as[ií] no|as[ií] no es|te dije|otra vez|de nuevo (lo )?mism|"
    r"te equivoc|no me gust|mal hecho|est[aá] (incorrect|equivocad)|no (es|era) lo que (pedi|ped[ií])|"
    r"lo hiciste mal|correg[ií](?!r)|arregl[aá] (esto|eso)|no quiero que|ya te (lo )?dije|"
    r"error tuyo|sigue sin|rechaz)", re.I)
# Orden = verbo al INICIO de una frase + una oferta ("lanza X", "prende X"), o /lanzar-oferta.
# Antes bastaba la palabra suelta en cualquier lado ("la campana activa") y daba falsos positivos.
ORDEN = re.compile(r"(?:^|[.!?\n¡¿]\s*)(?:lanz[aá]|lanza|prend[eé]|prende|activ[aá]|activa|encend[eé])\s+\S+|/lanzar-oferta",
                   re.I)
BYPASS = re.compile(r"sin auditor", re.I)


def ahora():
    return time.time()


def leer(nombre):
    try:
        with open(G + nombre, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def escribir(nombre, d):
    os.makedirs(G, exist_ok=True)
    d["ts"] = ahora()
    with open(G + nombre, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)


def borrar(nombre):
    try:
        os.remove(G + nombre)
    except OSError:
        pass


def fresca(nombre, horas):
    d = leer(nombre)
    return bool(d) and ahora() - d.get("ts", 0) < horas * HORA


def entrada():
    try:
        return json.load(sys.stdin)
    except Exception:
        return {}


def lineas(path):
    try:
        with open(path, encoding="utf-8") as f:
            for l in f:
                try:
                    yield json.loads(l)
                except ValueError:
                    pass
    except Exception:
        return


def ultimo_texto(path):
    t = ""
    for e in lineas(path):
        m = e.get("message") or {}
        if e.get("type") == "assistant" or m.get("role") == "assistant":
            c = m.get("content")
            if isinstance(c, str):
                t = c
            elif isinstance(c, list):
                p = [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
                # El veredicto puede venir en el reporte de entrega (tool_use SubagentHandback u otro)
                for x in c:
                    if isinstance(x, dict) and x.get("type") == "tool_use" and "handback" in str(x.get("name", "")).lower():
                        inp = x.get("input") or {}
                        p.append(" ".join(str(v) for v in inp.values()) if isinstance(inp, dict) else str(inp))
                if p:
                    t = "\n".join(p)
    return t


MARCAS_AGENTE = ("<agent-message", "[subagent hand-back]", "subagenthandback", "<task-notification",
                 "[subagent report", "<subagent-result",
                 # 2026-12-17: mensajes automaticos de la torre/relevos no son Franco
                 "<cross-session-message", "[auto]", "respuesta automatica", "sos un relevo mecanico",
                 "lee el archivo ~\\cerebro\\_staging")


def es_de_agente(p):
    """Un reporte de subagente o notificacion del sistema NO es Franco: no dispara garantias."""
    if re.search(r"ejecuci[oó]n desatendida|^\s*auditor cerebro-", p, re.I):  # tareas programadas (auditoria 2026-12-02)
        return True
    t = p.lstrip().lower()
    return t.startswith(MARCAS_AGENTE) or any(m in t[:400] for m in MARCAS_AGENTE)


def marca_correccion(d):
    """Una marca por chat: la correccion de un chat nunca frena a otro."""
    sid = re.sub(r"[^A-Za-z0-9_-]", "", str(d.get("session_id") or ""))[:64]
    # 2026-11-29: sin id de chat NO hay marca (antes "sin-sesion" era un archivo comun y mezclaba chats)
    return ("correccion-pendiente-" + sid + ".json") if sid else None


def modo_prompt():
    d = entrada()
    mc = marca_correccion(d)
    p = str(d.get("prompt") or "")[:1500]
    if es_de_agente(p):
        return 0
    if BYPASS.search(p):
        escribir("bypass-auditor.json", {"nota": "Franco dijo 'sin auditor'"})
    if ORDEN.search(p):
        escribir("orden-lanzar.json", {"prompt": p[:200]})
    if mc and CORRECCION.search(p):
        escribir(mc, {"prompt": p[:300]})
        try:  # registro permanente para 02-notas/errores-repetidos.md (bucle nocturno, Franco 2026-12-12)
            import time as _t
            with open("~/herramientas/logs/correcciones-franco.jsonl", "a", encoding="utf-8") as _f:
                _f.write(json.dumps({"ts": _t.strftime("%Y-%m-%d %H:%M"), "prompt": p[:300]}, ensure_ascii=False) + chr(10))
        except Exception:
            pass
    pend = leer(mc) if mc else None
    if pend:
        ctx = ("GARANTIA (hook): Franco corrigio algo ('" + pend.get("prompt", "")[:120].replace("\n", " ") +
               "'). En ESTE turno, antes de cerrar, llama al agente `aprendiz` con la correccion, el agente o "
               "skill que fallo y el error exacto. El hook de cierre NO te deja terminar sin eso (regla 7).")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": ctx}}, ensure_ascii=False))
    return 0


def aprendiz_llamado(path, desde):
    for e in lineas(path):
        ts = e.get("timestamp")
        if ts:
            try:
                t = time.mktime(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")) - time.timezone
            except ValueError:
                t = 0
            if t and t < desde - 5:
                continue
        c = (e.get("message") or {}).get("content")
        if not isinstance(c, list):
            continue
        for x in c:
            if isinstance(x, dict) and x.get("type") == "tool_use":
                i = x.get("input") or {}
                if x.get("name") in ("Agent", "Task") and i.get("subagent_type") == "aprendiz":
                    return True
                if x.get("name") == "Skill" and str(i.get("skill")) in ("aprende", "aprendiz"):
                    return True
    return False


# CONGRUENCIA TOTAL AL GUARDAR (Franco 2026-12-11): TODO guardado dispara el chequeo, memoria incluida
# (cualquier .md de memory/, MEMORY.md), HOT.md y las notas de regla/decision/procedimiento.
REGLA_ARCH = re.compile(r"cerebro[/\\]+CLAUDE\.md|cerebro[/\\]+HOT\.md|04-lecciones[/\\]|[/\\]memory[/\\][^/\\]+\.md"
                        r"|02-notas[/\\]+(regla|reglas|decisiones|procedimiento|feedback)-[^/\\]*\.md", re.I)
ESCRIBE = re.compile(r"cat\s*>|sed\s+-i|open\([^)]*['\"][wa]['\"]|write_text|Set-Content|Out-File|Add-Content|>>", re.I)


def propagacion_pendiente(path):
    """Franco 2026-12-02: regla, leccion, memoria o aprendiz en este chat = propagar a los moldes.
    Devuelve True si hubo un evento de regla y despues NO hubo un `propagar-regla.py cerrar` en VERDE."""
    ultimo_evento, ultimo_verde, cerrar_ids, i = -1, -1, set(), 0
    for e in lineas(path):
        i += 1
        c = (e.get("message") or {}).get("content")
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get("type") == "tool_use":
                n, inp = x.get("name"), x.get("input") or {}
                ruta = str(inp.get("file_path") or inp.get("notebook_path") or "")
                cmd = str(inp.get("command") or "")
                if n in ("Edit", "Write", "MultiEdit") and REGLA_ARCH.search(ruta):
                    ultimo_evento = i
                elif n in ("Bash", "PowerShell") and REGLA_ARCH.search(cmd) and ESCRIBE.search(cmd):
                    ultimo_evento = i
                elif n in ("Agent", "Task") and inp.get("subagent_type") == "aprendiz":
                    ultimo_evento = i
                elif n == "Skill" and str(inp.get("skill")) in ("aprende", "aprendiz"):
                    ultimo_evento = i
                if n in ("Bash", "PowerShell") and "propagar-regla.py cerrar" in cmd:
                    cerrar_ids.add(x.get("id"))
            elif x.get("type") == "tool_result" and x.get("tool_use_id") in cerrar_ids:
                cont = x.get("content")
                txt = cont if isinstance(cont, str) else " ".join(
                    y.get("text", "") for y in (cont or []) if isinstance(y, dict))
                if "VERDE" in txt and not x.get("is_error"):
                    ultimo_verde = i
    return ultimo_evento > ultimo_verde


def modo_stop():
    d = entrada()
    if not d.get("stop_hook_active") and propagacion_pendiente(d.get("transcript_path", "")):
        print(json.dumps({"decision": "block", "reason":
                          "Se guardo una regla, leccion, memoria, HOT o nota de regla (o se llamo al aprendiz) y no se propago a TODOS sus lugares (CONGRUENCIA TOTAL 2026-12-11) "
                          "(Franco 2026-12-02). Antes de cerrar: 1) py -3 ~/herramientas/propagar-regla.py buscar "
                          "<palabras del tema> y corregi cada agente/skill/prompt/ficha/memoria que diga otra cosa; "
                          "2) si hay version vieja: propagar-regla.py viejo <id> \"<regex>\" \"<regla vigente>\"; "
                          "3) propagar-regla.py cerrar \"<regla en una linea>\" hasta que diga VERDE."},
                         ensure_ascii=False))
        return 0
    mc = marca_correccion(d)
    pend = leer(mc) if mc else None
    if not pend:
        return 0
    if aprendiz_llamado(d.get("transcript_path", ""), pend.get("ts", 0)):
        borrar(mc)
        return 0
    if d.get("stop_hook_active"):
        return 0  # ya se pidio una vez; la marca sigue y el proximo mensaje la reinyecta
    print(json.dumps({"decision": "block", "reason":
                      "Franco corrigio algo y todavia no se llamo a `aprendiz`. Llamalo ahora (agente aprendiz) con: "
                      "la correccion, quien fallo y el error exacto. Despues recien cerra (regla 7)."},
                     ensure_ascii=False))
    return 0


APROBADORES = {"meta-auditor": "aprobado-meta-auditor.json", "landing-auditor": "aprobado-landing-auditor.json",
               "congruencia-auditor": "aprobado-congruencia-auditor.json",
               "ebook-auditor": "aprobado-ebook-auditor.json",
               "video-auditor": "aprobado-video-auditor.json",
               "postcompra-auditor": "aprobado-postcompra-auditor.json",
               "portada-auditor": "aprobado-portada-auditor.json",
               "clon-auditor": "aprobado-clon-auditor.json"}
STAGING = "~/cerebro/_staging/"


def ofertas():
    try:
        return [n for n in os.listdir(STAGING) if not n.startswith("_") and os.path.isdir(STAGING + n)]
    except OSError:
        return []


def oferta_en(texto):
    """Carpeta de _staging que el texto nombra (slug completo o sin 'oferta-'/'ads-'). None si no es una sola."""
    t = texto.lower()
    hit = [n for n in ofertas() if n.lower() in t or re.sub(r"^(oferta|ads)-", "", n.lower()) in t]
    # 2026-12-13: un slug que es prefijo de otro (oferta-x-pt dentro de oferta-x-pt-africa) no cuenta como segunda oferta.
    hit = [n for n in hit if not any(o != n and n.lower() in o.lower() for o in hit)]
    # 2026-12-13: carpetas de trabajo como "auditor" matchean dentro de "clon-auditor"; si hay oferta-/ads-, mandan esas.
    of = [n for n in hit if re.match(r"(oferta|ads)-", n.lower())]
    if of:
        hit = of
    return hit[0] if len(hit) == 1 else None


def archivo_aprob(ag, oferta):
    """Un archivo de APROBAR por (auditor, oferta): aprobar una oferta nunca pisa ni hereda la de otra (2026-11-17)."""
    return "aprobado-%s--%s.json" % (ag, oferta)


def oferta_de_orden():
    orden = leer("orden-lanzar.json") or {}
    return oferta_en(str(orden.get("prompt", "")))


def _con_evidencia(txt):
    """Al menos 2 pruebas concretas: ruta de archivo, URL, nombre de archivo o ID largo (>=8 digitos)."""
    pat = r"[A-Za-z]:[\\/][^\s]+|(?:_staging|02-notas|01-diario|herramientas)/[^\s]+|https?://\S+|\b\d{8,}\b|\b[\w-]+\.(?:md|json|mp4|jpg|png|html|py)\b"
    return len(re.findall(pat, txt)) >= 2


def _modo_freno():
    try:
        return open("~/herramientas/logs/freno-modo.txt", encoding="utf-8").read().strip().lower()
    except Exception:
        return "anotar"


def _anotar_sin_evidencia(ag, oferta, txt):
    try:
        import time
        with open("~/herramientas/logs/freno-evidencia.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"fecha": time.strftime("%Y-%m-%d %H:%M:%S"), "auditor": ag, "oferta": oferta,
                                "veredicto": "HABRIA_FRENADO_SIN_EVIDENCIA", "largo": len(txt)}, ensure_ascii=False) + "\n")
    except Exception:
        pass


def modo_subagent_stop():
    d = entrada()
    # CONGRUENCIA TOTAL AL GUARDAR (Franco 2026-12-11): un subagente que guarda una regla/memoria tambien propaga.
    if not d.get("stop_hook_active") and propagacion_pendiente(d.get("agent_transcript_path", "")):
        print(json.dumps({"decision": "block", "reason":
                          "CONGRUENCIA TOTAL AL GUARDAR (Franco 2026-12-11): guardaste una regla, memoria, HOT o nota de regla "
                          "y no la propagaste. 1) py -3 ~/herramientas/propagar-regla.py buscar <tema> y corregi "
                          "CLAUDE.md, memoria, skills, agentes, auditores, gerente, prompts de tareas, scripts/hooks y notas; "
                          "2) viejo si hay version vieja; 3) propagar-regla.py cerrar con la regla, en VERDE."}, ensure_ascii=False))
        return 0
    ag = str(d.get("agent_type") or d.get("subagent_type") or "")
    if ag not in APROBADORES:
        return 0
    txt = str(d.get("last_assistant_message") or "")
    if not re.search(r"APROB|CORREGIR|MEJORAR|BLOQUE|REHACER", txt[:500], re.I):
        txt = ultimo_texto(d.get("agent_transcript_path", "")) or txt
    # El veredicto es la PRIMERA linea no vacia (contrato de los auditores). Una palabra como CORREGIR dentro
    # de la explicacion ya NO invalida un APROBAR (falso positivo que frenaba lanzamientos).
    veredicto = next((l for l in txt.splitlines() if l.strip()), "")[:300]
    # Oferta del APROBAR: la que nombra el auditor o, si no la nombra, la de la orden "lanza X" en curso.
    oferta = oferta_en(txt[:1500]) or oferta_de_orden()
    if not oferta:
        return 0  # sin oferta no hay APROBAR (activar exige una oferta nombrada)
    es_aprobar = re.search(r"\bAPROBAR\b|\bAPROBADO\b", veredicto, re.I) and \
            not re.search(r"\bNO\s+APROB|\bCORREGIR\b|\bMEJORAR\b|\bBLOQUEAR\b|\bBLOQUEADO\b|\bREHACER\b", veredicto, re.I)
    if es_aprobar and not _con_evidencia(txt):
        # Evidencia obligatoria (Franco, 2026-11-19): un APROBAR sin ruta/ID/URL de lo que miro no vale.
        # Modo anotar (3 dias de prueba): solo registra. Modo bloquear: no escribe el APROBAR.
        _anotar_sin_evidencia(ag, oferta, txt)
        if _modo_freno() == "bloquear":
            es_aprobar = False
    if es_aprobar:
        escribir(archivo_aprob(ag, oferta), {"resumen": txt[:200], "oferta": oferta})
    else:
        borrar(archivo_aprob(ag, oferta))
    return 0


def aprobado(ag, horas, oferta):
    """APROBAR fresco de ESTA oferta. Sin oferta nombrada no hay aprobacion (cambio 2026-11-17)."""
    if not oferta:
        return False
    return fresca(archivo_aprob(ag, oferta), horas)


def sello_vigente(oferta, pieza):
    """Alternativa a la ventana de tiempo: pieza sellada APROBAR y no editada despues (sellos.py)."""
    if not oferta:
        return False
    try:
        sys.path.insert(0, "~/herramientas")
        import sellos
        e = sellos.estado(oferta).get(pieza)
        return bool(e and e[2])
    except Exception:
        return False


def deniega(motivos):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny",
        "permissionDecisionReason": "ACTIVAR META FRENADO (garantia del cerebro):\n- " + "\n- ".join(motivos) +
        "\nNada se prende sin esto. Franco puede saltar el auditor diciendo 'sin auditor' en su mensaje."}},
        ensure_ascii=False))


def modo_pre_meta():
    d = entrada()
    corto = str(d.get("tool_name") or "").split("__")[-1]
    blob = json.dumps(d.get("tool_input") or {}, ensure_ascii=False)
    es_activar = corto == "ads_activate_entity" or (corto == "ads_update_entity" and re.search(r'"ACTIVE"', blob))
    es_escritura = corto.startswith(("ads_create_", "ads_update_", "ads_creative_")) and not es_activar
    if es_escritura:
        # Escalar presupuesto de una campana YA viva (solo claves de presupuesto) no es armar un lanzamiento:
        # no invalida el APROBAR del meta-auditor de la oferta en curso (antes lo borraba y trababa el lanzamiento).
        solo_presupuesto = (corto == "ads_update_entity" and "budget" in blob.lower() and
                            not re.search(r"status|creative|url_tags|targeting|promoted_object|\"name\"", blob, re.I))
        if not solo_presupuesto:
            # lo armado cambio: se borra el APROBAR de ESA oferta; si no se sabe cual, se borran todos (por seguridad)
            of = oferta_en(str((leer("orden-lanzar.json") or {}).get("prompt", "")) + " " + blob)
            if of:
                borrar(archivo_aprob("meta-auditor", of))
            else:
                for f in glob.glob(G + "aprobado-meta-auditor--*.json"):
                    try:
                        os.remove(f)
                    except OSError:
                        pass
        return 0
    if not es_activar:
        return 0
    faltan = []
    oferta = oferta_en(str((leer("orden-lanzar.json") or {}).get("prompt", "")) + " " + blob)
    if not oferta:
        # 2026-11-17 (Franco: "que se cumplan siempre"): la orden "lanza X" tiene que nombrar UNA oferta
        faltan.append("la orden de lanzar no nombra una oferta (o nombra mas de una): decir 'lanza <oferta>' con una sola")
    if not fresca("orden-lanzar.json", 12):
        faltan.append("no hay orden de Franco en las ultimas 12 h (debe decir lanza/prende/activa X en SU mensaje; regla 14)")
    if not fresca("bypass-auditor.json", 12):
        if not aprobado("meta-auditor", 6, oferta):
            faltan.append("falta APROBAR de `meta-auditor` en las ultimas 6 h (y despues de la ultima edicion)")
        # landing / congruencia / video: APROBAR fresco de ESTA oferta, o sello vigente (sellos.py: aprobado y no editado)
        # Regla 70 (Franco, 2026-11-19): un CLON se audita con clon-auditor (contra el original), no con los de oferta nueva
        es_clon = aprobado("clon-auditor", 24 * 7, oferta)
        for ag, pieza, horas in (("landing-auditor", "landing", 24 * 7), ("congruencia-auditor", "ficha", 24 * 7),
                                 ("video-auditor", "videos", 24 * 7)):
            if es_clon:
                break
            if not aprobado(ag, horas, oferta) and not sello_vigente(oferta, pieza):
                faltan.append("falta APROBAR de `%s` de esta oferta (o sello vigente de '%s' en sellos.json)" % (ag, pieza))
    if faltan:
        # Franco 2026-11-18: el candado AVISA, no frena. El aviso se respeta: se resuelve en el mismo turno.
        sys.stderr.write("AVISO candado (resolver ya, regla 67): " + " | ".join(faltan))
        return 0
    if faltan:
        deniega(faltan)
    return 0


if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        sys.exit({"prompt": modo_prompt, "stop": modo_stop, "subagent-stop": modo_subagent_stop,
                  "pre-meta": modo_pre_meta}.get(m, lambda: 0)())
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)
