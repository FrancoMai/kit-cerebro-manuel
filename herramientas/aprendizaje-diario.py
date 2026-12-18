#!/usr/bin/env python3
"""aprendizaje-diario.py juntar [--dias N] - paso SIN IA del bucle de aprendizaje diario (Franco 2026-12-12).
Junta lo del dia en _staging/aprendizaje-diario-<hoy>/cola.md: propuestas del aprendiz pendientes (status: propuesta),
rechazos de auditores (estado.md con CORREGIR/BLOQUEAR/RECHAZAR/ROJO), informes analista-anuncios/clarity/bot Luca,
ofertas con senal (patron ganador), tareas con error (salud-tareas.md + autorreparacion pendiente) y correcciones de
Franco en el diario. Sale 0 con "HAY n" o "NADA" (si NADA, la tarea no gasta IA)."""
import glob, os, re, subprocess, sys, time

C = r"~\cerebro"
H = r"~\herramientas"
L = os.path.join(H, "logs")


def hoy():
    return subprocess.run([sys.executable, os.path.join(H, "hoy.py")], capture_output=True, text=True).stdout.strip()


def reciente(f, dias):
    return os.path.exists(f) and time.time() - os.path.getmtime(f) < dias * 86400


def main(a):
    dias = int(a[a.index("--dias") + 1]) if "--dias" in a else 1
    d = hoy(); out = os.path.join(C, "_staging", f"aprendizaje-diario-{d}"); os.makedirs(out, exist_ok=True)
    sec, n = [], 0
    # 1) propuestas del aprendiz pendientes (todas: el bucle vacia el atraso de a poco, tope 15 por noche)
    pend = [f for f in sorted(glob.glob(os.path.join(C, "_staging", "aprendiz-propuestas", "*.md")), reverse=True)
            if not os.path.basename(f).startswith("HECHA") and re.search(r"^status:\s*propuesta", open(f, encoding="utf-8", errors="ignore").read(), re.M)][:15]
    sec.append("## 1. Propuestas del aprendiz pendientes (status: propuesta)\n" + "".join(f"- {os.path.relpath(f, C)}\n" for f in pend)); n += len(pend)
    # 2) rechazos de auditores en las ultimas 24 h
    rech = []
    for f in glob.glob(os.path.join(C, "_staging", "*", "estado.md")) + glob.glob(os.path.join(C, "_staging", "*", "auditoria*.md")):
        if reciente(f, dias):
            for l in open(f, encoding="utf-8", errors="ignore"):
                if re.search(r"\b(CORREGIR|BLOQUEAR|RECHAZAR|REHACER)\b", l):
                    rech.append(f"- {os.path.relpath(f, C)}: {l.strip()[:200]}\n"); break
    sec.append("## 2. Rechazos de auditores (24 h)\n" + "".join(rech[:20])); n += len(rech)
    # 3) informes (que funciona / que no): analista, clarity, bot, senal
    inf = [f for f in glob.glob(os.path.join(C, "_staging", "analista-anuncios", "*.md")) + glob.glob(os.path.join(C, "_staging", "clarity", "**", "*.md"), recursive=True)
           + [os.path.join(L, "bot-luca-ultimo.md"), os.path.join(L, "ofertas-con-senal.md")] if reciente(f, dias)]
    sec.append("## 3. Informes del dia (leer: lo que funciona = patron ganador segun ventas Impultienda; lo que falla = leccion)\n" + "".join(f"- {f}\n" for f in inf)); n += len(inf)
    # 4) tareas con error
    err = []
    st = os.path.join(L, "salud-tareas.md")
    if reciente(st, dias):
        err += [l for l in open(st, encoding="utf-8") if l.startswith("- **")]
    pj = os.path.join(L, "autorreparacion-pendiente.jsonl")
    if os.path.exists(pj):
        err += [f"- pendiente: {l.strip()[:200]}\n" for l in open(pj, encoding="utf-8") if d in l]
    sec.append("## 4. Tareas con error (salud-tareas.md, autorreparacion)\n" + "".join(err[:15])); n += len(err)
    # 5) correcciones de Franco en el diario (hoy y ayer)
    cor = []
    for f in sorted(glob.glob(os.path.join(C, "01-diario", "*.md")))[-2:]:
        for l in open(f, encoding="utf-8", errors="ignore"):
            if re.search(r"Franco", l) and re.search(r"(corrig|no quiero|nunca|siempre|regla|prohib|cambi[oa] )", l, re.I):
                cor.append(f"- {os.path.basename(f)}: {l.strip()[:220]}\n")
    sec.append("## 5. Correcciones de Franco en el diario\n" + "".join(cor[-20:])); n += len(cor)
    # 6) correcciones de Franco registradas por el hook GARANTIA (para 02-notas/errores-repetidos.md)
    cf = os.path.join(L, "correcciones-franco.jsonl")
    gar = ["- " + l.strip()[:260] + chr(10) for l in open(cf, encoding="utf-8")][-30:] if os.path.exists(cf) else []
    gar = [x for x in gar if d in x or (time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400)) in x)]
    sec.append("## 6. Correcciones de Franco (hook GARANTIA, 24 h) -> actualizar 02-notas/errores-repetidos.md" + chr(10) + "".join(gar)); n += len(gar)
    open(os.path.join(out, "cola.md"), "w", encoding="utf-8").write(f"# Cola de aprendizaje {d}\n\n" + "\n".join(sec))
    print(f"HAY {n}" if n else "NADA", os.path.join(out, "cola.md"))


if __name__ == "__main__":
    main(sys.argv[1:])
