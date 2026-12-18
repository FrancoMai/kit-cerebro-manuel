#!/bin/zsh
# uso: v3_lanzar.sh <proyecto> <foto.png>  -> base.jpg, mide inclinacion y genera todos los clips en segundo plano
P=$HOME/herramientas/metodo-6c/proyectos; L=$HOME/herramientas/metodo-6c/proyectos/_ugc-dopamina/logs; mkdir -p $L
python3 $HOME/herramientas/metodo-6c/6c.py foto_base.py "$2" $P/$1 >/dev/null 2>&1
(cd $P/$1 && python3 $HOME/herramientas/metodo-6c/6c.py aceptar_caras.py --caras base.jpg 2>&1 | grep "base.jpg")
nohup $HOME/herramientas/metodo-6c/.venv/bin/python $P/_ugc-dopamina/gancho_cadena.py $P/$1 --corte-extra 0.06 > $L/gen-$1.log 2>&1 &
echo "lanzado $1"
