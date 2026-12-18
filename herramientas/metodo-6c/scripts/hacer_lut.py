"""Arma una LUT 3D (.cube) que lleva el color de un video al de una referencia (o al de la foto base).

  python hacer_lut.py --nuestro montaje/crudo.mov --referencia ref.mp4|base.jpg --salida color.cube [--segundos 55]

Iguala media y desvío por canal en LAB (L = luz, a/b = tono), medidos a 1 cuadro por segundo en los dos videos.
"""
import argparse
import os
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess

import cv2
import numpy as np

FF = compat.FF


def entrada(video, seg):
    """un video, o una foto (la foto base) repetida 1 segundo para que ffmpeg saque un cuadro"""
    if video.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        return ["-loop", "1", "-t", "1", "-i", video]
    return ["-t", str(seg), "-i", video]


def pixeles_lab(video, seg):
    crudo = subprocess.run([FF, "-loglevel", "error", *entrada(video, seg), "-vf", "fps=1,scale=270:480",
                            "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    px = np.frombuffer(crudo, np.uint8).reshape(-1, 1, 3)
    return cv2.cvtColor(px, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64)


def stats(video, seg):
    crudo = subprocess.run([FF, "-loglevel", "error", *entrada(video, seg), "-vf", "fps=1,scale=270:480",
                            "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    px = np.frombuffer(crudo, np.uint8).reshape(-1, 1, 3)
    lab = cv2.cvtColor(px, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64)
    return lab.mean(0), lab.std(0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--nuestro", required=True)
    p.add_argument("--referencia", required=True)
    p.add_argument("--salida", required=True)
    p.add_argument("--segundos", type=int, default=55)
    p.add_argument("--n", type=int, default=33)
    p.add_argument("--piel", nargs=6, type=float, metavar=("L_nuestra","a_nuestra","b_nuestra","L_ref","a_ref","b_ref"), help="corrección solo en tonos de piel (medidos DESPUÉS de la LUT general)")
    p.add_argument("--histograma", action="store_true", help="L por percentiles (no quema dientes ni blancos)")
    p.add_argument("--altas-tinte", nargs=2, type=float, default=[0, 0], help="corrección de a/b solo en luces altas (blancos sin tinte)")
    p.add_argument("--altas", type=float, default=0.0, help="suma de luz solo en las luces altas (L>200), en rampa")
    p.add_argument("--mas-luz", type=float, default=0.0, help="corrimiento extra de L (compensa el recorte en los blancos)")
    a = p.parse_args()
    mo, so = stats(a.nuestro, a.segundos)
    mr, sr = stats(a.referencia, a.segundos)
    mr = mr + np.array([a.mas_luz, 0, 0])
    n = a.n
    g = np.linspace(0, 255, n)
    # orden .cube: R varía más rápido, después G, después B
    b, gg, r = np.meshgrid(g, g, g, indexing="ij")
    bgr = np.stack([b, gg, r], -1).reshape(-1, 1, 3).astype(np.uint8)
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64)
    if a.histograma:
        qo = np.percentile(pixeles_lab(a.nuestro, a.segundos)[:, 0], np.arange(0, 100.5, 0.5))
        qr = np.percentile(pixeles_lab(a.referencia, a.segundos)[:, 0], np.arange(0, 100.5, 0.5)) + a.mas_luz
        L = np.interp(lab[:, 0], qo, qr)
        lab[:, 1:] = (lab[:, 1:] - mo[1:]) / np.maximum(so[1:], 1e-3) * sr[1:] + mr[1:]
        rampa = np.clip((L - 200) / 55.0, 0, 1)
        lab[:, 0] = L + a.altas * rampa
        lab[:, 1] += a.altas_tinte[0] * rampa
        lab[:, 2] += a.altas_tinte[1] * rampa
    else:
        lab = (lab - mo) / np.maximum(so, 1e-3) * sr + mr
    if a.piel:
        pn, pr = np.array(a.piel[:3]), np.array(a.piel[3:])
        # peso gaussiano por cercanía al tono de piel (a/b mandan; L con margen amplio)
        dist = ((lab[:, 1] - pn[1]) / 6.0) ** 2 + ((lab[:, 2] - pn[2]) / 6.0) ** 2 + ((lab[:, 0] - pn[0]) / 45.0) ** 2
        w = np.exp(-0.5 * dist)[:, None]
        lab = lab + w * (pr - pn)
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8).reshape(-1, 1, 3), cv2.COLOR_LAB2BGR).reshape(-1, 3)
    with open(a.salida, "w") as f:
        f.write(f'TITLE "igualar a referencia"\nLUT_3D_SIZE {n}\n')
        for B, G, R in out / 255.0:
            f.write(f"{R:.6f} {G:.6f} {B:.6f}\n")
    print({"nuestro_LAB": mo.round(1).tolist(), "referencia_LAB": mr.round(1).tolist(), "lut": a.salida})


if __name__ == "__main__":
    main()
