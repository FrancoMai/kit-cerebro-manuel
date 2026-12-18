#!/usr/bin/env python3
"""hook-candado-reglas.py - PreToolUse Edit|Write|MultiEdit (UNA REGLA UN LUGAR, Franco 2026-12-12).
Si se escribe en .claude/skills, .claude/agents, ~/.claude/skills o ~/herramientas/rutinas una linea de REGLA (umbral,
numero, prohibicion) que ya vive en una ficha, se BLOQUEA con el motivo: poner "(regla en ficha-regla-<tema>)" y cambiar
la regla en la ficha. Falla abierta: ante cualquier error sale 0. Log: logs/hook-candado-reglas.log."""
import json, os, sys, time

H = os.path.expanduser("~")
RUTAS = [os.path.join(H, "cerebro", ".claude", "skills"), os.path.join(H, "cerebro", ".claude", "agents"),
         os.path.join(H, ".claude", "skills"), os.path.join(H, "herramientas", "rutinas")]


def main():
    d = json.load(sys.stdin)
    ti = d.get("tool_input") or {}
    f = os.path.normcase(os.path.abspath(ti.get("file_path", "")))
    if not any(f.startswith(os.path.normcase(r)) for r in RUTAS): return
    texto = ti.get("new_string") or ti.get("content") or "\n".join(e.get("new_string", "") for e in ti.get("edits", []))
    viejo = ti.get("old_string") or ""
    sys.path.insert(0, os.path.join(H, "herramientas"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("sc", os.path.join(H, "herramientas", "sacar-copias.py"))
    sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
    F = sc.fichas()
    hits = []
    for l in texto.splitlines():
        if l.strip() and l.strip() not in viejo and sc.es_regla(l):
            t = sc.en_ficha(l, F)
            if t: hits.append((t, l.strip()[:120]))
    with open(os.path.join(H, "herramientas", "logs", "hook-candado-reglas.log"), "a", encoding="utf-8") as fh:
        fh.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')}\t{os.path.basename(f)}\t{'BLOQUEO' if hits else 'ok'}\t{len(hits)}\n")
    if hits:
        msg = ("UNA REGLA UN LUGAR (Franco 2026-12-12): estas lineas ya viven en una ficha; en el molde escribi '(regla en ficha-regla-<tema>)' "
               "y si la regla cambia, cambiala en la ficha (propagar-regla.py):\n" + "\n".join(f"- ficha-regla-{t}: {l}" for t, l in hits[:5]))
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": msg}}, ensure_ascii=False))


if __name__ == "__main__":
    try: main()
    except Exception: pass
    sys.exit(0)
