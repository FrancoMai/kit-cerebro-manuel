#!/usr/bin/env python3
"""hook-plata-pide-confirmar.py — PreToolUse sobre Bash.

POR QUE EXISTE
  Pasó en una operación real: el agente le presento al dueño, como criterio
  suyo, dos cosas que en realidad eran de un tercero. El riesgo no es citar mal:
  es ACTUAR sobre una cita mal atribuida. Un umbral ajeno tratado como propio se
  vuelve una regla de "pausar lo que no rinde" que mueve plata del dueño sin su
  autorizacion.

  La skill /meta-ads llego a decir que bajar un presupuesto NO pedia confirmacion.
  Esa regla no salio del dueño: la dedujo el agente, y contradice las reglas
  duras 11 y 14 de CLAUDE.md (lo que toca plata lo decide el). El codigo ya pide --confirmar;
  este hook lo vuelve independiente del codigo.

  CONTROL SEPARADO A PROPOSITO (CLAUDE.md 12): no importa el codigo de
  meta_ads.py — si manana alguien le saca la guarda a una funcion, esta compuerta
  sigue parada afuera, mirando la linea de comando.

QUE BLOQUEA
  Los subcomandos que MUEVEN PLATA o CREAN objetos en la cuenta, cuando les falta
  `--confirmar`. Deja pasar siempre:
    · `--simulacro`  — no escribe nada, es justamente el paso previo obligatorio
    · las lecturas   — salud, metricas, campanas, conjuntos, anuncios, ascenso...
"""
import json
import re
import sys

# Windows: con la salida redirigida (así la lee Claude Code) Python escribe en
# cp1252: revienta al imprimir ✓ o →, y lee mal (o se cae) con el texto en UTF-8.
for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


# Cambian el estado de las campanas del dueño. Sin --confirmar, no salen.
# `pausar` tambien: pausar lo define el dueño, siempre se pregunta. Antes pasaba
# libre con el razonamiento de que frenar gasto es reversible — un razonamiento
# deducido por el agente, igual al que ya habia estado mal con los presupuestos.
# No queda inutilizable: `pausar --confirmar` funciona, asi que en una urgencia
# alcanza con que el dueño lo diga.
PLATA = ("presupuesto", "prender", "pausar", "crear-campana", "crear-conjunto",
         "crear-anuncio", "cargar-tanda")

RE_HERRAMIENTA = re.compile(r"meta_ads\.py|meta-cli\.py|clonar-conjunto\.py")


def deniega(motivo):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": motivo}}))
    sys.exit(0)


def main():
    try:
        ev = json.load(sys.stdin)
        cmd = (ev.get("tool_input") or {}).get("command", "")
    except Exception:
        return                       # no es asunto de este hook
    if not RE_HERRAMIENTA.search(cmd):
        return
    if "--simulacro" in cmd:
        return                       # el simulacro no escribe: siempre pasa
    if "--confirmar" in cmd:
        return

    # El subcomando es lo PRIMERO que va despues del script, salteando las
    # opciones globales (--simulacro, --cuenta X). Buscar la palabra suelta en
    # cualquier parte de la linea daba falsos positivos: en la practica freno una
    # LECTURA porque la palabra "presupuesto" aparecia dentro de un print de
    # Python. Un guardian que frena de mas se termina ignorando.
    m = re.search(r"(?:meta_ads\.py|meta-cli\.py|clonar-conjunto\.py)\s+(.*)", cmd)
    if not m:
        return
    resto = m.group(1).split()
    sub_real = None
    i = 0
    while i < len(resto):
        if resto[i].startswith("-"):
            # las opciones globales con valor se comen el siguiente token
            if resto[i] in ("--cuenta", "--pagina", "--token"):
                i += 1
            i += 1
            continue
        sub_real = resto[i]
        break

    for sub in PLATA:
        if sub_real == sub:
            deniega(
                f"FALTA --confirmar en «{sub}», que cambia el estado de las "
                f"campañas del dueño.\n\n"
                f"Reglas duras 11 y 14 de CLAUDE.md: lo que toca plata, precio o "
                f"alcance lo decide el dueño. El riesgo de tomar por criterio suyo "
                f"algo que no lo es, es tocar sus campañas sin su autorización.\n\n"
                f"QUÉ HACER, en este orden:\n"
                f"  1. Corré lo mismo con --simulacro y mostrale qué cambiaría.\n"
                f"  2. Deciles de dónde sale el criterio con el que lo proponés.\n"
                f"  3. Recién con su OK EN ESTE TURNO, agregá --confirmar.\n\n"
                f"Un «dale» de hace tres mensajes sobre otra cosa no autoriza esto.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass                         # un hook que rompe la sesion es peor
    sys.exit(0)
