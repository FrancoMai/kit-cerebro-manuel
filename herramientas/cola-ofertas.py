"""COLA DE OFERTAS (Franco 2026-12-12). Palabra clave en el chat: "encola".
Cada oferta = un archivo _staging/cola-ofertas/pendientes/<carpeta>.md con el prompt EXACTO de Franco
y 3 lineas de cabecera:  corre=YYYY-MM-DD HH:MM  /  inicio=YYYY-MM-DD  /  ---
Uso:
  py -3 cola-ofertas.py agregar <carpeta> <corre "YYYY-MM-DD HH:MM"> <inicio YYYY-MM-DD> <archivo-prompt>
  py -3 cola-ofertas.py ver
  py -3 cola-ofertas.py correr     (lo llama la tarea Cerebro-Cola-Ofertas cada 20 min)
correr: lanza las vencidas, todas a la vez mientras la PC aguante (capacidad.py) (lanzar-trabajador.ps1, con candado propio),
elige la cuenta con cuenta-del-dia.py (Franco 2026-12-18: TESTEOS GLOBAL tope 10 nuevas/dia; S/O = ESCALA GLOBAL S/O; escalas/replicas = ESCALA Winners) y mueve el archivo a lanzadas/. Todo lo demas
del armado es el de siempre (lanzar-oferta / modelar-oferta)."""
import os, sys, json, shutil, subprocess, datetime
BASE = r"~\cerebro"
COLA = os.path.join(BASE, "_staging", "cola-ofertas")
PEND, HECHAS = os.path.join(COLA, "pendientes"), os.path.join(COLA, "lanzadas")
HERR = r"~\herramientas"
MAX_VIVAS = 10**6  # Franco 2026-12-14: SIN LIMITE FIJO; frena solo la capacidad real de la PC (capacidad.py)
LOG = os.path.join(HERR, "logs", "cola-ofertas.log")
DUENO = "cola-ofertas"

def log(m):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, "a", encoding="utf-8").write(f"{datetime.datetime.now():%Y-%m-%d %H:%M} {m}\n")

def leer(f):
    t = open(f, encoding="utf-8").read()
    cab, _, prompt = t.partition("\n---\n")
    d = dict(l.split("=", 1) for l in cab.splitlines() if "=" in l)
    return d, prompt.strip()

def vivas():
    try:
        out = subprocess.run([r"~\.local\bin\claude.exe", "agents", "--json", "--all"],
                             capture_output=True, text=True, timeout=60).stdout
        return sum(1 for a in json.loads(out or "[]") if str(a.get("name", "")).startswith("trab-oferta")
                   and a.get("state") not in ("done", "stopped", "exited", "failed"))
    except Exception:
        return 0

def agregar(car, corre, inicio, archivo):
    os.makedirs(PEND, exist_ok=True)
    prompt = open(archivo, encoding="utf-8").read().strip()
    car = car if car.startswith("oferta-") else "oferta-" + car
    open(os.path.join(PEND, car + ".md"), "w", encoding="utf-8").write(
        f"corre={corre}\ninicio={inicio}\nauto={'si' if corre == 'auto' else 'no'}\n---\n{prompt}\n")
    if corre == "auto":
        recalcular(inicio)
    print("ENCOLADA", car, "inicio", inicio)
    ver()

HORAS_OFERTA, MARGEN = 6, 2  # armado medido ~4-6 h por oferta; margen para vigia/rechazos

