# -*- coding: utf-8 -*-
"""Acepta o rechaza caras generadas, con medidas. SOLO LEE imágenes.

Sirve para dos cosas:
  1. Las 5 caras de las reseñas de una landing: que ninguna se parezca a otra de la página ni tenga la cabeza ladeada.
  2. Una persona de marca hecha desde la foto de una mujer real: que NO se parezca a ella.

    python aceptar_caras.py --caras <carpeta o archivos> [--profesional persona.png] [--selfie foto.webp[:x0,y0,x1,y1] ...]
                            [--lado 0.635] [--modelos ./modelos]

    --caras        una carpeta (toma cara-*.png, cara-*.jpg y cara-*.webp) o archivos sueltos
    --profesional  la cara de la persona de marca (o la foto real, en el uso 2)
    --selfie       las selfies que ya están en la página (fotos 4-6), con su recorte en píxeles si hace falta
    --lado         el lado del recorte cuadrado del círculo, en proporción del cuadro (0,635 = el de una reseña típica)
    --modelos      carpeta con los 3 modelos (los baja preparar.py); también sirve la variable CARAS_MODELOS

Por cada cara: inclinación de la cabeza (línea de los ojos; vara: < 5°), alto de la cara respecto del cuadro y del
círculo, si queda centrada y si el pelo entra en el recorte.
Entre caras (SFace, coseno):
    >= 0,50        la misma cara: se rehace UNA vez
    0,363 - 0,50   parecidas según el umbral del modelo: se miran lado a lado, a ojo
    < 0,363        distintas
Requiere: pip install opencv-python mediapipe numpy
"""
import argparse
import itertools
import math
import os
import re
import sys
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compat  # noqa: E402 — Windows: fotos y modelos en rutas con acentos

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
MISMA, PARECIDA = 0.50, 0.363
M = None
LM = None
REC = None


def cargar_modelos(carpeta):
    global M, LM, REC
    M = Path(carpeta)
    faltan = [n for n in ("face_landmarker.task", "face_detection_yunet_2023mar.onnx",
                          "face_recognition_sface_2021dec.onnx") if not (M / n).exists()]
    if faltan:
        sys.exit(f"Faltan modelos en {M.resolve()}: {', '.join(faltan)}. Corré: python3 ~/herramientas/metodo-6c/preparar.py (Windows: py -3)")
    LM = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=mpp.BaseOptions(model_asset_buffer=(M / "face_landmarker.task").read_bytes()), num_faces=1,
        min_face_detection_confidence=0.2, min_face_presence_confidence=0.2))
    REC = cv2.FaceRecognizerSF.create(compat.ruta_segura(str(M / "face_recognition_sface_2021dec.onnx")), "")


def leer(ruta, recorte=None):
    im = cv2.imdecode(np.fromfile(str(ruta), dtype=np.uint8), cv2.IMREAD_COLOR)
    if recorte:
        x0, y0, x1, y1 = recorte
        im = im[y0:y1, x0:x1]
    if im.shape[1] < 700:
        f = 1000 / im.shape[1]
        im = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_LANCZOS4)
    return im


def pose(im):
    H, W = im.shape[:2]
    r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im[:, :, ::-1])))
    if not r.face_landmarks:
        return None
    p = r.face_landmarks[0]
    a = ((p[33].x + p[133].x) / 2 * W, (p[33].y + p[133].y) / 2 * H)
    b = ((p[362].x + p[263].x) / 2 * W, (p[362].y + p[263].y) / 2 * H)
    return dict(roll=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), frente=p[10].y, menton=p[152].y,
                cx=(p[234].x + p[454].x) / 2, cy=(p[10].y + p[152].y) / 2)


def caja(im):
    """La cara más grande según YuNet, o None."""
    det = cv2.FaceDetectorYN.create(compat.ruta_segura(str(M / "face_detection_yunet_2023mar.onnx")), "", (im.shape[1], im.shape[0]), 0.5)
    _, caras = det.detect(im)
    return None if caras is None else max(caras, key=lambda c: c[2] * c[3])


def rasgo(im):
    c = caja(im)
    return None if c is None else REC.feature(REC.alignCrop(im, c))


def centro_yunet(im):
    c = caja(im)
    if c is None:
        return None
    return (c[0] + c[2] / 2) / im.shape[1], (c[1] + c[3] / 2) / im.shape[0]


def cos(a, b):
    return float(REC.match(a, b, cv2.FaceRecognizerSF_FR_COSINE))


def banda(v):
    return "MISMA CARA" if v >= MISMA else ("parecidas: mirar a ojo" if v >= PARECIDA else "ok")


def caras_de(entradas):
    rutas = []
    for e in entradas:
        p = Path(e)
        if p.is_dir():
            for ext in ("png", "jpg", "webp"):
                rutas += [r for r in p.glob("cara-*." + ext) if "acabado" not in r.stem]
        elif p.exists():
            rutas.append(p)
    return sorted(set(rutas), key=lambda r: r.name)


