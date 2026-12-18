"""Revisión de realismo de un video con persona de IA, SIN referencia: contra la vara de un video humano real
(medida sobre un video real de una persona filmada con el celular) y con las pruebas visuales que usa el ojo
para encontrar fallas.

  python revision_humana.py video.mp4 [--carpeta <carpeta del montaje con guion.json y clips/estado.json>]
                            [--salida <carpeta de la revisión>]

Escribe en <salida>: revision.json (cada medida con su veredicto), tiras/empalme-*.jpg (±0,3 s alrededor de cada
empalme, a 15 cuadros/s), boca/*.jpg (5 recortes de boca y dientes), hoja.jpg (12 cuadros del video).
El agente revisor-6c LEE esas imágenes: la medición sola no ve un reinicio de boca ni una cara doble.
"""
import argparse
import json
import os
import subprocess
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import comparar_clon as C  # noqa: E402

FF = C.FF

# vara humana (video real medido a 540x960) y tolerancias
VARA = {
    "repetidos_%": (0, 2.0, "cuadros repetidos: la boca va «a saltitos» (24→30 duplicando)"),
    "salto_max": (0, 11.0, "salto máximo de un cuadro al siguiente: corte o fundido visible"),
    "parpadeos_min": (12, 40, "parpadeos por minuto fuera de lo humano"),
    "apertura": (0.036, 0.050, "apertura de boca al hablar: <0,036 murmura, >0,050 exagera (voz «rápida»)"),
    "apertura_p90": (0.062, 0.085, "picos de apertura"),
    "sonrisa": (0.0, 0.040, "sonrisa media: habla sonriendo de más (sonreír poco depende de la cara: no es falla)"),
    "mov_cabeza": (0.0015, 0.0040, "cabeza: <0,0015 maniquí, >0,004 nerviosa"),
    "roll_var": (0.8, 3.0, "inclinación de cabeza: variación (<0,8 maniquí; el tope salía de una sola persona: 2,6 es humano)"),
    "textura_piel": (2.6, 4.2, "textura de piel: <2,6 plástica, >4,2 envejecida"),
    "nitidez": (40, 75, "nitidez de la cara (a 540x960)"),
    "pal_min": (130, 175, "palabras por minuto"),
    "lufs": (-15.5, -13.0, "volumen (Meta normaliza en -14)"),
    "ruido_fondo_db": (-62, -52, "piso de ruido: muy limpio suena a estudio, muy sucio molesta"),
    "brillo_hz": (1300, 1700, "brillo de la voz"),
}


