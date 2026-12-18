#!/usr/bin/env python3
"""validar-ficha.py: detecta cifras viejas de lanzamiento (1-1-5, 25 USD, 5 anuncios) en skill y agentes de lanzamiento.
Manda 02-notas/ficha-lanzamiento-vigente.md. Exit 1 si hay contradiccion sin referencia a la ficha."""
import glob, re, sys
B = "~/"
files = [B + ".claude/skills/lanzar-oferta/SKILL.md"] + glob.glob(B + "cerebro/.claude/agents/*.md")
pat = re.compile(r"1-1-5|25 USD por campa|5 anuncios|5 videos", re.I)
mal = 0
for f in files:
    for i, l in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
        if pat.search(l) and "ficha" not in l.lower() and "antes 5" not in l and "Nuggets" not in l and "LUCA" not in l:
            print("%s:%d: %s" % (f.split("/")[-1], i, l.strip()[:110])); mal += 1
print("contradicciones:", mal)
sys.exit(1 if mal else 0)
