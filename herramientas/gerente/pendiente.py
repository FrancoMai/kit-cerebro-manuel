"""pendiente.py - Torre v3 (Franco 2026-12-10). Pendientes de Franco que deja cada chat, con contexto.
  py -3 pendiente.py alta --sid <session_id> --que "..." --donde "..." --franco "..." --recomendacion "..."
  py -3 pendiente.py cerrar --sid <session_id> [--id <pid>] [--como "..."]
  py -3 pendiente.py listar
Se cierra SOLO cuando el chat lo resuelve (no hay boton "ya lo hice"). Nunca se borra: queda con estado=cerrado."""
import sys, os, json, time, argparse, hashlib, datetime

TORRE = r"~\cerebro\_staging\torre"
PEND = os.path.join(TORRE, "pendientes-chats.json")
CHATS = os.path.join(TORRE, "chats.json")


def leer(r, d):
    try:
        with open(r, encoding="utf-8") as h:
            return json.load(h)
    except Exception:
        return d


def escribir(r, dato):
    tmp = r + ".tmp%d" % os.getpid()
    try:
        with open(tmp, "w", encoding="utf-8") as h:
            json.dump(dato, h, ensure_ascii=False, indent=1)
        os.replace(tmp, r)
    except Exception:
        try: os.remove(tmp)
        except OSError: pass
        raise


def hora():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime("%Y-%m-%d %H:%M")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("accion", choices=["alta", "cerrar", "listar"])
    a.add_argument("--sid", default=os.environ.get("CLAUDE_CODE_SESSION_ID", ""))
    for k in ("que", "donde", "franco", "recomendacion", "id", "como"):
        a.add_argument("--" + k, default="")
    x = a.parse_args()
    P = leer(PEND, {"pendientes": []})
    L = P.setdefault("pendientes", [])
    if x.accion == "listar":
        for p in L:
            if p.get("estado") == "abierto":
                print(p["id"], p.get("sid", "")[:8], "|", p.get("que", ""))
        return
    if x.accion == "alta":
        if not x.que or not x.franco:
            print("Falta --que o --franco"); sys.exit(1)
        tit = (leer(CHATS, {}).get(x.sid) or {}).get("titulo", "")
        pid = "p-" + hashlib.sha1((x.sid + x.que + str(time.time())).encode()).hexdigest()[:8]
        # un solo pendiente abierto por chat: el nuevo reemplaza al anterior (el viejo queda cerrado, no se borra)
        tema = " ".join(x.que.lower().split())[:60]
        for p in L:   # 13/12: el mismo tema desde otra sesion (trabajador retomado) se duplicaba en la torre
            if p.get("estado") == "abierto" and ((p.get("sid") == x.sid and x.sid) or " ".join(str(p.get("que", "")).lower().split())[:60] == tema):
                p.update(estado="cerrado", cerrado=hora(), como="reemplazado por " + pid)
        L.append({"id": pid, "sid": x.sid, "chat": tit, "estado": "abierto", "creado": hora(), "epoch": time.time(),
                  "que": x.que, "donde": x.donde, "franco": x.franco, "recomendacion": x.recomendacion or x.franco})
        escribir(PEND, P)
        print("PENDIENTE ALTA", pid)
        return
    n = 0
    for p in L:
        if p.get("estado") != "abierto":
            continue
        if (x.id and p["id"] == x.id) or (not x.id and x.sid and p.get("sid") == x.sid):
            p.update(estado="cerrado", cerrado=hora(), como=x.como or "resuelto en el chat")
            n += 1
    escribir(PEND, P)
    print("CERRADOS", n)


main()
