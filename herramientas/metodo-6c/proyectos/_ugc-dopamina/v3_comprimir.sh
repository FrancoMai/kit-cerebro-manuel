#!/bin/zsh
# Comprime a <10 MB (x264 2 pasadas) cada video V3 renderizado que todavia no se comprimio. Baja prioridad, de a uno.
E=$HOME/herramientas/metodo-6c/proyectos/_ugc-dopamina; D=$HOME/cerebro/_staging/${TANDA:?exporta TANDA=<carpeta de la tanda en _staging>}/drive; mkdir -p $D
for f in $E/salida/v3-*.mp4; do
  n=${f:t:r}; [[ "$n" == *-v1 ]] && continue
  [ -f $HOME/herramientas/metodo-6c/proyectos/$n/.render ] || continue
  o=$D/${(U)n[1,5]}${n[6,-1]}.mp4
  [ -f $o ] && [ $o -nt $f ] && continue
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
  vb=$(python3 -c "print(int((9.4*8*1024*1024/$dur - 128000)/1000))")
  taskpolicy -b ffmpeg -v error -y -i $f -c:v libx264 -preset slow -tune animation -threads 2 -b:v ${vb}k -pass 1 -passlogfile /tmp/v3x264_$n -an -f mp4 /dev/null && \
  taskpolicy -b ffmpeg -v error -y -i $f -c:v libx264 -preset slow -tune animation -threads 2 -b:v ${vb}k -pass 2 -passlogfile /tmp/v3x264_$n -pix_fmt yuv420p -profile:v high -c:a aac -b:a 128k -movflags +faststart $o
  echo "COMPRIMIDO ${o:t} $(stat -f%z $o)"
done
