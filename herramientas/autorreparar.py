# AUTORREPARACION (Franco 2026-12-12: "cuando se traba algo no esperes a que te rescate, solucionalo vos").
# Reemplaza los avisos URGENTE de lanzar-trabajador.ps1 y fichas-continuar.ps1.
# Diagnostica, prueba otra via con tope, y solo deja una linea para el resumen 06:00 (telegram.encolar).
# Lo que no se pudo queda en logs/autorreparacion-pendiente.jsonl: salud-tareas.py lo suma y el reparador 04:00 lo toma (regla 75).
# URGENTE solo si: tope + via alternativa agotados Y --plata (hay plata en juego).
#
#   py -3 autorreparar.py candado <carpeta> --dueno <id> [--pedido <archivo>] [--espera 30] [--intentos 3] [--plata]
#       sale 0 e imprime  MISMA <abs>            -> candado recuperado en la misma carpeta
#                         OTRA <abs> <pedido>    -> carpeta alternativa propia (solo carpetas que NO son oferta-*)
#                         OTRO-CHAT <abs>        -> una oferta la esta haciendo otro chat vivo: no se duplica (no es falla)
#       sale 2 = no se pudo (queda pendiente para el reparador)
#   py -3 autorreparar.py informe --tarea X --detalle "..." [--resuelto] [--plata]
import argparse, json, os, shutil, subprocess, sys, time

H = r"~\herramientas"
L = os.path.join(H, "logs")
CAND = os.path.join(H, "candado-oferta.py")
sys.path.insert(0, H)


def hoy():
    try:
        return subprocess.run([sys.executable, os.path.join(H, "hoy.py")], capture_output=True, text=True).stdout.strip()
    except Exception:
        return time.strftime("%Y-%m-%d")


def registrar(tarea, detalle, resuelto, plata=False):
    os.makedirs(L, exist_ok=True)
    estado = "AUTORREPARADO" if resuelto else "NO RESUELTO"
    with open(os.path.join(L, "autorreparacion.md"), "a", encoding="utf-8") as f:
        f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} {tarea}: {detalle} -> {estado}\n")
    if not resuelto:
        with open(os.path.join(L, "autorreparacion-pendiente.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"fecha": hoy(), "tarea": tarea, "detalle": detalle}, ensure_ascii=False) + "\n")
    try:
        import telegram
        pre = "URGENTE " if (not resuelto and plata) else ""
        telegram.encolar(f"{pre}{estado} {tarea}: {detalle}"[:400])
    except Exception:
        pass


def candado(cmd, carpeta, dueno):
    env = dict(os.environ, CEREBRO_DUENO=dueno)
    r = subprocess.run([sys.executable, CAND, cmd, carpeta], capture_output=True, text=True, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()


def leer_dueno(abs_):
    d = {}
    f = os.path.join(abs_, "DUENO.txt")
    if os.path.exists(f):
        for l in open(f, encoding="utf-8"):
            if "=" in l:
                k, v = l.split("=", 1); d[k.strip()] = v.strip()
    return d


def main():
    a = argparse.ArgumentParser()
    a.add_argument("accion", choices=["candado", "informe"])
    a.add_argument("carpeta", nargs="?", default="")
    a.add_argument("--dueno", default="")
    a.add_argument("--pedido", default="")
    a.add_argument("--tarea", default="")
    a.add_argument("--detalle", default="")
    a.add_argument("--espera", type=int, default=30)
    a.add_argument("--intentos", type=int, default=3)
    a.add_argument("--resuelto", action="store_true")
    a.add_argument("--plata", action="store_true")
    o = a.parse_args()

    if o.accion == "informe":
        registrar(o.tarea or "tarea", o.detalle, o.resuelto, o.plata); return

    abs_ = os.path.abspath(o.carpeta)
    tarea = o.tarea or os.path.basename(abs_)
    dueno = o.dueno or os.environ.get("CEREBRO_DUENO") or "tarea-" + os.path.basename(abs_)
    d = leer_dueno(abs_)
    causa = f"candado de {d.get('chat', 'nadie')}" + (" (liberado)" if d.get("liberada") else "")
    # 1) candado vencido, liberado o sin dueno: tomarlo con dueno propio
    for i in range(max(1, o.intentos)):
        rc, out = candado("tomar", abs_, dueno)
        if rc == 0 and candado("verificar", abs_, dueno)[0] == 0:
            registrar(tarea, f"NO ES TU CANDADO ({causa}) -> candado propio en la misma carpeta (intento {i + 1})", True)
            print("MISMA", abs_); return
        if i < o.intentos - 1:
            time.sleep(o.espera)  # 2) otro chat lo tiene: esperar y reintentar con tope
    # 3) via alternativa
    if os.path.basename(abs_).startswith("oferta-"):
        # 1 oferta = 1 chat: si otro chat vivo la tiene, la esta haciendo el; lanzar otro duplicaria Meta/Impultienda.
        registrar(tarea, f"oferta tomada por otro chat vivo ({causa}): no se duplica, sigue ese chat", True)
        print("OTRO-CHAT", abs_); return
    alt = abs_ + "-auto-" + time.strftime("%H%M")
    os.makedirs(alt, exist_ok=True)
    ped = ""
    if o.pedido and os.path.exists(o.pedido):
        ped = os.path.join(alt, os.path.basename(o.pedido)); shutil.copy2(o.pedido, ped)
    rc, out = candado("tomar", alt, dueno)
    if rc == 0 and candado("verificar", alt, dueno)[0] == 0:
        registrar(tarea, f"NO ES TU CANDADO ({causa}), {o.intentos} intentos -> carpeta propia {os.path.basename(alt)}", True)
        print("OTRA", alt, ped); return
    registrar(tarea, f"NO ES TU CANDADO ({causa}); via alternativa fallo: {out[:120]}", False, o.plata)
    print("NO-RESUELTO"); sys.exit(2)


if __name__ == "__main__":
    main()
