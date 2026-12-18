"""gerente.py - las manos del GERENTE (Franco 2026-12-09). El gerente no construye: anota, lanza y queda libre.
  soy                               este chat es el gerente (lo anota en _staging/torre/gerente.json)
  estado                            resumen del tablero en texto (LO UNICO que lee el gerente; nunca transcripciones)
  lanzar <carpeta> <pedido.md> [--modelo fable|opus|sonnet|haiku] [--esfuerzo low|medium|high|xhigh|max]
                                    (sin modelo: el que Franco eligio en la torre para trabajadores, o el de siempre)
                                    lanza el trabajador de fondo de esa carpeta. Frena si ya hay uno vivo con ese
                                    nombre (SIN DUPLICADOS, tambien al lanzar nuevo). Si ya hay TOPE trabajando, va a la COLA.
                                    Antes: candado-oferta.py tomar <carpeta> (el chat que recibio la orden es el dueno).
  siguiente                         (lo llama el vigilante) lanza el primero de la cola si hay lugar
  cola                              muestra la cola
  tope <n>                          cambia el tope de trabajadores a la vez (ilimitado: 9999, Franco 2026-12-11)
  guardian                          (lo llama el vigilante) lanza la sesion que guarda en el cerebro lo que Franco dijo y nadie guardo
  guardado <sid> <msg_ts> <guardado|noop> <tipo> <texto> <donde>     (lo usa el guardian o cualquier chat) anota un guardado
  atendida <id>                     saca una orden de la lista "para el gerente"
  resolutor                         (lo llama el vigilante) lanza la sesion que guarda y EJECUTA lo que Franco respondio en la torre
  respuesta <id> <tomada|hecha|en-marcha|pregunta|no-pude> "<resultado, 1-2 frases simples>"    (lo usa el resolutor)
  cerrar-dia                        control de cierre: nada sin guardar, nada sin dueno, alarmas en 0 (sale 1 si falta algo)"""
import os, sys, json, time, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import (CEREBRO, TORRE, HERR, GER, CLAUDE, pieza, hora, leer_json, escribir_json, leer_lineas, sumar_linea, agentes, viva, limpiar)

STG = os.path.join(CEREBRO, "_staging")
LANZ = os.path.join(HERR, "lanzar-trabajador.ps1")
COLA = os.path.join(TORRE, "cola.json")
AJUSTE = os.path.join(HERR, "trabajador-settings.json")
YO = os.environ.get("CLAUDE_CODE_SESSION_ID", "")


def carpeta_abs(c):
    return c if os.path.isabs(c) else os.path.join(STG, os.path.basename(c.rstrip("/\\")))


def tiene_veredicto(c):
    try:
        return any(l.strip().startswith("VEREDICTO-FINAL") for l in open(os.path.join(c, "estado.md"), encoding="utf-8-sig", errors="ignore"))
    except OSError:
        return False


def trabajando(ag):
    """Trabajadores que de verdad ocupan lugar: sesion de fondo viva trab-* cuya carpeta no tiene VEREDICTO-FINAL."""
    n = []
    for x in ag:
        nom = x.get("name", "")
        if x.get("kind") == "background" and viva(x) and nom.startswith("trab-") and not tiene_veredicto(os.path.join(STG, nom[5:])):
            n.append(nom)
    return n


