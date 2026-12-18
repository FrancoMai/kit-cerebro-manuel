#!/bin/zsh
# GUARDIAN de Whisper Flow — corre solo cada 60 s (launchd: local.whisperflow.guardian).
#
# Arregla las tres formas en que el dictado deja de responder sin morirse:
#   1. el proceso no esta (launchd ya lo reintenta, esto es el cinturon)
#   2. la Mac durmio: al despertar, el listener de teclas puede quedar sordo
#      y el micro apuntando a un dispositivo que ya no esta
#   3. quedo "grabando" para siempre: nunca llego el key-up (caso ya observado)
#
# Solo reinicia. Nunca borra historial.jsonl ni toca config.json.
BASE="$HOME/herramientas/whisper-flow"
LOG="$BASE/whisper-flow.log"
GLOG="$BASE/guardian.log"
MARCA="$BASE/.guardian-ultima-corrida"
PLIST="$HOME/Library/LaunchAgents/local.whisperflow.plist"

TOPE_HOLD=150     # 2,5 min sosteniendo dos teclas = imposible, es un cuelgue
TOPE_LARGO=2100   # 35 min de dictado largo = pasado el duracion_maxima (1800)

ahora=$(date +%s)
motivo=""

# 1. el proceso
if ! pgrep -f "whisper_flow.py" >/dev/null 2>&1; then
  motivo="el proceso no estaba corriendo"
fi

# 2. la Mac durmio (el hueco entre dos corridas del guardian lo delata)
if [ -z "$motivo" ] && [ -f "$MARCA" ]; then
  previa=$(cat "$MARCA" 2>/dev/null || echo "$ahora")
  hueco=$(( ahora - previa ))
  if [ "$hueco" -gt 150 ]; then
    motivo="la Mac estuvo dormida $(( hueco / 60 )) min"
  fi
fi

# 3. grabacion colgada
if [ -z "$motivo" ] && [ -f "$LOG" ]; then
  ultima=$(tail -1 "$LOG")
  case "$ultima" in
    *Grabando*)
      edad=$(( ahora - $(stat -f %m "$LOG") ))
      tope=$TOPE_HOLD
      # Un dictado largo de verdad deja UNA sola linea "Grabando" despues del
      # ultimo "Capturados". Si hay dos o mas, es re-entrada: se abrieron varias
      # grabaciones encimadas y el modo largo quedo trabado (caso ya observado:
      # el dictado quedo varios minutos sin responder porque el tope largo
      # de 35 min tapaba el cuelgue). En ese caso vale el tope corto.
      case "$ultima" in
        *"[largo]"*)
          arranques=$(tail -40 "$LOG" | awk '/Capturados/{n=0} /Grabando/{n++} END{print n+0}')
          if [ "${arranques:-1}" -le 1 ]; then tope=$TOPE_LARGO; fi
          ;;
      esac
      if [ "$edad" -gt "$tope" ]; then
        motivo="se colgo grabando hace $(( edad / 60 )) min"
      fi
      ;;
  esac
fi

echo "$ahora" > "$MARCA"

if [ -n "$motivo" ]; then
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] reinicio: $motivo" >> "$GLOG"
  launchctl kickstart -k "gui/$(id -u)/local.whisperflow" >/dev/null 2>&1 \
    || launchctl bootstrap "gui/$(id -u)" "$PLIST" >/dev/null 2>&1
  # el modelo tarda ~2 s: no dejar que la proxima corrida lo mate de nuevo
  sleep 8
fi

# el guardian.log no crece para siempre
if [ -f "$GLOG" ]; then
  tail -300 "$GLOG" > "$GLOG.tmp" && mv "$GLOG.tmp" "$GLOG"
fi
