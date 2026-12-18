"""Candado de oferta v3 (Franco 2026-11-29): una carpeta _staging/oferta-* = UN solo orquestador.
Caso: el trabajador de la oferta del bebe (link 2046...) se compacto, retomo leyendo la carpeta de
OTRA oferta (Biblia en Comic) y la armo encima del chat que si era suyo. Causa raiz: el prompt le
decia "crea _staging/oferta-<slug-del-nombre>" (carpeta elegida TARDE) y al morir el trabajador el
orquestador adivino la ruta. Por eso: la carpeta se fija al arrancar y no se renombra nunca.

Uso:
  tomar <carpeta> [--chat ALIAS] --link "<link o pedido de Franco>"
      Crea DUENO.txt con chat=ALIAS y sesion=<id real del chat>. Ocupada por otro (<72 h) = sale 1.
  --id <page id/slug> en tomar/verificar: CARPETA EQUIVOCADA si la carpeta no lo menciona.
  verificar <carpeta>      sale 0 solo si es tuya (refresca el candado).
  mia                      imprime la(s) carpeta(s) que son tuyas: usar tras compactar, NUNCA adivinar.
  tienda <carpeta> <store_id>   anota la tienda de Impultienda: el hook frena a otros chats en ella.
  liberar <carpeta>        al terminar la oferta.
  ayudante <carpeta> <session_id>   (solo el dueno) suma una sesion de fondo propia (claude --bg --session-id)
      como co-duena: sus agentes escriben sin chocar con el candado (2026-12-02, modelo hibrido).
Identidad: env CEREBRO_DUENO (trabajador claude -p) o CLAUDE_CODE_SESSION_ID (chat). Toda TAREA PROGRAMADA que use el candado o gerente.py lanzar DEBE fijar CEREBRO_DUENO (no tiene sesion; 2026-12-11).
"""
import sys, os, time, argparse, glob

RAIZ = r"~\cerebro\_staging"
VENCE = 72 * 3600


def ruta(c):
    p = c if os.path.isabs(c) else os.path.join(RAIZ, os.path.basename(c.rstrip("/\\")))
    return os.path.join(p, "DUENO.txt")


def leer(f):
    d = {}
    if os.path.exists(f):
        for l in open(f, encoding="utf8"):
            if "=" in l:
                k, v = l.split("=", 1); d[k.strip()] = v.strip()
    return d


def escribir(f, d):
    with open(f, "w", encoding="utf8") as h:
        for k, v in d.items():
            h.write(f"{k}={v}\n")


def vivo(f, d):
    return d and not d.get("liberada") and time.time() - os.path.getmtime(f) < VENCE


def chequeo_id(f, idx):
    """CARPETA EQUIVOCADA (2026-11-29): si la carpeta tiene modelo/brief/estado/ficha y ninguno menciona el id, sale 1."""
    if not idx: return
    p = os.path.dirname(f)
    fs = [os.path.join(p, n) for n in ("modelo.md", "brief-franco.md", "estado.md", "ficha-maestra.md") if os.path.exists(os.path.join(p, n))]
    if fs and not any(idx in open(x, encoding="utf8", errors="ignore").read() for x in fs):
        print(f"CARPETA EQUIVOCADA: {p} no menciona '{idx}'. NO trabajes aca.")
        sys.exit(1)


def duenos(d):
    return {d.get("chat"), d.get("sesion")} | {x for x in d.get("ayudantes", "").split(",") if x}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("accion", choices=["tomar", "verificar", "liberar", "mia", "tienda", "ayudante"])
    a.add_argument("carpeta", nargs="?", default="")
    a.add_argument("store", nargs="?", default="")
    a.add_argument("--chat", default="")
    a.add_argument("--link", default="")
    a.add_argument("--id", default="", help="page id del competidor o slug que DEBE figurar en la carpeta")
    o = a.parse_args()
    sesion = os.environ.get("CEREBRO_DUENO") or os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    yo = {x for x in (o.chat, sesion) if x}

    if o.accion == "mia":
        mias = [os.path.dirname(f) for f in glob.glob(os.path.join(RAIZ, "oferta-*", "DUENO.txt"))
                if vivo(f, leer(f)) and yo & duenos(leer(f))]
        print("\n".join(mias) or "NINGUNA: no tenes candado. No elijas carpeta por fecha: pedi la ruta al chat que te lanzo.")
        sys.exit(0 if mias else 1)

    if not o.carpeta:
        sys.exit("falta <carpeta>")
    f = ruta(o.carpeta); d = leer(f)
    es_mio = bool(yo & duenos(d))
    if o.accion in ("tomar", "verificar"): chequeo_id(f, o.id or d.get("id", ""))

    if o.accion == "tomar":
        if vivo(f, d) and not es_mio:
            print(f"OCUPADA por chat {d.get('chat')} (pedido: {d.get('link','')[:120]}). NO trabajes aca: avisale a Franco en una linea.")
            sys.exit(1)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        escribir(f, {"v": "3", "chat": o.chat or sesion, "sesion": sesion, "link": o.link or d.get("link", ""), "id": o.id or d.get("id", ""),
                     "tiendas": d.get("tiendas", ""), "ayudantes": d.get("ayudantes", ""), "desde": time.strftime("%Y-%m-%d %H:%M")})
        print("TOMADA", os.path.dirname(f)); return
    if o.accion == "verificar":
        if es_mio:
            os.utime(f, None); print("TUYA", d.get("link", "")[:160]); return
        print(f"NO ES TUYA (dueno {d.get('chat','nadie')}). Corre `candado-oferta.py mia` para ver la tuya.")
        sys.exit(1)
    if not es_mio:
        print("NO ES TUYA"); sys.exit(1)
    if o.accion == "tienda":
        ts = {t for t in d.get("tiendas", "").split(",") if t} | {o.store.lower()}
        d["tiendas"] = ",".join(sorted(ts)); escribir(f, d); print("TIENDA ANOTADA", d["tiendas"]); return
    if o.accion == "ayudante":
        if not o.store: sys.exit("falta <session_id>")
        ay = {x for x in d.get("ayudantes", "").split(",") if x} | {o.store}
        d["ayudantes"] = ",".join(sorted(ay)); escribir(f, d); print("AYUDANTE ANOTADO", o.store); return
    if o.accion == "liberar":
        d["liberada"] = time.strftime("%Y-%m-%d %H:%M"); escribir(f, d); print("LIBERADA")


if __name__ == "__main__":
    main()
