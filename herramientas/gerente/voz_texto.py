"""voz_texto.py - audio del mic de la torre -> texto fiel (Franco 2026-12-10).

Usa Gemini (mismas claves GEMINI_API_KEY* de ~/herramientas/.env, rota clave y modelo ante 429/5xx).
Transcripcion LITERAL: cada palabra como Franco la dijo (rioplatense, jerga del negocio), con puntuacion,
sin resumir, sin corregir, sin agregar. Las claves nunca se escriben en ningun lado.
    py -3 voz_texto.py audio.webm      (prueba manual)
"""
import os, re, sys, json, base64, urllib.request, urllib.error

ENV = os.path.expanduser(r"~\herramientas\.env")
MODELOS = ["gemini-3-flash-preview", "gemini-flash-latest", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
PROMPT = (
    "Transcribi este audio palabra por palabra, EXACTAMENTE como se dijo. Es Franco, argentino (espanol rioplatense, voseo), "
    "dandole ordenes a su asistente de negocio. Reglas: 1) literal: no resumas, no reformules, no corrijas su gramatica, no "
    "agregues nada; 2) puntuacion y tildes correctas, mayuscula al empezar oracion; 3) si se corrige a si mismo, transcribi "
    "las dos versiones tal cual; 4) omiti solo muletillas sueltas sin significado (eh, emm); 5) palabras en ingles o nombres "
    "propios, escritos como se usan. Vocabulario frecuente: Meta, Meta Ads, Impultienda, Impul Pay, Stripe, Whop, ROAS, CPA, CTR, "
    "CPM, CBO, ABO, BIDCAP, pixel, CAPI, UTM, Utmiflow, Clarity, landing, checkout, upsell, downsell, order bump, AOV, ticket, "
    "ebook, oferta, modela, clona, lanza, escala, replica, renovacion, campana, conjunto, anuncio, creativo, gancho, hook, "
    "Claude, Opus, Fable, Sonnet, torre de control, cerebro, HOT, /aprende, /orden, gerente, trabajador, resolutor, vigilante, "
    "Telegram, Gemini, APIMart, Firecrawl, TikTok, Rumania, Chequia, Eslovaquia, S/O, CP CEREBRO. "
    "Devolve SOLO el texto transcripto, sin comillas ni comentarios. Si no hay voz, devolve vacio."
)


def claves():
    try:
        lineas = open(ENV, encoding="utf-8").read().splitlines()
    except OSError:
        return []
    return [m.group(1).strip().strip('"') for l in lineas
            if (m := re.match(r"\s*GEMINI_API_KEY(?:_\d+)?=(.*)", l)) and m.group(1).strip()]


def transcribir(audio: bytes, mime: str = "audio/webm") -> str:
    ks = claves()
    if not ks:
        raise RuntimeError("no hay claves GEMINI_API_KEY en ~/herramientas/.env")
    mime = (mime or "audio/webm").split(";")[0]
    body = {"contents": [{"parts": [{"text": PROMPT},
                                    {"inline_data": {"mime_type": mime, "data": base64.b64encode(audio).decode()}}]}],
            "generationConfig": {"temperature": 0}}
    datos = json.dumps(body).encode()
    ultimo = ""
    for mod in MODELOS:
        for k in ks:
            req = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent",
                data=datos, headers={"x-goog-api-key": k, "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=90) as r:
                    j = json.loads(r.read().decode("utf-8"))
                partes = j["candidates"][0]["content"]["parts"]
                return " ".join(p.get("text", "") for p in partes).strip()
            except urllib.error.HTTPError as e:
                ultimo = f"{mod} {e.code}"
                if e.code == 404:
                    break                       # modelo no existe: pasar al siguiente
                continue                        # 429/5xx/403: otra clave
            except Exception as e:
                ultimo = f"{mod} {type(e).__name__}"
                continue
    raise RuntimeError("Gemini no transcribio (" + ultimo + ")")


if __name__ == "__main__":
    f = sys.argv[1]
    ext = os.path.splitext(f)[1].lower().lstrip(".")
    print(transcribir(open(f, "rb").read(), {"webm": "audio/webm", "ogg": "audio/ogg", "mp3": "audio/mp3", "wav": "audio/wav", "m4a": "audio/mp4"}.get(ext, "audio/webm")))
