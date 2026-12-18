#!/usr/bin/env python3
"""Lista las notas de 02-notas/ y 04-lecciones/ que NO tienen '## Punto clave' (regla del CLAUDE.md).
Solo lee. Uso: py -3 notas-sin-punto-clave.py [--archivo salida.txt]"""
import sys, re
from pathlib import Path
for f in (sys.stdout,):
    try: f.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
C = Path("~/cerebro")
faltan = []
for d in ("02-notas", "04-lecciones"):
    for p in sorted((C / d).glob("*.md")):
        if p.name == "INDEX.md": continue
        t = p.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"(?mi)^##\s+punto clave", t):
            faltan.append("%s/%s" % (d, p.name))
if "--archivo" in sys.argv:
    Path(sys.argv[sys.argv.index("--archivo") + 1]).write_text("\n".join(faltan), encoding="utf-8")
print(len(faltan), "notas sin '## Punto clave'")
for x in faltan[:80]: print(x)
