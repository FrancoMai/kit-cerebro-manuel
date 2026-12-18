#!/usr/bin/env python3
"""medir_video.py — compuerta de DINAMISMO de un anuncio de video. Solo necesita ffmpeg/ffprobe en el PATH.

Uso:  py -3 medir_video.py anuncio.mp4 [otro.mp4 ...]      (Windows)
      python3 medir_video.py anuncio.mp4                    (Mac/Linux)

Mide el ARCHIVO FINAL (no el guion ni el codigo): cuantos cambios visuales hay por segundo, cual es el tramo
mas largo sin cambio, cuanto movimiento hay, cuanta imagen queda quieta y que tan fuerte suena.
Umbrales calibrados el 2026-11-05: piso con margen de los 5 videos aprobados de la tanda 01, y un video flojo de
control (un video armado con el arranque viejo de la plantilla: falla las 4 pruebas de movimiento por mucho). Mide DINAMISMO, no calidad: pasar
no prueba que el anuncio sea bueno ni que venda; no pasar prueba que se ve como una diapositiva.
Sale con codigo 1 si NO pasa: un video que no pasa no se entrega, se rehace el montaje.
"""
import subprocess, sys, re, json, statistics

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")

def info(f):
    p = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-show_entries", "format=duration", "-of", "json", f])
    j = json.loads(p.stdout)
    s = j["streams"][0]
    return float(j["format"]["duration"]), int(s["width"]), int(s["height"])

def scores(f):
    """score de cambio de escena (0-1) de CADA fotograma a 30 fps, reducido para ir rapido."""
    p = run(["ffmpeg", "-v", "info", "-i", f, "-vf", "fps=30,scale=270:-2,select='gte(scene,0)',metadata=print:key=lavfi.scene_score", "-an", "-f", "null", "-"])
    pts, sc = [], []
    for line in p.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m: pts.append(float(m.group(1)))
        m = re.search(r"lavfi.scene_score=([0-9.]+)", line)
        if m: sc.append(float(m.group(1)))
    n = min(len(pts), len(sc))
    return pts[:n], sc[:n]

def lufs(f):
    p = run(["ffmpeg", "-v", "info", "-i", f, "-af", "ebur128", "-vn", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", p.stderr)
    return float(m[-1]) if m else None

def medir(f):
    dur, w, h = info(f)
    pts, sc = scores(f)
    CORTE = 0.10   # salto de imagen que cuenta como cambio de plano / transicion / pagina nueva
    cortes, ultimo = [], -1.0
    for t, s in zip(pts, sc):
        if s >= CORTE and t - ultimo >= 0.15:   # un cambio de varios fotogramas cuenta una vez
            cortes.append(t); ultimo = t
    marcas = [0.0] + cortes + [dur]
    hueco_max = max(b - a for a, b in zip(marcas, marcas[1:]))
    # movimiento: segundos con CASI nada de cambio entre fotogramas (imagen quieta de verdad)
    quietos = 0
    for seg in range(int(dur)):
        v = [s for t, s in zip(pts, sc) if seg <= t < seg + 1]
        if v and statistics.mean(v) < 0.004:
            quietos += 1
    mov = statistics.mean(sc) if sc else 0
    return dict(archivo=f, dur=dur, w=w, h=h, cortes=len(cortes), cortes_por_s=len(cortes) / dur, hueco_max=hueco_max,
                movimiento=mov, seg_quietos=quietos, pct_quieto=100 * quietos / max(1, int(dur)), lufs=lufs(f))

# (nombre, valor -> ok?, regla legible)
REGLAS = [
    ("formato 1080x1920 (9:16)", lambda r: (r["w"], r["h"]) == (1080, 1920), "el video entero es vertical, sin franjas"),
    ("duracion <= 60 s", lambda r: r["dur"] <= 60.5, "tope de la tanda"),
    ("cambios por segundo >= 0.6", lambda r: r["cortes_por_s"] >= 0.6, "aprobados: 0.80 a 1.00 | arranque viejo: 0.13"),
    ("tramo mas largo sin cambio <= 6 s", lambda r: r["hueco_max"] <= 6.0, "aprobados: 3.2 a 4.3 s | arranque viejo: 15.8 s"),
    ("movimiento medio >= 0.015", lambda r: r["movimiento"] >= 0.015, "aprobados: 0.026 a 0.027 | arranque viejo: 0.004"),
    ("imagen quieta <= 30 % de los segundos", lambda r: r["pct_quieto"] <= 30, "aprobados: 8 a 22 % | arranque viejo: 81 %"),
    ("sonido -14 LUFS (+-1.5)", lambda r: r["lufs"] is not None and abs(r["lufs"] + 14) <= 1.5, "normalizado para Meta"),
]

# Modo anuncio corto (--ref25): umbrales del video de referencia de Franco (2026-11-07)
REF25 = [
    ("[ref25] cambios por segundo >= 1.2", lambda r: r["cortes_por_s"] >= 1.2, "referencia: 1.28"),
    ("[ref25] movimiento medio >= 0.03", lambda r: r["movimiento"] >= 0.03, "referencia: 0.036 | v3: 0.026"),
    ("[ref25] imagen quieta == 0 %", lambda r: r["pct_quieto"] == 0, "referencia: 0 % (video real, paginas animadas)"),
]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    if "--ref25" in sys.argv:
        sys.argv.remove("--ref25")
        REGLAS.extend(REF25)
    peor = 0
    for f in sys.argv[1:]:
        r = medir(f)
        print(f"\n=== {f}")
        print(f"  {r['dur']:.1f} s | {r['w']}x{r['h']} | cambios: {r['cortes']} ({r['cortes_por_s']:.2f}/s) | tramo mas largo sin cambio: {r['hueco_max']:.1f} s | "
              f"movimiento medio: {r['movimiento']:.3f} | imagen quieta: {r['seg_quietos']} s ({r['pct_quieto']:.0f} %) | {r['lufs']} LUFS")
        fallas = 0
        for nombre, ok, why in REGLAS:
            b = ok(r)
            fallas += (not b)
            print(f"  [{'OK ' if b else 'NO '}] {nombre}  ({why})")
        print("  VEREDICTO:", "PASA la compuerta de dinamismo" if not fallas else f"NO PASA ({fallas} falla/s): rehacer el montaje, no entregar")
        peor = max(peor, 1 if fallas else 0)
    sys.exit(peor)

if __name__ == "__main__":
    main()
