"""Comparación EXHAUSTIVA de un clon contra su referencia: color, textura, encuadre, boca, gestos, voz y montaje.

  python comparar_clon.py referencia.mp4 clon.mp4 [--json salida.json] [--seg 58]

Cada medida sale con su diferencia y un veredicto: IGUAL (dentro del umbral) o DISTINTO. El umbral de color es
2,3 en LAB (lo mínimo que el ojo nota); el resto, una diferencia relativa por medida, anotada en la tabla.
Se mide todo a 540x960 para comparar con la copia comprimida de la referencia.
"""
import argparse
import json
import os
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boca as B  # noqa: E402
import mediapipe as mp  # noqa: E402

FF = compat.FF
FP = compat.FP
SFACE = cv2.FaceRecognizerSF.create(compat.ruta_segura(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelos",
                                                 "face_recognition_sface_2021dec.onnx")), "")
YUNET = cv2.FaceDetectorYN.create(compat.ruta_segura(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "modelos",
                                               "face_detection_yunet_2023mar.onnx")), "", (540, 960), 0.7)
LABIO_EXT = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
LABIO_INT = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]


def dur(f):
    return float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def frames(f, seg, fps=30):
    raw = subprocess.run([FF, "-loglevel", "error", "-t", str(seg), "-i", f, "-vf", f"fps={fps},scale=540:960", "-f",
                          "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)


def poly_mask(p, idx, h=960, w=540):
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.array([[p[i].x * w, p[i].y * h] for i in idx], np.int32)], 255)
    return m


