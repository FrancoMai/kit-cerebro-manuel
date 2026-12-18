#!/usr/bin/env python3
"""Freno de conectores (Impultienda + Meta). PreToolUse. Franco, 2026-11-19.

MODO por defecto = ANOTAR (solo registra, NUNCA bloquea). Prueba de 3 dias (hasta 2026-11-22).
Para pasar a BLOQUEAR hace falta que Franco lo diga: se escribe 'bloquear' en logs/freno-modo.txt.
Que detecta (solo escrituras; leer nunca se frena):
  R1 mismo pedido identico (misma herramienta y mismos datos) 3 veces en 15 min = patron "2 intentos iguales".
  R2 mas de 40 escrituras en 10 min (bucle).
Log: logs/freno-conectores.jsonl  (campo 'veredicto': ok | HABRIA_FRENADO).
Un fallo del propio hook jamas frena nada en modo anotar.
"""
import sys, json, time, hashlib, os, re
for f in (sys.stdin, sys.stdout, sys.stderr):
    try: f.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
LOGS = "~/herramientas/logs"
LOG = LOGS + "/freno-conectores.jsonl"
MODO = LOGS + "/freno-modo.txt"
LECTURA = re.compile(r"__(impultienda_)?(ads_)?(get|list|listar|ver|leer|read|estadisticas|conocimiento|faq|insights|library|search|resumen|visitantes|carritos|campanas|metricas|estado|offer_report|describe|version|transferencias_pendientes|verificar|log_ui)", re.I)

def modo():
    try: return open(MODO, encoding="utf-8").read().strip().lower()
    except Exception: return "anotar"

def main():
    d = json.load(sys.stdin)
    tool = str(d.get("tool_name", ""))
    if not (tool.startswith("mcp__claude_ai_Impultienda__") or tool.startswith("mcp__claude_ai_Facebook_Ads__")):
        return 0
    if LECTURA.search(tool):
        return 0
    datos = json.dumps(d.get("tool_input", {}), sort_keys=True, ensure_ascii=False)
    h = hashlib.sha1(datos.encode()).hexdigest()[:12]
    ahora = time.time()
    previos = []
    try:
        with open(LOG, encoding="utf-8") as f:
            for l in f.readlines()[-400:]:
                try: previos.append(json.loads(l))
                except Exception: pass
    except Exception: pass
    iguales = sum(1 for p in previos if p.get("h") == h and p.get("tool") == tool and ahora - p.get("t", 0) < 900)
    ult10 = sum(1 for p in previos if ahora - p.get("t", 0) < 600)
    motivos = []
    if iguales >= 2: motivos.append("R1: mismo pedido identico por %dra vez en 15 min (cambiar de via, no repetir)" % (iguales + 1))
    if ult10 >= 40: motivos.append("R2: %d escrituras en 10 min (posible bucle)" % ult10)
    os.makedirs(LOGS, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": ahora, "fecha": time.strftime("%Y-%m-%d %H:%M:%S"), "tool": tool, "h": h,
                            "sesion": str(d.get("session_id", ""))[:8],
                            "veredicto": "HABRIA_FRENADO" if motivos else "ok", "motivos": motivos}, ensure_ascii=False) + "\n")
    if motivos and modo() == "bloquear":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
              "permissionDecisionReason": "FRENO: " + "; ".join(motivos)}}))
    return 0

if __name__ == "__main__":
    try: sys.exit(main())
    except Exception: sys.exit(0)
