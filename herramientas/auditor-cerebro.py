# -*- coding: utf-8 -*-
"""Auditor del cerebro, FASE 1: chequeos fijos, 0 tokens, sin IA.
Solo LEE el cerebro. Escribe unicamente en cerebro\\_staging\\auditor\\
(informe del dia + historial.csv). Nunca toca notas, reglas ni agentes.
Uso: py -3 ~\\herramientas\\auditor-cerebro.py
"""
import csv
import datetime
import glob
import os
import re

CER = r"~\cerebro"
MEM = r"~\.claude\projects\c--Users-franc-cerebro\memory\MEMORY.md"
OUT = os.path.join(CER, "_staging", "auditor")
HIST = os.path.join(OUT, "historial.csv")
TZ = datetime.timezone(datetime.timedelta(hours=-3))  # Buenos Aires, fijo
HOY = datetime.datetime.now(TZ).date().isoformat()

hallazgos = []  # (area, texto, propuesta)


def leer(p):
    try:
        with open(p, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def md_files(*dirs):
    out = []
    for d in dirs:
        out += glob.glob(os.path.join(CER, d, "*.md"))
    return out


# 1) Costo fijo que se paga en cada chat (tokens ~ caracteres / 4)
cargas = {
    "CLAUDE.md": os.path.join(CER, "CLAUDE.md"),
    "HOT.md": os.path.join(CER, "HOT.md"),
    "MEMORY.md": MEM,
}
tam = {k: len(leer(v)) for k, v in cargas.items()}
tokens_carga = sum(tam.values()) // 4
if tam["CLAUDE.md"] // 4 > 8000:
    hallazgos.append(("costo", f"CLAUDE.md pesa ~{tam['CLAUDE.md']//4} tokens y se carga en cada mensaje.",
                      "Mover reglas que solo aplican a un area a su MOC o skill; dejar en CLAUDE.md solo lo transversal."))

# 2) HOT.md <= 40 lineas (regla 8)
hot_lineas = len(leer(cargas["HOT.md"]).splitlines())
if hot_lineas > 40:
    hallazgos.append(("orden", f"HOT.md tiene {hot_lineas} lineas (maximo 40, regla 8).",
                      "Podar lo viejo en el proximo cierre de sesion."))

# 3) Links rotos en notas, lecciones, MOCs y proyectos
stems = set()
for root, dirs, files in os.walk(CER):
    dirs[:] = [d for d in dirs if d not in (".git", "_staging")]
    for fn in files:
        stems.add(os.path.splitext(fn)[0])
rotos = []
for p in md_files("02-notas", "03-mocs", "04-lecciones", "05-proyectos") + [cargas["HOT.md"]]:
    for m in re.finditer(r"\[\[([^\]]+)\]\]", leer(p)):
        tgt = re.split(r"[|#]", m.group(1))[0].strip()
        if tgt and tgt not in stems:
            rotos.append(f"{os.path.relpath(p, CER)} -> [[{tgt}]]")
if rotos:
    hallazgos.append(("enlaces", f"{len(rotos)} enlaces rotos. Primeros: " + "; ".join(rotos[:5]),
                      "Corregir el enlace o crear la nota faltante (decision de Franco si es crear)."))

# 4) Frontmatter obligatorio y "## Punto clave" en notas y lecciones
claves = ["type:", "created:", "tags:", "status:", "moc:"]
fm_mal, punto_mal = [], []
for p in md_files("02-notas", "04-lecciones"):
    if os.path.basename(p) == "INDEX.md":
        continue
    t = leer(p)
    cabeza = t.split("---", 2)[1] if t.startswith("---") and t.count("---") >= 2 else ""
    faltan = [c for c in claves if c not in cabeza]
    if faltan:
        fm_mal.append(f"{os.path.basename(p)} (falta {', '.join(faltan)})")
    if "## Punto clave" not in t:
        punto_mal.append(os.path.basename(p))
if fm_mal:
    hallazgos.append(("formato", f"{len(fm_mal)} notas sin frontmatter completo. Ej.: " + "; ".join(fm_mal[:4]),
                      "Completar el frontmatter (sin inventar propiedades nuevas)."))
if punto_mal:
    hallazgos.append(("formato", f"{len(punto_mal)} notas sin '## Punto clave'. Ej.: " + "; ".join(punto_mal[:4]),
                      "Agregar el bloque de 2-4 lineas a cada una."))

# 5) Agentes: YAML valido (el bug de description con ': ' sin comillas ya paso)
yaml_mal = []
try:
    import yaml  # opcional
except ImportError:
    yaml = None
for p in glob.glob(os.path.join(CER, ".claude", "agents", "*.md")):
    t = leer(p)
    partes = t.split("---", 2)
    if not t.startswith("---") or len(partes) < 3:
        yaml_mal.append(f"{os.path.basename(p)} (sin frontmatter)")
        continue
    cab = partes[1]
    if yaml:
        try:
            d = yaml.safe_load(cab)
            if not d.get("name") or not d.get("description"):
                yaml_mal.append(f"{os.path.basename(p)} (falta name o description)")
        except Exception as e:
            yaml_mal.append(f"{os.path.basename(p)} (YAML invalido: {str(e).splitlines()[0][:80]})")
    else:
        m = re.search(r"^description:\s*(.*)$", cab, re.M)
        if not m or not m.group(1).strip():
            yaml_mal.append(f"{os.path.basename(p)} (sin description)")
        elif not m.group(1).strip().startswith(('"', "'")) and ": " in m.group(1):
            yaml_mal.append(f"{os.path.basename(p)} (description con ': ' sin comillas)")
if yaml_mal:
    hallazgos.append(("agentes", f"{len(yaml_mal)} agentes con problema de YAML: " + "; ".join(yaml_mal),
                      "Poner la description entre comillas. Un agente roto no carga (regla de agentes siempre funcionando)."))

# 6) Carpetas de _staging sin tocar hace 30+ dias (regla 36/_staging)
viejas = []
ahora = datetime.datetime.now().timestamp()
for d in glob.glob(os.path.join(CER, "_staging", "*")):
    nombre = os.path.basename(d)
    if nombre.startswith("_") or not os.path.isdir(d):
        continue
    ult = 0
    for root, _, files in os.walk(d):
        for fn in files:
            ult = max(ult, os.path.getmtime(os.path.join(root, fn)))
    if ult and (ahora - ult) > 30 * 86400:
        viejas.append(nombre)
if viejas:
    hallazgos.append(("staging", f"{len(viejas)} carpetas de _staging sin tocar hace 30+ dias: " + ", ".join(viejas[:8]),
                      "Franco decide: borrar, destilar o dejar. Claude no las mueve."))

# 7) Lecciones totales (senal para fusionar por recurrencia)
n_lecc = len([p for p in glob.glob(os.path.join(CER, "04-lecciones", "*.md")) if os.path.basename(p) != "INDEX.md"])

# --- Informe ---
os.makedirs(OUT, exist_ok=True)
informe = os.path.join(OUT, f"informe-{HOY}.md")
lineas = [
    f"# Informe del auditor - {HOY}",
    "",
    "Fase 1: chequeos fijos, 0 tokens. Cada hallazgo es una propuesta: nada se aplico.",
    "",
    "## Cifras (la curva de mejora)",
    f"- Tokens fijos al abrir un chat (estimado): {tokens_carga}",
    f"  - CLAUDE.md ~{tam['CLAUDE.md']//4}, HOT.md ~{tam['HOT.md']//4}, MEMORY.md ~{tam['MEMORY.md']//4}",
    f"- HOT.md: {hot_lineas} lineas (tope 40)",
    f"- Enlaces rotos: {len(rotos)}",
    f"- Notas sin frontmatter completo: {len(fm_mal)}",
    f"- Agentes con YAML malo: {len(yaml_mal)}",
    f"- Lecciones totales: {n_lecc}",
    "",
    "## Hallazgos y propuestas",
]
if not hallazgos:
    lineas.append("Sin hallazgos. NOOP.")
for i, (area, txt, prop) in enumerate(hallazgos, 1):
    lineas += [f"{i}. [{area}] {txt}", f"   Propuesta: {prop}", ""]
with open(informe, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lineas) + "\n")

# --- Historial (una fila por dia; reemplaza si se corre dos veces) ---
filas = []
if os.path.exists(HIST):
    with open(HIST, encoding="utf-8") as f:
        filas = [r for r in csv.reader(f) if r and r[0] != HOY and r[0] != "fecha"]
filas.append([HOY, tokens_carga, hot_lineas, len(rotos), len(fm_mal), len(yaml_mal), n_lecc, len(hallazgos)])
with open(HIST, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["fecha", "tokens_carga", "hot_lineas", "enlaces_rotos", "frontmatter_mal", "agentes_yaml_mal", "lecciones", "hallazgos"])
    w.writerows(filas)

print(f"OK informe: {informe} ({len(hallazgos)} hallazgos)")
