"""memoria-lotes.py - arma los lotes de lectura para los subagentes (lectura inicial, una sola vez) y
valida/junta las fichas que devuelven.  py -3 memoria-lotes.py armar [KB]  |  py -3 memoria-lotes.py juntar
Tambien: py -3 memoria-lotes.py pendientes  (arma lotes solo con los chats que cambiaron o no tienen ficha)."""
import os, sys, json, re, textwrap, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import MEMORIA, leer_json, escribir_json, hora

EXT, LOT, FIC = (os.path.join(MEMORIA, x) for x in ("extraido", "lotes", "fichas"))
CAMPOS = ("sid", "tema", "area", "resumen", "decisiones", "quedo", "pendientes", "correcciones", "terminado")


def envolver(t, ancho=900):
    out = []
    for l in t.splitlines():
        out += textwrap.wrap(l, ancho, break_long_words=True, replace_whitespace=False) if len(l) > ancho else [l]
    return "\n".join(out)


def armar(kb, solo=None, prefijo="lote"):
    ses = leer_json(os.path.join(MEMORIA, "indice.json")).get("sesiones", {})
    ch = sorted((f for f in ses.values() if f.get("tipo") == "chat" and (solo is None or f["sid"] in solo)), key=lambda f: f.get("inicio", ""))
    os.makedirs(LOT, exist_ok=True)
    lotes, act, tam = [], [], 0
    for f in ch:
        b = f.get("extraido_bytes", 0)
        if act and tam + b > kb * 1024:
            lotes.append(act); act, tam = [], 0
        act.append(f["sid"]); tam += b
    if act: lotes.append(act)
    mapa = {}
    for i, sids in enumerate(lotes, 1):
        n = f"{prefijo}-{i:02d}"
        partes = [f"LOTE {n}: {len(sids)} chats. Las horas estan en UTC (Argentina = UTC-3).",
                  "SIDS: " + " ".join(sids), ""]
        for s in sids:
            partes += ["=" * 100, envolver(open(os.path.join(EXT, s + ".md"), encoding="utf8").read()), ""]
        cuerpo = "\n".join(partes)
        open(os.path.join(LOT, n + ".md"), "w", encoding="utf8").write(cuerpo)
        mapa[n] = {"sids": sids, "lineas": cuerpo.count("\n") + 1, "kb": len(cuerpo.encode("utf8")) // 1024}
    escribir_json(os.path.join(LOT, prefijo + "s.json"), mapa)
    for n, v in mapa.items():
        print(n, len(v["sids"]), "chats", v["lineas"], "lineas", v["kb"], "KB")


def juntar():
    ses = leer_json(os.path.join(MEMORIA, "indice.json")).get("sesiones", {})
    fichas, malas = leer_json(os.path.join(MEMORIA, "fichas.json")).get("fichas", {}), []
    for p in sorted(glob.glob(os.path.join(FIC, "*.jsonl"))):
        for n, l in enumerate(open(p, encoding="utf8", errors="ignore"), 1):
            l = l.strip()
            if not l: continue
            try:
                o = json.loads(l)
                assert o.get("sid") in ses, "sid desconocido"
                for c in CAMPOS: assert c in o, "falta " + c
                o["leida"] = ses[o["sid"]].get("fin", ""); o["lote"] = os.path.basename(p)
                fichas[o["sid"]] = o
            except Exception as e:
                malas.append(f"{os.path.basename(p)}:{n} {e}")
    chats = [s for s, f in ses.items() if f.get("tipo") == "chat"]
    faltan = [s for s in chats if s not in fichas]
    viejas = [s for s in chats if s in fichas and fichas[s].get("leida", "") < ses[s].get("fin", "")]
    escribir_json(os.path.join(MEMORIA, "fichas.json"), {"actualizado": hora(), "fichas": fichas})
    escribir_json(os.path.join(MEMORIA, "fichas-faltan.json"), {"faltan": faltan, "viejas": viejas, "malas": malas})
    print(f"sesiones={len(ses)} chats={len(chats)} con_ficha_IA={len(chats)-len(faltan)} faltan={len(faltan)} desactualizadas={len(viejas)} lineas_malas={len(malas)}")
    for m in malas[:10]: print("  MALA", m)


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "armar": armar(int(sys.argv[2]) if len(sys.argv) > 2 else 130)
    elif a == "juntar": juntar()
    elif a == "pendientes":
        juntar(); p = leer_json(os.path.join(MEMORIA, "fichas-faltan.json"))
        armar(int(sys.argv[2]) if len(sys.argv) > 2 else 130, set(p.get("faltan", []) + p.get("viejas", [])), "resto")
    else: print(__doc__)
