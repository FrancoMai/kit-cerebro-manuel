#!/usr/bin/env python3
"""Mide un anuncio de video para el jurado. Uso: medir.py video.mp4 carpeta_salida
Salida: medidas.json, gancho.jpg, completa.jpg. Gemini (gratis, clave de ~/herramientas/.env) para transcribir y mirar el gancho."""
import sys, os, re, json, base64, subprocess, urllib.request, urllib.error
from PIL import Image, ImageDraw

video, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)


dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video).stdout.strip())
tiene_audio = bool(sh("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name", "-of", "csv=p=0", video).stdout.strip())


def frame(t, path):
    sh("ffmpeg", "-v", "error", "-y", "-ss", str(min(t, max(dur - 0.1, 0))), "-i", video, "-frames:v", "1", "-vf", "scale=360:-2", path)


def hoja(tiempos, destino, cols):
    ims = []
    for i, t in enumerate(tiempos):
        p = os.path.join(out, f"_f{i}.jpg")
        frame(t, p)
        try:
            ims.append((t, Image.open(p).convert("RGB")))
        except Exception:
            pass
        try:
            os.remove(p)
        except Exception:
            pass
    if not ims:
        return
    w, h = ims[0][1].size
    rows = (len(ims) + cols - 1) // cols
    s = Image.new("RGB", (w * cols, h * rows), "black")
    for i, (t, im) in enumerate(ims):
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 52, 16], fill="black")
        d.text((3, 2), f"{t:g}s", fill="white")
        s.paste(im, ((i % cols) * w, (i // cols) * h))
    s.save(destino, quality=88)


hoja([0, 0.5, 1, 1.5, 2, 3, 4], os.path.join(out, "gancho.jpg"), 7)
hoja([i * 3 for i in range(int(dur // 3) + 1)][:20], os.path.join(out, "completa.jpg"), 5)

# cortes de plano
r = sh("ffmpeg", "-i", video, "-vf", "select='gt(scene,0.25)',showinfo", "-f", "null", "-")
cortes = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
m = {
    "duracion_s": round(dur, 2),
    "tiene_audio": tiene_audio,
    "cortes_de_plano": len(cortes),
    "cortes_por_10s": round(len(cortes) / dur * 10, 1),
    "cortes_en_los_primeros_4s": len([c for c in cortes if c <= 4]),
    "primer_corte_s": (round(cortes[0], 2) if cortes else None),
}
# volumen
r = sh("ffmpeg", "-i", video, "-af", "ebur128", "-f", "null", "-")
mm = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r.stderr)
m["lufs"] = float(mm[-1]) if mm else "NO MEDIDO"

# clave de Gemini (nunca se imprime)
k = None
envp = os.path.expanduser("~/herramientas/.env")
if os.path.exists(envp):
    for l in open(envp, encoding="utf-8"):
        mk = re.match(r"\s*GEMINI_API_KEY=(.*)", l)
        if mk:
            k = mk.group(1).strip().strip("\"'")


def claves_gemini():
    """GEMINI_API_KEY, GEMINI_API_KEY_2, ... en orden (regla de Franco 2026-11-05: si una se queda sin cuota, pasar a la siguiente)."""
    out = []
    for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8"):
        mk = re.match(r"\s*(GEMINI_API_KEY(?:_\d+)?)=(.*)", l)
        if mk and mk.group(2).strip():
            out.append((mk.group(1), mk.group(2).strip().strip("\"'")))
    out.sort(key=lambda kv: 0 if kv[0] == "GEMINI_API_KEY" else int(kv[0].rsplit("_", 1)[1]))
    return out


def gemini(partes, modelo="gemini-3.5-flash-lite", timeout=120):
    c = {"contents": [{"parts": partes}]}
    ultimo = None
    for _, clave in claves_gemini():
        rq = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",
            data=json.dumps(c).encode(),
            headers={"x-goog-api-key": clave, "Content-Type": "application/json"},
        )
        try:
            return json.load(urllib.request.urlopen(rq, timeout=timeout))["candidates"][0]["content"]["parts"][0]["text"]
        except urllib.error.HTTPError as e:
            ultimo = e
            if e.code == 429:
                continue
            raise
    raise ultimo


m["transcripcion"] = "NO MEDIDO"
m["palabras_por_minuto"] = "NO MEDIDO"
if tiene_audio and claves_gemini():
    wav = os.path.join(out, "_a.wav")
    sh("ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav)
    sil = sh("ffmpeg", "-i", wav, "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-").stderr
    ini = fin = 0.0
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", sil)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", sil)]
    if st and st[0] < 0.05 and en:
        ini = en[0]
    if st and (len(st) > len(en) or (en and en[-1] >= dur - 0.2)):
        fin = dur - st[-1]
    habla = max(dur - ini - fin, 1.0)
    try:
        t = gemini([
            {"text": "Transcribí literalmente este audio en el idioma en que se habla (polaco, español u otro; no traduzcas). Si no hay voz hablada (solo música o ruido), devolvé exactamente: SIN VOZ. Devolvé solo el texto."},
            {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(open(wav, "rb").read()).decode()}},
        ]).strip()
        m["transcripcion"] = t
        if t.upper().startswith("SIN VOZ"):
            m["palabras_por_minuto"] = "SIN VOZ"
        else:
            n = len(re.findall(r"\w+", t))
            m["palabras"] = n
            m["segundos_de_habla"] = round(habla, 1)
            m["palabras_por_minuto"] = round(n / habla * 60)
            v = m["palabras_por_minuto"]
            m["ritmo"] = "lento (<110)" if v < 110 else "agil (110-180)" if v <= 180 else "atropellado (>180)"
    except Exception as e:
        m["transcripcion"] = f"NO MEDIDO ({type(e).__name__})"
    try:
        os.remove(wav)
    except Exception:
        pass

# gancho visto por el modelo (estimado)
m["gancho_modelo"] = "NO MEDIDO"
if k:
    try:
        partes = [
            {"text": "Son 7 cuadros de los primeros 4 segundos de un anuncio de video (0, 0,5, 1, 1,5, 2, 3 y 4 s), en una sola imagen de izquierda a derecha. Respondé SOLO un JSON con: texto_escrito_en_pantalla (lista de textos que se leen), hay_cara_humana (true/false), hay_pregunta_escrita (true/false), hay_movimiento_o_cambio_entre_cuadros (true/false), que_cambia_antes_de_1_5s (frase corta), se_entiende_sin_sonido (true/false)."},
            {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(open(os.path.join(out, "gancho.jpg"), "rb").read()).decode()}},
        ]
        txt = gemini(partes)
        mj = re.search(r"\{.*\}", txt, re.S)
        m["gancho_modelo"] = json.loads(mj.group(0)) if mj else txt
    except Exception as e:
        m["gancho_modelo"] = f"NO MEDIDO ({type(e).__name__})"

json.dump(m, open(os.path.join(out, "medidas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({a: b for a, b in m.items() if a != "transcripcion"}, ensure_ascii=False))
