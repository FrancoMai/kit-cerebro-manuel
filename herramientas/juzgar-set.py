#!/usr/bin/env python3
"""juzgar-set.py <carpeta-resultados> <salida.json> - juez aparte (sonnet) del set de evaluacion (MEJORA COMPROBADA, Franco 2026-12-12).
Puntua cada tNN.md 0-10 contra su criterio y junta tokens/segundos de metricas.jsonl.
juzgar-set.py --tabla antes.json despues.json  -> tabla por tarea antes/despues (calidad, tokens, segundos)."""
import json, os, re, subprocess, sys

CLAUDE = r"~\.local\bin\claude.exe"


def juzgar(txt):
    p = ("Sos juez de un set de evaluacion. Abajo va una tarea con su CRITERIO y la SALIDA de un agente. "
         "Puntua de 0 a 10 cuanto cumple la salida el criterio (10 = todo; resta por cada punto del criterio que falte o contradiga). "
         'Responde SOLO una linea JSON: {"puntaje": <0-10>, "motivo": "<max 25 palabras>"}\n\n' + txt[:30000])
    r = subprocess.run([CLAUDE, "-p", p, "--model", "sonnet", "--effort", "low", "--permission-mode", "plan", "--disallowedTools", "Bash,Edit,Write,Agent,Skill"],
                       capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=os.path.expanduser("~"))
    m = re.search(r"\{.*\}", r.stdout, re.S)
    try: return json.loads(m.group(0))
    except Exception: return {"puntaje": None, "motivo": "juez sin JSON: " + r.stdout[:120]}


def main(a):
    if a[:1] == ["--tabla"]:
        A, D = json.load(open(a[1], encoding="utf-8")), json.load(open(a[2], encoding="utf-8"))
        print("| tarea | calidad antes | calidad despues | tokens antes | tokens despues | seg antes | seg despues |\n|---|---|---|---|---|---|---|")
        for t in sorted(set(A) | set(D)):
            x, y = A.get(t, {}), D.get(t, {})
            print(f"| {t} | {x.get('puntaje')} | {y.get('puntaje')} | {x.get('tokens')} | {y.get('tokens')} | {x.get('segundos')} | {y.get('segundos')} |")
        return
    d, out = a[0], a[1]
    met = {}
    mf = os.path.join(d, "metricas.jsonl")
    if os.path.exists(mf):
        for l in open(mf, encoding="utf-8"):
            j = json.loads(l); met[j["tarea"]] = j
    res = {}
    for f in sorted(os.listdir(d)):
        if re.match(r"t\d\d\.md$", f):
            t = f[:3]; j = juzgar(open(os.path.join(d, f), encoding="utf-8").read())
            res[t] = {**j, "tokens": met.get(t, {}).get("tokens"), "segundos": met.get(t, {}).get("segundos")}
            print(t, res[t])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
