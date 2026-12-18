"""vsl_cadena del metodo 6C sin cambios, salvo la linea de las manos y el encuadre: si la carpeta trae manos.txt o encuadre.txt, los reemplaza.
Uso: ~/herramientas/metodo-6c/.venv/bin/python gancho_cadena.py <carpeta> [opciones de vsl_cadena]"""
import os, sys
S = os.path.expanduser("~/herramientas/metodo-6c/scripts")
sys.path.insert(0, S)
os.chdir(S)
import vsl_cadena as v
m = os.path.join(os.path.abspath(sys.argv[1]), "manos.txt")
if os.path.exists(m):
    v.MANOS = open(m).read().strip()
e = os.path.join(os.path.abspath(sys.argv[1]), "encuadre.txt")
if os.path.exists(e):
    v.ENCUADRE = open(e).read().strip()

# Recuperar tareas ya pagadas (corte de luz, proceso cortado): si este mismo clip se pidio despues de lanzar la
# foto buena (.lanzado) y ApiMart lo completo, se baja en vez de pedirlo de nuevo.
import json as _json, time as _time, urllib.request as _ur
_orig = v.apimart.generar
_carpeta = os.path.abspath(sys.argv[1])
_desde = os.path.getmtime(os.path.join(_carpeta, ".lanzado")) - 5 if os.path.exists(os.path.join(_carpeta, ".lanzado")) else 1e18
_usadas = set()


def _ya_evaluadas(carpeta_clips):
    """tareas que ya pasaron por el control (estan en estado.json): no se recuperan, se piden nuevas"""
    try:
        e = _json.load(open(os.path.join(carpeta_clips, "estado.json")))["clips"]
    except Exception:
        return set()
    t = set()
    for v in e.values():
        if v.get("task"): t.add(v["task"])
        for i in v.get("intentos", []) if isinstance(v.get("intentos"), list) else []:
            if i.get("task"): t.add(i["task"])
    return t


def _generar(prompt, salida, *a, **k):
    reg = os.path.join(os.path.dirname(os.path.abspath(salida)), "registro-apimart.jsonl")
    _usadas.update(_ya_evaluadas(os.path.dirname(os.path.abspath(salida))))
    if os.path.exists(reg):
        for linea in reversed(open(reg).read().splitlines()):
            try:
                e = _json.loads(linea)
            except Exception:
                continue
            if e.get("salida") != salida or e.get("t", 0) < _desde or e["task"] in _usadas or e.get("recuperada"):
                continue
            _usadas.add(e["task"])
            for _ in range(120):
                d = (v.apimart.pedir("GET", "/tasks/" + e["task"]).get("data") or {})
                if d.get("status") == "completed":
                    url = d["result"]["videos"][0]["url"]
                    url = url[0] if isinstance(url, list) else url
                    _ur.urlretrieve(url, salida)
                    print("RECUPERADA", os.path.basename(salida), e["task"], flush=True)
                    return {"estado": "ok", "task": e["task"], "costo_usd": d.get("cost"), "salida": salida, "recuperada": True}
                if d.get("status") in ("failed", "cancelled"):
                    break
                _time.sleep(8)
            break
    return _orig(prompt, salida, *a, **k)


v.apimart.generar = _generar

v.main()
