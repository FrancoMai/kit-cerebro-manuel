#!/usr/bin/env python3
"""hook-veredicto-gates.py - PreToolUse Edit|Write|MultiEdit (aprendizaje diario 2026-12-13, error repetido).

Si un trabajador escribe "VEREDICTO-FINAL: LANZADA" en _staging/oferta-*/estado.md, corre
chequeo-lanzamiento.py <oferta> (falla cerrado: sellos APROBAR vigentes de todos los auditores + Meta en vivo).
NO LISTO = bloquea (exit 2) con las fallas: re-correr ESE auditor hasta su APROBAR o cerrar NO LANZADA.
Fuente: [[ficha-regla-forma-trabajo]] (AUDITORIA COMPLETA). Escape solo Franco: env VEREDICTO_SIN_GATES=1.
"""
import json, os, re, subprocess, sys

def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    ti = d.get("tool_input") or {}
    path = (ti.get("file_path") or "").replace("\\", "/")
    m = re.search(r"/_staging/(oferta-[^/]+)/estado\.md$", path, re.I)
    if not m or os.environ.get("VEREDICTO_SIN_GATES") == "1":
        return 0
    nuevo = ti.get("content") or ti.get("new_string") or ""
    for e in ti.get("edits") or []:
        nuevo += "\n" + (e.get("new_string") or "")
    if not re.search(r"VEREDICTO-FINAL\s*:\s*\**\s*LANZADA", nuevo, re.I):
        return 0
    oferta = m.group(1)
    try:
        r = subprocess.run(["py", "-3", "~/herramientas/chequeo-lanzamiento.py", oferta],
                           capture_output=True, text=True, timeout=110)
        out, code = (r.stdout + r.stderr), r.returncode
    except Exception as ex:
        out, code = f"no se pudo correr chequeo-lanzamiento: {ex}", 1
    if code == 0:
        return 0
    sys.stderr.write(
        f"BLOQUEADO: VEREDICTO-FINAL LANZADA de {oferta} con chequeo-lanzamiento NO LISTO.\n"
        f"{out.strip()[:1500]}\n"
        "Re-correr ESE auditor hasta su APROBAR (el orquestador no reinterpreta su veredicto); "
        "si no se logra, cerrar NO LANZADA. [[ficha-regla-forma-trabajo]]\n")
    return 2

if __name__ == "__main__":
    sys.exit(main())