def lanzar(carpeta, pedido, dueno="", modelo="", esfuerzo=""):
    c = carpeta_abs(carpeta); nom = "trab-" + os.path.basename(c)
    ag = agentes()
    if ag is None:
        print("NO PUEDO VER LAS SESIONES (claude agents no responde): no lanzo nada para no duplicar. Reintenta en 1 minuto."); return 3
    vivas = [x for x in ag if x.get("name") == nom and viva(x)]
    if vivas:
        print(f"YA HAY UNA VIVA: {vivas[0].get('id') or vivas[0].get('sessionId','')[:8]} ({nom}). No lanzo otra. "
              f"Para cambios usa: powershell -File {LANZ} -Carpeta {carpeta} -Retomar -Pedido <pedido>"); return 0
    cola = leer_json(COLA); tope = cola.get("tope", 9999); esp = cola.setdefault("espera", [])
    act = trabajando(ag)
    if pieza("cola") and len(act) >= tope:
        if not any(e["carpeta"] == os.path.basename(c) for e in esp):
            esp.append({"carpeta": os.path.basename(c), "pedido": os.path.abspath(pedido) if not os.path.isabs(pedido) else pedido,
                        "ts": hora(), "sid": dueno or YO, "intentos": 0, "modelo": modelo, "esfuerzo": esfuerzo})
            escribir_json(COLA, cola)
        print(f"EN COLA (puesto {len(esp)}): ya hay {len(act)} trabajando (tope {tope}). El vigilante lo lanza solo cuando haya lugar."); return 0
    env = dict(os.environ)
    if dueno:
        env["CEREBRO_DUENO"] = dueno          # el vigilante lanza en nombre del chat dueno del candado
    extra = (["-Modelo", modelo] if modelo else []) + (["-Esfuerzo", esfuerzo] if esfuerzo else [])
    r = subprocess.run(["powershell", "-NoProfile", "-File", LANZ, "-Carpeta", c, "-Pedido", pedido] + extra, capture_output=True, text=True,
                       errors="replace", stdin=subprocess.DEVNULL, timeout=240, env=env, cwd=CEREBRO)
    out = (r.stdout or "").strip()
    print(out[-400:] or (r.stderr or "")[-300:])
    ok = "TRABAJADOR " in out
    if ok:  # la ultima orden de este chat queda atada al trabajo (deja de figurar como 'recibida')
        f = os.path.join(TORRE, "ordenes.jsonl"); L = leer_lineas(f)
        for o in reversed(L):
            if o.get("sid") == (dueno or YO) and not o.get("trabajo"):
                o["trabajo"] = os.path.basename(c); break
        if L:
            with open(f, "w", encoding="utf8") as h:
                for o in L: h.write(json.dumps(o, ensure_ascii=False) + "\n")
        sumar_linea(os.path.join(TORRE, "lanzados.jsonl"), {"ts": hora(), "carpeta": os.path.basename(c), "por": dueno or YO})
    return 0 if ok else 1


def siguiente():
    cola = leer_json(COLA); esp = cola.get("espera", [])
    if not esp:
        print("cola vacia"); return 0
    ag = agentes()
    if ag is None:
        print("sin sesiones a la vista: no lanzo"); return 3
    if len(trabajando(ag)) >= cola.get("tope", 9999):
        print("sin lugar todavia"); return 0
    e = esp[0]
    rc = lanzar(e["carpeta"], e["pedido"], e.get("sid", ""), e.get("modelo", ""), e.get("esfuerzo", ""))
    cola = leer_json(COLA); esp = cola.get("espera", [])
    if rc == 0:
        cola["espera"] = [x for x in esp if x["carpeta"] != e["carpeta"]]
    else:
        for x in esp:
            if x["carpeta"] == e["carpeta"]:
                x["intentos"] = x.get("intentos", 0) + 1
                if x["intentos"] >= 3:
                    subprocess.run([sys.executable, os.path.join(GER, "aviso.py"), "problema",
                                    f"No pude lanzar de la cola {e['carpeta']} en 3 intentos. El gerente lo lanza a mano.", "--de", "cola"],
                                   stdin=subprocess.DEVNULL, capture_output=True)
                    cola["espera"] = [y for y in esp if y["carpeta"] != e["carpeta"]]
    escribir_json(COLA, cola)
    return rc


def guardian():
    ag = agentes()
    if ag is None or any(x.get("name") == "guardian-guardado" and viva(x) for x in ag):
        print("guardian ya vivo o sesiones sin ver: no lanzo"); return 0
    msg = ("GUARDIAN-GUARDADO. Corres solo, nadie te va a responder. Lee el archivo "
           r"~\herramientas\gerente\guardian-prompt.md y cumplilo entero. Trabaja en ~\cerebro directo, nunca en un worktree.")
    r = subprocess.run([CLAUDE, "--bg", "-n", "guardian-guardado", "--model", "opus", "--effort", "low", f"--settings={AJUSTE}", "--disallowedTools=EnterWorktree", "--", msg],
                       capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=120, cwd=CEREBRO)
    print(((r.stdout or "") + (r.stderr or "")).strip()[-200:]); return 0


