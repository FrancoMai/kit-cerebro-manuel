"""propagar-regla.py - una regla o un error guardado tiene que llegar a los MOLDES que se usan de verdad.

Por que existe (Franco, 2026-12-02: "si no, siempre vamos a tener este error"): la regla nueva se
escribia en CLAUDE.md, pero lo que se ejecuta es el molde (agente, skill, prompt de tarea programada,
ficha vigente, procedimiento, memoria) y ahi seguia la vieja. Auditoria 2026-12-02: 3 bumps, cuenta
francia, hora Paris, ESCALAR, mejoras IA... todas "guardadas" y todas repetidas.

FICHAS (PLAN-FICHAS 2026-12-11): la fuente de cada regla es su 02-notas/ficha-regla-<tema>.md; cambiar una regla =
cambiar SU ficha (las piezas la cargan con ficha.py) y despues barrer copias sueltas con `buscar`.

Uso (en este orden, cada vez que se guarda una regla, una leccion o una correccion de Franco):
  py -3 propagar-regla.py buscar <palabra> [<palabra> ...]
        lista cada molde y linea donde aparece el tema -> corregir CADA uno en el mismo turno.
  py -3 propagar-regla.py viejo <id> "<regex de la version vieja>" "<que dice la regla vigente>"
        registra la version vieja en reglas-descartadas.py: el detector la frena para siempre.
        (si no hay version vieja que prohibir, saltear este paso)
  py -3 propagar-regla.py cerrar "<regla en una linea>" [--sesion ID]
        corre el detector; si queda alguna regla vieja viva = ROJO (exit 1) y lista donde.
        En verde anota la propagacion en logs/propagaciones.jsonl. El hook de cierre
        (hook-garantias-agentes.py stop) no deja terminar el turno sin este cierre en verde.
"""
import glob, json, os, re, subprocess, sys, time

H = os.path.expanduser("~")
HERR = os.path.join(H, "herramientas")
LOG = os.path.join(HERR, "logs", "propagaciones.jsonl")
MOLDES = [
    H + "/cerebro/CLAUDE.md", H + "/cerebro/HOT.md",
    H + "/cerebro/.claude/agents/*.md", H + "/cerebro/.claude/skills/*/SKILL.md",
    H + "/cerebro/.claude/skills/*/*.py",
    H + "/.claude/skills/*/SKILL.md", H + "/.claude/commands/*.md",
    H + "/herramientas/*.prompt.md", H + "/herramientas/*.ps1", H + "/herramientas/*.py",
    H + "/cerebro/02-notas/ficha-*.md", H + "/cerebro/02-notas/procedimiento-*.md",
    H + "/cerebro/02-notas/payload-*.md", H + "/cerebro/02-notas/regla*.md",
    H + "/cerebro/02-notas/reglas-*.md", H + "/cerebro/02-notas/checklist-*.md",
    H + "/cerebro/02-notas/decisiones-*.md", H + "/cerebro/_plantillas/*",
    H + "/.claude/projects/c--Users-franc-cerebro/memory/*.md",
]
SALTAR = (".respaldo", ".bak", "propagar-regla.py", "reglas-descartadas.py")


def archivos():
    vistos = set()
    for pat in MOLDES:
        for f in sorted(glob.glob(pat)):
            if any(s in f for s in SALTAR) or f in vistos or not os.path.isfile(f):
                continue
            vistos.add(f)
            yield f


def buscar(palabras):
    rx = [re.compile(re.escape(p), re.I) for p in palabras]
    n = 0
    for f in archivos():
        try:
            L = open(f, encoding="utf-8-sig", errors="replace").read().splitlines()
        except OSError:
            continue
        hits = [(i + 1, l) for i, l in enumerate(L) if all(r.search(l) for r in rx)]
        if hits:
            print(os.path.relpath(f, H))
            for i, l in hits[:8]:
                print(f"   {i}: {l.strip()[:170]}")
            if len(hits) > 8:
                print(f"   ... {len(hits) - 8} lineas mas")
            n += 1
    print(f"\n{n} moldes nombran {' + '.join(palabras)}. Corregir CADA uno que diga otra cosa que la regla vigente;"
          " despues: viejo (si aplica) y cerrar.")
    return 0


def viejo(rid, rx, desc):
    re.compile(rx)
    f = os.path.join(HERR, "reglas-descartadas.py")
    s = open(f, encoding="utf-8").read()
    if f"('{rid}'," in s:
        print(f"ya existe el patron {rid}")
        return 0
    linea = f"    ({rid!r}, {rx!r},\n     {desc!r}),\n]"
    i = s.index("\n]\nOK = ")
    s = s[:i] + "\n" + linea + s[i + 2:]
    open(f, "w", encoding="utf-8").write(s)
    print(f"patron {rid} agregado al detector")
    return 0


def cerrar(regla, sesion):
    r = subprocess.run([sys.executable, os.path.join(HERR, "reglas-descartadas.py")],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    vivas = [l for l in r.stdout.splitlines() if l.startswith("VIVA")]
    if vivas:
        print("ROJO: quedan reglas viejas vivas en moldes. Corregilas (o, si es historial, sumar el archivo a SALTAR):")
        print("\n".join(vivas[:40]))
        return 1
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"ts": time.time(), "sesion": sesion or os.environ.get("CLAUDE_SESSION_ID", ""),
                             "regla": regla}, ensure_ascii=False) + "\n")
    print("VERDE: detector en 0, propagacion anotada.")
    return 0


def main(a):
    if len(a) >= 2 and a[0] == "buscar":
        return buscar(a[1:])
    if len(a) == 4 and a[0] == "viejo":
        return viejo(a[1], a[2], a[3])
    if len(a) >= 2 and a[0] == "cerrar":
        ses = a[a.index("--sesion") + 1] if "--sesion" in a else ""
        return cerrar(a[1], ses)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
