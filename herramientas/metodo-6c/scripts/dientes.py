"""Mide el color de los dientes (píxeles claros dentro de los labios) y de la piel, en LAB, en fotos o videos.

  python dientes.py archivo [archivo ...]

Dientes: dentro del contorno interior de los labios (MediaPipe), los píxeles con luz alta y poco color.
L = luz (más alto = más blanco), b = amarillo (más alto = más natural; dientes de IA salen con b bajo).
"""
import os
import subprocess
import sys

import cv2
import mediapipe as mp
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boca as B  # noqa: E402
import piel  # noqa: E402

INTERIOR = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]


def dientes_de(rgb):
    r = B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    if not r.face_landmarks:
        return None
    h, w = rgb.shape[:2]
    p = r.face_landmarks[0]
    poly = np.array([[p[i].x * w, p[i].y * h] for i in INTERIOR], np.int32)
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [poly], 255)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)[m > 0].astype(np.float64)
    if len(lab) < 30:
        return None
    t = lab[(lab[:, 0] > np.percentile(lab[:, 0], 60))]  # lo claro de la boca abierta = dientes
    return t


def medir(f):
    if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        frames = [cv2.cvtColor(cv2.resize(cv2.imread(f), (540, 960)), cv2.COLOR_BGR2RGB)]
    else:
        frames = B.cuadros(f, 55)[::5]
    ts = [d for d in (dientes_de(x) for x in frames) if d is not None and len(d) > 20]
    t = np.concatenate(ts) if ts else None
    return t


if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = medir(f)
        dt = "sin dientes visibles" if t is None else f"dientes L {t[:, 0].mean():.1f} a {t[:, 1].mean():.1f} b {t[:, 2].mean():.1f}"
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            print(f"{os.path.basename(f):26} {dt}")
        else:
            m, _ = piel.stats(f)
            print(f"{os.path.basename(f):26} {dt} | piel L {m[0]:.1f} a {m[1]:.1f} b {m[2]:.1f}")
