#!/bin/bash
# Render del molde: borra lo viejo, renderiza, normaliza a -14 LUFS y comprueba el ARCHIVO final.
# Uso: render_seguro.sh <carpeta del video (con remotion/)> <salida.mp4> [concurrencia=3]
# Sale con error si falta algo o el archivo no es nuevo. Un log verde no alcanza: el render puede fallar y dejar el viejo.
set -u
WORK="$(cd "$1" && pwd)"; OUT="$2"; CONC="${3:-3}"
case "$OUT" in /*|[A-Za-z]:*) ;; *) OUT="$PWD/$OUT" ;; esac  # ruta relativa: desde donde se llamo, no desde remotion/
cd "$WORK/remotion" || exit 1
mkdir -p out "$(dirname "$OUT")"
rm -f out/render.mp4 "$OUT"
INI=$(date +%s)
npx remotion render src/index.ts Main out/render.mp4 --crf=18 --concurrency="$CONC" --timeout=240000 --log=error
RC=$?
if [ "$RC" -ne 0 ] || [ ! -s out/render.mp4 ]; then echo "FALLO: el render salio con codigo $RC o sin archivo."; exit 2; fi
bash "$(dirname "$(readlink -f "$0")")/normaliza.sh" out/render.mp4 "$WORK/voz_sfx.wav" || { echo "FALLO: volumen."; exit 3; }
ffmpeg -v error -y -i out/render.mp4 -i "$WORK/voz_sfx.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$OUT" || { echo "FALLO: union."; exit 4; }
[ -s "$OUT" ] || { echo "FALLO: no existe $OUT."; exit 5; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
RES=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 "$OUT")
LUFS=$(ffmpeg -hide_banner -i "$OUT" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | tr -s ' ')
HOJA="${OUT%.mp4}-hoja.jpg"
ffmpeg -v error -y -i "$OUT" -vf "fps=1/2,scale=216:-1,tile=8x4" -frames:v 1 "$HOJA"
echo "OK $OUT"
echo "duracion=$D resolucion=$RES volumen=$LUFS bytes=$(stat -c %s "$OUT") render_seg=$(( $(date +%s) - INI ))"
echo "hoja=$HOJA (abrirla: un cuadro cada 2 s)"
