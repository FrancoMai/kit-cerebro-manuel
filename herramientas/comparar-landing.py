#!/usr/bin/env python3
"""Captura dos URLs a ancho de celular y las pega lado a lado (original | copia) para auditar un clon.
Uso: comparar-landing.py <url_original> <url_copia> <salida.png> [alto=9000]"""
import subprocess, sys, os, tempfile
from PIL import Image
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
def shot(url, out, h):
    subprocess.run([CH, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.gettempdir()}/cmp-chrome", f"--window-size=500,{h}",
                    "--hide-scrollbars", "--virtual-time-budget=9000", f"--screenshot={out}", url], capture_output=True)
    return Image.open(out).convert("RGB")
a, b, o = sys.argv[1:4]; h = int(sys.argv[4]) if len(sys.argv) > 4 else 9000
d = tempfile.mkdtemp(); A = shot(a, d + "/a.png", h); B = shot(b, d + "/b.png", h)
H = max(A.size[1], B.size[1]); W = A.size[0] + B.size[0] + 20
im = Image.new("RGB", (W, H), (200, 0, 0)); im.paste(A, (0, 0)); im.paste(B, (A.size[0] + 20, 0)); im.save(o); print(o, im.size)