def medir_video(f, seg):
    fr = frames(f, seg)
    n = len(fr)
    R = {k: [] for k in ["piel", "labios", "dientes", "pelo", "fondo", "img", "textura_piel", "nitidez", "grano",
                         "cara_x", "cara_y", "cara_h", "roll", "yaw", "pitch", "nariz", "parpado", "ceja",
                         "apertura", "ancho", "redondeo", "sonrisa", "dientes_vis", "manos", "ident"]}
    prev_low = None
    for i, rgb in enumerate(fr):
        lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
        if i % 3 == 0:
            R["img"].append(lab.reshape(-1, 3).mean(0))
            R["fondo"].append(lab[30:200, 380:540].reshape(-1, 3).mean(0))  # estantes y ventana a la derecha
            pass
        if 0 < i and i % 30 == 1:
            g1 = cv2.cvtColor(fr[i - 1], cv2.COLOR_RGB2GRAY).astype(np.float32)[40:160, 400:520]
            g2 = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)[40:160, 400:520]
            dif = g2 - g1
            R["grano"].append(float(np.median(np.abs(dif - np.median(dif)))))
        low = cv2.cvtColor(rgb[700:960], cv2.COLOR_RGB2GRAY).astype(np.float32)  # zona de manos y mesa
        if prev_low is not None:
            R["manos"].append(float(np.abs(low - prev_low).mean()))
        prev_low = low
        r = B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
        if not r.face_landmarks:
            continue
        p = r.face_landmarks[0]
        hh = abs(p[152].y - p[10].y)
        R["cara_x"].append(p[1].x)
        R["cara_y"].append(p[1].y)
        R["cara_h"].append(hh)
        R["roll"].append(np.degrees(np.arctan2(p[263].y - p[33].y, p[263].x - p[33].x)))
        R["yaw"].append((p[1].x - (p[234].x + p[454].x) / 2) / abs(p[454].x - p[234].x))
        R["pitch"].append((p[1].y - (p[10].y + p[152].y) / 2) / hh)
        R["nariz"].append((p[1].x, p[1].y))
        R["parpado"].append((abs(p[159].y - p[145].y) + abs(p[386].y - p[374].y)) / 2 / hh)
        R["ceja"].append(((p[159].y - p[105].y) + (p[386].y - p[334].y)) / 2 / hh)
        R["apertura"].append(abs(p[14].y - p[13].y) / hh)
        R["ancho"].append(abs(p[291].x - p[61].x) / hh)
        R["redondeo"].append(abs(p[14].y - p[13].y) / max(abs(p[308].x - p[78].x), 1e-4))
        R["sonrisa"].append(((p[13].y + p[14].y) / 2 - (p[61].y + p[291].y) / 2) / hh)
        if i % 3 == 0:
            mi = poly_mask(p, LABIO_INT)
            me = cv2.subtract(poly_mask(p, LABIO_EXT), mi)
            if me.sum() > 255 * 50:
                R["labios"].append(lab[me > 0].mean(0))
            if mi.sum() > 255 * 60:
                inner = lab[mi > 0]
                t = inner[inner[:, 0] > np.percentile(inner[:, 0], 60)]
                R["dientes"].append(t.mean(0))
                R["dientes_vis"].append(1.0 if (inner[:, 0] > 140).mean() > 0.25 else 0.0)
            else:
                R["dientes_vis"].append(0.0)
            x0, x1 = int(min(p[234].x, p[454].x) * 540), int(max(p[234].x, p[454].x) * 540)
            y0, y1 = int(p[10].y * 960), int(p[152].y * 960)
            w, h = x1 - x0, y1 - y0
            mej = [(x0 + int(.18 * w), y0 + int(.5 * h), int(.2 * w), int(.17 * h)),
                   (x0 + int(.62 * w), y0 + int(.5 * h), int(.2 * w), int(.17 * h)),
                   (x0 + int(.32 * w), y0 + int(.1 * h), int(.36 * w), int(.12 * h))]
            px = np.concatenate([lab[y:y + hh2, x:x + ww].reshape(-1, 3) for x, y, ww, hh2 in mej])
            R["piel"].append(px.mean(0))
            g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
            tx = [np.std(g[y:y + hh2, x:x + ww] - cv2.GaussianBlur(g[y:y + hh2, x:x + ww], (0, 0), 1.5)) for x, y, ww, hh2 in mej]
            R["textura_piel"].append(float(np.mean(tx)))
            cara = g[y0:y1, x0:x1]
            if cara.size:
                R["nitidez"].append(float(cv2.Laplacian(cv2.resize(cara, (cara.shape[1] * 2, cara.shape[0] * 2)).astype(np.uint8), cv2.CV_64F).var()))
            R["pelo"].append(lab[max(0, y0 - int(.12 * h)):y0 + int(.04 * h), x0 + int(.2 * w):x0 + int(.8 * w)].reshape(-1, 3).mean(0))
        if i % 15 == 0:
            bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
            _, fc = YUNET.detect(bgr)
            if fc is not None:
                R["ident"].append(SFACE.feature(SFACE.alignCrop(bgr, fc[0])))
    # parpadeos: caídas del párpado debajo del 55 % de su mediana
    pa = np.array(R["parpado"])
    cerr = pa < 0.55 * np.median(pa)
    parpadeos = int(np.sum(cerr[1:] & ~cerr[:-1]))
    nar = np.array(R["nariz"])
    mov_cab = float(np.mean(np.linalg.norm(np.diff(nar, axis=0), axis=1))) if len(nar) > 2 else 0
    ce = np.array(R["ceja"])
    cejas = int(np.sum((ce[1:] > np.median(ce) * 1.08) & (ce[:-1] <= np.median(ce) * 1.08)))
    ap = np.array(R["apertura"])
    en = B.energia(f, seg, len(ap)) if len(ap) else np.zeros(1)
    habla = en > np.percentile(en, 35)
    pk = [i for i in range(1, len(ap) - 1) if ap[i] > ap[i - 1] and ap[i] >= ap[i + 1] and ap[i] > np.percentile(ap, 40) and habla[i]]
    out = {
        "img": np.mean(R["img"], 0), "fondo": np.mean(R["fondo"], 0), "piel": np.mean(R["piel"], 0),
        "labios": np.mean(R["labios"], 0), "dientes": np.mean(R["dientes"], 0), "pelo": np.mean(R["pelo"], 0),
        "textura_piel": np.mean(R["textura_piel"]), "nitidez": float(np.median(R["nitidez"])), "grano": float(np.median(R["grano"])),
        "cara_x": np.mean(R["cara_x"]), "cara_y": np.mean(R["cara_y"]), "cara_h": np.mean(R["cara_h"]),
        "roll_medio": np.mean(R["roll"]), "roll_var": np.std(R["roll"]), "yaw_var": np.std(R["yaw"]),
        "pitch_var": np.std(R["pitch"]), "mov_cabeza": mov_cab,
        "parpadeos_min": parpadeos / (len(pa) / 30) * 60, "cejas_min": cejas / (len(ce) / 30) * 60,
        "apertura": float(np.mean(ap[habla[:len(ap)]])), "apertura_p90": float(np.percentile(ap[habla[:len(ap)]], 90)),
        "ancho_var": float(np.std(np.array(R["ancho"])[habla[:len(ap)]])), "redondeo": float(np.mean(R["redondeo"])),
        "silabas_s": len(pk) / max(habla.sum() / 30, 1e-3), "sonrisa": float(np.mean(R["sonrisa"])),
        "dientes_visibles_%": 100 * float(np.mean(R["dientes_vis"])), "manos": float(np.mean(R["manos"])),
        "_ident": R["ident"],
    }
    return out


