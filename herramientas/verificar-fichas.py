#!/usr/bin/env python3
"""verificar-fichas.py - prueba de NO-PERDIDA del PLAN-FICHAS (Franco 2026-12-11).
Extrae de CLAUDE.md actual y de la copia literal 02-notas/claude-md-texto-completo-2026-12-11.md:
numeros de regla, umbrales (numeros con USD/EUR/%/ROAS/horas/dias/min), IDs (9+ digitos) y wikilinks,
y verifica que cada uno este en alguna 02-notas/ficha-regla-*.md o en CLAUDE.md.
Uso: py -3 verificar-fichas.py [--solo-fichas]  (exit 1 si falta algo; --solo-fichas no cuenta CLAUDE.md como destino)"""
import glob, os, re, sys

H = os.path.expanduser("~")
CER = os.path.join(H, "cerebro")
FUENTES = [os.path.join(CER, "CLAUDE.md"), os.path.join(CER, "02-notas", "claude-md-texto-completo-2026-12-11.md")]


def norm(s): return re.sub(r"\s+", " ", s)


def items(txt):
    out = set()
    for m in re.finditer(r"^(\d{1,2})\. ", txt, re.M): out.add(("regla", m.group(1)))
    for m in re.finditer(r"\d+(?:[.,]\d+)?\s?(?:USD|EUR|%|h\b|horas|dias|min\b|KB|x\b)", txt): out.add(("umbral", norm(m.group(0))))
    for m in re.finditer(r"ROAS[^\d\n]{0,25}\d+(?:[.,]\d+)?", txt): out.add(("umbral", norm(m.group(0))))
    for m in re.finditer(r"(?<!\d)\d{9,}(?!\d)", txt): out.add(("id", m.group(0)))
    for m in re.finditer(r"\[\[([^\]|#]+)", txt): out.add(("wikilink", m.group(1)))
    return out


def main():
    solo = "--solo-fichas" in sys.argv
    fichas = sorted(glob.glob(os.path.join(CER, "02-notas", "ficha-regla-*.md")))
    if not fichas: print("FALTA: no hay fichas"); sys.exit(1)
    destino = "\n".join(open(f, encoding="utf-8").read() for f in fichas)
    if not solo: destino += "\n" + "\n".join(open(f, encoding="utf-8").read() for f in FUENTES)  # v2: CLAUDE.md + copia literal
    grandes = [(os.path.basename(f), os.path.getsize(f)) for f in fichas if os.path.getsize(f) > 8000]
    for n, b in grandes: print(f"SOBRE TOPE 8 KB: {n} {b} bytes")
    dn = norm(destino)
    reglas_dest = set(re.findall(r"^(\d{1,2})\. ", destino, re.M))
    faltan, total = [], 0
    for f in FUENTES:
        txt = open(f, encoding="utf-8").read()
        for tipo, v in sorted(items(txt)):
            total += 1
            ok = (v in reglas_dest) if tipo == "regla" else (f"[[{v}" in destino if tipo == "wikilink" else v in dn)
            if not ok: faltan.append(f"{os.path.basename(f)}\t{tipo}\t{v}")
    print(f"fichas: {len(fichas)} | items revisados: {total} | faltantes: {len(faltan)}")
    for x in faltan: print("FALTA", x)
    sys.exit(1 if faltan or grandes else 0)


if __name__ == "__main__":
    main()
