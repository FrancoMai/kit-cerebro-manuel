#!/bin/bash
# fuente-artifact.sh — baja el HTML COMPLETO de un artifact de claude.ai.
#
# Por qué existe: pasó en una operación real que se entregó una landing que
# decía calcar una referencia y no calcaba nada — porque nunca se tuvo el fuente.
# Se tenía el TEXTO (ojos.py ver) y una captura del hero. Con eso se
# reconstruyó una impresión, no la pieza. El HTML estaba a un curl de
# distancia y nadie fue a buscarlo.
#
# El truco: el artifact pinta su contenido en un iframe de otro origen
# (<uuid>.frame.claudeusercontent.com/_f/<token>/). Ese iframe SÍ responde a
# curl sin cookies. El token sale de listar las pestañas del Chrome de ojos
# con el artifact abierto.
#
# Uso:  fuente-artifact.sh <url-o-uuid> [salida.html]

set -uo pipefail
OJOS="$HOME/herramientas/ojos.py"

ARG="${1:-}"
[ -z "$ARG" ] && { echo "uso: $(basename "$0") <url-o-uuid-del-artifact> [salida.html]" >&2; exit 1; }

UUID=$(printf '%s' "$ARG" | grep -oE '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}' | head -1)
[ -z "$UUID" ] && { echo "[error] no encontré un UUID en: $ARG" >&2; exit 1; }
SALIDA="${2:-$HOME/fuentes/artifacts/$(date +%Y-%m-%d)_fuente_${UUID:0:8}.html}"

# 1. abrir el artifact en el Chrome de ojos para que exista el iframe
"$OJOS" ver --url "https://claude.ai/code/artifact/$UUID" --espera 25 >/dev/null 2>&1

# 2. sacar la URL del frame de la lista de pestañas
FRAME=$("$OJOS" pestanias 2>/dev/null \
  | grep -oE "<URL>]]+" | head -1)
[ -z "$FRAME" ] && {
  echo "[error] no apareció el iframe. ¿El Chrome de ojos está vivo? -> $OJOS estado" >&2
  exit 1; }

# 3. bajar el HTML crudo
curl -sL --max-time 60 "$FRAME" -o "$SALIDA" || { echo "[error] falló el curl" >&2; exit 1; }
BYTES=$(wc -c < "$SALIDA" | tr -d ' ')
[ "$BYTES" -lt 2000 ] && { echo "[error] bajó $BYTES bytes: no es la pieza" >&2; exit 1; }

echo "[ok] $BYTES bytes -> $SALIDA"
echo "     frame: $FRAME"
echo
echo "Antes de replicar, extraé los tokens y guardalos. El entregable se"
echo "valida como DIFF contra ellos: si no podés decir qué valores cambiaron"
echo "y cuáles quedaron igual, no calcaste — reinterpretaste."
