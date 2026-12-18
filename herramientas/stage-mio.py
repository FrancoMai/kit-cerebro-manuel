#!/usr/bin/env python3
"""stage-mio.py - sube al commit SOLO las lineas que escribio ESTE chat.

Problema: `git add archivo` sube el archivo entero, incluidas las lineas que
otro chat agrego al mismo archivo. Esto arma la version del indice = version
ya guardada + SOLO los bloques cuyas lineas nuevas estan todas en la lista
de lineas propias. Lo ajeno queda sin commitear, intacto en el disco.

Uso:
  py -3 stage-mio.py <archivo-del-repo> <mis-lineas.txt> [--borro <mis-lineas-viejas.txt>]
  py -3 stage-mio.py <archivo-del-repo> --todo   (archivo 100% propio, ej. nota nueva)

<mis-lineas.txt>: las lineas que agrego/cambio este chat (por linea, sin espacios al borde).
--borro <viejas.txt> (2026-11-25): las lineas VIEJAS que este chat reemplazo o borro.
  Sin esto, al REEMPLAZAR una linea en un archivo compartido el commit queda con la
  vieja y la nueva juntas. Con esto, la vieja se quita del commit (solo si esta en la
  lista: nunca se quita una linea que no declaraste). Una linea vieja que parece un
  reemplazo tuyo pero no esta en la lista se avisa, no se toca.
Nada se pierde: lo quitado del commit sigue en el commit anterior (git show <hash>:ruta) y en 99-archivo.
Compara ignorando saltos de linea (CRLF/LF) y escribe sin filtros de git (autocrlf).
"""
import difflib, subprocess, sys, os

def git(*a, inp=None):
    r = subprocess.run(["git", *a], input=inp, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(a)} fallo: {r.stderr.decode(errors='replace')}")
    return r.stdout

def clave(l):
    return l.rstrip(b"\r\n")

def leer_set(ruta):
    with open(ruta, "rb") as f:
        return {l.strip() for l in f.read().decode("utf-8", "replace").splitlines() if l.strip()}

def main():
    args = sys.argv[1:]
    borro_f = None
    if "--borro" in args:
        i = args.index("--borro")
        if i + 1 >= len(args):
            raise SystemExit(__doc__)
        borro_f = args[i + 1]
        args = args[:i] + args[i + 2:]
    if len(args) != 2:
        raise SystemExit(__doc__)
    ruta, mias = args
    top = git("rev-parse", "--show-toplevel").decode().strip()
    rel = os.path.relpath(os.path.abspath(ruta), top).replace("\\", "/")
    os.chdir(top)
    if mias == "--todo":
        git("add", "--", rel); print(f"{rel}: subido entero (--todo)"); return
    try:
        base = git("show", f":{rel}")
    except SystemExit:
        base = b""
    with open(rel, "rb") as f:
        actual = f.read()
    propias = leer_set(mias)
    viejas = leer_set(borro_f) if borro_f else set()
    a = base.splitlines(keepends=True); b = actual.splitlines(keepends=True)
    ka = [clave(l) for l in a]; kb = [clave(l) for l in b]
    txt = lambda l: clave(l).decode("utf-8", "replace").strip()
    es_mia = lambda l: (not l.strip()) or txt(l) in propias
    es_vieja_mia = lambda l: txt(l) in viejas
    out, subidas, quitadas, ajenas, avisos = [], 0, 0, 0, []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
        if op == "equal":
            out += a[i1:i2]; continue
        nuevas = [clave(l) + b"\n" for l in b[j1:j2]]       # normalizo a LF (como el filtro de git)
        viejas_bloque = a[i1:i2]
        nuevas_mias = [l for l in b[j1:j2] if l.strip() and es_mia(l)]
        nuevas_ajenas = [l for l in b[j1:j2] if l.strip() and not es_mia(l)]
        if nuevas and not nuevas_ajenas and nuevas_mias:
            out += nuevas; subidas += len(nuevas_mias)       # bloque 100% propio: reemplazo propio
            continue
        # bloque mezclado o ajeno: lo viejo se queda, salvo lo que declare con --borro
        for l in viejas_bloque:
            if l.strip() and es_vieja_mia(l):
                quitadas += 1                                # linea vieja mia: se quita del commit
            else:
                out.append(l)
                if l.strip():
                    ajenas += 1
                    for m in nuevas_mias:
                        if difflib.SequenceMatcher(None, txt(l), txt(m)).ratio() >= 0.6 and not es_vieja_mia(l):
                            avisos.append(txt(l)[:70]); break
        out += [clave(l) + b"\n" for l in nuevas_mias]; subidas += len(nuevas_mias)
        ajenas += len(nuevas_ajenas)
    data = b"".join(out)
    sha = git("hash-object", "--no-filters", "-w", "--stdin", inp=data).decode().strip()
    git("update-index", "--add", "--cacheinfo", f"100644,{sha},{rel}")
    print(f"{rel}: {subidas} lineas propias subidas; {quitadas} viejas propias quitadas; {ajenas} lineas ajenas o sin declarar quedan SIN subir")
    for v in avisos:
        print(f"  AVISO: la linea vieja '{v}...' parece reemplazada por una tuya: si es tuya, pasala en --borro")

if __name__ == "__main__":
    main()