def voz(f, seg):
    import librosa
    raw = subprocess.run([FF, "-loglevel", "error", "-t", str(seg), "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    y, sr = np.frombuffer(raw, np.int16).astype(np.float32) / 32768, 16000
    f0, vflag, _ = librosa.pyin(y, fmin=120, fmax=400, sr=sr, frame_length=1024)
    f0 = f0[~np.isnan(f0)]
    S = np.abs(librosa.stft(y, n_fft=1024))
    cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    rms = librosa.feature.rms(S=S, frame_length=1024)[0]
    habla = rms > np.percentile(rms, 40)
    piso = 20 * np.log10(np.percentile(rms, 5) + 1e-9)
    return {"tono_hz": float(np.median(f0)), "tono_rango": float(np.percentile(f0, 90) - np.percentile(f0, 10)),
            "brillo_hz": float(np.mean(cen[habla])), "ruido_fondo_db": float(piso)}


def lufs(f):
    e = subprocess.run([FF, "-hide_banner", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float([l for l in e.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def palabras_y_subtitulo(f, seg):
    import vsl_cadena as vc
    _, ws = vc.transcribir(f)
    ws = [w for w in ws if w[0].strip(".!?,")]
    d = dur(f)
    gaps = [ws[i + 1][1] - ws[i][2] for i in range(len(ws) - 1)]
    # subtítulo: franja del 70-80 % de alto; texto blanco con borde negro
    fr = frames(f, seg, fps=5)
    alto, cubierto = [], 0
    for rgb in fr:
        band = rgb[640:790]
        blanco = band.min(2) > 235
        negro = (band.max(2) < 50).astype(np.uint8)
        texto = (blanco & (cv2.dilate(negro, np.ones((7, 7), np.uint8)) > 0)).astype(np.uint8)
        n_, lbl, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(texto, np.ones((9, 25), np.uint8)))
        if n_ > 1:
            k = 1 + int(np.argmin(np.abs(cen[1:, 0] - 270)))  # el bloque más centrado = la palabra
            if st[k, cv2.CC_STAT_AREA] > 400:
                alto.append(st[k, cv2.CC_STAT_WIDTH] - 24)
            cubierto += 1
    return {"duracion": d, "pal_min": len(ws) / d * 60, "pausas_035": sum(g > 0.35 for g in gaps),
            "subtitulo_ancho_px": float(np.median(alto)) if alto else 0.0,
            "subtitulo_en_pantalla_%": 100 * cubierto / max(len(fr), 1)}


def saltos(f):
    raw = subprocess.run([FF, "-loglevel", "error", "-i", f, "-fps_mode", "passthrough", "-vf", "scale=180:320,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    v = np.frombuffer(raw, np.uint8).reshape(-1, 320, 180).astype(np.float32)
    dm = np.abs(np.diff(v[:, 120:200, 50:130], axis=0)).mean((1, 2))
    dd = np.abs(np.diff(v[:, 16:220], axis=0)).mean((1, 2))
    return {"repetidos_%": 100 * float((dm < 0.25 * np.median(dm)).mean()), "salto_max": float(dd.max() / np.median(dd))}


UMBRAL = {  # tolerancia relativa (fracción) para lo que no es color
    "textura_piel": .08, "nitidez": .08, "grano": .15, "cara_x": .03, "cara_y": .03, "cara_h": .04, "roll_medio": None,
    "roll_var": .25, "yaw_var": .25, "pitch_var": .25, "mov_cabeza": .2, "parpadeos_min": .3, "cejas_min": .35,
    "apertura": .06, "apertura_p90": .06, "ancho_var": .15, "redondeo": .1, "silabas_s": .08, "sonrisa": .2,
    "dientes_visibles_%": .15, "manos": .25, "tono_hz": .04, "tono_rango": .2, "brillo_hz": .1, "ruido_fondo_db": None,
    "duracion": .02, "pal_min": .03, "pausas_035": .5, "subtitulo_ancho_px": .08, "subtitulo_en_pantalla_%": .1,
    "repetidos_%": None, "salto_max": None, "lufs": None,
}


def boca_por_frases(ref, clon, n=8):
    """Boca medida sobre el MISMO texto: alinea las palabras de los dos videos y compara ventanas de n palabras."""
    import difflib
    import vsl_cadena as vc
    _, wr = vc.transcribir(ref)
    _, wc = vc.transcribir(clon)
    norm = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())
    a, b = [norm(w[0]) for w in wr], [norm(w[0]) for w in wc]
    pares = []
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(0, blk.size - n + 1, n):
            i, j = blk.a + k, blk.b + k
            pares.append(((wr[i][1], wr[i + n - 1][2]), (wc[j][1], wc[j + n - 1][2])))

    def serie(f):
        fr = frames(f, 70)
        ap, so = [], []
        for rgb in fr:
            r = B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
            if not r.face_landmarks:
                ap.append(np.nan); so.append(np.nan); continue
            p = r.face_landmarks[0]
            hh = abs(p[152].y - p[10].y)
            ap.append(abs(p[14].y - p[13].y) / hh)
            so.append(((p[13].y + p[14].y) / 2 - (p[61].y + p[291].y) / 2) / hh)
        return np.array(ap), np.array(so)

    ar, sr_ = serie(ref)
    ac, sc = serie(clon)

    def met(ap, so, t0, t1):
        x = ap[int(t0 * 30): int(t1 * 30) + 1]
        x = np.where(np.isnan(x), np.nanmedian(x), x)
        pk = [i for i in range(1, len(x) - 1) if x[i] > x[i - 1] and x[i] >= x[i + 1] and x[i] > np.percentile(x, 40)]
        return len(pk) / max(t1 - t0, 1e-3), float(np.nanmean(x)), float(np.nanmean(so[int(t0 * 30): int(t1 * 30) + 1]))

    R = np.array([met(ar, sr_, *p[0]) for p in pares])
    C_ = np.array([met(ac, sc, *p[1]) for p in pares])
    return len(pares), R.mean(0), C_.mean(0)


def sincronia_y_empalmes(ref, clon):
    """Lo que el promedio no ve: (1) desfase de cada palabra contra la referencia; (2) salto de color de un
    cuadro al siguiente (cara y pelo); (3) cuadros con la boca cerrada en medio de una palabra."""
    import vsl_cadena as vc
    _, wr = vc.transcribir(ref)
    _, wc = vc.transcribir(clon)
    import difflib
    norm = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())
    a_, b_ = [norm(w[0]) for w in wr], [norm(w[0]) for w in wc]
    des = []
    for blk in difflib.SequenceMatcher(None, a_, b_, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            des.append(abs(wc[blk.b + k][1] - wr[blk.a + k][1]))
    def saltos_color(f):
        fr = frames(f, 70, fps=30)
        vals = []
        for rgb in fr:
            lab = cv2.cvtColor(rgb[150:520, 120:420], cv2.COLOR_RGB2LAB).astype(np.float32).reshape(-1, 3).mean(0)
            vals.append(lab)
        v = np.array(vals)
        d = np.linalg.norm(np.diff(v, axis=0), axis=1)
        return float(np.percentile(d, 99.5)), int((d > 2.5).sum())
    sr, nr_ = saltos_color(ref)
    sc, nc = saltos_color(clon)
    return {"desfase_palabras_s": float(np.median(des)) if des else 9.9, "desfase_p90_s": float(np.percentile(des, 90)) if des else 9.9,
            "salto_color_ref": sr, "salto_color_clon": sc, "saltos_color_ref": nr_, "saltos_color_clon": nc}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref")
    ap.add_argument("clon")
    ap.add_argument("--json")
    ap.add_argument("--seg", type=int, default=58)
    a = ap.parse_args()
    M = {}
    for nom, f in [("ref", a.ref), ("clon", a.clon)]:
        m = medir_video(f, a.seg)
        m.update(voz(f, a.seg))
        m.update(palabras_y_subtitulo(f, a.seg))
        m.update(saltos(f))
        m["lufs"] = lufs(f)
        M[nom] = m
    filas = []
    distintos = 0
    for k in ["img", "fondo", "piel", "labios", "dientes", "pelo"]:
        r, c = M["ref"][k], M["clon"][k]
        de = float(np.linalg.norm(r - c))
        ok = de <= 2.3
        distintos += not ok
        filas.append((k, f"{r[0]:.1f}/{r[1]:.1f}/{r[2]:.1f}", f"{c[0]:.1f}/{c[1]:.1f}/{c[2]:.1f}",
                      f"ΔE {de:.1f}", "IGUAL" if ok else "DISTINTO"))
    for k, tol in UMBRAL.items():
        r, c = float(M["ref"][k]), float(M["clon"][k])
        if tol is None:
            if k == "roll_medio":
                ok = abs(r - c) <= 1.5
            elif k in ("repetidos_%",):
                ok = c <= max(r, 1.0) + 1
            elif k == "salto_max":
                ok = c <= r * 1.1
            else:
                ok = abs(r - c) <= 1.0
            dif = f"{c - r:+.2f}"
        else:
            rel = (c - r) / (abs(r) + 1e-9)
            ok = abs(rel) <= tol
            dif = f"{100 * rel:+.0f}%"
        info = k in ("silabas_s", "apertura")  # globales: mezclan bordes de frase; manda la medida por frases
        distintos += (not ok) and not info
        filas.append((k + (" (global, info)" if info else ""), f"{r:.4g}", f"{c:.4g}", dif, ("IGUAL" if ok else "DISTINTO") if not info else "info"))
    np_, rb, cb = boca_por_frases(a.ref, a.clon)
    for nom, k in [("boca: sílabas/s (mismas frases)", 0), ("boca: apertura (mismas frases)", 1), ("boca: sonrisa al hablar", 2)]:
        rel = (cb[k] - rb[k]) / (abs(rb[k]) + 1e-9)
        ok = abs(rel) <= (0.06 if k < 2 else 0.12)
        distintos += not ok
        filas.append((nom, f"{rb[k]:.4g}", f"{cb[k]:.4g}", f"{100 * rel:+.0f}%", "IGUAL" if ok else "DISTINTO"))
    sy = sincronia_y_empalmes(a.ref, a.clon)
    ok = sy["desfase_palabras_s"] <= 0.08 and sy["desfase_p90_s"] <= 0.2
    distintos += not ok
    filas.append(("sincronía: desfase de palabras", "0", f"med {sy['desfase_palabras_s']:.2f}s p90 {sy['desfase_p90_s']:.2f}s", "", "IGUAL" if ok else "DISTINTO"))
    ok = sy["saltos_color_clon"] <= sy["saltos_color_ref"] + 1
    distintos += not ok
    filas.append(("saltos de color en la cara", str(sy["saltos_color_ref"]), str(sy["saltos_color_clon"]), f"p99,5 {sy['salto_color_ref']:.1f} vs {sy['salto_color_clon']:.1f}", "IGUAL" if ok else "DISTINTO"))
    ij = [x for x in M["ref"]["_ident"] if x is not None]
    ic = [x for x in M["clon"]["_ident"] if x is not None]
    mj = np.mean(np.vstack(ij), 0, keepdims=True).astype(np.float32)
    auto = np.mean([SFACE.match(mj, x, cv2.FaceRecognizerSF_FR_COSINE) for x in ij])
    cruz = [SFACE.match(mj, x, cv2.FaceRecognizerSF_FR_COSINE) for x in ic]
    ok = np.mean(cruz) >= auto - 0.03 and min(cruz) >= 0.6
    distintos += not ok
    filas.append(("identidad (vs cara media ref)", f"{auto:.2f}", f"{np.mean(cruz):.2f} (mín {min(cruz):.2f})", "", "IGUAL" if ok else "DISTINTO"))
    print(f"{'medida':32} {'referencia':>22} {'clon':>26} {'dif':>10}  veredicto")
    for f_ in filas:
        print(f"{f_[0]:32} {f_[1]:>22} {f_[2]:>26} {f_[3]:>10}  {f_[4]}")
    print(f"\nDISTINTOS: {distintos} de {len(filas)}")
    if a.json:
        json.dump([dict(zip(["medida", "ref", "clon", "dif", "veredicto"], f_)) for f_ in filas], open(a.json, "w"),
                  ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
