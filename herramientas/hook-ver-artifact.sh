#!/bin/bash
# hook-ver-artifact.sh — PostToolUse sobre Artifact.
#
# Por qué existe: entre "publiqué" y "acá lo tenés" no había ningún paso. La
# lección `2026-07-28-cerebro-ia-compuerta-antes-de-entregar` se escribió y
# se rompió el mismo día, porque una lección que depende de que el
# agente se acuerde de leerla no es una compuerta. Esto lo ejecuta el harness.
#
# Qué hace: saca la foto del artifact publicado y sale con código 2, que en
# PostToolUse manda el stderr de vuelta al modelo como error bloqueante.
# El modelo no puede reportarle al dueño sin antes leer las capturas.
#
# Nunca bloquea de verdad el trabajo: si algo falla, igual sale 2 con el
# recordatorio. Un fallo silencioso sería peor que no tener el hook.

set -uo pipefail

OJOS="$HOME/herramientas/ojos.py"
IN=$(cat)

# Solo en publicaciones reales: `action:list` no trae file_path, y su salida
# está llena de URLs de otros artifacts que no hay que fotografiar.
FILE=$(printf '%s' "$IN" | /usr/bin/jq -r '.tool_input.file_path // empty' 2>/dev/null)
[ -z "$FILE" ] && exit 0

URL=$(printf '%s' "$IN" \
  | grep -oE '<URL>]{36}' \
  | head -1)
[ -z "$URL" ] && exit 0

# ¿Es una maqueta de landing? Entonces además va la compuerta de 12 puntos.
ES_LANDING=""
if [ -f "$FILE" ] && grep -qiE 'class="L"|maqueta|landing|precio\(|--p-acento|pliegue' "$FILE" 2>/dev/null; then
  ES_LANDING="si"
fi

# ¿El entregable manda al lector a OTRO documento? Entonces está partido, y el
# que lo recibe va a tener una sola mitad: nadie reenvía tres links, se manda el
# principal. Ejemplo típico: los prompts de imagen viven en un artifact
# aparte y quien monta queda frenado pidiéndolos
# (2026-08-03-productos-digitales-dos-fuentes-de-verdad, recurrencia 3).
# Patrones deliberadamente angostos: un hook que grita de más se ignora.
PARTIDO=""
if [ -f "$FILE" ] && grep -qiE 'e[ns] el artifact de|otro artifact|artifact de (prompts|imágenes|imagenes)|(está|esta|van|viven) en el otro documento' "$FILE" 2>/dev/null; then
  PARTIDO="si"
fi

FOTOS=$("$OJOS" foto --url "$URL" --escritorio --espera 12 --max 3 2>/dev/null \
  | grep -oE '/Users/[^[:space:]]+\.png')

{
  echo "COMPUERTA · publicaste un artifact y todavía NO se lo podés mostrar al dueño."
  echo
  if [ -n "$FOTOS" ]; then
    echo "1) MIRALO. Capturas listas — leelas con la herramienta Read, una por una:"
    printf '   %s\n' $FOTOS
  else
    echo "1) MIRALO. No se pudo fotografiar solo (¿Chrome de ojos caído?)."
    echo "   Corré: $OJOS estado   y después:"
    echo "   $OJOS foto --url $URL --escritorio"
  fi
  echo
  if [ -n "$ES_LANDING" ]; then
    echo "2) Esto parece una maqueta de landing → corré /evaluar-landing ANTES de"
    echo "   pasar el link. Si una compuerta dura falla, no se entrega: se arregla."
  else
    echo "2) Preguntate qué decisión tiene que tomar el dueño mirando esto, y verificá"
    echo "   que esa parte esté resuelta y no sea un placeholder."
  fi
  if [ -n "$PARTIDO" ]; then
    echo
    echo "2b) ESTE ENTREGABLE MANDA A OTRO DOCUMENTO → está partido en dos."
    echo "    Nadie reenvía dos links: se manda el principal y la otra mitad no"
    echo "    llega. Traé el contenido ADENTRO de este documento antes de pasarlo."
    echo "    Si de verdad tiene que vivir afuera, decí por qué al entregarlo."
  fi
  echo
  echo "3) Recién después reportá. Verificar por artefacto, no por proxy:"
  echo "   una URL perfecta no prueba que se vea (regla dura 10)."
} >&2

exit 2
