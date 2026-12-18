"""hook-guardar-cerebro.py (Franco 2026-12-14): cuando Franco dice "guarda esto en el cerebro", "guardalo", "guarda esto"...
se activa SOLO la regla CONGRUENCIA TOTAL AL GUARDAR: fuente (ficha) + CLAUDE.md nucleo + todos los moldes + memoria + diario,
con propagar-regla.py buscar/cerrar en VERDE. Inyecta el recordatorio como contexto (UserPromptSubmit)."""
import json, re, sys, unicodedata
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
t = unicodedata.normalize("NFKD", d.get("prompt", "")).encode("ascii", "ignore").decode().lower()
if re.search(r"\bguard(a|á|alo|ala|en|ar|es|emos)\b.{0,25}(cerebro|esto|eso|lo)|\bguardalo\b|\bguardala\b", t):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext":
        "GUARDAR EN EL CEREBRO (Franco 2026-12-14, se activa solo): guardar AUTOMATICAMENTE en TODOS los lugares, congruente y sin engordar: "
        "1) texto completo en su ficha 02-notas/ficha-regla-<tema>.md; 2) nucleo de 1 linea en CLAUDE.md; 3) py -3 ~/herramientas/propagar-regla.py buscar <tema> "
        "y corregir cada skill/agente/prompt/script/hook que diga otra cosa; 4) memoria (1 linea en MEMORY.md) y diario; "
        "5) linea en claude-md-texto-movido-2026-11-19; 6) propagar-regla.py cerrar \"<regla>\" hasta VERDE. Sin preguntar."}}))
