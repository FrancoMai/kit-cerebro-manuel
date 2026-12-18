#!/usr/bin/env python3
"""NO PROBADO (requiere bajar el modelo de Whisper ~1,5 GB; no se corrio en esta maquina).
Transcribe una locucion (voz.wav) con faster-whisper y escribe src/words.ts con los tiempos por palabra.
Uso: palabras.py <voz.wav> <carpeta>/remotion/src/words.ts [--idioma es]
Revisar el resultado a mano: nombres propios, numeros con moneda (Whisper se come "dolares") y palabras con dos grafias."""
import argparse, json, subprocess
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("salida"); ap.add_argument("--idioma", default="es")
ap.add_argument("--modelo", default="small")
a = ap.parse_args()

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.audio]).decode().strip())
segs, _ = WhisperModel(a.modelo, compute_type="int8").transcribe(a.audio, language=a.idioma, word_timestamps=True)
words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
with open(a.salida, "w", encoding="utf-8") as f:
    f.write(f"export const DURATION = {round(dur, 2)};\nexport const HAS_SCREEN = false;\nexport const SCREEN_H = 1200;\n")
    f.write("export const WORDS: { w: string; s: number; e: number }[] = " + json.dumps(words, ensure_ascii=False) + ";\n")
print(f"{len(words)} palabras, {dur:.1f}s -> {a.salida}")
