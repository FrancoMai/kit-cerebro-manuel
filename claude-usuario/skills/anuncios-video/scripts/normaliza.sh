#!/bin/bash
# Normaliza a -14 LUFS en dos pasadas (la de una sola pasada se quedo en -15,1). Uso: normaliza.sh <entrada con audio> <salida.wav>
set -u
J=$(ffmpeg -hide_banner -nostats -i "$1" -vn -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | tr -d '\r')
val() { echo "$J" | sed -n "s/.*\"$1\" *: *\"\([^\"]*\)\".*/\1/p" | tail -1; }
ffmpeg -v error -y -i "$1" -vn -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(val input_i):measured_TP=$(val input_tp):measured_LRA=$(val input_lra):measured_thresh=$(val input_thresh):offset=$(val target_offset):linear=true" -ar 48000 "$2"