def resolutor_hilos():
    """Franco 2026-12-10: cada conversacion de la torre = su propia sesion, al instante y en paralelo (como un chat de VS Code).
    Lanza una sesion 'torre-<hilo>' por cada hilo con mensajes nuevos y sin sesion viva. La llaman el servidor (al enviar) y el vigilante."""
    ag = agentes()
    if ag is None:
        print("sesiones sin ver: no lanzo"); return 0
    vivas = {x.get("name") for x in ag if viva(x)}
    todas = leer_lineas(os.path.join(TORRE, "respuestas.jsonl")); est = leer_json(os.path.join(TORRE, "respuestas-estado.json"))
    pend = [r for r in todas if est.get(r.get("id"), {}).get("estado", "nueva") == "nueva"]
    hilos = {}
    for r in pend:
        hilos.setdefault(r.get("hilo") or r.get("id"), []).append(r)
    lanz = 0
    MAX = 8                                           # tope de conversaciones a la vez (Meta, git); lo mas nuevo primero
    vivas_torre = sum(1 for n in vivas if n and n.startswith("torre-"))
    orden_h = sorted(hilos.items(), key=lambda kv: -max(r.get("epoch", 0) for r in kv[1]))
    for h, rs in orden_h:
        if vivas_torre + lanz >= MAX and time.time() - max(r.get("epoch", 0) for r in rs) > 600:
            continue                                  # la fila vieja espera; lo que Franco escribio hace <10 min arranca SIEMPRE
        nombre = "torre-" + h
        if nombre in vivas:
            continue                                  # esa conversacion ya trabaja: su siguiente mensaje sale apenas termine
        rs.sort(key=lambda r: r.get("epoch", 0))
        modelo = rs[-1].get("modelo") if rs[-1].get("modelo") in ("fable", "opus", "sonnet", "haiku") else "opus"
        esfuerzo = rs[-1].get("esfuerzo") if rs[-1].get("esfuerzo") in ("low", "medium", "high", "xhigh", "max") else "low"
        ids = {r.get("id") for r in rs}
        previo = [{"franco": (a.get("respuesta") or "")[:700], "claude": (est.get(a.get("id"), {}).get("resultado") or "")[:700],
                   "estado": est.get(a.get("id"), {}).get("estado", "nueva"), "ts": a.get("ts", "")}
                  for a in todas if (a.get("id") == h or a.get("hilo") == h) and a.get("id") not in ids][-6:]
        for r in rs:
            r["hilo_previo"] = previo
        otras = sorted(n for n in vivas if n and (n.startswith("torre-") or n.startswith("trabajador") or n.startswith("guardian")))
        flote = os.path.join(TORRE, f"respuestas-lote-{h}.json")
        escribir_json(flote, {"ts": hora(), "modelo": modelo, "esfuerzo": esfuerzo, "hilo": h, "otras_sesiones_vivas": otras, "respuestas": rs[:6]})
        for r in rs[:6]:
            respuesta(r["id"], "tomada", "")
        msg = ("RESOLUTOR-RESPUESTAS (conversacion " + h + "). Corres solo, nadie te va a responder. Lee "
               "~/herramientas/gerente/resolutor-prompt.md y cumplilo entero. TU LOTE es " + flote.replace("\\", "/") +
               " (no respuestas-lote.json). Trabaja en ~/cerebro directo, nunca en un worktree.")
        subprocess.Popen([CLAUDE, "--bg", "-n", nombre, "--model", modelo, "--effort", esfuerzo, f"--settings={AJUSTE}", "--disallowedTools=EnterWorktree", "--", msg],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=CEREBRO,
                         creationflags=0x08000000 if os.name == "nt" else 0)
        lanz += 1
    print(f"conversaciones lanzadas: {lanz}"); return 0


