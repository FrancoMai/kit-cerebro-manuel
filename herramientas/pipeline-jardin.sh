#!/bin/zsh
# Jardinero semanal del cerebro. Lo dispara launchd (com.cerebro.jardin).
# Cura lo que ya existe: nunca crea contenido nuevo, nunca borra.
# Log: ~/herramientas/logs/jardin.log

set -u

# La Mac puede estar en cualquier huso, pero el cerebro se fecha siempre en la
# misma zona horaria. Anclamos el huso aca (cambialo por el tuyo si es otro, y
# que coincida con el de CLAUDE.md).
export TZ='America/Argentina/Buenos_Aires'

HOME_DIR="$HOME"
LOGDIR="$HOME_DIR/herramientas/logs"
LOG="$LOGDIR/jardin.log"
LOCK="$HOME_DIR/herramientas/.jardin.lock"
VAULT="$HOME_DIR/cerebro"
CLAUDE="$HOME_DIR/.local/bin/claude"

mkdir -p "$LOGDIR"
exec >> "$LOG" 2>&1

echo ""
echo "===== $(date '+%Y-%m-%d %H:%M:%S') ====="

# Una sola corrida a la vez
if [ -d "$LOCK" ]; then
  if [ -f "$LOCK/pid" ] && kill -0 "$(cat "$LOCK/pid")" 2>/dev/null; then
    echo "[skip] ya hay una corrida en curso (pid $(cat "$LOCK/pid"))"
    exit 0
  fi
  echo "[warn] lock huerfano, lo limpio"
  rm -rf "$LOCK"
fi
mkdir "$LOCK" || { echo "[error] no pude tomar el lock"; exit 1; }
echo $$ > "$LOCK/pid"
trap 'rm -rf "$LOCK"' EXIT INT TERM

cd "$VAULT" || { echo "[error] no existe $VAULT"; exit 1; }

# Sesion humana activa (commit muy reciente) -> no interferir
ULTIMO=$(git log -1 --format=%ct 2>/dev/null || echo 0)
AHORA=$(date +%s)
if [ "$ULTIMO" -gt 0 ] && [ $((AHORA - ULTIMO)) -lt 1800 ]; then
  echo "[skip] ultimo commit hace $(( (AHORA - ULTIMO) / 60 )) min: sesion activa. No curo."
  exit 0
fi

if ! git pull --ff-only >/dev/null 2>&1; then
  echo "[skip] git pull --ff-only fallo (divergencia con origin). Lo resuelve el dueño."
  exit 0
fi

echo "[jardin] arrancando corrida semanal"

"$CLAUDE" -p "/jardin

CONTEXTO: corrida AUTOMATICA semanal, sin humano presente. Nadie puede contestarte.
- Nunca preguntes ni esperes confirmacion. Todo lo que requiera la decision del
  dueño (crear MOCs, fusionar, renombrar, mover o archivar notas, tocar diario
  o archivo) NO se ejecuta: se anota en JARDIN.md -> ## Para aprobar con fecha
  y razon, y seguis con el proximo item.
- Respetas las listas PUEDES / NO PUEDES del prompt del jardinero tal cual.
- Nunca borres nada. rm no existe.
- Cerras con el diagnostico antes -> despues en JARDIN.md, commit y push." \
  --permission-mode bypassPermissions

echo "[fin] $(date '+%Y-%m-%d %H:%M:%S')"
