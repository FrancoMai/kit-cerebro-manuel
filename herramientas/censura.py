#!/usr/bin/env python3
"""Pinta un brochazo rojo opaco ENCIMA de una palabra (los modelos lo dejan detras).

Uso:
    python3 censura.py entrada.png salida.png X0 Y0 X1 Y1 [--recorte vista.png]

X0..Y1 = caja en pixeles de la imagen original sobre las letras a tapar (dejar visibles
la primera y la ultima letra). Ubicarla con --recorte y mirar la vista antes de entregar.
Requiere Pillow (en un venv: python3 -m venv v && v/bin/pip install pillow).
"""
import random, sys
from PIL import Image, ImageDraw, ImageFilter

ent, sal = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7])
random.seed(7)
im = Image.open(ent).convert("RGB")
m = Image.new("L", im.size, 0)
d = ImageDraw.Draw(m)
r = max(8, (y1 - y0) // 5)
for i in range(60):
    t = i / 59
    x = x0 + (x1 - x0) * t
    yc = (y0 + y1) / 2 - (y1 - y0) * 0.08 * t + random.uniform(-2, 2)
    h = (y1 - y0) / 2 * random.uniform(0.85, 1.03)
    d.ellipse([x - r, yc - h, x + r, yc + h], fill=255)
for _ in range(36):
    x = random.uniform(x0, x1)
    y = random.choice([y0 + 2, y1 - 6]) + random.uniform(-3, 3)
    d.line([x, y, x + random.uniform(8, 22), y + random.uniform(-2, 2)],
           fill=random.randint(150, 255), width=random.randint(2, 4))
m = m.filter(ImageFilter.GaussianBlur(1.2))
rojo = Image.new("RGB", im.size, (205, 22, 24))
ruido = Image.effect_noise(im.size, 18).convert("L").point(lambda v: 255 if v > 120 else 140)
rojo = Image.composite(rojo, Image.new("RGB", im.size, (170, 12, 16)), ruido)
im = Image.composite(rojo, im, m)
im.save(sal)
if "--recorte" in sys.argv:
    pad = 120
    im.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad)).save(
        sys.argv[sys.argv.index("--recorte") + 1])
