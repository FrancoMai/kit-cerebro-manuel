"""Transcripción LITERAL (verbatim) de un clip o audio, para verificar palabra por palabra contra el guion.

Whisper normal borra repeticiones y muletillas; esta versión las conserva
(condition_on_previous_text=False + un initial_prompt con tartamudeos de ejemplo).

Uso:
  python transcribir_literal.py clip.mp4 [--idioma es] [--guion "la frase esperada"] [--normal] [--json ref.json]
El audio se decodifica con el ffmpeg instalado, no con la librería de faster-whisper.
Con --json guarda los segmentos con tiempos por palabra (para copiar el ritmo de un video propio de referencia).
"""
import argparse
import difflib
import os
import re
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
FFMPEG = compat.FF
MODELOS = os.path.join(AQUI, "..", "modelos", "whisper")
PROMPT = {
    "es": "Eh, bueno, las las llamadas, o sea, este, literal con repeticiones y tartamudeos.",
    "en": "Umm, so, the the report, I- I mean, uh, you know, verbatim with repeats and stutters.",
    "pt": "Hã, então, tipo, o o curso, né, literalmente com repetições e gaguejos.",
}


def audio(ruta):
    crudo = subprocess.run([FFMPEG, "-nostdin", "-loglevel", "error", "-i", ruta, "-f", "s16le", "-ac", "1",
                            "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(crudo, np.int16).astype(np.float32) / 32768.0


def palabras(t):
    return re.findall(r"[\w'-]+", t.lower())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("archivo")
    p.add_argument("--idioma", default="es")
    p.add_argument("--guion")
    p.add_argument("--normal", action="store_true", help="también muestra la transcripción normal, para comparar")
    p.add_argument("--json", help="guarda segmentos con tiempos por palabra (formato de --ref-json de montar_warp.py)")
    a = p.parse_args()
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", download_root=compat.ruta_segura(MODELOS))
    x = audio(a.archivo)
    modos = [("literal", dict(condition_on_previous_text=False, initial_prompt=PROMPT.get(a.idioma, PROMPT["en"])))]
    if a.normal:
        modos.insert(0, ("normal", {}))
    texto = ""
    for nombre, kw in modos:
        segs, _ = m.transcribe(x, language=a.idioma, word_timestamps=True, **kw)
        segs = list(segs)
        texto = " ".join(s.text.strip() for s in segs)
        fin = max((w.end for s in segs for w in (s.words or [])), default=0)
        print(f"{nombre:8} -> {texto}   (última palabra termina en {fin:.2f} s; corte = {fin + 0.15:.2f} s)")
    if a.json:
        import json
        json.dump([{"ini": round(s.start, 3), "fin": round(s.end, 3), "texto": s.text.strip(),
                    "palabras": [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for w in (s.words or [])]}
                   for s in segs], open(a.json, "w"), ensure_ascii=False, indent=1)
        print("tiempos por palabra guardados en", a.json)
    if a.guion:
        g, t = palabras(a.guion), palabras(texto)
        dif = [(op, g[i1:i2], t[j1:j2]) for op, i1, i2, j1, j2 in
               difflib.SequenceMatcher(None, g, t, autojunk=False).get_opcodes() if op != "equal"]
        if not dif:
            print("GUION: coincide palabra por palabra")
        for op, gg, tt in dif:
            print(f"GUION {op}: esperado {' '.join(gg) or '—'} | dicho {' '.join(tt) or '—'}")
        sys.exit(1 if dif else 0)


if __name__ == "__main__":
    main()
