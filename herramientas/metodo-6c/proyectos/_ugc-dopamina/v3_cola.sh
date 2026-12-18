#!/bin/zsh
# Cola V3: por cada proyecto generado -> (reintento con reancla si fallo) -> ritmo + montaje (timeout) -> armar3 + render. De a uno.
P=$HOME/herramientas/metodo-6c/proyectos; E=$P/_ugc-dopamina; L=$E/logs; M="python3 $HOME/herramientas/metodo-6c/6c.py"
conto() { python3 -c "
import subprocess,sys
try: r=subprocess.run(sys.argv[2:],timeout=int(sys.argv[1]),stdout=open(sys.argv[2+0] if False else '/dev/null','w'),stderr=subprocess.STDOUT); print(r.returncode)
except subprocess.TimeoutExpired: print('timeout')" "$@"; }
while true; do
  pend=0
  for c in $P/v3-*(N/); do
    p=${c:t}
    [ -f $c/.lanzado ] || { pend=1; continue; }
    [ -f $c/.render ] && continue
    [ -f $c/.falla ] && continue
    pend=1
    grep -q "costo_total_usd" $L/gen-$p.log 2>/dev/null || continue
    pgrep -f "gancho_cadena.py $c " >/dev/null && continue
    if grep -q "FALLÓ" $L/gen-$p.log; then
      if [ -f $c/.reintento ]; then echo "FALLA $p (sigue fallando despues del reintento)"; touch $c/.falla; continue; fi
      python3 - $c <<'PY'
import json,sys
c=sys.argv[1]; e=json.load(open(c+"/clips/estado.json")); g=json.load(open(c+"/guion.json"))
for n,t in enumerate(g["tramos"]):
    for i,cl in enumerate(t):
        k=f"t{n}-c{i+1:02d}"
        if not e["clips"].get(k,{}).get("ok"): cl["reanclar"]=True
json.dump(g,open(c+"/guion.json","w"),ensure_ascii=False,indent=1)
PY
      touch $c/.reintento; echo "REINTENTO $p (reancla en los clips que fallaron)"
      $HOME/herramientas/metodo-6c/.venv/bin/python $E/gancho_cadena.py $c --corte-extra 0.06 > $L/gen-$p.log 2>&1
      continue
    fi
    if [ ! -f $c/.montado ]; then
      $M ritmo_natural.py $c > $L/ritmo-$p.log 2>&1
      T=$(grep -o '"total": [0-9.]*' $L/ritmo-$p.log | tail -1 | awk '{print $2}')
      python3 -c "
import subprocess,sys
try: subprocess.run(sys.argv[1:],timeout=900,stdout=open('$L/montaje-$p.log','w'),stderr=subprocess.STDOUT)
except subprocess.TimeoutExpired: pass" python3 $HOME/herramientas/metodo-6c/6c.py montar_warp.py $c --ref-json $c/ritmo.json --total $T --cada 2 --enfoque 0.12 --grano 0.6 --audio-limpio --nr 10 --brillo-voz 4 --lufs -13.2 --retraso-audio 0.04
      for q in $(pgrep -f "metodo-6c/remotion/node_modules/.remotion/chrome-headless-shell"); do [ "$(ps -o ppid= -p $q | tr -d ' ')" = "1" ] && kill $q 2>/dev/null; done
      if [ -f $HOME/herramientas/metodo-6c/remotion/public/proyectos-$p-warp.mp4 ] && [ -f $c/montaje/props.json ]; then touch $c/.montado; echo "MONTADO $p (total $T s antes de acelerar)"; else echo "FALLA $p (montaje sin toma limpia)"; touch $c/.falla; continue; fi
    fi
    (cd $E && python3 -c "
import subprocess,sys
try: r=subprocess.run(['python3','armar3.py','$p'],timeout=1500,stdout=open('$L/render-$p.log','w'),stderr=subprocess.STDOUT); print(r.returncode)
except subprocess.TimeoutExpired: print('timeout')") > $L/render-$p.rc
    if [ -f $E/salida/$p.mp4 ] && grep -q "listo" $L/render-$p.log; then touch $c/.render; echo "RENDER $p listo"; else echo "FALLA $p (render: $(tail -2 $L/render-$p.log | tr '\n' ' ' | cut -c1-200))"; touch $c/.falla; fi
  done
  [ "$pend" = "0" ] && { echo "COLA TERMINADA"; exit 0; }
  sleep 20
done
