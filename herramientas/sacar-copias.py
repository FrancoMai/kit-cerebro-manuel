#!/usr/bin/env python3
"""sacar-copias.py [--aplicar] [--respaldo DIR] [--solo patron] - UNA REGLA UN LUGAR (Franco 2026-12-12).
En skills/agentes/rutinas, cada linea de REGLA (umbral, numero, prohibicion) que ya vive en una ficha se reemplaza por
"(regla en ficha-regla-<tema>)". El molde queda con el procedimiento. Lo que NO esta en ninguna ficha se deja y se lista
(para pasarlo por auditor-aprendizajes y agregarlo a su ficha antes de quitarlo: nunca se pierde).
NO-PERDIDA por archivo: despues de escribir, cada linea quitada se vuelve a buscar en las fichas; si alguna no esta, se
restaura el archivo del respaldo. Sin --aplicar solo informa. Tambien lo usa hook-candado-reglas.py (funcion en_ficha)."""
import glob, os, re, shutil, sys, json

H = os.path.expanduser("~")
NOTAS = os.path.join(H, "cerebro", "02-notas")
MOLDES = [os.path.join(H, "cerebro", ".claude", "skills", "*", "SKILL.md"), os.path.join(H, "cerebro", ".claude", "agents", "*.md"),
          os.path.join(H, ".claude", "skills", "*", "SKILL.md"), os.path.join(H, "herramientas", "rutinas", "*.md")]
REGLA = re.compile(r"(\d|nunca|prohibid|siempre|exactamente|jamas|minimo|maximo|tope|>=|<=|USD|%)", re.I)
VACIAS = set("de la el los las y o a en un una con por para que se del al es no lo su sus sin mas ya cada solo".split())


def palabras(t):
    return [w for w in re.findall(r"[a-z0-9]+(?:[.,][0-9]+)?", t.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").replace("ñ", "n")) if w not in VACIAS]


def fichas():
    out = {}
    for f in glob.glob(os.path.join(NOTAS, "ficha-regla-*.md")):
        t = os.path.basename(f)[12:-3]
        cuerpo = open(f, encoding="utf-8").read()
        out[t] = [set(palabras(l)) for l in cuerpo.splitlines() if len(l) > 20]
    return out


def en_ficha(linea, F=None, umbral=0.8):
    """Tema de la ficha que contiene la linea (>=90% de sus palabras con contenido en UNA linea de la ficha, numeros todos), o None."""
    F = F or fichas()
    p = palabras(linea)
    if len(p) < 6: return None
    nums = {w for w in p if re.search(r"\d", w)}
    for t, lineas in F.items():
        for s in lineas:
            if nums <= s and sum(w in s for w in p) / len(p) >= umbral:
                return t
    return None


def es_regla(l):
    s = l.strip()
    cuerpo = re.sub(r"^(?:[-*]\s+|\d+[.)]\s+)", "", s).lstrip("*")
    if not cuerpo or cuerpo[0].islower() or cuerpo[0] in "`(" or not s.rstrip("*").endswith((".", ")", "]]")):
        return False  # fragmento de oracion partida o paso con comando: no es una regla completa (no-perdida)
    return len(s) > 40 and REGLA.search(s) and not s.startswith(("#", "|", "```", "---", "name:", "description:", "tools:", "model:", "(regla en ficha"))


def temas_de(f):
    """Temas de ficha que hook-ficha-inyectar le inyecta a este molde (ficha-agentes.json / ficha-skills.json)."""
    n = os.path.basename(os.path.dirname(f)) if f.endswith("SKILL.md") else os.path.basename(f)[:-3]
    mp = "ficha-skills.json" if f.endswith("SKILL.md") else "ficha-agentes.json"
    try: return json.load(open(os.path.join(H, "herramientas", mp), encoding="utf-8")).get(n, "").split()
    except Exception: return []


def procesar(f, F, aplicar, resp):
    txt = open(f, encoding="utf-8-sig").read()
    L = txt.splitlines(keepends=True)
    quitadas, fuera, enfm = [], [], False
    for i, l in enumerate(L):
        if i == 0 and l.strip() == "---": enfm = True; continue
        if enfm:
            if l.strip() == "---": enfm = False
            continue
        if not es_regla(l): continue
        t = en_ficha(l, F)
        if t and t not in temas_de(f):
            fuera.append("(ficha no inyectada a este molde) " + l.strip()[:140]); continue  # no-perdida: el hook no le lleva esa ficha
        if t:
            ind = re.match(r"\s*(?:[-*]\s+|\d+[.)]\s+)?", l).group(0)
            quitadas.append((l, t)); L[i] = f"{ind}(regla en ficha-regla-{t})\n"
        else:
            fuera.append(l.strip()[:160])
    if aplicar and quitadas:
        os.makedirs(resp, exist_ok=True)
        dst = os.path.join(resp, re.sub(r"[\\/:]", "_", f))
        if not os.path.exists(dst): shutil.copy2(f, dst)
        open(f, "w", encoding="utf-8").write("".join(L))
        F2 = fichas()  # no-perdida: re-chequeo contra fichas recien leidas
        if any(en_ficha(l, F2) != t for l, t in quitadas):
            shutil.copy2(dst, f); return {"archivo": f, "estado": "REVERTIDO no-perdida", "quitadas": len(quitadas)}
    return {"archivo": f, "estado": "aplicado" if aplicar and quitadas else "informe", "quitadas": len(quitadas),
            "detalle": [f"{t}: {l.strip()[:120]}" for l, t in quitadas], "no_en_ficha": fuera}


def main(a):
    aplicar = "--aplicar" in a
    resp = a[a.index("--respaldo") + 1] if "--respaldo" in a else os.path.join(H, "cerebro", "_staging", "medicion-cerebro", "respaldo-moldes")
    solo = a[a.index("--solo") + 1] if "--solo" in a else ""
    F = fichas(); res = []
    for pat in MOLDES:
        for f in sorted(glob.glob(pat)):
            if solo and solo not in f: continue
            res.append(procesar(f, F, aplicar, resp))
    tot = sum(r["quitadas"] for r in res); nf = sum(len(r.get("no_en_ficha", [])) for r in res)
    for r in res:
        if r["quitadas"]: print(f"{r['estado']:22s} {r['quitadas']:3d} {r['archivo']}")
    print(f"TOTAL lineas en ficha quitadas={tot} | lineas de regla que NO estan en ficha (se quedan)={nf}")
    json.dump(res, open(os.path.join(H, "herramientas", "logs", "sacar-copias-ultimo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
