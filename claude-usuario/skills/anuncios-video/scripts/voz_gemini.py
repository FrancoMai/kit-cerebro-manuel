import os, sys
if os.environ.get('VOZ_IDIOMA') not in ('pl','it','es','pt','ro','el','ko','cs','ja','hu','nl','hr','uk','sk','fr'):
    sys.exit('ERROR: falta VOZ_IDIOMA (pl/it/es/pt/ro/el/ko/cs). Sin idioma explicito no se genera voz (Franco 2026-11-16: voz en espanol en oferta italiana).')
#!/usr/bin/env python3
"""Voz en off y transcripcion gratis con Gemini. La clave sale de GEMINI_API_KEY en ~/herramientas/.env y nunca se imprime.
Generar:    voz_gemini.py voz guion.txt salida.wav        (gasta 1 de los 10 pedidos gratis por dia; no pisa un archivo existente)
Transcribir: voz_gemini.py oir audio.wav                  (Flash-Lite, 500 por dia; sirve para comprobar que la voz dice el guion)
En guion.txt {31|treinta y uno} se lee como lo segundo. Sin cuota gratis, el script frena: no hay plan pago detras.
"""
import base64, json, os, re, sys, urllib.error, urllib.request, wave
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"
ESTILO = ("Decilo con acento argentino rioplatense, como una chica joven de Buenos Aires que le cuenta algo importante a una amiga en un video de Instagram. "
          "Alegre, cálida, con energía y sonrisa en la voz, ritmo rápido y ágil, pegado, sin pausas largas entre frases, entonación muy natural y expresiva, "
          "nada de lectura robótica. Arrancá con fuerza y cerrá con entusiasmo: ")


if os.environ.get("VOZ_IDIOMA") == "pl":
    ESTILO = ("Read this in Polish, as a native Polish woman in her 30s speaking to a friend in a short social video. "
              "Warm, lively, fast and tight pacing, natural expressive intonation, not robotic. Pronounce every Polish word exactly as written: ")
