#!/usr/bin/env python3
"""Convierte portada + paginas elegidas del PDF REAL a PNG para PdfPreview.
Uso: pdf_a_png.py <producto.pdf> <carpeta public/pdf> [--paginas 2,5,9] [--ancho 1400]
Deja cover.png (pagina 1) y p01.png, p02.png... (las paginas pedidas, en orden)."""
import argparse, os, sys
import pypdfium2 as pdfium

ap = argparse.ArgumentParser()
ap.add_argument("pdf"); ap.add_argument("salida")
ap.add_argument("--paginas", default="2,3,4", help="numeros de pagina (1 = portada), separados por coma")
ap.add_argument("--ancho", type=int, default=1400)
a = ap.parse_args()

doc = pdfium.PdfDocument(a.pdf)
os.makedirs(a.salida, exist_ok=True)

def guardar(n, nombre):
    if n < 1 or n > len(doc):
        sys.exit(f"Pagina {n} fuera de rango (el PDF tiene {len(doc)})")
    pg = doc[n - 1]
    w = pg.get_size()[0]
    img = pg.render(scale=a.ancho / w).to_pil().convert("RGB")
    img.save(os.path.join(a.salida, nombre))
    print(f"pagina {n} -> {nombre} ({img.width}x{img.height})")

guardar(1, "cover.png")
for i, n in enumerate([int(x) for x in a.paginas.split(",") if x.strip()], 1):
    guardar(n, f"p{i:02d}.png")
