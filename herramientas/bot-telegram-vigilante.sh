#!/bin/zsh
# bot-telegram-vigilante.sh — que el bot de Telegram del cerebro este siempre prendido.
#
# POR QUE EXISTE
#   El dueno prefirio dejar la Mac prendida (2026-10-18) antes que nube o VPS, y no
#   quiere tener una Terminal abierta. El bot es una sesion `claude --channels` en
#   segundo plano (screen "bot-telegram"); si la Mac se reinicia o la sesion se cae,
#   nadie la vuelve a prender. Esto lo hace solo.
#
# QUE HACE
#   Lo corre launchd al iniciar sesion y cada 5 minutos (local.cerebro.bot-telegram).
#   Si la sesion esta, no hace nada: nunca dos a la vez (dos sesiones con el mismo
#   token se pisan). Si no esta, la arranca con entorno limpio, para que no herede
#   la sesion de un chat.
#
# APAGARLO DE VERDAD (si no, vuelve a los 5 minutos)
#   launchctl bootout gui/$(id -u)/local.cerebro.bot-telegram
#   screen -S bot-telegram -X quit
LOG="$HOME/herramientas/logs/bot-telegram.log"
if pgrep -f "^claude --channels plugin:telegram" >/dev/null; then
  exit 0
fi
/usr/bin/screen -S bot-telegram -X quit >/dev/null 2>&1   # restos de una sesion caida
env -i HOME="$HOME" USER="$(id -un)" LOGNAME="$(id -un)" SHELL=/bin/zsh \
  TERM=xterm-256color LANG="${LANG:-es_ES.UTF-8}" PATH=/usr/bin:/bin:/usr/sbin:/sbin \
  /usr/bin/screen -dmS bot-telegram /bin/zsh -ilc 'export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:$PATH"; cd ~/cerebro && exec caffeinate -i claude --channels plugin:telegram@claude-plugins-official'
mkdir -p "${LOG:h}"
echo "$(date '+%Y-%m-%d %H:%M:%S') bot arrancado" >> "$LOG"
