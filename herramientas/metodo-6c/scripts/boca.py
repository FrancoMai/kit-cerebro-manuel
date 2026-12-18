"""Mide cómo se mueve la boca al hablar («apertura de la boca contra la energía de la voz»).

  python boca.py video.mp4 [otro.mp4 ...] [--segundos 55]

Por cuadro (30 fps): apertura de labios interior y ancho de la boca, normalizados por el alto de la cara
(MediaPipe Face Landmarker). Contra la voz: energía por cuadro. Devuelve:
  apertura media / p90         cuánto abre
  ancho: variación             cuánto estira y redondea (o/u contra i/e)
  sílabas por segundo          picos de apertura por segundo de habla
  correlación boca-voz y desfase (cuadros; + = la boca va atrasada)
  suavidad                     cambio medio cuadro a cuadro (alto = nervioso/temblor; bajo = «muñeco»)
  boca cerrada mientras habla  % de cuadros con voz y labios casi cerrados
"""
import argparse
import json
import os
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision

FF = compat.FF
MOD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelos", "face_landmarker.task")
LM = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpp.BaseOptions(model_asset_buffer=open(MOD, "rb").read()), num_faces=1, running_mode=vision.RunningMode.IMAGE))


def cuadros(video, seg):
    raw = subprocess.run([FF, "-loglevel", "error", "-t", str(seg), "-i", video, "-vf", "fps=30,scale=540:960",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)


def energia(video, seg, n):
    raw = subprocess.run([FF, "-loglevel", "error", "-t", str(seg), "-i", video, "-ac", "1", "-ar", "48000", "-f", "s16le",
                          "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    a = a[: n * 1600].reshape(-1, 1600) if len(a) >= n * 1600 else np.pad(a, (0, n * 1600 - len(a))).reshape(-1, 1600)
    return np.sqrt((a ** 2).mean(1))


def medir(video, seg=55):
    fr = cuadros(video, seg)
    ap, an = [], []
    for f in fr:
        r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
        if not r.face_landmarks:
            ap.append(np.nan); an.append(np.nan); continue
        p = r.face_landmarks[0]
        alto = abs(p[152].y - p[10].y)  # mentón a frente
        ap.append(abs(p[14].y - p[13].y) / alto)  # labio interior inferior - superior
        an.append(abs(p[291].x - p[61].x) / alto)  # comisuras
    ap, an = np.array(ap), np.array(an)
    en = energia(video, seg, len(ap))
    habla = en > np.percentile(en, 35)
    ok = ~np.isnan(ap)
    a = np.where(ok, ap, np.nanmedian(ap))
    # picos de apertura (sílabas) en tramos con voz
    pk = [i for i in range(1, len(a) - 1) if a[i] > a[i - 1] and a[i] >= a[i + 1] and a[i] > np.percentile(a, 40) and habla[i]]
    seg_habla = habla.sum() / 30
    mejor, lag = -1, 0
    for L in range(-6, 7):
        x = a[max(0, L): len(a) + min(0, L)]
        y = en[max(0, -L): len(en) + min(0, -L)]
        c = np.corrcoef(x, y)[0, 1]
        if c > mejor:
            mejor, lag = c, L
    return {
        "apertura_media": round(float(np.nanmean(ap[habla])), 4), "apertura_p90": round(float(np.nanpercentile(ap[habla], 90)), 4),
        "ancho_variacion": round(float(np.nanstd(an[habla])), 4),
        "silabas_por_s": round(len(pk) / max(seg_habla, 1e-3), 2),
        "corr_boca_voz": round(float(mejor), 3), "desfase_cuadros": int(lag),
        "suavidad": round(float(np.nanmean(np.abs(np.diff(ap)))), 4),
        "cerrada_hablando_%": round(float(100 * np.mean((ap < 0.012)[habla & ok])), 1),
    }


if __name__ == "__main__":
    pa = argparse.ArgumentParser()
    pa.add_argument("videos", nargs="+")
    pa.add_argument("--segundos", type=int, default=55)
    a = pa.parse_args()
    for v in a.videos:
        print(os.path.basename(v), json.dumps(medir(v, a.segundos), ensure_ascii=False))