def frames_en(video, t0, t1, fps=15):
    raw = subprocess.run([FF, "-loglevel", "error", "-ss", f"{max(0, t0):.3f}", "-to", f"{t1:.3f}", "-i", video, "-vf",
                          f"fps={fps},scale=270:480", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 480, 270, 3)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--carpeta")
    p.add_argument("--salida")
    p.add_argument("--seg", type=int, default=58)
    p.add_argument("--idioma", help="código de Whisper (es, pt, en...); sin esto sale de idioma.json de la carpeta")
    a = p.parse_args()
    import vsl_cadena as vc
    if a.carpeta:
        vc.configurar_idioma(os.path.abspath(a.carpeta))
    if a.idioma:
        vc.IDIOMA["codigo"] = a.idioma
    sal = a.salida or os.path.join(os.path.dirname(os.path.abspath(a.video)), "revision")
    for d in ("tiras", "boca"):
        os.makedirs(os.path.join(sal, d), exist_ok=True)
    m = C.medir_video(a.video, a.seg)
    m.update(C.voz(a.video, a.seg))
    m.update(C.palabras_y_subtitulo(a.video, a.seg))
    m.update(C.saltos(a.video))
    m["lufs"] = C.lufs(a.video)
    filas, fallas = [], 0
    vara = dict(VARA)
    base = os.path.join(a.carpeta, "base.jpg") if a.carpeta else None
    if base and os.path.exists(base):
        # textura y nitidez dependen de la persona y del encuadre: se miden contra SU foto base (el video no puede
        # quedar más liso ni más blando que la foto de la que sale)
        tmpb = os.path.join(sal, "base-2s.mp4")
        subprocess.run([FF, "-loglevel", "error", "-y", "-loop", "1", "-i", base, "-f", "lavfi", "-i", "anoisesrc=r=48000:a=0.3:d=2",
                        "-t", "2", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-r", "30",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", tmpb], check=True)
        mb = C.medir_video(tmpb, 2)
        vara["textura_piel"] = (0.75 * mb["textura_piel"], 1.6 * mb["textura_piel"],
                                f"textura de piel contra la foto base ({mb['textura_piel']:.2f}): más baja = plástica")
        vara["nitidez"] = (0.7 * mb["nitidez"], VARA["nitidez"][1],  # el enfoque del montaje la sube: arriba vale el tope absoluto
                           f"nitidez de la cara contra la foto base ({mb['nitidez']:.1f}): más baja = blanda")
    for k, (lo, hi, que) in vara.items():
        v = float(m[k])
        ok = lo <= v <= hi
        fallas += not ok
        filas.append({"medida": k, "valor": round(v, 4), "rango_humano": [lo, hi], "veredicto": "OK" if ok else "FALLA",
                      "que_significa": que})
    # saltos de color cuadro a cuadro en la cara (los cambios de tono en los empalmes)
    fr = C.frames(a.video, 70, fps=30)
    lab = np.array([cv2.cvtColor(x[150:520, 120:420], cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32).mean(0) for x in fr])
    d = np.linalg.norm(np.diff(lab, axis=0), axis=1)
    saltos_color = [round(i / 30, 2) for i in np.where(d > 2.5)[0]]
    ok = len(saltos_color) <= max(2, len(fr) / 30 / 60 * 8)
    fallas += not ok
    filas.append({"medida": "saltos_de_color", "valor": len(saltos_color), "en_segundos": saltos_color[:20],
                  "rango_humano": [0, 8], "veredicto": "OK" if ok else "FALLA",
                  "que_significa": "el tono de piel/pelo cambia de golpe (color no igualado por clip)"})
    # SyncNet
    try:
        sn = os.path.join(AQUI, "..", "syncnet_python")  # OPCIONAL: si no está, queda «NO MEDIDO» y sigue
        if not os.path.exists(os.path.join(sn, ".venv", "bin", "python")):
            raise FileNotFoundError("SyncNet no está instalado (es opcional)")
        tmp = os.path.join(sal, "sn")
        os.makedirs(tmp, exist_ok=True)
        v25 = os.path.join(tmp, "v.mp4")
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", a.video, "-vf", "scale=540:960", "-r", "25", "-ar", "16000", v25], check=True)
        env = dict(os.environ)
        subprocess.run([f"{sn}/.venv/bin/python", "run_pipeline.py", "--videofile", v25, "--reference", "rev", "--data_dir", tmp],
                       cwd=sn, env=env, capture_output=True)
        out = subprocess.run([f"{sn}/.venv/bin/python", "run_syncnet.py", "--videofile", v25, "--reference", "rev", "--data_dir", tmp],
                             cwd=sn, env=env, capture_output=True, text=True)
        txt = out.stdout + out.stderr
        off = int(txt.split("AV offset:")[1].split()[0])
        conf = float(txt.split("Confidence:")[1].split()[0])
        ok = abs(off) <= 1 and conf >= 6.0
        fallas += not ok
        filas.append({"medida": "syncnet", "valor": {"desfase_cuadros": off, "confianza": conf}, "rango_humano": "desfase ≤ 1, confianza ≥ 6",
                      "veredicto": "OK" if ok else "FALLA", "que_significa": "sincronía de labios (video real: 1 y 6,43)"})
    except Exception as e:
        filas.append({"medida": "syncnet", "veredicto": "NO MEDIDO", "error": repr(e)[:200]})
    # empalmes: del guion, o de los saltos detectados
    empalmes = []
    if a.carpeta:
        g = json.load(open(os.path.join(a.carpeta, "guion.json")))
        for tr in g["tramos"]:
            for f in tr[1:] if tr is g["tramos"][0] else tr:
                if "ref_ini" in f:
                    empalmes.append(f["ref_ini"])
        rj = os.path.join(a.carpeta, "ritmo.json")
        if not empalmes and os.path.exists(rj):  # sin referencia: los empalmes salen de ritmo_natural.py
            empalmes = [s["ini"] for s in json.load(open(rj))[1:]]
    if not empalmes:
        dd = np.abs(np.diff(fr.astype(np.float32).mean(3), axis=0)).mean((1, 2))
        empalmes = [round(i / 30, 2) for i in np.argsort(dd)[-12:]]
    for t in sorted(set(round(x, 2) for x in empalmes)):
        ims = frames_en(a.video, t - 0.3, t + 0.3)
        if len(ims):
            cv2.imwrite(os.path.join(sal, "tiras", f"empalme-{t:06.2f}.jpg"), np.hstack([x[60:420] for x in ims[:9]]))
    dur = C.dur(a.video)
    import mediapipe as mp
    for t in np.linspace(3, dur - 3, 5):
        raw = subprocess.run([FF, "-loglevel", "error", "-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1", "-vf",
                              "scale=1080:1920", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(raw) != 1080 * 1920 * 3:
            continue
        rgb = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
        r = C.B.LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
        if not r.face_landmarks:
            continue
        q = r.face_landmarks[0]
        cx, cy = int((q[61].x + q[291].x) / 2 * 1080), int((q[13].y + q[14].y) / 2 * 1920)  # centro de la boca
        hh = int(abs(q[152].y - q[10].y) * 1920)
        x0, y0 = max(0, cx - int(hh * 0.3)), max(0, cy - int(hh * 0.18))  # boca y dientes de cerca (0,6 × 0,36 del alto de cara)
        recorte = rgb[y0:y0 + int(hh * 0.36), x0:x0 + int(hh * 0.6)]
        cv2.imwrite(os.path.join(sal, "boca", f"boca-{t:05.1f}.jpg"), cv2.cvtColor(cv2.resize(recorte, (400, 320)), cv2.COLOR_RGB2BGR))
    hoja = frames_en(a.video, 0, dur, fps=12 / dur)
    if len(hoja):
        cv2.imwrite(os.path.join(sal, "hoja.jpg"), np.vstack([np.hstack(hoja[i:i + 6]) for i in range(0, min(len(hoja), 12) - 5, 6)]))
    rep = {"video": a.video, "fallas": fallas, "medidas": filas, "imagenes": sal}
    json.dump(rep, open(os.path.join(sal, "revision.json"), "w"), ensure_ascii=False, indent=1)
    for f in filas:
        print(f"{f['veredicto']:9} {f['medida']:20} {f.get('valor')}  {'' if f['veredicto'] == 'OK' else f.get('que_significa', '')}")
    print(f"\nFALLAS: {fallas} · imágenes para mirar en {sal}")


if __name__ == "__main__":
    main()
