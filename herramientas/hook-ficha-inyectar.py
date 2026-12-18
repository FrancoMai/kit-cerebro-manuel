#!/usr/bin/env python3
"""hook-ficha-inyectar.py <evento> - carga FORZADA de fichas (PLAN-FICHAS, Franco 2026-12-12).
Eventos: SessionStart (env CEREBRO_FICHAS de tareas .ps1), SubagentStart (agente del mapa ficha-agentes.json), PreToolUse matcher Skill,
UserPromptExpansion y UserPromptSubmit ("/<skill>" al inicio) con mapa ficha-skills.json.
Devuelve hookSpecificOutput.additionalContext con la salida de ficha.py --pieza hook-<nombre>.
Falla abierta: ante cualquier error sale 0 sin bloquear. Log: logs/hook-ficha-inyectar.log.
Dedupe: la misma skill en la misma sesion no se inyecta dos veces en 120 s."""
import json, os, re, subprocess, sys, time

HERR = os.path.dirname(os.path.abspath(__file__))
BIT = os.path.join(HERR, "logs", "hook-ficha-inyectar.log")
DED = os.path.join(HERR, "logs", "hook-ficha-inyectar.dedupe.json")


def anotar(t):
    try:
        with open(BIT, "a", encoding="utf-8") as f: f.write(time.strftime("%Y-%m-%dT%H:%M:%S") + "\t" + t + "\n")
    except Exception: pass


def mapa(n):
    return json.load(open(os.path.join(HERR, n), encoding="utf-8"))


def repetido(clave):
    try: d = json.load(open(DED, encoding="utf-8"))
    except Exception: d = {}
    now = time.time(); d = {k: v for k, v in d.items() if now - v < 600}
    rep = now - d.get(clave, 0) < 120
    d[clave] = now
    try: json.dump(d, open(DED, "w", encoding="utf-8"))
    except Exception: pass
    return rep


def main():
    ev = sys.argv[1] if len(sys.argv) > 1 else ""
    idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0  # una ficha por hook: el tope de additionalContext es 10.000 chars
    d = json.loads(sys.stdin.buffer.read().decode("utf-8", "ignore") or "{}")
    nombre, temas, tipo = None, None, ""
    if ev == "SessionStart":
        # tareas programadas: el .ps1 fija CEREBRO_FICHAS="<temas>" (y CEREBRO_FICHAS_PIEZA) antes de lanzar claude
        temas = os.environ.get("CEREBRO_FICHAS", "").strip() or None
        nombre = os.environ.get("CEREBRO_FICHAS_PIEZA", "tarea"); tipo = "tarea"
    elif ev == "SubagentStart":
        nombre = d.get("agent_type") or ""
        temas = mapa("ficha-agentes.json").get(nombre); tipo = "agente"
    else:
        if ev == "PreToolUse":
            ti = d.get("tool_input") or {}
            nombre = ti.get("skill") or ti.get("name") or ti.get("command") or ""
        elif ev == "UserPromptExpansion":
            nombre = d.get("command_name") or ""
        elif ev == "UserPromptSubmit":
            m = re.match(r"\s*/([A-Za-z0-9:_\-]+)", d.get("prompt") or "")
            nombre = m.group(1) if m else ""
        nombre = nombre.split(":")[-1].lstrip("/").strip()
        temas = mapa("ficha-skills.json").get(nombre); tipo = "skill"
        if temas and repetido(f"{d.get('session_id','')}|{nombre}|{idx}"):
            anotar(f"DEDUPE\t{ev}\t{nombre}"); return
    if not temas:
        if ev == "PreToolUse": anotar(f"SIN-MAPA\t{ev}\t{nombre}\t{json.dumps(d.get('tool_input'))[:200]}")
        return
    lt = temas.split()
    if idx >= len(lt): return
    tema = lt[idx]
    r = subprocess.run([sys.executable, os.path.join(HERR, "ficha.py"), tema, "--pieza", f"hook-{nombre}"],
                       capture_output=True, timeout=20)
    txt = r.stdout.decode("utf-8", "ignore")
    if r.returncode != 0 or not txt.strip():
        txt = txt or "FALTA FICHA (ficha.py fallo)"
    ctx = (f"FICHAS DE REGLAS CARGADAS POR EL SISTEMA para {tipo} '{nombre}' (ficha {idx+1} de {len(lt)}: {tema}; todas: {temas}). "
           f"Son obligatorias y mandan sobre cualquier texto viejo; ya estan cargadas, no hace falta correr ficha.py.\n\n{txt}")
    out = {"hookSpecificOutput": {"hookEventName": ev, "additionalContext": ctx}}
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    if len(ctx) > 9800: anotar(f"AVISO-TOPE	{nombre}	{tema}	{len(ctx)}")
    anotar(f"INYECTADO\t{ev}\t{nombre}\t{tema} ({idx+1}/{len(lt)})\t{len(ctx)} chars\trc={r.returncode}")


if __name__ == "__main__":
    try: main()
    except Exception as e: anotar(f"ERROR-ABIERTO\t{sys.argv[1:]}\t{e!r}")
    sys.exit(0)
