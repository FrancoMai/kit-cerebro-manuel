#!/usr/bin/env python3
"""Genera imagenes con APIMart (gpt-image-2 por defecto) desde un archivo de piezas JSON.

Uso:
    python3 ~/herramientas/apimart_imagen.py piezas.json carpeta_salida [--modelo gpt-image-2]

piezas.json = lista de {"slug": "01-algo", "prompt": "...", "size": "4:5",
                        "resolution": "2k", "refs": ["<URL>", ...]}
Cada llamada GASTA SALDO (~0,05 USD por imagen 1k-2k, doc oficial 2026-10-14):
correr solo con orden del dueno. La clave sale de APIMART_API_KEY o de ~/.zshrc;
nunca se imprime.
"""
import json, os, re, sys, time, urllib.request

API = "https://api.apimart.ai/v1"


def clave():
    k = os.environ.get("APIMART_API_KEY")
    if k:
        return k
    for linea in open(os.path.expanduser("~/.zshrc")):
        m = re.match(r'\s*export\s+APIMART_API_KEY="?([^"\s]+)"?', linea)
        if m:
            k = m.group(1)
    if not k:
        sys.exit("Falta APIMART_API_KEY")
    return k


def pedir(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(
        API + ruta, method=metodo,
        data=json.dumps(cuerpo).encode() if cuerpo else None,
        headers={"Authorization": "Bearer " + clave(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def generar(pieza, salida, modelo):
    cuerpo = {"model": modelo, "prompt": pieza["prompt"], "n": 1,
              "size": pieza.get("size", "4:5"), "resolution": pieza.get("resolution", "2k")}
    if pieza.get("refs"):
        cuerpo["image_urls"] = pieza["refs"]
    tarea = pedir("POST", "/images/generations", cuerpo)["data"][0]["task_id"]
    for _ in range(90):
        time.sleep(6)
        d = pedir("GET", "/tasks/" + tarea)["data"]
        if d["status"] == "completed":
            url = d["result"]["images"][0]["url"][0]
            destino = os.path.join(salida, pieza["slug"] + ".png")
            urllib.request.urlretrieve(url, destino)
            return destino, d.get("cost")
        if d["status"] == "failed":
            return None, (d.get("error") or {}).get("message", "fallo sin mensaje")
    return None, "timeout"


if __name__ == "__main__":
    piezas = json.load(open(sys.argv[1]))
    salida = sys.argv[2]
    modelo = sys.argv[sys.argv.index("--modelo") + 1] if "--modelo" in sys.argv else "gpt-image-2"
    solo = sys.argv[sys.argv.index("--solo") + 1].split(",") if "--solo" in sys.argv else None
    os.makedirs(salida, exist_ok=True)
    for p in piezas:
        if solo and p["slug"] not in solo:
            continue
        try:
            archivo, info = generar(p, salida, modelo)
        except Exception as e:  # sigue con la proxima pieza
            archivo, info = None, str(e)
        print(("OK   " if archivo else "FALLA") + " " + p["slug"] + " -> " + str(archivo or info)
              + ("  costo=" + str(info) if archivo else ""), flush=True)
