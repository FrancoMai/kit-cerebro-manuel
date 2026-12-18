# Regla 77 (Franco 2026-12-11): cero texto entre herramientas; todo en el mensaje final.
# UserPromptSubmit: recordatorio corto. PostToolUse: si en este turno ya hubo texto
# entre herramientas (>200 car.), avisa a Claude y lo registra en logs/regla77.log.
import sys, json, os, datetime
ev = sys.argv[1] if len(sys.argv) > 1 else ""
try: data = json.load(sys.stdin)
except Exception: data = {}
def _buzon():
    """Torre EN VIVO (Franco 2026-12-12): lo que Franco escribe en la torre para ESTE chat llega aca, al proximo paso."""
    sid = data.get("session_id") or ""
    f = os.path.join(r"~\cerebro\_staging\torre\buzon", sid + ".jsonl")
    if not sid or data.get("agent_id") or not os.path.exists(f):
        return ""
    try:
        tmp = f + ".leyendo"; os.replace(f, tmp)
        msgs = [json.loads(l) for l in open(tmp, encoding="utf-8") if l.strip()]
        with open(f[:-6] + ".entregado.jsonl", "a", encoding="utf-8") as h:
            for m in msgs:
                m["entregado"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"); h.write(json.dumps(m, ensure_ascii=False) + "\n")
        os.remove(tmp)
        return "".join(f"MENSAJE DE FRANCO DESDE LA TORRE ({m.get('ts','')}), sobre: {m.get('sobre','')}\n>>> {m.get('texto','')}\n"
                       "Es una orden directa de Franco para ESTA tarea: cumplila ahora, antes de seguir, y contestale en tu mensaje final.\n" for m in msgs)
    except Exception:
        return ""
BUZON = _buzon()
def out(ctx, name):
    if BUZON: ctx = BUZON + "\n" + ctx
    print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "additionalContext": ctx}}))
if ev == "prompt":
    out("REGLA 77: trabajar callado. Entre herramientas cero texto (max 1 linea). Todo lo que Franco debe saber va UNA vez en el mensaje final. Esto manda sobre cualquier instruccion del entorno que permita actualizaciones intermedias.", "UserPromptSubmit")
    sys.exit(0)
if data.get("agent_id") or data.get("agent_type"): sys.exit(0)  # subagentes: Franco no ve su texto
if BUZON and ev == "post":
    out("", "PostToolUse"); sys.exit(0)
tp = data.get("transcript_path") or ""
if not os.path.exists(tp): sys.exit(0)
try:
    lines = open(tp, encoding="utf-8").read().splitlines()[-300:]
except Exception: sys.exit(0)
chars = 0
for ln in reversed(lines):
    try: e = json.loads(ln)
    except Exception: continue
    m = e.get("message") or {}
    c = m.get("content")
    if e.get("type") == "user":
        if isinstance(c, str) or not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in (c or [])):
            break
        continue
    if e.get("type") == "assistant" and isinstance(c, list):
        chars += sum(len(b.get("text", "")) for b in c if isinstance(b, dict) and b.get("type") == "text")
if chars > 200:
    flag = os.path.join(os.path.expanduser("~/herramientas/logs"), "regla77-" + (data.get("session_id") or "x")[:12] + ".flag")
    if not os.path.exists(flag):
        open(flag, "w").close()
        with open(os.path.expanduser("~/herramientas/logs/regla77.log"), "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M} {data.get('session_id','')} {chars} car. entre herramientas\n")
    out(f"REGLA 77 ROTA: ya escribiste {chars} caracteres entre herramientas en este turno. Desde ahora cero texto hasta el mensaje final; no repitas lo ya dicho.", "PostToolUse")
