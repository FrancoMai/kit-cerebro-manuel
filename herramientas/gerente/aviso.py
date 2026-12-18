"""aviso.py - canal de avisos de trabajadores y chats hacia la torre y el gerente (respaldo del mensaje directo).
    py -3 aviso.py <tipo> "<texto>" [--carpeta _staging/oferta-x] [--de nombre]
tipos: info | problema | espera-franco | terminado | para-gerente
Queda en _staging/torre/avisos.jsonl; el vigilante lo lee y la torre lo muestra. 'problema' y 'espera-franco'
salen tambien por Telegram (si la pieza telegram esta prendida).   py -3 aviso.py resolver "<parte del texto>" """
import sys, os, json, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import TORRE, limpiar, sumar_linea, hora, telegram, leer_lineas

a = argparse.ArgumentParser()
a.add_argument("tipo", choices=["info", "problema", "espera-franco", "terminado", "para-gerente", "resolver"])
a.add_argument("texto"); a.add_argument("--carpeta", default=""); a.add_argument("--de", default="")
o = a.parse_args()
f = os.path.join(TORRE, "avisos.jsonl")
if o.tipo == "resolver":
    L = leer_lineas(f); n = 0
    for x in L:
        if o.texto.lower() in x.get("texto", "").lower() and not x.get("resuelto"):
            x["resuelto"] = hora(); n += 1
    with open(f, "w", encoding="utf8") as h:
        for x in L: h.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("RESUELTOS", n); sys.exit(0)
d = {"ts": hora(), "epoch": time.time(), "tipo": o.tipo, "texto": limpiar(o.texto)[:600], "carpeta": o.carpeta,
     "de": o.de or os.path.basename(o.carpeta.rstrip("/\\")), "sid": os.environ.get("CLAUDE_CODE_SESSION_ID", "")}
sumar_linea(f, d)
if o.tipo in ("problema", "espera-franco"):
    telegram(("PROBLEMA" if o.tipo == "problema" else "ESPERA DE VOS") + f" ({d['de']}): {d['texto'][:500]}")
print("AVISO ANOTADO")
