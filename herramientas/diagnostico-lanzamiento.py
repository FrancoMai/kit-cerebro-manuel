#!/usr/bin/env python3
"""Autodiagnostico de un lanzamiento: lee el archivo de estado (checklist con [x]/[ ]) y dice que falta."""
import re, sys
secs, cur = {}, None
for l in open(sys.argv[1], encoding="utf8"):
    if l.startswith("## "): cur = l[3:].strip(); secs[cur] = []
    m = re.match(r"- \[( |x)\] (.*)", l.strip())
    if m and cur: secs[cur].append((m[1] == "x", m[2]))
done = sum(d for s in secs.values() for d, _ in s); total = sum(len(s) for s in secs.values())
duras = [(k, t) for k, s in secs.items() for d, t in s if not d and "(DURA)" in t]
for k, s in secs.items():
    print(f"\n{k}  {sum(d for d, _ in s)}/{len(s)}")
    for d, t in s:
        if not d: print("   FALTA:", t)
print(f"\nTOTAL {done}/{total}")
print("VEREDICTO:", "LISTO PARA QUE EL DUENO PRENDA" if not duras else f"NO PRENDER: {len(duras)} compuertas duras pendientes")
