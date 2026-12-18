#!/usr/bin/env python3
"""hoja_cuadros.py — arma hojas de contactos (fotogramas con su segundo) de un video para MIRARLO como lo mira una persona.

Uso:  py -3 hoja_cuadros.py anuncio.mp4 [--fps 2] [--cols 6] [--filas 2] [--salida carpeta]
Escribe hoja_01.jpg, hoja_02.jpg ... y despues hay que ABRIR cada imagen (con la herramienta de lectura de imagenes).
Un video que no se miro cuadro por cuadro no esta revisado. 2 fps = un cuadro cada 0,5 s (el ritmo del gancho se ve ahi).
Necesita ffmpeg. Si no encuentra fuente para el rotulo, las hojas salen sin segundos (se avisa).
"""
import argparse, subprocess, sys, os, glob
FUENTES = ["C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--fps", type=float, default=2); ap.add_argument("--cols", type=int, default=6)
ap.add_argument("--filas", type=int, default=2); ap.add_argument("--salida", default=None)
a = ap.parse_args()
out = a.salida or os.path.join(os.path.dirname(os.path.abspath(a.video)), "hojas_" + os.path.splitext(os.path.basename(a.video))[0])
os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, "hoja_*.jpg")): os.remove(f)
fuente = next((f for f in FUENTES if os.path.exists(f)), None)
vf = f"fps={a.fps},scale=270:480"
if fuente:
    ff = fuente.replace(":", "\\:")
    vf += f",drawtext=fontfile='{ff}':text='%{{pts\\:hms}}':x=8:y=8:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6"
else:
    print("AVISO: sin fuente del sistema, las hojas salen sin segundos (cada cuadro = 1/fps s, en orden).", file=sys.stderr)
vf += f",tile={a.cols}x{a.filas}"
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", vf, "-qscale:v", "3", os.path.join(out, "hoja_%02d.jpg")], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
hojas = sorted(glob.glob(os.path.join(out, "hoja_*.jpg")))
print(f"{len(hojas)} hojas en {out}")
for h in hojas: print(" ", h)
