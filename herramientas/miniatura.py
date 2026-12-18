#!/usr/bin/env python3
"""miniatura.py — achica una captura o imagen a 1024 px de ancho en JPEG.

POR QUE EXISTE
  Leer un PNG completo con la herramienta Read mete 90-170 mil tokens por imagen
  en el chat, y cada turno siguiente los relee del cache (2026-11-07: 417 veces).
  Esta miniatura pesa una fraccion y se ve bien para revisar.

USO
  py -3 miniatura.py <ruta> [<ruta> ...]
  Escribe <nombre>-mini.jpg al lado de cada original y muestra la ruta.
  Leer el -mini.jpg con Read. El original NO se toca.
  py -3 miniatura.py --par <original> <copia>
  Une las dos lado a lado a 512 px c/u (calidad 70) en <copia>-par.jpg: UNA
  sola lectura para comparar clon vs original (2026-11-19: el clon NL leyo
  minis de 100-470 KB, cada una 3-4 veces).
"""
import sys
from pathlib import Path

from PIL import Image

ANCHO_MAX = 1024
CALIDAD = 85


def achicar(ruta: Path) -> Path:
    destino = ruta.with_name(ruta.stem + "-mini.jpg")
    with Image.open(ruta) as img:
        img = img.convert("RGB")
        if img.width > ANCHO_MAX:
            alto = round(img.height * ANCHO_MAX / img.width)
            img = img.resize((ANCHO_MAX, alto), Image.LANCZOS)
        img.save(destino, "JPEG", quality=CALIDAD, optimize=True)
    return destino


def par(a: Path, b: Path) -> Path:
    ims = []
    for r in (a, b):
        im = Image.open(r).convert("RGB")
        im = im.resize((512, round(im.height * 512 / im.width)), Image.LANCZOS)
        ims.append(im)
    lienzo = Image.new("RGB", (1032, max(i.height for i in ims)), "white")
    lienzo.paste(ims[0], (0, 0)); lienzo.paste(ims[1], (520, 0))
    destino = b.with_name(b.stem + "-par.jpg")
    lienzo.save(destino, "JPEG", quality=70, optimize=True)
    return destino


def main() -> int:
    if len(sys.argv) == 4 and sys.argv[1] == "--par":
        print(par(Path(sys.argv[2]), Path(sys.argv[3])))
        return 0
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    rc = 0
    for arg in sys.argv[1:]:
        ruta = Path(arg)
        if not ruta.is_file():
            print(f"no existe: {ruta}", file=sys.stderr)
            rc = 1
            continue
        print(achicar(ruta))
    return rc


if __name__ == "__main__":
    sys.exit(main())
