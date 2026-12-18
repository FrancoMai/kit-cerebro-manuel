"""hook-reglas-protegidas.py - PreToolUse (Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell). MODO GERENTE, pieza 6.
(1) Un TRABAJADOR de fondo no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git: se le niega y se le dice
    que proponga en _staging/aprendiz-propuestas (pieza bloqueo_trabajadores).
(2) Los chats donde habla Franco SI guardan reglas, pero de a uno por vez: candado de escritura de 3 minutos
    sobre CLAUDE.md, MEMORY.md e INDEX.md; cada cambio queda en _staging/torre/cambios-reglas.jsonl.
Sin interruptor no hace nada. Error interno = deja pasar."""
import sys, os, json, re, time
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from comun import TORRE, pieza, sumar_linea, hora, es_trabajador, leer_json, escribir_json
    if not pieza("bloqueo_trabajadores"):
        sys.exit(0)
    d = json.load(sys.stdin)
    tool, ti, sid = d.get("tool_name", ""), d.get("tool_input") or {}, d.get("session_id", "")
    PROT = re.compile(r"(cerebro[\\/]+CLAUDE\.md|[\\/]memory[\\/]+[\w.-]+\.md|MEMORY\.md|cerebro[\\/]+04-lecciones[\\/]|cerebro[\\/]+03-mocs[\\/]|"
                      r"cerebro[\\/]+HOT\.md|\.claude[\\/]+settings(\.local)?\.json)", re.I)
    PROT_REL = re.compile(r"(?<![\w-])(CLAUDE\.md|MEMORY\.md|04-lecciones[\\/]|03-mocs[\\/]|HOT\.md)", re.I)
    ESCRIBE = re.compile(r"(>>?\s*[\"']?[^|&;]*$|>>?\s*\S|\bsed\s+-i|\btee\b|Set-Content|Add-Content|Out-File|\bcp\b|\bmv\b|Copy-Item|Move-Item|"
                         r"Remove-Item|\brm\b|open\([^)]*[\"'][wa]|write_text|\.write\()", re.I)
    GIT = re.compile(r"\bgit\b(\s+-C\s+\S+)?\s+(commit|push|merge|rebase|reset|checkout|restore|add|stash|pull)\b", re.I)
    ruta = str(ti.get("file_path") or ti.get("notebook_path") or "")
    cmd = str(ti.get("command") or "")
    if es_trabajador(sid):
        motivo = ""
        if ruta and (PROT.search(ruta) or (PROT_REL.search(ruta) and "_staging" not in ruta)):
            motivo = "archivo de reglas: " + ruta
        elif cmd and GIT.search(cmd):
            motivo = "git: " + cmd[:120]
        elif cmd and PROT_REL.search(cmd) and ESCRIBE.search(cmd) and not re.search(r"_staging[\\/]+aprendiz-propuestas", cmd):
            # solo si el destino de la escritura es un archivo protegido (leerlos con grep/cat esta bien)
            dest = re.findall(r"(?:>>?|tee|Set-Content|Add-Content|Out-File(?:\s+-FilePath)?|-Path|-Destination|sed\s+-i\S*\s+(?:'[^']*'|\"[^\"]*\"|\S+))\s+[\"']?([^\s\"'|;&]+)", cmd)
            if any(PROT_REL.search(x) or PROT.search(x) for x in dest) or re.search(r"open\([^)]*(CLAUDE\.md|MEMORY\.md|04-lecciones|03-mocs|HOT\.md)[^)]*[\"'][wa]", cmd):
                motivo = "escritura sobre reglas: " + cmd[:120]
        if motivo:
            sumar_linea(os.path.join(TORRE, "bloqueos.jsonl"), {"ts": hora(), "epoch": time.time(), "sid": sid, "tool": tool, "motivo": motivo[:300]})
            print("BLOQUEADO (modo gerente): un trabajador de fondo no toca CLAUDE.md, MEMORY, 04-lecciones, MOCs, HOT ni git. "
                  "Escribi tu propuesta en ~\\cerebro\\_staging\\aprendiz-propuestas\\ (un .md corto: que regla o leccion y por que) "
                  "y segui con tu trabajo; el chat dueno la guarda.", file=sys.stderr)
            sys.exit(2)
        sys.exit(0)
    # chat de Franco: candado de escritura sobre los 3 archivos de reglas
    if tool in ("Write", "Edit", "MultiEdit") and re.search(r"(cerebro[\\/]+CLAUDE\.md|MEMORY\.md|04-lecciones[\\/]+INDEX\.md)$", ruta, re.I):
        f = os.path.join(TORRE, "candado-reglas.json")
        c = leer_json(f)
        if c.get("sid") and c.get("sid") != sid and time.time() - c.get("epoch", 0) < 180:
            print(f"OCUPADO: otro chat ({c.get('sid','')[:8]}) esta guardando reglas ahora mismo. Espera 1 minuto y reintenta "
                  f"(vuelve a leer el archivo antes: pudo cambiar).", file=sys.stderr)
            sys.exit(2)
        escribir_json(f, {"sid": sid, "epoch": time.time(), "ts": hora(), "archivo": ruta})
        sumar_linea(os.path.join(TORRE, "cambios-reglas.jsonl"), {"ts": hora(), "sid": sid, "archivo": os.path.basename(ruta),
                                                                 "cambio": str(ti.get("new_string") or ti.get("content") or "")[:200]})
    sys.exit(0)
except SystemExit:
    raise
except Exception:
    sys.exit(0)
