#!/usr/bin/env python3
"""Genera src/words.ts desde la voz y su guion, sin Whisper y gratis.
Uso: tiempos_voz.py voz.wav guion.txt salida/words.ts [--silencio -32] [--min 0.12] [--tabla]
Reparte las palabras por largo hablado dentro del tiempo con voz (silencedetect). Cada oracion se ancla al
silencio real mas cercano a donde deberia terminar, asi el error no se acumula.
Es una ESTIMACION: revisar las frases clave en una hoja de cuadros.

En guion.txt lo escrito va tal cual se muestra. Para que un numero se vea en cifras y pese como se dice:
{31|treinta y uno}
"""
import argparse, json, re, subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("voz")
ap.add_argument("guion")
ap.add_argument("salida")
ap.add_argument("--silencio", type=float, default=-32)
ap.add_argument("--min", type=float, default=0.12)
ap.add_argument("--tabla", action="store_true", help="imprime el inicio y fin de cada oracion")
a = ap.parse_args()

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.voz]))
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.voz, "-af", f"silencedetect=noise={a.silencio}dB:d={a.min}", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
sil = list(zip(ini, fin + [dur] * (len(ini) - len(fin))))

# palabras: (visible, largo hablado, termina oracion)
texto = Path(a.guion).read_text(encoding="utf-8")
pal = []
for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}([.,:;?!]*)|(\S+)", texto):
    if m.group(4):
        vis = m.group(4)
        hablado = vis
    else:
        vis = m.group(1) + m.group(3)
        hablado = m.group(2)
    peso = max(1, len(re.sub(r"[^\wáéíóúñü]", "", hablado.lower()))) + 1.5
    if re.search(r"[,:;]$", vis):
        peso += 0.5
    pal.append({"w": vis, "p": peso, "fin": bool(re.search(r"[.?!]$", vis))})

t0 = sil[0][1] if sil and sil[0][0] < 0.02 else 0.0
t1 = sil[-1][0] if sil and sil[-1][1] >= dur - 0.02 else dur
internos = [(s, e) for s, e in sil if s > t0 and e < t1]


def con_voz(a_, b_):
    return (b_ - a_) - sum(max(0, min(e, b_) - max(s, a_)) for s, e in internos)


def avanzar(desde, voz):
    """Instante al que se llega tras `voz` segundos con voz, saltando silencios."""
    t = desde
    for s, e in internos:
        if e <= t:
            continue
        s_ = max(s, t)
        if t + voz <= s_:
            return t + voz
        voz -= s_ - t
        t = e
    return t + voz


# Trozos de frase: cortan en cualquier puntuacion. Se alinean con los silencios reales por programacion dinamica:
# cada grupo de trozos consecutivos termina en un silencio, buscando que su tiempo con voz sea proporcional a su largo.
trozos, cur = [], []
for w in pal:
    cur.append(w)
    if re.search(r"[.?!,:;]$", w["w"]):
        trozos.append(cur)
        cur = []
if cur:
    trozos.append(cur)
K = len(trozos)
pesos = [sum(w["p"] for w in x) for x in trozos]
total_p = sum(pesos)
vel = con_voz(t0, t1) / total_p  # segundos con voz por unidad de peso
marcas = [(t0, t0)] + [(s, e) for s, e in internos] + [(t1, t1)]  # (fin de voz, reinicio de voz)
M = len(marcas)
INF = float("inf")
best = [[INF] * M for _ in range(K + 1)]
prev = [[None] * M for _ in range(K + 1)]
best[0][0] = 0.0
for j in range(1, K + 1):
    for m in range(1, M):
        if j == K and m != M - 1:
            continue
        if j < K and m == M - 1:
            continue
        for i in range(j):
            peso = sum(pesos[i:j])
            for n in range(m):
                if best[i][n] == INF:
                    continue
                real = con_voz(marcas[n][1], marcas[m][0])
                costo = (real - peso * vel) ** 2 + 0.02 * (j - i - 1)
                # un corte de oracion que no cae en silencio cuesta mas que una coma
                costo += sum(0.15 for x in trozos[i:j - 1] if x[-1]["fin"])
                # saltear un silencio largo sin ninguna puntuacion que lo explique cuesta poco, pero cuesta
                costo += sum(max(0, (marcas[q][1] - marcas[q][0]) - 0.3) * 0.5 for q in range(n + 1, m))
                if best[i][n] + costo < best[j][m]:
                    best[j][m] = best[i][n] + costo
                    prev[j][m] = (i, n)
tramos, j, m = [], K, M - 1
while j > 0:
    i, n = prev[j][m]
    tramos.append((i, j, n, m))
    j, m = i, n
tramos.reverse()

words, tabla = [], []
for i, j, n, m in tramos:
    ini_, fin_ = marcas[n][1], marcas[m][0]
    grupo = [w for x in trozos[i:j] for w in x]
    peso_g = sum(w["p"] for w in grupo)
    vz, acum = con_voz(ini_, fin_), 0.0
    for w in grupo:
        s_ = avanzar(ini_, vz * acum / peso_g)
        acum += w["p"]
        e_ = avanzar(ini_, vz * acum / peso_g)
        words.append({"w": w["w"], "s": round(s_, 2), "e": round(max(e_ - 0.02, s_ + 0.05), 2)})

# La tabla sale por trozo aunque el alineado haya agrupado varios entre dos silencios (frases sin pausa medible).
k = 0
for x in trozos:
    u = words[k : k + len(x)]
    k += len(x)
    tabla.append((u[0]["s"], u[-1]["e"], " ".join(w["w"] for w in u)))

D = round(dur + 0.04, 2)
Path(a.salida).write_text(
    f"export const DURATION = {D};\nexport const HAS_SCREEN = false;\nexport const SCREEN_H = 1200;\n"
    f"export const WORDS: {{ w: string; s: number; e: number }}[] = {json.dumps(words, ensure_ascii=False)};\n",
    encoding="utf-8",
)
print(f"{len(words)} palabras, DURATION {D}, {len(internos)} silencios internos -> {a.salida}")
if a.tabla:
    for s, e, x in tabla:
        print(f"{s:6.2f} {e:6.2f}  {x}")
