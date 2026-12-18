#!/bin/zsh
# Vigila fotos-n-*.log: por cada foto nueva mide inclinacion; si |inclinacion| <= 9 lanza la generacion del proyecto.
S=$HOME/cerebro/_staging/${TANDA:?exporta TANDA=<carpeta de la tanda en _staging>}; P=$HOME/herramientas/metodo-6c/proyectos; L=$P/_ugc-dopamina/logs; mkdir -p $L
hechos=" "
while true; do
  for linea in $(cat $S/fotos-n-*.log $S/fotos-r-*.log 2>/dev/null | grep "^OK" | awk '{print $2}'); do
    [[ "$hechos" == *" $linea "* ]] && continue
    hechos="$hechos$linea "
    proy=${linea%-?}
    if [ -f $P/$proy/.lanzado ]; then echo "YA $linea (proyecto ya lanzado)"; continue; fi
    T=$L/tilt-$linea; mkdir -p $T
    python3 $HOME/herramientas/metodo-6c/6c.py foto_base.py $S/fotos/$linea.png $T >/dev/null 2>&1
    inc=$(cd $T && python3 $HOME/herramientas/metodo-6c/6c.py aceptar_caras.py --caras base.jpg 2>&1 | grep -o "inclinación *[-+0-9.]*°" | grep -o "[-+0-9.]*" | head -1)
    ok=$(python3 -c "print(1 if abs(float('${inc:-99}'))<=9 else 0)")
    if [ "$ok" = "1" ]; then
      cp $T/base.jpg $P/$proy/base.jpg; touch $P/$proy/.lanzado; echo "$linea" > $P/$proy/.foto
      nohup $HOME/herramientas/metodo-6c/.venv/bin/python $P/_ugc-dopamina/gancho_cadena.py $P/$proy --corte-extra 0.06 > $L/gen-$proy.log 2>&1 &
      echo "LANZADO $proy con $linea (inclinacion $inc)"
    else
      echo "TORCIDA $linea (inclinacion $inc)"
    fi
  done
  n=$(ls $P/v3-*/.lanzado 2>/dev/null | wc -l | tr -d ' ')
  [ "$n" -ge ${TOTAL:-6} ] && { echo "TODOS LANZADOS"; exit 0; }
  sleep 15
done