def recalcular(inicio):
    """Hora de arranque automatica: todas las ofertas de ese inicio terminan antes de las 00:00.
    rondas = ceil(n / MAX_VIVAS); arranque = 00:00 del inicio - (rondas*HORAS_OFERTA + MARGEN) h, nunca antes de ahora."""
    fs = [f for f in os.listdir(PEND) if f.endswith(".md") and leer(os.path.join(PEND, f))[0].get("inicio") == inicio]
    rondas = -(-len(fs) // MAX_VIVAS)
    t = datetime.datetime.fromisoformat(inicio) - datetime.timedelta(hours=rondas * HORAS_OFERTA + MARGEN)
    corre = max(t, datetime.datetime.now()).strftime("%Y-%m-%d %H:%M")
    for f in fs:
        r = os.path.join(PEND, f); d, pr = leer(r)
        if d.get("auto", "si") == "si":
            open(r, "w", encoding="utf-8").write(f"corre={corre}\ninicio={inicio}\nauto=si\n---\n{pr}\n")

def ver():
    for f in sorted(os.listdir(PEND)) if os.path.isdir(PEND) else []:
        d, _ = leer(os.path.join(PEND, f)); print(f, d.get("corre"), "inicio", d.get("inicio"))

def correr():
    if not os.path.isdir(PEND):
        return
    ahora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    libres = MAX_VIVAS - vivas()
    for f in sorted(os.listdir(PEND)):
        if libres <= 0:
            break
        from capacidad import hay_lugar
        ok, motivo = hay_lugar()
        if not ok:
            log(f"PC al limite, espero a la proxima vuelta: {motivo}"); break
        ruta = os.path.join(PEND, f)
        d, prompt = leer(ruta)
        if d.get("corre", "9999") > ahora:
            continue
        car, inicio = f[:-3], d["inicio"]
        carpeta = os.path.join(BASE, "_staging", car)
        if os.path.exists(os.path.join(carpeta, "DUENO.txt")) and ("chat=" + DUENO) not in open(os.path.join(carpeta, "DUENO.txt"), encoding="utf-8").read():
            log(f"SALTO {car}: ya tiene dueno (otro chat)"); shutil.move(ruta, os.path.join(PEND, f + ".ocupada")); continue
        env = dict(os.environ, CEREBRO_DUENO=DUENO)
        cta = subprocess.run(["py", "-3", os.path.join(HERR, "cuenta-del-dia.py"), inicio, "--reservar", car],
                             capture_output=True, text=True, env=env).stdout.strip().splitlines()[-1:]
        if not cta or not cta[0].startswith("act_"):
            log(("TOPE 10 TESTEOS GLOBAL (espera al dia siguiente, nunca otra cuenta) " if cta and cta[0].startswith("LLENO") else "ERROR cuenta ") + f"{car}: {cta}"); continue
        os.makedirs(carpeta, exist_ok=True)
        dd = datetime.date.fromisoformat(inicio).strftime("%d/%m/%y")
        pedido = os.path.join(carpeta, "pedido-trabajador.md")
        open(pedido, "w", encoding="utf-8").write(
            f"# Pedido del trabajador (COLA, Franco 2026-12-12)\n\nPROMPT EXACTO DE FRANCO (ejecutarlo tal cual, regla 28):\n\n{prompt}\n\n"
            f"## Lo que fija la cola (manda sobre el prompt solo en esto)\n"
            f"- Campana publicada y PROGRAMADA con inicio {inicio} 00:00 AR ({dd}).\n"
            f"- Cuenta: {cta[0]} (cuenta-del-dia.py, Franco 2026-12-18: TESTEOS GLOBAL max 10 nuevas/dia; S/O = ESCALA GLOBAL S/O; escalas = ESCALA Winners; pagina de esa cuenta, sin instagram_user_id). Todo lo demas del armado igual.\n"
            f"- Nadie te va a responder: decidi solo (regla 12). Termina con VEREDICTO-FINAL en estado.md. Al final meta-vigia de fondo.\n")
        subprocess.run(["py", "-3", os.path.join(HERR, "candado-oferta.py"), "tomar", carpeta, "--chat", DUENO,
                        "--link", "cola-ofertas " + f], env=env)
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                            os.path.join(HERR, "lanzar-trabajador.ps1"), "-Carpeta", carpeta, "-Pedido", pedido,
                            "-Dueno", DUENO], capture_output=True, text=True, env=env, cwd=BASE)
        log(f"LANZADA {car} cuenta {cta[0]} inicio {inicio}: {(r.stdout or r.stderr).strip()[-200:]}")
        if "TRABAJADOR" not in (r.stdout or ""):  # 2026-12-16: si no lanzo (disco, PC, error) queda en pendientes y se reintenta
            log(f"NO LANZO {car}: queda en pendientes para la proxima vuelta"); continue
        os.makedirs(HECHAS, exist_ok=True); shutil.move(ruta, os.path.join(HECHAS, f))
        libres -= 1

if __name__ == "__main__":
    a = sys.argv[1:] or ["ver"]
    {"agregar": lambda: agregar(*a[1:5]), "ver": ver, "correr": correr}[a[0]]()
