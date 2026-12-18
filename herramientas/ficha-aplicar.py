#!/usr/bin/env python3
"""ficha-aplicar.py - escribe un aprendizaje APROBADO (auditor-aprendizajes = PASA) como linea operativa en su ficha
(bucle de aprendizaje diario, Franco 2026-12-12). Asi llega solo a agentes, skills y tareas por hook-ficha-inyectar.

  py -3 ficha-aplicar.py agregar <tema> "<linea operativa completa>" --fuente <wikilink> [--patron] [--respaldo DIR]
      -> agrega bajo "### Aprendizajes automaticos" (o "### Patrones ganadores a replicar" con --patron),
         sin duplicar; sube version del frontmatter (YYYY-MM-DD o YYYY-MM-DD.N); respalda la ficha antes.
  py -3 ficha-aplicar.py revertir <tema> --respaldo DIR      -> vuelve la ficha al respaldo (si el set de evaluacion empeora)
  py -3 ficha-aplicar.py tamano                               -> tamano de cada ficha (tope 8 KB)

Tope 8 KB por ficha: si se pasa, las lineas automaticas mas viejas se MUEVEN (nunca se borran) a
02-notas/ficha-detalle-<tema>.md y en la ficha queda el enlace. Log: logs/ficha-aplicar.log."""
import os, re, shutil, sys, time, datetime

NOTAS = r"~\cerebro\02-notas"
LOG = r"~\herramientas\logs\ficha-aplicar.log"
TOPE = 8 * 1024
SEC = {False: "### Aprendizajes automaticos", True: "### Patrones ganadores a replicar"}


def hoy():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime("%Y-%m-%d")


def ruta(t):
    return os.path.join(NOTAS, f"ficha-regla-{t}.md")


def log(t):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M") + " " + t + "\n")


def subir_version(s):
    m = re.search(r"^version:\s*(\S+)", s, re.M)
    v, d = (m.group(1) if m else ""), hoy()
    if v.startswith(d):
        n = int(v.split(".")[1]) + 1 if "." in v[len(d):] else 2
        nv = f"{d}.{n}"
    else:
        nv = d
    return (re.sub(r"^version:\s*\S+", f"version: {nv}", s, count=1, flags=re.M) if m else s), nv


def compactar(t, s):
    if len(s.encode("utf-8")) <= TOPE:
        return s
    det = os.path.join(NOTAS, f"ficha-detalle-{t}.md")
    if not os.path.exists(det):
        open(det, "w", encoding="utf-8").write(
            f"---\ntype: nota\ncreated: {hoy()}\ntags: [cerebro-ia]\nstatus: activa\nmoc: pendiente\n---\n"
            f"# Detalle de la ficha {t}: aprendizajes movidos por tope 8 KB\n\n## Punto clave\n"
            f"Aprendizajes automaticos mas viejos de [[ficha-regla-{t}]], movidos (no borrados) por el tope de 8 KB. Siguen vigentes salvo que la ficha diga otra cosa.\n\n## Lineas\n")
    movidas = []
    while len(s.encode("utf-8")) > TOPE:
        for sec in SEC.values():
            i = s.find(sec + "\n")
            if i < 0: continue
            j = i + len(sec) + 1
            m = re.match(r"- .*\n", s[j:])
            if m and not m.group(0).startswith("- Mas viejas:"):
                movidas.append(m.group(0)); s = s[:j] + s[j + len(m.group(0)):]
                break
        else:
            break
    if movidas:
        open(det, "a", encoding="utf-8").write("".join(movidas))
        if f"[[ficha-detalle-{t}]]" not in s:
            s = s.replace("## Notas de detalle\n", f"## Notas de detalle\n- Aprendizajes viejos movidos por tope: [[ficha-detalle-{t}]]\n", 1)
        log(f"compactar {t}: {len(movidas)} lineas -> ficha-detalle-{t}")
    return s


def agregar(t, linea, fuente, patron, resp):
    f = ruta(t)
    if not os.path.exists(f):
        print(f"NO EXISTE ficha {t}"); return 2
    s = open(f, encoding="utf-8").read()
    clave = re.sub(r"\W+", " ", linea.lower()).strip()[:80]
    if clave and clave in re.sub(r"\W+", " ", s.lower()):
        print(f"YA ESTA en {t}: no se duplica"); return 0
    if resp:
        os.makedirs(resp, exist_ok=True)
        dst = os.path.join(resp, os.path.basename(f))
        if not os.path.exists(dst): shutil.copy2(f, dst)
    sec = SEC[patron]
    ln = f"- {hoy()} {linea.strip()}" + (f" [[{fuente.strip('[]')}]]" if fuente else "") + "\n"
    if sec not in s:
        s = s.replace("\n## Notas de detalle", f"\n{sec}\n" + "\n## Notas de detalle", 1) if "## Notas de detalle" in s else s + f"\n{sec}\n"
    i = s.index(sec + "\n") + len(sec) + 1
    j = s.find("\n#", i)
    j = len(s) if j < 0 else j + 1
    s = s[:j].rstrip("\n") + "\n" + ln + ("\n" + s[j:] if j < len(s) else "")
    s, nv = subir_version(s)
    s = compactar(t, s)
    open(f, "w", encoding="utf-8").write(s)
    log(f"agregar {t} v{nv}: {linea[:120]}")
    print(f"APLICADO {t} version {nv} ({len(s.encode('utf-8'))} bytes)")
    return 0


def main(a):
    if len(a) >= 3 and a[0] == "agregar":
        fu = a[a.index("--fuente") + 1] if "--fuente" in a else ""
        rp = a[a.index("--respaldo") + 1] if "--respaldo" in a else ""
        return agregar(a[1], a[2], fu, "--patron" in a, rp)
    if len(a) >= 2 and a[0] == "revertir" and "--respaldo" in a:
        src = os.path.join(a[a.index("--respaldo") + 1], f"ficha-regla-{a[1]}.md")
        if not os.path.exists(src): print("SIN RESPALDO"); return 2
        shutil.copy2(src, ruta(a[1])); log(f"revertir {a[1]}"); print("REVERTIDA", a[1]); return 0
    if a[:1] == ["tamano"]:
        for n in sorted(os.listdir(NOTAS)):
            if n.startswith("ficha-regla-"):
                b = os.path.getsize(os.path.join(NOTAS, n)); print(f"{b:6d} {'PASADA' if b > TOPE else 'ok':6s} {n}")
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
