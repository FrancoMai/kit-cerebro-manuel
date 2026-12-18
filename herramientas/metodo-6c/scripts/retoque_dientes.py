"""Corrige el color de los dientes SOLO dentro de la boca, cuadro por cuadro (los dientes de IA salen blancos y fríos).

  python retoque_dientes.py entrada.mp4 salida.mp4 --hacia L a b [--desde L a b]

Detecta el contorno interior de los labios (MediaPipe), toma los píxeles claros de adentro (los dientes) y los
lleva al color medido en la referencia, con un borde suave. El resto del cuadro no se toca. El audio se copia.
Si no se pasa --desde, se mide en el propio video (dientes.py).
"""
import argparse
import os
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess
import sys

import cv2
import mediapipe as mp
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boca as B  # noqa: E402
import dientes as D  # noqa: E402

FF = compat.FF
FP = compat.FP


def main():
    p = argparse.ArgumentParser()
    p.add_argument("entrada")
    p.add_argument("salida")
    p.add_argument("--hacia", nargs=3, type=float, required=True)
    p.add_argument("--desde", nargs=3, type=float)
    p.add_argument("--labios-hacia", nargs=3, type=float, help="también lleva el color de los labios a este L a b")
    a = p.parse_args()
    desde = np.array(a.desde) if a.desde else D.medir(a.entrada).mean(0)
    dlab = None
    if a.labios_hacia:
        import comparar_clon as C
        muestras = []
        for rgb in C.frames(a.entrada, 40, fps=3):
            r0 = B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
            if r0.face_landmarks:
                q = r0.face_landmarks[0]
                ring = cv2.subtract(C.poly_mask(q, C.LABIO_EXT), C.poly_mask(q, C.LABIO_INT))
                if ring.sum() > 255 * 50:
                    muestras.append(cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)[ring > 0].astype(np.float64).mean(0))
        dlab = np.array(a.labios_hacia) - np.mean(muestras, 0)
        print("labios", np.mean(muestras, 0).round(1), "->", a.labios_hacia, "delta", dlab.round(1), flush=True)
    delta = np.array(a.hacia) - desde
    print("dientes", desde.round(1), "->", a.hacia, "delta", delta.round(1), flush=True)
    w, h = [int(x) for x in subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries",
                                             "stream=width,height", "-of", "csv=p=0", a.entrada],
                                            capture_output=True, text=True).stdout.strip().split(",")]
    fps = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                          "-of", "csv=p=0", a.entrada], capture_output=True, text=True).stdout.strip()
    lee = subprocess.Popen([FF, "-loglevel", "error", "-i", a.entrada, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    tmp = a.salida + ".solo-video.mp4"
    escribe = subprocess.Popen([FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                                "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "medium",
                                "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    n = tocados = 0
    tam = w * h * 3
    while True:
        buf = lee.stdout.read(tam)
        if len(buf) < tam:
            break
        f = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
        chica = cv2.resize(f, (540, int(540 * h / w)))
        r = B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(chica)))
        if r.face_landmarks:
            pts = r.face_landmarks[0]
            poly = np.array([[pts[i].x * w, pts[i].y * h] for i in D.INTERIOR], np.int32)
            m = np.zeros((h, w), np.uint8)
            cv2.fillPoly(m, [poly], 255)
            lab = cv2.cvtColor(f, cv2.COLOR_RGB2LAB).astype(np.float32)
            cambio = False
            if m.sum() > 255 * 200:  # boca abierta: dientes
                dentro = m > 0
                umbral = np.percentile(lab[..., 0][dentro], 60)
                peso = ((lab[..., 0] - umbral) / 12.0).clip(0, 1) * (m / 255.0)  # solo lo claro de adentro
                peso = cv2.GaussianBlur(peso.astype(np.float32), (0, 0), 2)
                lab += peso[..., None] * delta.astype(np.float32)
                cambio = True
            if dlab is not None:  # labios: abiertos o cerrados
                ext = np.zeros((h, w), np.uint8)
                cv2.fillPoly(ext, [np.array([[pts[i].x * w, pts[i].y * h] for i in
                                             [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]], np.int32)], 255)
                ring = cv2.GaussianBlur(cv2.subtract(ext, m).astype(np.float32) / 255.0, (0, 0), 2)
                lab += ring[..., None] * dlab.astype(np.float32)
                cambio = True
            if cambio:
                f = cv2.cvtColor(lab.clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)
                tocados += 1
        escribe.stdin.write(f.tobytes())
        n += 1
    escribe.stdin.close()
    escribe.wait()
    lee.wait()
    subprocess.run([FF, "-loglevel", "error", "-y", "-i", tmp, "-i", a.entrada, "-map", "0:v", "-map", "1:a?", "-c", "copy",
                    a.salida], check=True)
    os.remove(tmp)
    print(f"cuadros {n}, con boca retocada {tocados}")


if __name__ == "__main__":
    main()