elif os.environ.get("VOZ_IDIOMA") == "it":
    ESTILO = ("Read this in Italian, as a native Italian woman in her 40s speaking warmly to a friend in a short social video. "
              "Warm, lively, tight pacing, natural expressive intonation, not robotic, standard Italian accent. Pronounce every Italian word exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "ro":
    ESTILO = ("Read this in Romanian, as a native Romanian woman in her 50s from Romania, warm, calm and caring, speaking to a friend in a short social video. "
              "Gentle but tight pacing, natural expressive intonation, not robotic, standard Romanian accent. Pronounce every Romanian word with its diacritics exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "pt":
    ESTILO = ("Read this in European Portuguese (pt-PT, Portugal accent, not Brazilian), as a native Portuguese woman in her 30s speaking warmly to a friend in a short social video. "
              "Calm, intriguing, tight pacing, natural expressive intonation, not robotic. Pronounce every word exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "el":
    ESTILO = ("Read this in Greek, as a native Greek woman in her 40s from Greece speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, natural expressive intonation, not robotic, standard Greek accent. Pronounce every Greek word exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "ja":
    ESTILO = ("Read this in Japanese, as a native Japanese man in his 40s from Tokyo, calm, confident and warm, speaking to a friend in a short social video. "
              "Fast, brisk, tight pacing, no long pauses, natural expressive intonation, not robotic, standard Tokyo accent. Pronounce every Japanese word exactly as written: ")
if os.environ.get("VOZ_IDIOMA") == "ko":
    ESTILO = ("Read this in Korean, as a native Korean woman in her 30s from Seoul speaking warmly to a friend in a short social video. "
              "Lively, brisk, tight pacing, natural expressive intonation, not robotic, standard Seoul Korean accent. Pronounce every Korean word exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "cs":
    ESTILO = ("Read this in Czech, as a native Czech woman in her 40s from Prague speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, caring and calm, natural expressive intonation, not robotic, standard Czech accent. Pronounce every Czech word with its diacritics exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "sk":
    ESTILO = ("Read this in Slovak (not Czech), as a native Slovak woman in her 40s from Slovakia speaking warmly to a friend in a short social video. "
              "Warm, lively, tight pacing, natural expressive intonation, not robotic, standard Slovak accent. Pronounce every Slovak word exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "hu":
    ESTILO = ("Read this in Hungarian, as a native Hungarian woman in her 40s from Budapest speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, no long pauses, natural expressive intonation, not robotic, standard Hungarian accent. Pronounce every Hungarian word with its accents exactly as written: ")


if os.environ.get("VOZ_IDIOMA") == "hr":
    ESTILO = ("Read this in Croatian, as a native Croatian woman in her 30s from Zagreb speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, natural expressive intonation, not robotic, standard Croatian accent. Pronounce every Croatian word with its diacritics exactly as written: ")
if os.environ.get("VOZ_IDIOMA") == "nl":
    ESTILO = ("Read this in Dutch (Netherlands), as a native Dutch woman in her 40s from Amsterdam speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, no long pauses, natural expressive intonation, not robotic, standard Netherlands Dutch accent: ")

if os.environ.get("VOZ_IDIOMA") == "fr":
    ESTILO = ("Read this in French (France, standard Parisian accent, not Canadian), as a native French man in his 40s, calm, confident and warm, speaking to a friend in a short social video. "
              "Fast, brisk, tight pacing, no long pauses, natural expressive intonation, not robotic. Pronounce every French word exactly as written: ")

if os.environ.get("VOZ_ESTILO"):
    ESTILO = os.environ["VOZ_ESTILO"]


if os.environ.get("VOZ_IDIOMA") == "uk":
    ESTILO = ("Read this in Ukrainian, as a native Ukrainian woman in her 40s from Kyiv speaking warmly to a friend in a short social video. "
              "Fast, brisk, tight pacing, natural expressive intonation, not robotic, standard Ukrainian accent (not Russian). Pronounce every Ukrainian word exactly as written: ")


def claves():
    """GEMINI_API_KEY, GEMINI_API_KEY_2, ... en orden (regla de Franco 2026-11-05: ante 429 se pasa a la siguiente)."""
    out = []
    for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8"):
        m = re.match(r"\s*GEMINI_API_KEY(?:_\d+)?=(.*)", l)
        if m and m.group(1).strip():
            out.append(m.group(1).strip().strip("\"'"))
    if not out:
        sys.exit("Falta GEMINI_API_KEY en ~/herramientas/.env")
    return out


def llamar(modelo, cuerpo):
    ultimo = ""
    for i, k in enumerate(claves(), 1):
        req = urllib.request.Request(URL.format(modelo), data=json.dumps(cuerpo).encode(), headers={"x-goog-api-key": k, "Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(req, timeout=280))
        except urllib.error.HTTPError as e:
            ultimo = f"Gemini HTTP {e.code} (clave {i}): {e.read()[:200].decode('utf-8', 'replace')}"
            if e.code not in (429, 400, 403):
                sys.exit(ultimo)
            print(f"clave {i} sin cuota/sin free tier ({e.code}), pruebo la siguiente", file=sys.stderr)
    sys.exit(ultimo)


if len(sys.argv) < 3:
    sys.exit(__doc__)
if sys.argv[1] == "voz":
    salida = Path(sys.argv[3])
    if salida.exists():
        sys.exit(f"Ya existe {salida}: no se pisa ni se gasta cuota.")
    texto = re.sub(r"\{[^|}]+\|([^}]+)\}", r"\1", Path(sys.argv[2]).read_text(encoding="utf-8")).strip()
    r = llamar("gemini-2.5-flash-preview-tts", {"contents": [{"parts": [{"text": ESTILO + texto}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Zephyr"}}}}})
    d = r["candidates"][0]["content"]["parts"][0]["inlineData"]
    data = base64.b64decode(d["data"])
    if "wav" in d.get("mimeType", ""):
        salida.write_bytes(data)
    else:
        with wave.open(str(salida), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(data)
    print("ok", salida, d.get("mimeType"))
elif sys.argv[1] == "oir":
    audio = base64.b64encode(Path(sys.argv[2]).read_bytes()).decode()
    r = llamar("gemini-3.5-flash-lite", {"contents": [{"parts": [{"text": {"pl": "Transcribe this Polish audio word by word, in Polish, no comments.", "it": "Trascrivi questo audio in italiano, parola per parola, senza commenti.", "ro": "Transcrie acest audio în limba română, cuvânt cu cuvânt, fără comentarii.", "hu": "Írd le ezt a magyar hangfelvételt szóról szóra, magyarul, megjegyzés nélkül.", "el": "Μετέγραψε αυτό το ελληνικό ηχητικό λέξη προς λέξη, στα ελληνικά, χωρίς σχόλια.", "nl": "Transcribeer deze Nederlandse audio woord voor woord, in het Nederlands, zonder commentaar.", "pt": "Transcreve este áudio em português de Portugal, palavra por palavra, sem comentários.", "hr": "Prepiši ovaj hrvatski audio riječ po riječ, na hrvatskom, bez komentara.", "fr": "Transcris cet audio en français, mot pour mot, sans commentaires.", "sk": "Prepíš túto slovenskú nahrávku slovo po slove, po slovensky, bez komentárov."}.get(os.environ.get("VOZ_IDIOMA"), "Transcribí este audio en español, palabra por palabra, sin comentarios.")}, {"inlineData": {"mimeType": "audio/wav", "data": audio}}]}]})
    print(r["candidates"][0]["content"]["parts"][0]["text"])
else:
    sys.exit(__doc__)