def resolutor():
    ag = agentes()
    if ag is None or any(x.get("name") == "resolutor-respuestas" and viva(x) for x in ag):
        print("resolutor ya vivo o sesiones sin ver: no lanzo"); return 0
    # el LOTE: las respuestas mas viejas que comparten modelo y potencia (los eligio Franco en la torre), 6 como mucho
    pend = leer_json(os.path.join(TORRE, "respuestas-pendientes.json")).get("respuestas", [])
    if not pend:
        print("sin respuestas pendientes"); return 0
    pend.sort(key=lambda r: (1 if r.get("por") else 0, r.get("epoch", 0)))   # primero lo que Franco escribio el mismo en la torre
    modelo = pend[0].get("modelo") if pend[0].get("modelo") in ("fable", "opus", "sonnet", "haiku") else "opus"
    esfuerzo = pend[0].get("esfuerzo") if pend[0].get("esfuerzo") in ("low", "medium", "high", "xhigh", "max") else "low"
    lote = [r for r in pend if (r.get("modelo") or "opus") == modelo and (r.get("esfuerzo") or "low") == esfuerzo][:6]
    # conversacion: si el mensaje sigue un hilo, va con lo anterior de ESE hilo (y nada mas: ahorra tokens)
    todas = leer_lineas(os.path.join(TORRE, "respuestas.jsonl")); est = leer_json(os.path.join(TORRE, "respuestas-estado.json"))
    for r in lote:
        h = r.get("hilo")
        if h:
            r["hilo_previo"] = [{"franco": (a.get("respuesta") or "")[:700], "claude": (est.get(a.get("id"), {}).get("resultado") or "")[:700],
                                 "estado": est.get(a.get("id"), {}).get("estado", "nueva"), "ts": a.get("ts", "")}
                                for a in todas if (a.get("id") == h or a.get("hilo") == h) and a.get("id") != r.get("id")][-6:]
    escribir_json(os.path.join(TORRE, "respuestas-lote.json"), {"ts": hora(), "modelo": modelo, "esfuerzo": esfuerzo, "respuestas": lote})
    msg = ("RESOLUTOR-RESPUESTAS. Corres solo, nadie te va a responder. Lee el archivo "
           r"~\herramientas\gerente\resolutor-prompt.md y cumplilo entero. Trabaja en ~\cerebro directo, nunca en un worktree.")
    r = subprocess.run([CLAUDE, "--bg", "-n", "resolutor-respuestas", "--model", modelo, "--effort", esfuerzo, f"--settings={AJUSTE}", "--disallowedTools=EnterWorktree", "--", msg],
                       capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=120, cwd=CEREBRO)
    print(((r.stdout or "") + (r.stderr or "")).strip()[-200:]); return 0


def respuesta(rid, estado, resultado=""):
    if estado not in ("tomada", "hecha", "en-marcha", "pregunta", "no-pude"):
        print("estado invalido: tomada | hecha | en-marcha | pregunta | no-pude"); return 1
    f = os.path.join(TORRE, "respuestas-estado.json")
    lk = f + ".lock"                           # 2026-12-10: sesiones en paralelo pisaban la marca; candado al leer-escribir
    for _ in range(100):
        try: fd = os.open(lk, os.O_CREAT | os.O_EXCL); os.close(fd); break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lk) > 30: os.remove(lk)
            except OSError: pass
            time.sleep(0.1)
    try:
        return _respuesta_marcar(f, rid, estado, resultado)
    finally:
        try: os.remove(lk)
        except OSError: pass


