#!/usr/bin/env python3
"""Baja sonidos cortos (whoosh, click, golpe) de Openverse, solo licencias aptas para anuncios pagos.
Uso: openverse.py "consulta" <carpeta> [--n 8] [--max-seg 3] [--prefijo wh]
- Licencias: solo CC0 y CC BY (sin NC = no comercial, sin ND = no se puede editar, sin SA).
- Sin clave: la API publica de Openverse no pide registro. Anota autor y origen en creditos.json
  (mismo formato que pixabay.py) para poner el credito en el LEEME.
- Solo duraciones cortas (--max-seg), porque son efectos, no musica.
"""
import argparse, json, re, sys, urllib.parse, urllib.request
from pathlib import Path

UA = {"User-Agent": "cerebro-anuncios/1.0 (uso personal, anuncios comerciales)"}
API = "<URL>"
LICENCIAS = {"cc0", "by"}  # sin nc, sin nd, sin sa


def pedir(url, binario=False):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
    return r.read() if binario else json.load(r)


ap = argparse.ArgumentParser()
ap.add_argument("consulta")
ap.add_argument("carpeta")
ap.add_argument("--n", type=int, default=8)
ap.add_argument("--max-seg", type=float, default=3.0)
ap.add_argument("--prefijo", default="")
a = ap.parse_args()

dest = Path(a.carpeta)
dest.mkdir(parents=True, exist_ok=True)
pref = a.prefijo or re.sub(r"[^a-z0-9]", "", a.consulta.lower())[:6]
# page_size: tope sin clave = 20 (con 40 la API responde HTTP 401)
q = {"q": a.consulta, "license": "cc0,by", "page_size": 20, "mature": "false"}
try:
    datos = pedir(API + "?" + urllib.parse.urlencode(q))
except urllib.error.HTTPError as e:
    sys.exit(f"Openverse respondio HTTP {e.code}")

cred_path = dest / "creditos.json"
cred = json.loads(cred_path.read_text(encoding="utf-8")) if cred_path.exists() else {}
hechos = []
for r in datos.get("results", []):
    if len(hechos) >= a.n:
        break
    lic = (r.get("license") or "").lower()
    if lic not in LICENCIAS:
        continue  # red de seguridad: la API ya filtra, esto evita sorpresas
    dur = (r.get("duration") or 0) / 1000.0
    if dur and dur > a.max_seg:
        continue
    url = r.get("url")
    if not url:
        continue
    ext = "." + url.rsplit(".", 1)[-1].split("?")[0].lower()
    if ext not in (".mp3", ".ogg", ".wav", ".oga", ".flac"):
        continue
    nombre = f"{pref}{r['id'][:8]}{ext}"
    f = dest / nombre
    if not f.exists():
        try:
            f.write_bytes(pedir(url, binario=True))
        except Exception as e:
            print("no bajo", nombre, type(e).__name__)
            continue
    cred[nombre] = {
        "licencia": f"{lic} {r.get('license_version') or ''}".strip(),
        "titulo": r.get("title"),
        "autor": r.get("creator"),
        "pagina": r.get("foreign_landing_url"),
        "origen": "openverse",
        "consulta": a.consulta,
    }
    hechos.append(f)

cred_path.write_text(json.dumps(cred, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(hechos)} sonidos en {dest} (de {datos.get('result_count', '?')} resultados)")
for f in hechos:
    print(" ", f.name, "|", cred[f.name]["licencia"], "|", cred[f.name]["titulo"])
