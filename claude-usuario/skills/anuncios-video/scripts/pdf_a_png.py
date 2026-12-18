#!/usr/bin/env python3
"""Convierte portada + paginas elegidas del PDF REAL a PNG para PdfPreview.
Uso: pdf_a_png.py <producto.pdf> <carpeta public/pdf> [--paginas 2,5,9] [--ancho 1400]
Deja cover.png (pagina 1) y p01.png, p02.png... (las paginas pedidas, en orden).
Con --jpg (molde v3): deja p1.jpg, p25.jpg... con el numero REAL de pagina, listas para public/page/ (usar --ancho 1000)."""
import argparse, os, sys
import pypdfium2 as pdfium

ap = argparse.ArgumentParser()
ap.add_argument("pdf"); ap.add_argument("salida")
ap.add_argument("--paginas", default="2,3,4", help="numeros de pagina (1 = portada), separados por coma")
ap.add_argument("--ancho", type=int, default=1400)
ap.add_argument("--jpg", action="store_true", help="p<numero real>.jpg, sin cover.png")
a = ap.parse_args()

doc = pdfium.PdfDocument(a.pdf)
os.makedirs(a.salida, exist_ok=True)

def guardar(n, nombre):
    if n < 1 or n > len(doc):
        sys.exit(f"Pagina {n} fuera de rango (el PDF tiene {len(doc)})")
    pg = doc[n - 1]
    w = pg.get_size()[0]
    img = pg.render(scale=a.ancho / w).to_pil().convert("RGB")
    img.save(os.path.join(a.salida, nombre), **({"quality": 88} if nombre.endswith(".jpg") else {}))
    print(f"pagina {n} -> {nombre} ({img.width}x{img.height})")

if a.jpg:
    for n in [int(x) for x in a.paginas.split(",") if x.strip()]:
        guardar(n, f"p{n}.jpg")
    sys.exit(0)
guardar(1, "cover.png")
for i, n in enumerate([int(x) for x in a.paginas.split(",") if x.strip()], 1):
    guardar(n, f"p{i:02d}.png")
