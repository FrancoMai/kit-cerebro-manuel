# reintentar.py (Franco 2026-12-14): "cuando una tarea no se pudo correr por errores, reintentala cada 2 horas
# hasta que salga bien; si se libera antes, antes; cuando sale bien, se para". Sin IA (cero tokens).
# Lo corre la tarea Cerebro-Reintentos cada 15 min:
#   1) DETECTA tareas Cerebro-* (no repetitivas) que fallaron: codigo != OK, errores reales en su registro de hoy
#      (mismo criterio que salud-tareas.py) o el bot de Luca frenado por Meta ("FRENO de Meta" en su reporte).
#   2) REINTENTA cada una con schtasks /run: si Meta esta en enfriamiento, espera a que termine (antes que 2 h);
#      si no, cada 2 h. Sale bien = codigo OK, sin errores nuevos en su registro (y el bot sin FRENO) -> se borra
#      de la lista y queda anotada como resuelta. Nunca la vuelve a tirar salvo una falla NUEVA posterior.
#   3) TORRE: si la foto de campanas (campanas.json) tiene mas de 2 h y Meta no frena, la rearma (solo lectura).
#   py -3 reintentar.py correr | estado
import datetime, importlib.util, json, os, re, subprocess, sys, time

H = r"~\herramientas"; L = os.path.join(H, "logs")
EST = os.path.join(L, "reintentos.json"); LOG = os.path.join(L, "reintentos.log")
FRIO = os.path.join(L, "meta-ads-enfriamiento.json")
BOT = os.path.join(L, "bot-luca-ultimo.md")
TORRE_JSON = r"~\cerebro\_staging\torre\campanas.json"
CADA = 2 * 3600
TAREA_BOT = "Cerebro-Escala-Presupuesto"
NO_TOCAR = {"Cerebro-Reintentos"}
# 2026-12-14 (fuga de tokens): las tareas que corren con Claude se reintentan UNA sola vez por dia, y nunca si ya
# dejaron su artefacto de hoy (el 14/12 el robot A/B corrio 2 veces completo = 22 sesiones por una linea de error).
TOPE_IA = 1
TAREAS_IA = {"Cerebro-Upsells-AB", "Cerebro-Markets-Auto", "Cerebro-Markets-Auto-Tarde", "Cerebro-Atencion-Diaria",
             "Cerebro-Contracargos-Diario", "Cerebro-Contracargos-Semanal", "Cerebro-Clarity-Diario", "Cerebro-Analista-Anuncios",
             "Cerebro-Jardin-Semanal", "Cerebro-Ampliacion-Idioma", "Cerebro-Renovacion-Diaria", "Cerebro-Aprendizaje-Diario",
             "Cerebro-Congruencia-Diaria", "Cerebro-Auditor-Diario", "Cerebro-Historico", "Cerebro-Tablero-Mejora"}
ARTEFACTO_HOY = {"Cerebro-Upsells-AB": r"~\cerebro\_staging\upsells-ab\{hoy}.md"}  # ademas se saltean las que ya se repiten solas (intervalo de repeticion)

