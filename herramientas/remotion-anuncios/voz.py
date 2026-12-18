"""Genera la voz en polaco de cada escena de ads.ts (edge-tts, voz pl-PL-ZofiaNeural).

Uso: py -3 voz_pl.py <ruta/a/video/src/ads.ts> <carpeta_salida>
Cada escena con texto -> <carpeta_salida>/<id>-<n>.mp3. Si la voz dura mas que la escena,
sube la velocidad en pasos (+10%, +20%, +30%) hasta que entre. Deja voz.json con la duracion final.
"""
import json
import os
import re
import subprocess
import sys

VOZ = "pl-PL-ZofiaNeural"
FFPROBE = "ffprobe"
FFMPEG = "ffmpeg"


def escenas(ts_path):
    src = open(ts_path, encoding="utf-8").read()
    out = []
    for bloque in re.split(r"\{\s*id:", src)[1:]:
        ad_id = re.search(r"'([^']+)'", bloque).group(1)
        for n, linea in enumerate(re.findall(r"\{[^{}]*desde:[^{}]*\}", bloque)):
            texto = re.search(r"texto: (?:'([^']*)'|PORTADA(?: \+ '([^']*)')?)", linea)
            if not texto:
                continue
            if "PORTADA" in linea:
                base = "Nuggetsy z kurczaka z ukrytymi warzywami"
                extra = texto.group(2) or ""
                txt = base + extra
            else:
                txt = texto.group(1)
            desde = float(re.search(r"desde: ([\d.]+)", linea).group(1))
            dura = float(re.search(r"dura: ([\d.]+)", linea).group(1))
            out.append({"ad": ad_id, "n": n, "texto": txt, "desde": desde, "dura": dura})
    return out


def dur(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def sintetizar(texto, path, rate):
    subprocess.run(["py", "-3", "-m", "edge_tts", "--voice", VOZ, f"--rate={rate}",
                    "--text", texto, "--write-media", path], check=True, capture_output=True)


def main():
    ts, salida = sys.argv[1], sys.argv[2]
    os.makedirs(salida, exist_ok=True)
    resumen = []
    for e in escenas(ts):
        nombre = f"{e['ad']}-{e['n']}.mp3"
        path = os.path.join(salida, nombre)
        final_rate = "+0%"
        for rate in ["+0%", "+10%", "+20%", "+30%"]:
            sintetizar(e["texto"], path, rate)
            final_rate = rate
            if dur(path) <= e["dura"] - 0.3:
                break
        d = dur(path)
        resumen.append({**e, "archivo": nombre, "voz_s": round(d, 2), "velocidad": final_rate,
                        "entra": d <= e["dura"] - 0.3})
        print(("OK " if d <= e["dura"] - 0.3 else "LARGO ") + f"{nombre} {d:.2f}s de {e['dura']}s ({final_rate})")
    json.dump(resumen, open(os.path.join(salida, "voz.json"), "w"), indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
