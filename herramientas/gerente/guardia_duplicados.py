"""guardia_duplicados.py - guardia SIN IA contra procesos duplicados (Franco 2026-12-14: hubo 31 globo.py).
Regla: todo proceso de larga vida = instancia unica + guardia (02-notas/ficha-regla-forma-trabajo.md).
Lo corre el vigilante (tarea Cerebro-Gerente-Vigilante, cada 5 min) al empezar cada vuelta; tambien a mano:
    py -3 guardia_duplicados.py            barre y mata duplicados
    py -3 guardia_duplicados.py --seco     solo cuenta y muestra
Que hace: cuenta procesos python/pythonw por script (+ 'servir' si lo lleva). Si hay 2+ copias:
  - scripts UNICOS (servidores, bucles y tareas periodicas, lista abajo): deja 1 y mata el resto.
  - cualquier otro script con la MISMA linea de comando 2+ veces y todas con 30+ min: igual.
  Queda la copia sana: la que escucha un puerto (si es servidor); si no, la mas vieja.
Registra en _staging/torre/duplicados.log; si el mismo script se duplica de nuevo en 24 h, aviso en la torre (avisos.jsonl).
Nunca toca procesos que no sean python (Chrome, node de las sesiones de Claude, etc.)."""
import os, sys, json, time, subprocess

TORRE = r"~\cerebro\_staging\torre"
LOG = os.path.join(TORRE, "duplicados.log")
EST = os.path.join(TORRE, "duplicados-estado.json")
UNICOS = ("torre-servidor.py", "globo.py servir", "telegram-escucha.py", "vigilante.py", "reintentar.py correr",
          "cola-ofertas.py correr", "vigia-rechazos.py", "luca_bot.py", "salud-tareas.py", "autoresolutor.py",
          "guardia-prueba.py")
GENERICO_MIN = 30 * 60
SECO = "--seco" in sys.argv


def procesos():
    ps = ("$l=@{}; Get-NetTCPConnection -State Listen -ErrorAction SilentlyContinue | % { $l[[int]$_.OwningProcess]=1 }; "
          "Get-CimInstance Win32_Process -Filter \"Name='python.exe' or Name='pythonw.exe'\" | % { [pscustomobject]@{"
          "pid=$_.ProcessId; ppid=$_.ParentProcessId; cmd=$_.CommandLine; t=$_.CreationDate.ToString('yyyy-MM-ddTHH:mm:sszzz'); escucha=[bool]$l[[int]$_.ProcessId] } }"
          " | ConvertTo-Json -Compress")
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], capture_output=True, text=True,
                       timeout=60, creationflags=0x08000000 if os.name == "nt" else 0)
    d = json.loads(r.stdout or "[]")
    return [d] if isinstance(d, dict) else d


def clave(cmd):
    """'globo.py servir' / 'vigilante.py' ... a partir de la linea de comando."""
    c = (cmd or "").replace('"', " ").replace("\\", "/")
    partes = c.split()
    for i, p in enumerate(partes):
        if p.lower().endswith(".py"):
            k = os.path.basename(p)
            if i + 1 < len(partes) and partes[i + 1] in ("servir", "correr"):
                k += " " + partes[i + 1]
            return k
    return None


def edad(p):
    from datetime import datetime
    try:
        return time.time() - datetime.fromisoformat(p["t"]).timestamp()
    except Exception:
        return 0


def anotar(t):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {t}\n")


def main():
    P = [p for p in procesos() if p.get("cmd")]
    pids = {p["pid"] for p in P}
    P = [p for p in P if p["ppid"] not in pids]          # un hijo del mismo script (multiprocessing) no es copia
    grupos = {}
    for p in P:
        k = clave(p["cmd"])
        if not k:
            continue
        p["edad"] = edad(p)
        if k in UNICOS:
            grupos.setdefault(("U", k), []).append(p)
        else:
            grupos.setdefault(("G", " ".join(p["cmd"].split()).lower()), []).append(p)
    try:
        est = json.load(open(EST, encoding="utf-8"))
    except Exception:
        est = {}
    total = 0
    for (tipo, k), L in grupos.items():
        if len(L) < 2:
            continue
        if tipo == "G" and min(x["edad"] for x in L) < GENERICO_MIN:
            continue
        L.sort(key=lambda x: (not x.get("escucha"), -x["edad"]))       # primero el que escucha, despues el mas viejo
        queda, sobran = L[0], L[1:]
        nombre = k if tipo == "U" else (clave(k) or k[:60])
        msg = f"{nombre}: {len(L)} copias; queda PID {queda['pid']} ({int(queda['edad']//60)} min" + \
              (", escucha puerto" if queda.get("escucha") else "") + f"); {'mataria' if SECO else 'mato'} " + \
              ", ".join(str(x["pid"]) for x in sobran)
        print(msg)
        if SECO:
            continue
        for x in sobran:
            subprocess.run(["taskkill", "/PID", str(x["pid"]), "/T", "/F"], capture_output=True,
                           creationflags=0x08000000 if os.name == "nt" else 0)
        total += len(sobran)
        anotar(msg)
        h = est.setdefault(nombre, [])
        h[:] = [t for t in h if time.time() - t < 86400] + [time.time()]
        if len(h) >= 2:   # se repite: a la torre
            try:
                subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "aviso.py"), "info",
                                f"Procesos duplicados de {nombre} {len(h)} veces en 24 h (el guardia los mato, quedo 1). "
                                f"Revisar quien lo lanza de mas. Ver _staging/torre/duplicados.log", "--de", "guardia-duplicados"],
                               capture_output=True, timeout=30)
            except Exception:
                pass
    if not SECO:
        json.dump(est, open(EST, "w", encoding="utf-8"))
    print(f"guardia: {len(P)} procesos python, {total} duplicados cerrados")
    return total


if __name__ == "__main__":
    main()
