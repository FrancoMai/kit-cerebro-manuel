#!/usr/bin/env python3
"""ficha.py <tema> [<tema> ...] [--pieza NOMBRE]
Imprime las fichas de reglas 02-notas/ficha-regla-<tema>.md (PLAN-FICHAS, Franco 2026-12-11) con su version.
Resuelve marcadores {{json:<archivo>:<clave.ruta>[|len]}} leyendo el json en vivo (ruta relativa a ~/herramientas
o absoluta). Si falta una ficha, un json o una clave: imprime "FALTA FICHA ..." y sale con codigo 2 (la pieza NO sigue).
Registra cada uso en ~/herramientas/logs/ficha-uso.log (fecha, pieza, temas, versiones)."""
import json, os, re, sys, datetime

H = os.path.expanduser("~")
NOTAS = os.path.join(H, "cerebro", "02-notas")
HERR = os.path.join(H, "herramientas")
LOG = os.path.join(HERR, "logs", "ficha-uso.log")


def falta(msg):
    print(f"FALTA FICHA: {msg}. La pieza NO debe seguir sin su ficha.")
    sys.stderr.write(f"FALTA FICHA: {msg}\n")
    sys.exit(2)


def resolver_json(m):
    arch, clave = m.group(1), m.group(2)
    op = None
    if "|" in clave: clave, op = clave.split("|", 1)
    p = arch if os.path.isabs(arch) else os.path.join(HERR, arch)
    if not os.path.exists(p): falta(f"json {arch} no existe")
    try: v = json.load(open(p, encoding="utf-8"))
    except Exception as e: falta(f"json {arch} ilegible ({e})")
    for k in clave.split("."):
        if isinstance(v, list) and k.isdigit() and int(k) < len(v): v = v[int(k)]
        elif isinstance(v, dict) and k in v: v = v[k]
        else: falta(f"clave {clave} no esta en {arch}")
    if op == "len": v = len(v)
    return f"{v if not isinstance(v, (dict, list)) else json.dumps(v, ensure_ascii=False)} (de {arch}:{clave})"


def main():
    args = sys.argv[1:]
    pieza = "sin-nombre"
    if "--pieza" in args:
        i = args.index("--pieza"); pieza = args[i + 1] if i + 1 < len(args) else pieza; del args[i:i + 2]
    pieza = os.environ.get("FICHA_PIEZA", pieza) if pieza == "sin-nombre" else pieza
    if not args: falta("no se pidio ningun tema (uso: ficha.py <tema> ...)")
    salida, vers = [], []
    for t in args:
        p = os.path.join(NOTAS, f"ficha-regla-{t}.md")
        if not os.path.exists(p): falta(f"no existe 02-notas/ficha-regla-{t}.md")
        txt = open(p, encoding="utf-8").read()
        m = re.search(r"^version:\s*(\S+)", txt, re.M)
        if not m: falta(f"ficha-regla-{t} sin version en el frontmatter")
        vers.append(f"{t}@{m.group(1)}")
        cuerpo = re.sub(r"\A---\n.*?\n---\n", "", txt, flags=re.S)
        cuerpo = re.sub(r"\{\{json:([^:}]+(?::\\[^:}]*)?):([^}]+)\}\}", resolver_json, cuerpo)
        salida.append(f"===== FICHA {t} (version {m.group(1)}) =====\n{cuerpo.strip()}\n")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(salida))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{pieza}\t{' '.join(args)}\t{' '.join(vers)}\n")


if __name__ == "__main__":
    main()
