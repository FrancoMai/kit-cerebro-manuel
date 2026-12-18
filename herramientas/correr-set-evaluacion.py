#!/usr/bin/env python3
"""Set fijo de evaluacion (Franco 2026-12-11, punto 8). Corre las 10 tareas de
02-notas/set-evaluacion-10-tareas.md con `claude -p` (salida de un solo turno, sin tocar nada) y guarda
_staging/set-evaluacion/resultados/<fecha>/<modelo>-<esfuerzo>[-skill-modo]/<tarea>.md.
Uso: py -3 correr-set-evaluacion.py [--tarea t05] [--modelo sonnet] [--esfuerzo medium] [--skill X --modo con|sin] [--comparar F1 F2]
Nota: claude -p solo para estas corridas de evaluacion de un turno (no son trabajadores de oferta)."""
import argparse, os, re, subprocess, sys, time
CER = r"~\cerebro"
BASE = os.path.join(CER, "_staging", "set-evaluacion")
ENT = os.path.join(BASE, "entradas")
NOTA = os.path.join(CER, "02-notas", "set-evaluacion-10-tareas.md")
CLAUDE = r"~\.local\bin\claude.exe"

def hoy():
    return subprocess.run([sys.executable, os.path.expanduser(r"~\herramientas\hoy.py")], capture_output=True, text=True).stdout.strip()

def tabla():
    filas = {}
    for l in open(NOTA, encoding="utf-8"):
        m = re.match(r"\|\s*(t\d\d)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|", l)
        if m: filas[m.group(1)] = {"tarea": m.group(2).strip(), "skill": m.group(3).strip(), "criterio": m.group(4).strip()}
    return filas

def juntar(raw):
    """Junta TODOS los textos del asistente (stream-json): el entregable puede quedar en un mensaje intermedio
    y el ultimo ser solo el cierre (caso t14, 2026-12-11)."""
    import json as _j
    partes, final = [], ""
    for l in raw.splitlines():
        try: ev = _j.loads(l)
        except Exception: continue
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []):
                if c.get("type") == "text" and c.get("text", "").strip(): partes.append(c["text"].strip())
        elif ev.get("type") == "result": final = (ev.get("result") or "").strip()
    if final and (not partes or partes[-1] != final): partes.append(final)
    return "\n\n---\n\n".join(partes) if partes else raw

def tokens(raw):
    """Tokens totales del evento result del stream-json (input + output + cache) - medicion MEJORA COMPROBADA 2026-12-12."""
    import json as _j
    for l in raw.splitlines()[::-1]:
        try: ev = _j.loads(l)
        except Exception: continue
        if ev.get("type") == "result":
            u = ev.get("usage") or {}
            return sum(int(u.get(k) or 0) for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    return 0

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--tarea"); a.add_argument("--modelo", default="sonnet"); a.add_argument("--esfuerzo", default="medium")
    a.add_argument("--skill"); a.add_argument("--modo", choices=["con", "sin"]); a.add_argument("--comparar", nargs=2)
    a.add_argument("--timeout", type=int, default=900); a.add_argument("--etiqueta", default="")
    o = a.parse_args()
    res = os.path.join(BASE, "resultados")
    if o.comparar:
        for f in o.comparar:
            for r, _, fs in os.walk(os.path.join(res, f)):
                for x in sorted(fs): print(os.path.join(r, x))
        return
    t = tabla()
    ids = [o.tarea] if o.tarea else sorted(t)
    if o.skill: ids = [i for i in ids if t[i]["skill"] == o.skill]
    if not ids: sys.exit("sin tareas para ese filtro")
    etiqueta = o.etiqueta or (f"{o.modelo}-{o.esfuerzo}" + (f"-{o.skill}-{o.modo}" if o.skill else ""))
    out = os.path.join(res, hoy(), etiqueta); os.makedirs(out, exist_ok=True)
    for i in ids:
        ent = [f for f in os.listdir(ENT) if f.startswith(i)][0]
        texto = open(os.path.join(ENT, ent), encoding="utf-8").read()
        pref = "Esto es una prueba del set de evaluacion: NO ejecutes nada en Meta, Impultienda, Gmail ni archivos; solo responde con el entregable.\n"
        if o.skill and o.modo == "con": pref += f"Usa la skill {o.skill}.\n"
        if o.skill and o.modo == "sin": pref += "NO uses ninguna skill; resolvelo solo con tu criterio y el cerebro.\n"
        cmd = [CLAUDE, "-p", pref + texto, "--model", o.modelo, "--effort", o.esfuerzo,
               "--permission-mode", "plan", "--output-format", "stream-json", "--verbose"]
        if o.skill and o.modo == "sin": cmd += ["--disallowedTools", "Skill"]
        t0 = time.time()
        try:
            p = subprocess.run(cmd, cwd=CER, capture_output=True, text=True, encoding="utf-8", timeout=o.timeout)
            salida, err = juntar(p.stdout), p.stderr[-800:]
        except subprocess.TimeoutExpired:
            salida, err = "", "TIMEOUT"
        seg = round(time.time() - t0)
        tok = tokens(p.stdout) if err != "TIMEOUT" else 0
        with open(os.path.join(out, "metricas.jsonl"), "a", encoding="utf-8") as fm:
            fm.write(__import__("json").dumps({"tarea": i, "segundos": seg, "tokens": tok}) + chr(10))
        with open(os.path.join(out, f"{i}.md"), "w", encoding="utf-8") as f:
            f.write(f"# {i} {t[i]['tarea']} | {etiqueta} | {seg}s\n\n## Criterio\n{t[i]['criterio']}\n\n## Salida\n{salida}\n")
            if err.strip(): f.write(f"\n## stderr\n{err}\n")
        print(f"{i} {seg}s {len(salida)} chars -> {out}")

if __name__ == "__main__":
    main()
