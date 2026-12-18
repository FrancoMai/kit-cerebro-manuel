#!/bin/zsh
# Cola SEGURA para un M1 de 8 GB: 1 generacion + 1 post-proceso a la vez, todo en baja prioridad (nucleos de eficiencia),
# con freno por carga, swap y temperatura. Uso: v3_seguro.sh gen | v3_seguro.sh post
P=$HOME/herramientas/metodo-6c/proyectos; E=$P/_ugc-dopamina; L=$E/logs
ORDEN=(v3-en-01-selfie v3-en-03-podcast v3-en-02-restaurante v3-en-06-chimenea v3-fr-02-restaurante v3-fr-03-podcast v3-fr-05-auto v3-en-04-pareja v3-en-05-auto v3-fr-04-pareja v3-fr-06-chimenea v3-fr-01-selfie)
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 REMOTION_CONC=2
fresco() {  # espera hasta que la maquina este tranquila
  while true; do
    carga=$(sysctl -n vm.loadavg | awk '{print $2}')
    libre=$(memory_pressure 2>/dev/null | grep -o "free percentage: [0-9]*" | grep -o "[0-9]*$")
    limite=$(pmset -g therm 2>/dev/null | grep -o "CPU_Speed_Limit[^0-9]*[0-9]*" | grep -o "[0-9]*$")
    if (( carga < 7 )) && (( ${libre:-50} >= 18 )) && (( ${limite:-100} >= 100 )); then return; fi
    echo "$(date +%H:%M) PAUSA carga=$carga memoria_libre=${libre}% limite_cpu=${limite:-100}"
    sleep 60
  done
}
corre() { taskpolicy -b "$@"; }
generado() { python3 -c "
import json,sys
c='$P/$1'; g=json.load(open(c+'/guion.json')); n=sum(len(t) for t in g['tramos'])
try: e=json.load(open(c+'/clips/estado.json'))['clips']
except Exception: sys.exit(1)
sys.exit(0 if sum(1 for v in e.values() if v.get('ok'))>=n else 1)"; }
if [ "$1" = "gen" ]; then
  for vuelta in 1 2; do
  for p in $ORDEN; do
    [ -f $P/$p/.generado ] && continue
    c=$P/$p
    for intento in 1 2; do
      generado $p && break
      fresco
      if [ "$intento" = "2" ] || grep -q "FALLÓ" $L/gen-$p.log 2>/dev/null; then
        python3 - $c <<'PY'
import json,sys
c=sys.argv[1]
try: e=json.load(open(c+"/clips/estado.json"))
except Exception: sys.exit()
g=json.load(open(c+"/guion.json"))
for n,t in enumerate(g["tramos"]):
    for i,cl in enumerate(t):
        if not e["clips"].get(f"t{n}-c{i+1:02d}",{}).get("ok") and i>0: cl["reanclar"]=True
json.dump(g,open(c+"/guion.json","w"),ensure_ascii=False,indent=1)
PY
      fi
      [ -f $L/gen-$p.log ] && mv $L/gen-$p.log $L/gen-$p-$(date +%H%M%S).log
      echo "$(date +%H:%M) GENERANDO $p (intento $intento)"
      corre $HOME/herramientas/metodo-6c/.venv/bin/python $E/gancho_cadena.py $c --corte-extra 0.06 > $L/gen-$p.log 2>&1
      grep -E "^t[0-9]-c|costo_total" $L/gen-$p.log | cut -c1-120 | sed "s/^/   $p /"
    done
    generado $p && { touch $c/.generado; echo "$(date +%H:%M) GENERADO $p"; } || echo "$(date +%H:%M) FALLA-GEN $p"
  done
  done
  echo "GEN TERMINADA"
else
  while true; do
    pend=0
    for p in $ORDEN; do
      c=$P/$p
      [ -f $c/.render ] && continue; [ -f $c/.falla ] && continue
      pend=1
      [ -f $c/.generado ] || continue
      if [ ! -f $c/.montado ]; then
        fresco; echo "$(date +%H:%M) MONTANDO $p"
        nice -n 10 python3 $HOME/herramientas/metodo-6c/6c.py ritmo_natural.py $c > $L/ritmo-$p.log 2>&1
        T=$(grep -o '"total": [0-9.]*' $L/ritmo-$p.log | tail -1 | awk '{print $2}')
        python3 $E/montar_rapido.py $c $T $L/montaje-$p.log > /dev/null 2>&1
        pkill -f "remotion render src/index.ts VslPalabra" 2>/dev/null
        for q in $(pgrep -f "metodo-6c/remotion/node_modules/.remotion/chrome-headless-shell"); do [ "$(ps -o ppid= -p $q | tr -d ' ')" = "1" ] && kill $q 2>/dev/null; done
        if [ -f $HOME/herramientas/metodo-6c/remotion/public/proyectos-$p-warp.mp4 ] && [ -f $c/montaje/props.json ]; then touch $c/.montado; echo "$(date +%H:%M) MONTADO $p"; else echo "$(date +%H:%M) FALLA $p montaje"; touch $c/.falla; continue; fi
      fi
      fresco; echo "$(date +%H:%M) RENDERIZANDO $p"
      (cd $E && python3 -c "
import subprocess
try: subprocess.run(['nice','-n','10','python3','armar3.py','$p'],timeout=2700,stdout=open('$L/render-$p.log','w'),stderr=subprocess.STDOUT)
except subprocess.TimeoutExpired: pass")
      for q in $(pgrep -f "_ugc-dopamina/node_modules/.remotion/chrome-headless-shell|metodo-6c/remotion/node_modules/.remotion/chrome-headless-shell"); do [ "$(ps -o ppid= -p $q | tr -d ' ')" = "1" ] && kill $q 2>/dev/null; done
      if [ -f $E/salida/$p.mp4 ] && grep -q "^listo" $L/render-$p.log; then touch $c/.render; echo "$(date +%H:%M) RENDER $p listo"; else echo "$(date +%H:%M) FALLA $p render: $(grep -v objc $L/render-$p.log | tail -3 | tr '\n' ' ' | cut -c1-220)"; touch $c/.falla; fi
    done
    [ "$pend" = "0" ] && { echo "POST TERMINADO"; exit 0; }
    sleep 30
  done
fi
