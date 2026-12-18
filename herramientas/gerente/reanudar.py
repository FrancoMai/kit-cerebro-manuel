"""reanudar.py - retoma chats y trabajadores donde quedaron, con el MISMO mecanismo de la torre (/api/enviar). Franco 2026-12-14.
Lo usa el RESOLUTOR cuando Franco toca "Ya lo solucione" en una tarjeta agrupada de la torre.
    py -3 reanudar.py --mensaje "<texto>" [--sid <sid>]... [--carpeta <oferta-x>]... [--pid <p-xxx>]...
Por cada carpeta: trabajador quieto -> lanzar-trabajador.ps1 -Retomar (misma memoria); si esta trabajando -> buzon.
Por cada sid: chat cerrado -> claude --resume (misma memoria); abierto -> buzon. Cada pid se cierra con pendiente.py."""
import argparse, json, os, subprocess, sys, urllib.request

ap = argparse.ArgumentParser()
ap.add_argument("--mensaje", required=True)
ap.add_argument("--sid", action="append", default=[])
ap.add_argument("--carpeta", action="append", default=[])
ap.add_argument("--pid", action="append", default=[])
ap.add_argument("--sobre", default="Franco lo soluciono desde la torre")
ap.add_argument("--grupo", default="", help="clave de la tarjeta agrupada: toma los afectados de la torre (1 retomada por oferta, sin duplicar)")
ap.add_argument("--probar", action="store_true", help="solo muestra a quien retomaria, sin enviar")
a = ap.parse_args()
LOG = r"~\cerebro\_staging\torre\reanudaciones.log"
import time
def log(t):
    with open(LOG, "a", encoding="utf-8") as h:
        h.write(time.strftime("%Y-%m-%d %H:%M:%S") + " | " + t + "\n")
respaldo = {}   # carpeta -> sid del chat que la reporto (si el trabajador no se puede retomar)
if a.grupo:
    g = json.load(urllib.request.urlopen("http://127.0.0.1:8787/api/app/grupos", timeout=60))["grupos"]
    g = next((x for x in g if x["clave"] == a.grupo), None)
    if not g:
        print("ese grupo ya no esta abierto"); log(f"grupo {a.grupo}: ya no estaba abierto"); sys.exit(0)
    for x in g["afectados"]:
        if x.get("carpeta"):
            a.carpeta.append(x["carpeta"])
            if x.get("sid"): respaldo.setdefault(x["carpeta"], x["sid"])
        elif x.get("sid"):
            a.sid.append(x["sid"])          # chat sin oferta propia: se retoma el chat
        if x.get("pid"): a.pid.append(x["pid"])
    log(f"grupo {a.grupo}: {len(set(a.carpeta))} ofertas, {len(set(a.sid))} chats sueltos, {len(set(a.pid))} pendientes")


def enviar(d):
    r = urllib.request.Request("http://127.0.0.1:8787/api/enviar", data=json.dumps(d).encode(), method="POST",
                               headers={"Content-Type": "application/json", "X-Torre": "1"})
    try:
        return json.load(urllib.request.urlopen(r, timeout=30))
    except Exception as e:
        return {"error": str(e)[:200]}


hechos = []
if a.probar:
    print("PROBAR (no envia):", sorted(set(a.carpeta)), sorted(set(a.sid))); sys.exit(0)
for c in dict.fromkeys(a.carpeta):
    r = enviar({"carpeta": c, "texto": a.mensaje, "sobre": a.sobre})
    if r.get("error") and respaldo.get(c):    # sin trabajador para retomar: se retoma el chat que la reporto
        r = enviar({"sid": respaldo[c], "texto": a.mensaje, "sobre": a.sobre}); r["via"] = "chat " + respaldo[c][:8]
    hechos.append(("carpeta", c, r))
for s_ in dict.fromkeys(a.sid):
    hechos.append(("sid", s_, enviar({"sid": s_, "texto": a.mensaje, "sobre": a.sobre})))
for p in dict.fromkeys(a.pid):
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pendiente.py"), "cerrar", "--id", p, "--como", "Franco lo soluciono; retomado desde la torre"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for t, x, r in hechos:
    linea = f"{t} {x}: {r.get('modo') or 'ERROR ' + str(r.get('error'))}{' via ' + r['via'] if r.get('via') else ''} - {r.get('aviso', '')}"
    print(linea); log(linea)
