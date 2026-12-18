"""Transcribe un wav en polaco con Gemini Flash-Lite (misma clave). Uso: py -3 oir_pl.py audio.wav"""
import base64, json, os, re, sys, urllib.request
from pathlib import Path
def clave():
    for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8"):
        m = re.match(r"\s*GEMINI_API_KEY=(.*)", l)
        if m and m.group(1).strip():
            return m.group(1).strip().strip("\"'")
audio = base64.b64encode(Path(sys.argv[1]).read_bytes()).decode()
cuerpo = {"contents": [{"parts": [{"text": "Transkrybuj ten nagrany tekst po polsku, słowo w słowo, bez komentarzy."}, {"inlineData": {"mimeType": "audio/wav", "data": audio}}]}]}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent", data=json.dumps(cuerpo).encode(), headers={"x-goog-api-key": clave(), "Content-Type": "application/json"})
r = json.load(urllib.request.urlopen(req, timeout=280))
print(r["candidates"][0]["content"]["parts"][0]["text"])