def _respuesta_marcar(f, rid, estado, resultado):
    e = leer_json(f)
    x = e.setdefault(rid, {})
    x.update({"estado": estado, "ts": hora(), "por": YO[:8]})
    if resultado: x["resultado"] = limpiar(resultado)[:900]
    x.setdefault("pasos", []).append({"estado": estado, "ts": hora(), "nota": limpiar(resultado)[:900] if resultado else ""})
    x["pasos"] = x["pasos"][-12:]
    if estado != "tomada" and resultado:
        from comun import al_diario
        x["en_diario"] = al_diario("Claude", rid, resultado, estado) or x.get("en_diario", False)
    escribir_json(f, e)
    subprocess.Popen([sys.executable, os.path.join(GER, "tablero.py")], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("ANOTADO", rid, estado); return 0


def cerrar_dia():
    subprocess.run([sys.executable, os.path.join(GER, "tablero.py")], stdin=subprocess.DEVNULL, capture_output=True, timeout=300)
    T = leer_json(os.path.join(TORRE, "tablero.json")); mal = []
    if T.get("sin_guardar"): mal.append(f"{len(T['sin_guardar'])} mensaje(s) de Franco sin guardar")
    if T.get("problemas"): mal.append(f"{len(T['problemas'])} alarma(s) activa(s)")
    for t in T.get("trabajando", []):
        if t.get("color") == "rojo": mal.append(f"trabajo sin dueno o trabado: {t['titulo'][:50]} ({t.get('nota','')})")
    sd = [r for r in T.get("recibidas", []) if r.get("sin_dueno")]
    if sd: mal.append(f"{len(sd)} orden(es) sin dueno")
    n = (T.get("arriba", {}).get("git", {}) or {}).get("sin_commit")
    print("CIERRE DEL DIA " + hora())
    print("  cambios sin commit en git: " + str(n) + " (guardar con /orden)")
    for m in mal: print("  FALTA: " + m)
    print("  OK: todo guardado, con dueno y sin alarmas" if not mal else f"  {len(mal)} cosa(s) por cerrar")
    return 1 if mal else 0


def main():
    a = sys.argv[1:] or [""]
    if a[0] == "soy":
        if not YO: print("sin CLAUDE_CODE_SESSION_ID: corre esto desde el chat gerente"); return 1
        escribir_json(os.path.join(TORRE, "gerente.json"), {"sid": YO, "desde": hora()}); print("GERENTE ANOTADO", YO[:8]); return 0
    if a[0] == "estado":
        return subprocess.run([sys.executable, os.path.join(GER, "tablero.py"), "--ver"], stdin=subprocess.DEVNULL).returncode
    if a[0] == "lanzar" and len(a) >= 3:
        op = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else ""
        es = op("--esfuerzo")
        if es and es != "low" and "--pedido-franco" not in a:   # MODELO Y POTENCIA (Franco 2026-12-10): baja salvo pedido de Franco
            print("RECHAZADO: potencia " + es + " sin pedido de Franco. Lanza sin --esfuerzo o agrega --pedido-franco citando su pedido."); return 2
        return lanzar(a[1], a[2], modelo=op("--modelo"), esfuerzo=es)
    if a[0] == "siguiente": return siguiente()
    if a[0] == "cola":
        c = leer_json(COLA); print("tope", c.get("tope", 9999)); [print(" -", e["carpeta"], e["ts"]) for e in c.get("espera", [])]; return 0
    if a[0] == "tope" and len(a) >= 2:
        c = leer_json(COLA); c["tope"] = int(a[1]); c.setdefault("espera", []); escribir_json(COLA, c); print("TOPE", a[1]); return 0
    if a[0] == "guardian": return guardian()
    if a[0] == "resolutor": return resolutor_hilos()
    if a[0] == "respuesta" and len(a) >= 3: return respuesta(a[1], a[2], a[3] if len(a) > 3 else "")
    if a[0] == "guardado" and len(a) >= 7:
        sumar_linea(os.path.join(TORRE, "guardado.jsonl"), {"ts": hora(), "sid": a[1], "msg_ts": a[2], "estado": a[3], "tipo": a[4],
                                                           "texto": limpiar(a[5])[:300], "donde": a[6], "por": YO[:8]})
        print("ANOTADO"); return 0
    if a[0] == "atendida" and len(a) >= 2:
        f = os.path.join(TORRE, "para-gerente.json"); p = leer_json(f)
        p["pendientes"] = [x for x in p.get("pendientes", []) if x.get("id") != a[1]]; escribir_json(f, p)
        fo = os.path.join(TORRE, "ordenes.jsonl"); L = leer_lineas(fo)      # la orden deja de estar "sin dueno": la tomo el gerente
        for o in L:
            if f"{o.get('sid','')[:8]}-{int(o.get('epoch',0))}" == a[1]: o["trabajo"] = "tomada-por-el-gerente"
        with open(fo, "w", encoding="utf8") as h:
            for o in L: h.write(json.dumps(o, ensure_ascii=False) + "\n")
        print("OK"); return 0
    if a[0] == "cerrar-dia": return cerrar_dia()
    print(__doc__); return 0


if __name__ == "__main__":
    sys.exit(main())
