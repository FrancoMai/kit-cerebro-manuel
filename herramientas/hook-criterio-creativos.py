#!/usr/bin/env python3
"""hook-criterio-creativos.py — PreToolUse (matcher Bash) sobre la generacion de imagenes.

POR QUE EXISTE
  La leccion "releer el criterio del dueno antes de cada tanda" llego a recurrencia 3
  (2026-10-15 x2, 2026-10-16): piezas contra el criterio de la oferta, piezas con la marca
  de otro mercado y una propuesta de reemplazos "en el molde" de un anuncio que rompia el
  criterio. El criterio cambia el mismo dia desde otros chats: leerlo al inicio no alcanza.

QUE HACE
  Frena cada corrida de apimart_imagen.py y le muestra a Claude, en el motivo, lo que
  esta escrito EN ESE MOMENTO en el vault:
    - la seccion "Creativos" de 02-notas/reglas-operacion-de-lautaro.md;
    - la seccion "Criterio del dueno" de cada nota de 02-notas/ que la tenga (la nota de
      imagenes de cada oferta; las mas recientes primero, hasta 3).
  Para generar, Claude chequea cada pieza contra eso y vuelve a correr el comando con
  CRITERIO_OK=1 adelante.

REGISTRO (lo hace instalar.py en ~/.claude/settings.json, hooks.PreToolUse):
  {"matcher": "Bash", "hooks": [{"type": "command",
   "command": "python3 ~/herramientas/hook-criterio-creativos.py"}]}
"""
import glob
import json
import os
import sys

for _f in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

VAULT = os.path.expanduser("~/cerebro/02-notas")
NOTA_REGLAS = os.path.join(VAULT, "reglas-operacion-de-lautaro.md")
MAX_NOTAS = 3
MAX_CHARS = 2500


def seccion(ruta, titulo):
    """Texto de la seccion '## titulo...' hasta el proximo '## ', o None si no esta."""
    try:
        with open(ruta, encoding="utf-8") as f:
            lineas = f.read().splitlines()
    except OSError:
        return None
    dentro, salida = False, []
    for l in lineas:
        if l.startswith("## "):
            if dentro:
                break
            dentro = l[3:].lower().startswith(titulo.lower())
            continue
        if dentro:
            salida.append(l)
    texto = "\n".join(salida).strip()
    return texto[:MAX_CHARS] if texto else None


def criterios_de_ofertas():
    notas = sorted(glob.glob(os.path.join(VAULT, "*.md")), key=os.path.getmtime, reverse=True)
    hallados = []
    for ruta in notas:
        texto = seccion(ruta, "Criterio del due")
        if texto:
            hallados.append((os.path.basename(ruta)[:-3], texto))
        if len(hallados) >= MAX_NOTAS:
            break
    return hallados


def main():
    try:
        datos = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    if datos.get("tool_name") != "Bash":
        sys.exit(0)
    comando = (datos.get("tool_input") or {}).get("command", "")
    if "apimart_imagen.py" not in comando or "CRITERIO_OK=1" in comando:
        sys.exit(0)
    partes = ["IMAGENES FRENADAS hasta chequear el criterio del dueno (leido recien del vault)."]
    reglas = seccion(NOTA_REGLAS, "Creativos")
    partes.append("== Reglas de creativos (reglas-operacion-de-lautaro) ==\n"
                  + (reglas or f"(no pude leer la seccion Creativos de {NOTA_REGLAS}: abrila a mano)"))
    ofertas = criterios_de_ofertas()
    if ofertas:
        for nombre, texto in ofertas:
            partes.append(f"== Criterio del dueno ({nombre}) ==\n{texto}")
    else:
        partes.append("== Criterio de la oferta ==\nNinguna nota tiene una seccion \"Criterio del "
                      "dueno\". Pedile a Lautaro el criterio y la marca local de esta oferta antes de generar.")
    partes.append("Marca de cada pieza: la local del mercado, nunca la de una referencia. Chequea CADA "
                  "pieza del json contra esto. Si todas cumplen, volve a correr el mismo comando con "
                  "CRITERIO_OK=1 adelante. Si alguna no cumple, corregila primero.")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "\n\n".join(partes)}}))
    sys.exit(0)


if __name__ == "__main__":
    main()