spec = importlib.util.spec_from_file_location("salud", os.path.join(H, "salud-tareas.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)


def log(m):
    open(LOG, "a", encoding="utf-8").write(time.strftime("%Y-%m-%d %H:%M:%S ") + m + "\n")


def leer():
    try:
        return json.load(open(EST, encoding="utf-8"))
    except (OSError, ValueError):
        return {"pendientes": {}, "resueltas": {}}


def guardar(e):
    json.dump(e, open(EST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def frio_hasta():
    try:
        h = float(json.load(open(FRIO, encoding="utf-8")).get("hasta", 0))
        if h > 1e11: h /= 1000
        return h if h > time.time() else 0
    except (OSError, ValueError, TypeError):
        return 0


def tareas():
    ps = ("Get-ScheduledTask | ? {$_.TaskName -like 'Cerebro*' -and $_.State -ne 'Disabled'} | % { $i=$_|Get-ScheduledTaskInfo;"
          " [pscustomobject]@{n=$_.TaskName;s=[string]$_.State;r=$i.LastTaskResult;"
          " rep=(($_.Triggers | % {$_.Repetition.Interval}) -join '');"
          " last=$(if($i.LastRunTime){$i.LastRunTime.ToString('yyyy-MM-dd HH:mm:ss')}else{''})} } | ConvertTo-Json")
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8", errors="replace")
    j = json.loads(r.stdout) if r.stdout.strip() else []
    return {t["n"]: t for t in (j if isinstance(j, list) else [j])}


def errores(lineas):
    fuera = S.titulos_de_limite_conocido(lineas)
    return [l.strip()[:160] for i, l in enumerate(lineas) if i not in fuera and S.REAL.search(l)
            and not any(re.search(p, l) for p in S.RUIDO)]


def tamano(n):
    f = S.LOGS.get(n)
    return os.path.getsize(os.path.join(L, f)) if f and os.path.exists(os.path.join(L, f)) else 0


def nuevo_del_log(n, desde):
    f = S.LOGS.get(n)
    if not f or not os.path.exists(os.path.join(L, f)): return []
    with open(os.path.join(L, f), "rb") as fh:
        fh.seek(desde); return fh.read().decode("utf-8", "replace").splitlines()


def bot_frenado():
    try:
        return "FRENO de Meta" in open(BOT, encoding="utf-8").read()
    except OSError:
        return False


def cuenta_deshabilitada():
    # reparador 2026-12-17: cuenta de Meta deshabilitada (error 200/2490592) no se arregla repitiendo, y el bot mueve plata
    try:
        return "200/2490592" in open(BOT, encoding="utf-8").read()
    except OSError:
        return False


def falla_de(n, t):
    m = []
    if t["r"] not in S.CODIGO_OK: m.append(f"codigo {t['r']}")
    f = S.LOGS.get(n)
    if f: m += errores(S.parte_de_hoy(os.path.join(L, f)))[:2]
    if n == TAREA_BOT and bot_frenado(): m.append("bot frenado por Meta")
    return "; ".join(m)


def correr():
    e = leer(); ts = tareas(); ahora = time.time(); hoy = datetime.date.today().isoformat()
    # 1) detectar fallas nuevas (corrida de hoy, posterior a la ultima vez que se resolvio)
    for n, t in ts.items():
        if n in NO_TOCAR or t.get("rep") or n in e["pendientes"] or t["s"] == "Running": continue
        if not t["last"].startswith(hoy): continue
        if e["resueltas"].get(n, "") >= t["last"]: continue
        motivo = falla_de(n, t)
        if motivo:
            e["pendientes"][n] = {"motivo": motivo, "desde": time.strftime("%Y-%m-%d %H:%M"), "intentos": 0,
                                  "proximo": ahora, "corriendo": False}
            log(f"ALTA {n}: {motivo}")
    # 2) evaluar y reintentar
    frio = frio_hasta()
    for n, p in list(e["pendientes"].items()):
        t = ts.get(n)
        if not t: del e["pendientes"][n]; log(f"BAJA {n}: la tarea ya no existe"); continue
        if p["corriendo"]:
            if t["s"] == "Running": continue
            malos = errores(nuevo_del_log(n, p.get("offset", 0)))
            if t["r"] in S.CODIGO_OK and not malos and not (n == TAREA_BOT and bot_frenado()):
                del e["pendientes"][n]; e["resueltas"][n] = time.strftime("%Y-%m-%d %H:%M:%S")
                log(f"OK {n}: salio bien en el intento {p['intentos']} -> se para")
                continue
            p["corriendo"] = False; p["motivo"] = "; ".join(([f"codigo {t['r']}"] if t["r"] not in S.CODIGO_OK else []) + malos[:2]
                                                         + (["bot frenado por Meta"] if n == TAREA_BOT and bot_frenado() else []))
            p["proximo"] = ahora + CADA
            log(f"FALLO {n} intento {p['intentos']}: {p['motivo']}")
        if n == TAREA_BOT and cuenta_deshabilitada():
            del e["pendientes"][n]; e["resueltas"][n] = time.strftime("%Y-%m-%d %H:%M:%S")
            log(f"TOPE {n}: cuenta de Meta deshabilitada -> no se repite, corre en su horario de la madrugada")
            continue
        if ahora < p["proximo"]: continue
        if n in TAREAS_IA:
            art = ARTEFACTO_HOY.get(n, "").format(hoy=datetime.date.today().isoformat())
            if (art and os.path.exists(art)) or p["intentos"] >= TOPE_IA:
                del e["pendientes"][n]; e["resueltas"][n] = time.strftime("%Y-%m-%d %H:%M:%S")
                log(f"TOPE {n}: tarea con Claude, {'ya dejo su artefacto de hoy' if art and os.path.exists(art) else 'ya tuvo su reintento del dia'} -> no se repite")
                continue
        if frio:
            p["proximo"] = frio + 60; continue  # Meta frena: se espera a que libere (antes que 2 h si libera antes)
        p.update(offset=tamano(n), intentos=p["intentos"] + 1, corriendo=True, ultimo=time.strftime("%Y-%m-%d %H:%M"))
        r = subprocess.run(["schtasks", "/run", "/tn", n], capture_output=True, text=True, encoding="utf-8", errors="replace")
        log(f"REINTENTO {n} #{p['intentos']}: {(r.stdout + r.stderr).strip()[:120]}")
        if r.returncode != 0: p.update(corriendo=False, proximo=ahora + CADA)
    guardar(e)
    # 3) foto de la torre
    if not frio and (not os.path.exists(TORRE_JSON) or ahora - os.path.getmtime(TORRE_JSON) > CADA):
        r = subprocess.run([sys.executable, os.path.join(H, "gerente", "auditoria_campanas.py")], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=900)
        log(f"TORRE foto {'OK' if r.returncode == 0 else 'fallo: ' + (r.stdout + r.stderr).strip()[-120:]}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "estado":
        print(json.dumps(leer(), ensure_ascii=False, indent=1))
    else:
        correr()
