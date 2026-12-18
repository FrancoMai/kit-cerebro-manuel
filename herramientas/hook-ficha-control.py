#!/usr/bin/env python3
"""hook-ficha-control.py - SubagentStop (PLAN-FICHAS, Franco 2026-12-11).
Si un agente del cerebro (listado en ficha-agentes.json) termina sin haber corrido
ficha.py --pieza <agente>, lo devuelve UNA vez a correrla. Falla abierta: ante cualquier error, no bloquea."""
import json, os, sys, time

HERR = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERR, "logs", "ficha-uso.log")
MAPA = os.path.join(HERR, "ficha-agentes.json")
BIT = os.path.join(HERR, "logs", "hook-ficha-control.log")


def anotar(t):
    try:
        with open(BIT, "a", encoding="utf-8") as f: f.write(time.strftime("%Y-%m-%dT%H:%M:%S") + "\t" + t + "\n")
    except Exception: pass


def main():
    d = json.loads(sys.stdin.read() or "{}")
    if d.get("stop_hook_active"): return
    tipo = d.get("agent_type") or d.get("subagent_type") or ""
    mapa = json.load(open(MAPA, encoding="utf-8"))
    if tipo not in mapa: return
    tr = d.get("agent_transcript_path") or d.get("transcript_path") or ""
    vio = False
    # Prueba = linea exacta de esta pieza en ficha-uso.log (la escribe ficha.py al correr), no texto del prompt.
    desde = os.path.getctime(tr) if tr and os.path.exists(tr) else time.time() - 3600
    if not vio and os.path.exists(LOG):
        for l in open(LOG, encoding="utf-8", errors="ignore").read().splitlines()[-400:]:
            p = l.split("\t")
            if len(p) > 1 and p[1] in (tipo, "hook-" + tipo):
                try:
                    if time.mktime(time.strptime(p[0][:19], "%Y-%m-%dT%H:%M:%S")) >= desde - 60: vio = True
                except Exception: pass
    if vio: anotar(f"OK\t{tipo}"); return
    anotar(f"DEVUELTO\t{tipo}")
    print(json.dumps({"decision": "block", "reason": f"PLAN-FICHAS: no corriste tu primer paso obligatorio. Corre ahora `py -3 ~/herramientas/ficha.py {mapa[tipo]} --pieza {tipo}`, revisa que tu trabajo cumpla esas reglas (corrige si no) y recien ahi termina."}))


if __name__ == "__main__":
    try: main()
    except Exception as e: anotar(f"ERROR-ABIERTO\t{e!r}")
    sys.exit(0)
