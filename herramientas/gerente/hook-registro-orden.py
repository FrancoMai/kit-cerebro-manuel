"""hook-registro-orden.py - UserPromptSubmit (global). MODO GERENTE, pieza 2 (Franco 2026-12-09).
Todo mensaje de Franco, en CUALQUIER chat interactivo (gerente o suelto), queda anotado con hora en
_staging/torre/ordenes.jsonl (con secretos tapados). No anota trabajadores de fondo ni tareas programadas
(no son Franco). Si el chat es el gerente, le suma al contexto el resumen del tablero (alarmas, espera,
sin guardar) para que nunca tenga que leer nada mas. Sin interruptor (pieza registro) no hace nada.
Nunca bloquea: ante cualquier error sale 0 y calla."""
import sys, os, json, time
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from comun import TORRE, pieza, limpiar, sumar_linea, hora, es_automatica, AUTOMATICO, gerente_sid, leer_json
    if not pieza("registro"):
        sys.exit(0)
    d = json.load(sys.stdin)
    sid, txt = d.get("session_id", ""), (d.get("prompt") or "").strip()
    if not txt or AUTOMATICO.search(txt) or es_automatica(sid):
        sys.exit(0)
    sumar_linea(os.path.join(TORRE, "ordenes.jsonl"), {"ts": hora(), "epoch": time.time(), "sid": sid,
                                                        "texto": limpiar(txt)[:700], "largo": len(txt)})
    if sid and sid == gerente_sid():
        T = leer_json(os.path.join(TORRE, "tablero.json"))
        if T:
            al = T.get("problemas", [])
            L = [f"[torre {T.get('actualizado','')}] alarmas {len(al)} | espera de Franco {len(T.get('espera_de_vos', []))} | "
                 f"trabajando {len(T.get('trabajando', []))} | trabajadores {T.get('arriba', {}).get('trabajadores_vivos')}/{T.get('arriba', {}).get('tope')} | "
                 f"sin guardar {len(T.get('sin_guardar', []))} | ordenes sin dueno {sum(1 for r in T.get('recibidas', []) if r.get('sin_dueno'))}"]
            L += ["  ALARMA: " + (a.get("titulo") or a.get("tipo", "")) + ": " + a.get("texto", "")[:160] for a in al[:5]]
            for o in leer_json(os.path.join(TORRE, "para-gerente.json")).get("pendientes", [])[:5]:
                L.append("  PARA EL GERENTE: " + o.get("texto", "")[:200])
            print("\n".join(L))
    sys.exit(0)
except SystemExit:
    raise
except Exception:
    sys.exit(0)
