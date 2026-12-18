#!/usr/bin/env python3
"""Crea la carpeta de un video de la tanda: copia template-anuncio/ a <carpeta>/remotion y enlaza node_modules al engine.
Uso: nuevo_video.py <carpeta del video>        (ej. tanda-01/ps1-dolor)
Despues: poner en <carpeta>/remotion/public/ : voz.wav (o cam.mp4), pdf/ (pdf_a_png.py), img/ ; escribir src/words.ts y src/video.tsx.
Render: bash scripts/render.sh <carpeta> <salida.mp4>   (render.sh espera <carpeta>/remotion)"""
import shutil, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
dest = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else sys.exit(__doc__)
rem = dest / "remotion"
if rem.exists():
    sys.exit(f"Ya existe {rem}: no se pisa.")
dest.mkdir(parents=True, exist_ok=True)
shutil.copytree(SKILL / "template-anuncio", rem)
(rem / "public" / "img").mkdir(parents=True, exist_ok=True)
(rem / "out").mkdir(exist_ok=True)
# El arranque es el MOLDE APROBADO (references/plantilla-v3.tsx), no el video.tsx viejo del template (tarjeta + PDF quieto =
# diapositiva). Cambio 2026-11-05: el primer video de Fran salio asi por partir del archivo viejo.
shutil.copyfile(SKILL / "references" / "plantilla-v3.tsx", rem / "src" / "video.tsx")
for d in ("foto", "clip", "page", "bono", "s"):
    (rem / "public" / d).mkdir(parents=True, exist_ok=True)
target = SKILL / "engine" / "node_modules"
if not target.exists():
    sys.exit("Falta engine/node_modules: correr scripts/setup.sh primero.")
link = rem / "node_modules"
if sys.platform == "win32":  # union (junction): no pide permisos de administrador
    subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True, stdout=subprocess.DEVNULL)
else:
    link.symlink_to(target)
print(f"Listo: {rem}\nsrc/video.tsx YA es el molde aprobado (plantilla-v3): editar solo su bloque CONFIG y src/words.ts.")
print("Poner voz.wav en public/, fotos en public/foto, clips en public/clip, paginas del PDF en public/page, sonidos del pack en public/s.")
print("Al terminar el render: py -3 <GUIA>/medir_video.py <mp4>  (compuerta de dinamismo; si no pasa, no se entrega).")
