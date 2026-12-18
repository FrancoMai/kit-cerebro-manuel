#!/usr/bin/env python3
"""Voz en off de una locucion (edge-tts, voz neural de Microsoft) -> public/voz.wav a 48 kHz mono.
Uso: voz_edge.py <texto.txt> <salida.wav> [--voz pl-PL-ZofiaNeural] [--dura 35]
Con --dura sube la velocidad en pasos (+10%, +20%, +30%) hasta que la voz entre en la duracion pedida.
Aviso: edge-tts usa un servicio de Microsoft no oficial para uso publico. Para una voz de cuenta propia hace falta
una clave de un proveedor de voz (pedirla al dueno)."""
import argparse, os, subprocess, sys, tempfile

ap = argparse.ArgumentParser()
ap.add_argument("texto"); ap.add_argument("salida")
ap.add_argument("--voz", default="pl-PL-ZofiaNeural")
ap.add_argument("--dura", type=float, default=None, help="segundos maximos; sube la velocidad si no entra")
a = ap.parse_args()

PY = sys.executable
texto = open(a.texto, encoding="utf-8").read().strip()
if not texto:
    sys.exit("El texto esta vacio")


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def sintetizar(rate, mp3):
    subprocess.run([PY, "-m", "edge_tts", "--voice", a.voz, f"--rate={rate}", "--file", a.texto,
                    "--write-media", mp3], check=True, capture_output=True)


tmp = tempfile.mkdtemp(prefix="voz-")
mp3 = os.path.join(tmp, "voz.mp3")
rates = ["+0%", "+10%", "+20%", "+30%"] if a.dura else ["+0%"]
for rate in rates:
    sintetizar(rate, mp3)
    d = dur(mp3)
    if a.dura is None or d <= a.dura - 0.3:
        break
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", "48000", "-ac", "1", a.salida], check=True)
d = dur(a.salida)
estado = "OK" if (a.dura is None or d <= a.dura - 0.3) else "LARGO: acortar el texto o alargar el tramo"
print(f"{a.salida} {d:.2f}s (velocidad {rate}) {estado}")
