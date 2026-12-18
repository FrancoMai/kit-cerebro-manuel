"""Guarda y repone las lineas que el cerebro agrego (2026-12-11) a skills del kit en ~/.claude/skills.
Uso: py -3 reponer-lineas-kit.py guardar | reponer   (reponer se corre al final de /actualizar)."""
import json, os, sys, re
SK = os.path.expanduser("~/.claude/skills")
DB = os.path.join(os.path.expanduser("~"), "cerebro", "_respaldo-lineas-kit", "lineas.json")
MARCAS = re.compile(r"mejor profesional|magnifica|Copy: 1\)|adversari|agente juez|juez decide", re.I)
def guardar():
    d = {}
    for s in sorted(os.listdir(SK)):
        f = os.path.join(SK, s, "SKILL.md")
        if not os.path.isfile(f): continue
        L = open(f, encoding="utf-8").read().split("\n")
        items = [{"ancla": L[i-1] if i else "", "linea": l} for i, l in enumerate(L) if MARCAS.search(l)]
        if items: d[s] = items
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("GUARDADO", {k: len(v) for k, v in d.items()})
def reponer():
    d = json.load(open(DB, encoding="utf-8")); n = 0
    for s, items in d.items():
        f = os.path.join(SK, s, "SKILL.md")
        if not os.path.isfile(f): print("FALTA SKILL", s); continue
        L = open(f, encoding="utf-8").read().split("\n")
        for it in items:
            if it["linea"] in L: continue
            i = L.index(it["ancla"]) + 1 if it["ancla"] in L else min(len(L), 6)
            L.insert(i, it["linea"]); n += 1
        open(f, "w", encoding="utf-8").write("\n".join(L))
    print("REPUESTAS", n)
{"guardar": guardar, "reponer": reponer}[sys.argv[1]]()