def selfie(arg):
    """«ruta» o «ruta:x0,y0,x1,y1» (la ruta puede traer la letra de la unidad, C:\\...)."""
    i = arg.rfind(":")
    if i > 1 and re.fullmatch(r"\d+,\d+,\d+,\d+", arg[i + 1:]):
        return Path(arg[:i]), tuple(int(v) for v in arg[i + 1:].split(","))
    return Path(arg), None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--caras", nargs="+", required=True)
    ap.add_argument("--profesional")
    ap.add_argument("--selfie", action="append", default=[])
    ap.add_argument("--lado", type=float, default=0.635)
    ap.add_argument("--modelos", default=os.environ.get("CARAS_MODELOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelos")))
    a = ap.parse_args()
    cargar_modelos(a.modelos)
    rutas = caras_de(a.caras)
    if not rutas:
        sys.exit(f"no encontré caras (cara-*.png/jpg/webp o archivos sueltos) en {a.caras}")
    LADO = a.lado
    F = {}
    mal, ojo, recorte = [], [], []
    print(f"CABEZA Y ENCUADRE (vara: inclinación < 5°; recorte de lado {LADO:.3f} centrado en la cara)")
    for ruta in rutas:
        im = leer(ruta)
        m = pose(im)
        F[ruta.stem] = rasgo(im)
        if not m:
            print(f"  {ruta.name:28s} sin cara detectable")
            mal.append(ruta.stem)
            continue
        alto = m["menton"] - m["frente"]
        yx, yy = centro_yunet(im) or (m["cx"], m["cy"])
        arr = min(max(yy - LADO / 2, 0), 1 - LADO)
        izq = min(max(yx - LADO / 2, 0), 1 - LADO)
        # Dónde empieza el pelo: ESTIMACIÓN (≈ 43 % del alto de la cara por encima de la frente, ±3 % del cuadro).
        # El encuadre se arregla en el recorte o en el prompt, no regenerando.
        pelo = max(m["frente"] - 0.43 * alto, 0)
        corta = arr - pelo
        ok_roll = abs(m["roll"]) < 5
        ok_cx = abs((m["cx"] - izq) / LADO - 0.5) < 0.06
        if not ok_roll:
            mal.append(ruta.stem)
        if corta > 0.02 or not ok_cx:
            recorte.append(ruta.stem)
        print(f"  {ruta.name:28s} inclinación {m['roll']:+5.1f}° {'OK' if ok_roll else 'FALLA'} | cara {alto:.0%} del cuadro = "
              f"{alto / LADO:.0%} del círculo | {'centrada' if ok_cx else 'DESCENTRADA en el círculo'} | pelo desde ≈ {pelo:.0%}, "
              f"recorte desde {arr:.0%}: " + ("entra" if corta <= 0.02 else f"se corta ≈ {corta:.0%} del cuadro arriba"))
    otras = {}
    if a.profesional:
        otras["profesional"] = (Path(a.profesional), None)
    for k, s in enumerate(a.selfie, 1):
        r, c = selfie(s)
        otras[f"selfie {k} ({r.stem})"] = (r, c)
    G = {k: rasgo(leer(r, c)) for k, (r, c) in otras.items() if r.exists()}
    nuevas = [k for k, v in F.items() if v is not None]
    if len(nuevas) > 1:
        print()
        print("PARECIDO ENTRE LAS NUEVAS (SFace; >= 0,50 misma cara · 0,363-0,50 parecidas · < 0,363 distintas)")
        for x, y in itertools.combinations(nuevas, 2):
            v = cos(F[x], F[y])
            if v >= MISMA:
                mal += [x, y]
            elif v >= PARECIDA:
                ojo += [x, y]
            print(f"  {x:22s} ~ {y:22s} {v:.2f} {banda(v)}")
    if G:
        print()
        print("CONTRA LAS CARAS QUE YA ESTÁN EN LA PÁGINA (persona de marca y selfies) o CONTRA LA FOTO REAL")
        for x in nuevas:
            fila = {k: cos(F[x], g) for k, g in G.items() if g is not None}
            if any(v >= MISMA for v in fila.values()):
                mal.append(x)
            elif any(v >= PARECIDA for v in fila.values()):
                ojo.append(x)
            print(f"  {x:22s} " + " | ".join(f"{k} {v:.2f}" + ("" if v < PARECIDA else " <-- " + banda(v))
                                              for k, v in fila.items()))
    print()
    print("PARA REHACER UNA VEZ (cabeza ladeada o misma cara que otra):", sorted(set(mal)) or "ninguna")
    print("PARA MIRAR A OJO, lado a lado:", sorted(set(ojo) - set(mal)) or "ninguna")
    print("PARA AJUSTAR EL RECORTE (no se regenera):", sorted(set(recorte)) or "ninguna")


if __name__ == "__main__":
    main()
