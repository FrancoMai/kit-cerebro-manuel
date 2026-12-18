"""Baja clips verticales de Pexels (licencia libre: <URL>).

Uso: py -3 bajar_pexels.py "<busqueda>" <cantidad> <carpeta_destino>
Guarda cada clip como <slug>.mp4 y deja fuentes.json con la URL de la pagina de origen.
"""
import sys
# RETIRADO (Franco, 2026-11-16): Pexels prohibido. La base visual sale solo de TikTok (regla 63).
sys.exit("Pexels retirado por orden de Franco (2026-11-16). Usar TikTok (regla 63).")
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"


def get(url):
    # urllib da 403 en Pexels; curl sí pasa.
    return subprocess.run(["curl", "-s", "-L", "-m", "120", "-A", UA, url], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def buscar(query):
    q = urllib.parse.quote(query)
    html = get(f"<URL>")
    slugs = re.findall(r"/video/([a-z0-9-]+-\d{5,})/", html)
    return list(dict.fromkeys(slugs))


def vertical(slug):
    html = get(f"<URL>")
    files = re.findall(r"<URL>"'\s<]+?_1080_1920_25fps\.mp4", html)
    if not files:
        files = re.findall(r"<URL>"'\s<]+?_720_1280_25fps\.mp4", html)
    return files[0] if files else None


def main():
    query, n, destino = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    os.makedirs(destino, exist_ok=True)
    meta_path = os.path.join(destino, "fuentes.json")
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else []
    hechos = 0
    for slug in buscar(query):
        if hechos >= n:
            break
        url = vertical(slug)
        if not url:
            continue
        nombre = slug + ".mp4"
        ruta = os.path.join(destino, nombre)
        subprocess.run(["curl", "-s", "-L", "-m", "300", "-A", UA, "-o", ruta, url], check=True)
        meta.append({"archivo": nombre, "busqueda": query, "pagina": f"<URL>", "licencia": "Pexels (libre, sin atribucion obligatoria)"})
        hechos += 1
        print("OK", nombre)
    json.dump(meta, open(meta_path, "w"), indent=2, ensure_ascii=False)
    print(f"{hechos} clips en {destino}")


if __name__ == "__main__":
    main()
