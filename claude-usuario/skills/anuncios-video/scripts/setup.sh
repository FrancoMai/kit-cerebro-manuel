#!/bin/bash
# Instala las dependencias de la skill (una sola vez; es seguro volver a correrlo).
# Primera vez: 5–15 minutos (descarga Remotion, el navegador de render y el modelo de transcripción).
set -e
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
falta=0
# En Windows "python3" suele ser el acceso directo de Microsoft Store: probar que funcione de verdad.
PY=""
for c in python3 python; do
  if command -v $c >/dev/null && $c -c 'import sys' >/dev/null 2>&1; then PY=$c; break; fi
done
command -v ffmpeg >/dev/null || { echo "❌ Falta ffmpeg.  Mac: brew install ffmpeg  ·  Windows: winget install ffmpeg  ·  Linux: sudo apt install ffmpeg"; falta=1; }
command -v node >/dev/null || { echo "❌ Falta Node.js 18 o superior: https://nodejs.org (versión LTS)"; falta=1; }
[ -n "$PY" ] || { echo "❌ Falta Python 3.9 o superior: https://www.python.org/downloads/"; falta=1; }
[ $falta = 1 ] && exit 1
$PY -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' || { echo "❌ Necesitas Python 3.9 o superior"; exit 1; }
if [ ! -x "$SKILL/.venv/bin/python" ]; then
  echo "→ Creando entorno de Python…"
  $PY -m venv "$SKILL/.venv"
  # Windows crea .venv/Scripts: enlazar .venv/bin para que las rutas de la skill funcionen igual.
  if [ -d "$SKILL/.venv/Scripts" ] && [ ! -e "$SKILL/.venv/bin" ]; then
    cmd //c mklink //J "$(cygpath -w "$SKILL/.venv/bin")" "$(cygpath -w "$SKILL/.venv/Scripts")" >/dev/null
  fi
fi
"$SKILL/.venv/bin/python" -c "import faster_whisper, numpy, cv2" 2>/dev/null || {
  echo "→ Instalando transcripción (faster-whisper) y detección de cara (OpenCV)…"
  "$SKILL/.venv/bin/python" -m pip install -q --upgrade pip
  "$SKILL/.venv/bin/python" -m pip install -q faster-whisper numpy opencv-python-headless pypdfium2 pillow edge-tts
}
if [ ! -d "$SKILL/engine/node_modules/remotion" ]; then
  echo "→ Instalando Remotion (motor de edición)…"
  (cd "$SKILL/engine" && npm install --silent)
fi
chmod +x "$SKILL"/scripts/*.sh 2>/dev/null || true
echo "✅ Listo: dependencias instaladas"
