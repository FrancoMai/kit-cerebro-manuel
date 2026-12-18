"""VSL en toma continua con Omni por ApiMart (el método 6C).

  python vsl_cadena.py <carpeta> [--solo-tramo 0 --max-clips 3]

<carpeta> tiene: guion.json (tramos de frases), base.jpg (foto base) y persona.txt (bloque [PERSONA]); opcionales:
voz.txt, cola.txt. Las imágenes se suben solas al depósito de ApiMart (base_url.txt se crea y se renueva solo).

Por tramo (en paralelo): el clip 1 arranca en la base; cada clip siguiente arranca en el cuadro de corte del
anterior (fin de la última palabra + 0,15 s), con la nitidez de la cara llevada a <= 1,1 x la de la base y el color
igualado midiendo solo el fondo. Cada clip se verifica con transcripción literal contra su frase; si falla, se
regenera UNA vez y queda el mejor. Todo queda en <carpeta>/clips/estado.json (no se repaga lo ya bajado).
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import apimart  # noqa: E402
import compat  # noqa: E402,F401 — Windows/Mac: ffmpeg, node y rutas con acentos
from faster_whisper import WhisperModel  # noqa: E402

FF = compat.FF
MOD = os.path.join(AQUI, "..", "modelos")
LOCK_W, LOCK_E, LOCK_P = threading.Lock(), threading.Lock(), threading.Lock()
W = None
BASE = None
VOZ_CARPETA = None
COLA_CARPETA = None
CORTE_EXTRA = 0.06  # el cuadro de empalme = fin de la última palabra + esto
# si la cola dice «...stops talking and simply smiles at the camera», sonríe en cada empalme. Medido:
COLA = ("When the line is finished she simply stays like someone taking a short pause between two sentences who is "
        "about to keep talking: relaxed face, lips relaxed and slightly parted, NO smile, eyes still on the camera.")

ENCUADRE = ("IDENTICAL framing to the reference image in every clip: same distance to the camera, same head size, "
            "the same objects in the same places behind her; the camera does not move, zoom or reframe. Vertical 9:16 "
            "front-camera medium close-up from a fixed camera at eye level (not a selfie), shallow depth of field, natural "
            "window light. She speaks directly to the camera like a friend sharing a tip, warm and confident, no dead "
            "air. She starts speaking immediately, from the first frame.")
MANOS = ("Her hands rest relaxed on the table in front of her and may move a little with small natural gestures "
         "while she talks. The camera is fixed and is never visible: she never touches, holds, reaches for, starts or "
         "stops it, not at the start, not during and not at the end. No tripod, no phone and no camera anywhere in the "
         "frame.")  # con «the phone is fixed on a tripod» Omni dibuja un trípode con un celular en el borde
SIGUE = ("This clip continues one single uninterrupted take: begin exactly from the pose, expression and position "
         "of the first frame, with no new entrance, no greeting gesture and no reset of her posture.")
VOZ = ("Voice: a female Spanish voice in her early 30s, medium pitch, warm, friendly and confident, natural brisk "
       "delivery at roughly 2.7 words per second, no long pauses, no breaths between sentences, never salesy. "
       "The same voice in every clip.")
ACENTO = "Accent: neutral Latin American Spanish, native pronunciation, natural and clear."
INIT_ES = "Eh, bueno, este, este curso, o sea, literalmente con repeticiones."
IDIOMA = {"codigo": "es", "nombre": "Spanish", "acento": ACENTO, "inicio": INIT_ES}


def configurar_idioma(carpeta):
    """idioma.json en la carpeta: {"codigo": "es", "nombre": "Spanish", "acento": "Accent: ...", "inicio": "Eh, bueno..."}
    (sin archivo: castellano). «inicio» empuja a Whisper a transcribir literal, con muletillas."""
    global ACENTO
    ruta = os.path.join(carpeta, "idioma.json")
    if os.path.exists(ruta):
        IDIOMA.update(json.load(open(ruta)))
        ACENTO = IDIOMA["acento"]


def prompt_de(persona, frase, extra=""):
    voz = VOZ_CARPETA or VOZ
    return "\n".join([persona, ENCUADRE, MANOS + (" " + extra if extra else ""), SIGUE,
                      f'She says, in {IDIOMA["nombre"]}, this line and NOTHING else, word for word, without repeating or '
                      f'restarting any words: "{frase}" She must NOT add, improvise or continue with any extra '
                      f'sentence. {COLA_CARPETA or COLA}', voz, ACENTO,
                      "One take, no jump cuts. No on-screen text, no subtitles, no captions."])


def duracion(frase):
    pal = len(frase.split())
    pausas = len(re.findall(r"[,.?!;:](?=\s+\S)", frase))
    ef = pal + 2 * pausas
    return 4 if ef <= 7 else 6 if ef <= 13 else 8


def palabras(t):
    return re.findall(r"[\w'-]+", t.lower())


def transcribir(ruta):
    global W
    crudo = subprocess.run([FF, "-nostdin", "-loglevel", "error", "-i", ruta, "-f", "s16le", "-ac", "1", "-ar",
                            "16000", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(crudo, np.int16).astype(np.float32) / 32768.0
    with LOCK_W:
        if W is None:
            W = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8",
                             download_root=compat.ruta_segura(os.path.join(MOD, "whisper")))
        segs, _ = W.transcribe(x, language=IDIOMA["codigo"], word_timestamps=True, condition_on_previous_text=False,
                               initial_prompt=IDIOMA["inicio"])
        segs = list(segs)
    ws = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
    return " ".join(s.text.strip() for s in segs), ws


def errores(esperado, dicho):
    g, t = palabras(esperado), palabras(dicho)
    return [(op, " ".join(g[i1:i2]), " ".join(t[j1:j2])) for op, i1, i2, j1, j2 in
            difflib.SequenceMatcher(None, g, t, autojunk=False).get_opcodes() if op != "equal"]


# ---------- control visual: ¿es la misma persona? ----------
REC = None


def rasgo(img):
    global REC
    caja = caja_cara(img)
    if caja is None:
        return None
    with LOCK_E:
        if REC is None:
            REC = cv2.FaceRecognizerSF.create(compat.ruta_segura(os.path.join(MOD, "face_recognition_sface_2021dec.onnx")), "")
        h, w = img.shape[:2]
        DET.setInputSize((w, h))
        _, f = DET.detect(img)
        al = REC.alignCrop(img, f[0])
        return REC.feature(al)


def misma_persona(ruta, base):
    fb = rasgo(cv2.resize(base, (1080, 1920)))
    d = float(subprocess.run([compat.FP, "-v", "error", "-show_entries",
                              "format=duration", "-of", "csv=p=0", ruta], capture_output=True, text=True).stdout)
    notas = []
    for t in (0.05, d / 2, max(0.0, d - 0.3)):
        png = ruta.replace(".mp4", f"-ctl.png")
        subprocess.run([FF, "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", ruta, "-frames:v", "1", png], check=True)
        im = cv2.imread(png)
        fx = rasgo(im)
        sim = float(REC.match(fb, fx, cv2.FaceRecognizerSF_FR_COSINE)) if fx is not None and fb is not None else 0.0
        notas.append(round(sim, 2))
    return min(notas) >= 0.65, notas


# ---------- normalización del eslabón ----------
DET = None


def caja_cara(img):
    global DET
    with LOCK_E:
        if DET is None:
            DET = cv2.FaceDetectorYN.create(compat.ruta_segura(os.path.join(MOD, "face_detection_yunet_2023mar.onnx")), "", (320, 320), 0.7)
        h, w = img.shape[:2]
        DET.setInputSize((w, h))
        _, f = DET.detect(img)
    if f is None or not len(f):
        return None
    x, y, bw, bh = f[0][:4].astype(int)
    return max(0, x), max(0, y), bw, bh


def nitidez(img, caja):
    x, y, w, h = caja
    g = cv2.cvtColor(img[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY)
    return cv2.Laplacian(g, cv2.CV_64F).var()


def mascara_fondo(img, caja):
    h, w = img.shape[:2]
    m = np.zeros((h, w), np.uint8)
    m[: int(h * 0.42), :] = 255  # la parte de arriba: estantes, ventana, frascos (quieto)
    x, y, bw, bh = caja
    cv2.rectangle(m, (x - bw // 2, 0), (x + bw + bw // 2, y + int(1.6 * bh)), 0, -1)  # fuera la cabeza y el pelo
    return m


def normalizar(frame, base):
    base = cv2.resize(base, (frame.shape[1], frame.shape[0]), interpolation=cv2.INTER_AREA)
    cb, cf = caja_cara(base), caja_cara(frame)
    info = {}
    if cb and cf:
        nb = nitidez(base, cb)
        sigma, out = 0.0, frame
        while nitidez(out, cf) > 1.1 * nb and sigma < 3.0:
            sigma += 0.25
            out = cv2.GaussianBlur(frame, (0, 0), sigma)
        info["nitidez_antes"] = round(nitidez(frame, cf) / nb, 2)
        info["nitidez_despues"] = round(nitidez(out, cf) / nb, 2)
        info["sigma"] = sigma
        frame = out
        mb, mf = mascara_fondo(base, cb), mascara_fondo(frame, cf)
        if (mb > 0).sum() < 0.05 * mb.size or (mf > 0).sum() < 0.05 * mf.size:
            info["color"] = "sin tocar: fondo insuficiente"
            return frame, info
        lb = cv2.cvtColor(base, cv2.COLOR_BGR2LAB).astype(np.float32)
        lf = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB).astype(np.float32)
        for c in range(3):
            vb, vf = lb[..., c][mb > 0], lf[..., c][mf > 0]
            lf[..., c] = (lf[..., c] - vf.mean()) * (vb.std() / max(vf.std(), 1e-3)) + vb.mean()
        frame = cv2.cvtColor(np.clip(lf, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
        info["color"] = "igualado por el fondo"
    else:
        info["aviso"] = "sin cara detectada: eslabón sin normalizar"
    return frame, info


def cuadro_en(ruta, t):
    d = float(subprocess.run([compat.FP, "-v", "error", "-show_entries",
                              "format=duration", "-of", "csv=p=0", ruta], capture_output=True, text=True).stdout)
    t = min(t, d - 0.12)  # el corte nunca después del último cuadro (24 fps: el último está ~0,04 s antes del final)
    out = ruta.replace(".mp4", f"-corte.png")
    subprocess.run([FF, "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", ruta, "-frames:v", "1", out], check=True)
    return out


def subir(ruta_jpg, pool, estado, carpeta):
    for intento in range(4):  # el depósito a veces devuelve 5xx pasajeros: otra dirección y otro intento
        try:
            return _subir(ruta_jpg, pool, estado, carpeta)
        except RuntimeError as e:
            print("subida reintenta:", e, flush=True)
            time.sleep(5 * (intento + 1))
    raise RuntimeError("subida falló 4 veces")


def _subir(ruta_jpg, pool, estado, carpeta):
    if not pool:  # lo normal: el depósito de ApiMart (72 h)
        return apimart.subir_imagen(ruta_jpg)
    with LOCK_P:  # depósito alternativo: direcciones prefirmadas en pool-subidas.json
        usados = estado.setdefault("pool_usados", [])
        libre = next(p for p in pool if p["media_id"] not in usados)
        usados.append(libre["media_id"])
        guardar(estado, carpeta)
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H",
                        "Content-Type: image/jpeg", "--data-binary", f"@{ruta_jpg}", libre["upload_url"]],
                       capture_output=True, text=True)
    if r.stdout.strip() != "200":
        raise RuntimeError(f"subida falló: {r.stdout}")
    return libre["url"]


def guardar(estado, carpeta):
    with open(os.path.join(carpeta, "clips", "estado.json"), "w") as f:
        json.dump(estado, f, ensure_ascii=False, indent=1)


def un_clip(carpeta, persona, frase, img_url, nombre, estado):
    ruta = os.path.join(carpeta, "clips", nombre + ".mp4")
    previo = estado["clips"].get(nombre)
    if previo and previo.get("ok") and os.path.exists(previo["archivo"]):
        return previo
    intentos = []
    for k in range(2):
        r = apimart.generar(prompt_de(persona, frase["dicho"], frase.get("extra", "")), ruta.replace(".mp4", f"-i{k}.mp4"), img_url,
                            duracion=frase.get("duracion") or duracion(frase["dicho"]))
        if r["estado"] != "ok":
            intentos.append(r)
            continue
        dicho, ws = transcribir(r["salida"])
        err = min((errores(frase["dicho"], dicho), errores(frase.get("escrito", frase["dicho"]), dicho)), key=len)
        ok_cara, sims = misma_persona(r["salida"], BASE)
        if not ok_cara:
            err = err + [("cara", "otra persona", f"parecido {sims}")]
        intentos.append({**r, "dicho": dicho, "errores": err, "parecido": sims,
                         "fin_voz": ws[-1][2] if ws else None, "ini_voz": ws[0][1] if ws else None})
        if not err:
            break
    malos = [i for i in intentos if i.get("estado") == "ok" and i.get("errores")]
    if len(malos) == len([i for i in intentos if i.get("estado") == "ok"]) and malos:
        # la frase no entró o salió mal dos veces: un intento más con 2 s más de duración (no se acepta un clip incompleto)
        dur2 = (frase.get("duracion") or duracion(frase["dicho"])) + 2
        r = apimart.generar(prompt_de(persona, frase["dicho"], frase.get("extra", "")), ruta.replace(".mp4", "-i2.mp4"), img_url, duracion=min(dur2, 10))
        if r["estado"] == "ok":
            dicho, ws = transcribir(r["salida"])
            err = min((errores(frase["dicho"], dicho), errores(frase.get("escrito", frase["dicho"]), dicho)), key=len)
            ok_cara, sims = misma_persona(r["salida"], BASE)
            if not ok_cara:
                err = err + [("cara", "otra persona", f"parecido {sims}")]
            intentos.append({**r, "dicho": dicho, "errores": err, "parecido": sims,
                             "fin_voz": ws[-1][2] if ws else None, "ini_voz": ws[0][1] if ws else None})
    buenos = [i for i in intentos if i.get("estado") == "ok" and i.get("fin_voz")]
    if not buenos:
        res = {"ok": False, "intentos": intentos}
    else:
        mejor = min(buenos, key=lambda i: len(i["errores"]))
        os.replace(mejor["salida"], ruta)
        if any(e[0] == "cara" for e in mejor["errores"]):
            res = {"ok": False, "intentos": intentos, "motivo": "no es la misma persona"}
            with LOCK_P:
                estado["clips"][nombre] = res
                guardar(estado, carpeta)
            return res
        res = {"ok": True, "archivo": ruta, "frase": frase, "parecido": mejor["parecido"], "dicho": mejor["dicho"], "errores": mejor["errores"],
               "ini_voz": mejor["ini_voz"], "corte": round(mejor["fin_voz"] + CORTE_EXTRA, 3),
               "costo_usd": sum((i.get("costo_usd") or 0) for i in intentos), "intentos": len(intentos),
               "img_url": img_url}
    with LOCK_P:
        estado["clips"][nombre] = res
        guardar(estado, carpeta)
    return res


def tramo(carpeta, persona, frases, n, base, base_url, pool, estado, max_clips):
    url = base_url
    for i, fr in enumerate(frases[:max_clips]):
        nombre = f"t{n}-c{i + 1:02d}"
        if fr.get("reanclar"):
            url = base_url  # reanclar en la foto base antes de que la cara se aleje
        r = un_clip(carpeta, persona, fr, url, nombre, estado)
        print(nombre, "ok" if r.get("ok") else "FALLÓ", r.get("dicho", r.get("intentos")), flush=True)
        if not r.get("ok"):
            return
        if i + 1 < min(len(frases), max_clips):
            sig = estado["clips"].get(f"t{n}-c{i + 2:02d}", {})
            if sig.get("ok") or frases[i + 1].get("reanclar"):
                url = sig.get("img_url", url)  # el siguiente ya está hecho o arranca en la base: no se sube nada
                continue
            png = cuadro_en(r["archivo"], r["corte"])
            norm, info = normalizar(cv2.imread(png), base)
            jpg = png.replace(".png", "-norm.jpg")
            cv2.imwrite(jpg, norm, [cv2.IMWRITE_JPEG_QUALITY, 95])
            with LOCK_P:
                estado["clips"][nombre]["eslabon"] = info
                guardar(estado, carpeta)
            url = subir(jpg, pool, estado, carpeta)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("carpeta")
    p.add_argument("--solo-tramo", type=int)
    p.add_argument("--max-clips", type=int, default=99)
    p.add_argument("--corte-extra", type=float, default=0.06, help="segundos después de la última palabra para el cuadro de empalme")
    a = p.parse_args()
    c = os.path.abspath(a.carpeta)
    os.makedirs(os.path.join(c, "clips"), exist_ok=True)
    g = json.load(open(os.path.join(c, "guion.json")))
    persona = open(os.path.join(c, "persona.txt")).read().strip()
    global BASE, VOZ_CARPETA, COLA_CARPETA, CORTE_EXTRA
    configurar_idioma(c)
    CORTE_EXTRA = a.corte_extra
    if os.path.exists(os.path.join(c, "cola.txt")):  # qué hace al terminar la frase (si sonríe, se ve un «tic» en cada empalme)
        COLA_CARPETA = open(os.path.join(c, "cola.txt")).read().strip()
    if os.path.exists(os.path.join(c, "voz.txt")):
        VOZ_CARPETA = open(os.path.join(c, "voz.txt")).read().strip()
    for nom, txt in (("persona.txt", persona), ("voz.txt", VOZ_CARPETA or ""), ("cola.txt", COLA_CARPETA or "")):
        if "[" in txt or "]" in txt:
            sys.exit(f"{nom} todavía tiene partes [entre corchetes] sin completar: completalas antes de generar "
                     "(no se gastó nada)")
    if not os.path.exists(os.path.join(c, "base.jpg")):
        sys.exit("falta base.jpg en la carpeta (no se gastó nada)")
    base = cv2.imread(os.path.join(c, "base.jpg"))
    BASE = base
    bu = os.path.join(c, "base_url.txt")
    if not os.path.exists(bu) or time.time() - os.path.getmtime(bu) > 60 * 3600:  # la URL de ApiMart dura 72 h
        open(bu, "w").write(apimart.subir_imagen(os.path.join(c, "base.jpg")))
    base_url = open(bu).read().strip()
    pp = os.path.join(c, "pool-subidas.json")
    pool = json.load(open(pp)) if os.path.exists(pp) else []
    ep = os.path.join(c, "clips", "estado.json")
    estado = json.load(open(ep)) if os.path.exists(ep) else {"clips": {}}
    tramos = list(enumerate(g["tramos"]))
    if a.solo_tramo is not None:
        tramos = [tramos[a.solo_tramo]]
    with ThreadPoolExecutor(len(tramos)) as ex:
        for f in [ex.submit(tramo, c, persona, fr, n, base, base_url, pool, estado, a.max_clips) for n, fr in tramos]:
            try:
                f.result()
            except Exception as e:  # un tramo con problemas no frena a los otros
                print("TRAMO CON ERROR:", repr(e), flush=True)
    total = sum((v.get("costo_usd") or 0) for v in estado["clips"].values())
    print(json.dumps({"clips": len(estado["clips"]), "costo_total_usd": round(total, 2)}))


if __name__ == "__main__":
    main()
