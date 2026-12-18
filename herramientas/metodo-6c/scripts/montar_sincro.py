"""Monta el clon SINCRONIZADO con la referencia: cada clip empieza en el mismo segundo que su frase en el video de
referencia y dura lo mismo; el color de cada clip se iguala al de todos antes de la LUT general.

  python montar_sincro.py <carpeta> --total 60.07 --lut cuenta.cube [--enfoque 0.4 --grano 0.6 --audio-limpio
       --brillo-voz 4 --zoom Z X Y --zoom-destino TX TY --dientes-hacia L a b --labios-hacia L a b
       --sub-tamano 89 --sub-top 74.4 --retraso-audio 0.04 --salida final.mp4]

guion.json: cada frase con ref_ini / ref_fin (segundos de la referencia). Velocidad por clip = habla propia ÷
duración en la referencia, entre 1,25 y 1,6 (24 → 30 fps sin repetir cuadros).
"""
import argparse
import json
import os
import re
import shutil

import compat  # noqa: F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import subprocess
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
FF = compat.FF
FP = compat.FP
REM = os.path.join(AQUI, "..", "remotion")


def run(*a):
    subprocess.run(list(a), check=True)


def dur_v(r):
    return float(subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of",
                                 "csv=p=0", r], capture_output=True, text=True).stdout)


def color_clip(ruta, t0, t1):
    """LAB medio del cuadro (sin la franja del subtítulo) en 5 cuadros del tramo usado."""
    vals = []
    for t in np.linspace(t0 + 0.1, max(t0 + 0.2, t1 - 0.1), 5):
        raw = subprocess.run([FF, "-loglevel", "error", "-ss", f"{t:.3f}", "-i", ruta, "-frames:v", "1", "-vf",
                              "scale=270:480", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        if len(raw) == 270 * 480 * 3:
            im = np.frombuffer(raw, np.uint8).reshape(480, 270, 3)[:330]
            vals.append(cv2.cvtColor(im, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64).mean(0))
    return np.mean(vals, 0)


def cubo_offset(delta, ruta, n=17):
    g = np.linspace(0, 255, n)
    b, gg, r = np.meshgrid(g, g, g, indexing="ij")
    bgr = np.stack([b, gg, r], -1).reshape(-1, 1, 3).astype(np.uint8)
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64) + delta
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8).reshape(-1, 1, 3), cv2.COLOR_LAB2BGR).reshape(-1, 3)
    with open(ruta, "w") as f:
        f.write(f"LUT_3D_SIZE {n}\n")
        for B, G, R in out / 255.0:
            f.write(f"{R:.6f} {G:.6f} {B:.6f}\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("carpeta")
    p.add_argument("--total", type=float, required=True)
    p.add_argument("--lut")
    p.add_argument("--enfoque", type=float, default=0.0)
    p.add_argument("--grano", type=float, default=0.6)
    p.add_argument("--audio-limpio", action="store_true")
    p.add_argument("--nr", type=float, default=10)
    p.add_argument("--brillo-voz", type=float, default=0.0)
    p.add_argument("--zoom", nargs=3, type=float)
    p.add_argument("--zoom-destino", nargs=2, type=float)
    p.add_argument("--dientes-hacia", nargs=3, type=float)
    p.add_argument("--labios-hacia", nargs=3, type=float)
    p.add_argument("--sub-tamano", type=float, default=89)
    p.add_argument("--sub-top", type=float, default=74.4)
    p.add_argument("--retraso-audio", type=float, default=0.0)
    p.add_argument("--sin-igualar-color", action="store_true")
    p.add_argument("--salida", default="final.mp4")
    a = p.parse_args()
    c = os.path.abspath(a.carpeta)
    g = json.load(open(os.path.join(c, "guion.json")))
    est = json.load(open(os.path.join(c, "clips", "estado.json")))["clips"]
    orden = [(f"t{n}-c{i + 1:02d}", f) for n, tr in enumerate(g["tramos"]) for i, f in enumerate(tr)]
    tmp = os.path.join(c, "montaje")
    os.makedirs(tmp, exist_ok=True)
    T = [max(0.0, f["ref_ini"] - 0.05) for _, f in orden] + [a.total]
    T[0] = 0.0
    salto = [o.endswith("-c01") for o, _ in orden]
    X = [((8 if salto[k + 1] else 3) / 30) for k in range(len(orden) - 1)] + [0.0]
    facs, cols = [], []
    for k, (o, f) in enumerate(orden):
        e = est[o]
        habla = e["corte"] - 0.15 - e["ini_voz"]
        facs.append(min(1.6, max(1.25, habla / max(f["ref_fin"] - f["ref_ini"], 0.3))))
    print("velocidad por clip:", [round(x, 2) for x in facs], flush=True)
    # color de cada clip en el tramo que se usa
    tramos_raw = []
    for k, (o, f) in enumerate(orden):
        e = est[o]
        ini = max(0.0, e["ini_voz"] - 0.05 * facs[k]) if k else max(0.0, e["ini_voz"] - 0.05)
        largo_final = T[k + 1] - T[k] + X[k]
        tramos_raw.append((ini, ini + largo_final * facs[k], largo_final))
        cols.append(color_clip(e["archivo"], ini, min(ini + largo_final * facs[k], dur_v(e["archivo"]))))
    objetivo = np.median(np.array(cols), 0)
    partes = []
    for k, (o, f) in enumerate(orden):
        e = est[o]
        ini, fin_raw, largo_final = tramos_raw[k]
        n = round(largo_final * 30)
        cub = os.path.join(tmp, f"color-{o}.cube")
        delta = np.zeros(3) if a.sin_igualar_color else (objetivo - cols[k])
        cubo_offset(delta, cub)
        out = os.path.join(tmp, f"{k:02d}-{o}.mov")
        disp = dur_v(e["archivo"]) - ini
        hold = max(0.0, largo_final * facs[k] - disp) / facs[k] + 0.1  # si el clip no alcanza, se sostiene el último cuadro
        run(FF, "-loglevel", "error", "-y", "-ss", f"{ini:.3f}", "-i", e["archivo"], "-frames:v", str(n),
            "-vf", f"setpts=PTS/{facs[k]:.5f},fps=30,tpad=stop_mode=clone:stop_duration={hold:.3f},"
                   f"lut3d=file={compat.ruta_filtro(cub)},scale=1080:1920:flags=lanczos,setsar=1",
            "-af", f"aresample=48000,atempo={facs[k]:.5f},apad,atrim=0:{n / 30:.6f}",
            "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "pcm_s16le", out)
        partes.append(out)
        print(f"{o}: empieza {T[k]:6.2f}s  dura {largo_final:5.2f}s  x{facs[k]:.2f}  color Δ {np.round(delta, 1)}", flush=True)
    entradas, fv, fa = [], [], []
    for pth in partes:
        entradas += ["-i", pth]
    lv, la = "[0:v]", "[0:a]"
    for i in range(1, len(partes)):
        xi = X[i - 1]
        fv.append(f"{lv}[{i}:v]xfade=transition=fade:duration={xi:.4f}:offset={T[i]:.4f}[v{i}]")
        fa.append(f"{la}[{i}:a]acrossfade=d={xi:.4f}[a{i}]")
        lv, la = f"[v{i}]", f"[a{i}]"
    crudo = os.path.join(tmp, "crudo.mov")
    run(FF, "-loglevel", "error", "-y", *entradas, "-filter_complex", ";".join(fv + fa), "-map", lv, "-map", la,
        "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "pcm_s16le", crudo)
    # acabado
    zoom = ""
    if a.zoom:
        z, fx, fy = a.zoom
        tx, ty = a.zoom_destino
        sw, sh = round(1080 * z / 2) * 2, round(1920 * z / 2) * 2
        cx = int(round(min(max(fx * sw - tx * 1080, 0), sw - 1080)))
        cy = int(round(min(max(fy * sh - ty * 1920, 0), sh - 1920)))
        zoom = f",scale={sw}:{sh}:flags=lanczos,crop=1080:1920:{cx}:{cy}"
    audio_extra = (f"afftdn=nr={a.nr:g}:nf=-50," if a.audio_limpio else "") + (f"highshelf=g={a.brillo_voz}:f=2000," if a.brillo_voz else "")
    retraso = f"adelay={int(a.retraso_audio * 1000)}:all=1," if a.retraso_audio else ""
    med = subprocess.run([FF, "-hide_banner", "-nostats", "-i", crudo, "-af",
                          f"{retraso}{audio_extra}loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    lut = f"lut3d=file={compat.ruta_filtro(a.lut)}," if a.lut else ""
    enf = f"unsharp=5:5:{a.enfoque}," if a.enfoque else ""
    acab = os.path.join(tmp, "acabado.mp4")
    run(FF, "-loglevel", "error", "-y", "-i", crudo, "-filter_complex",
        f"[0:v]{lut}{enf}noise=alls={a.grano:g}:allf=t+u{zoom}[v];[0:a]{retraso}{audio_extra}{ln},atrim=0:{a.total:.3f}[a]",
        "-map", "[v]", "-map", "[a]", "-t", f"{a.total:.3f}", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", acab)
    if a.dientes_hacia:
        ret = os.path.join(tmp, "acabado-boca.mp4")
        run(sys.executable, os.path.join(AQUI, "retoque_dientes.py"), acab, ret, "--hacia", *[str(x) for x in a.dientes_hacia],
            *(["--labios-hacia", *[str(x) for x in a.labios_hacia]] if a.labios_hacia else []))
        acab = ret
    import vsl_cadena as vc
    _, ws = vc.transcribir(acab)
    pal = []
    for w, s, e_ in ws:
        limpio = re.sub(r"[^\w0-9-]", "", w)
        if limpio:
            pal.append({"w": limpio.lower() if not limpio.isupper() else limpio, "ini": round(s, 3), "fin": round(e_, 3)})
    nombre = os.path.basename(os.path.dirname(c)) + "-" + os.path.basename(c) + ".mp4"
    shutil.copy(acab, os.path.join(REM, "public", nombre))
    props = {"video": nombre, "palabras": pal, "duracion": round(a.total, 3), "tamano": a.sub_tamano, "top": a.sub_top}
    pj = os.path.join(tmp, "props.json")
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    env = compat.env_node()  # node de Homebrew o de winget aunque la Terminal no lo vea todavía
    subprocess.run([compat.herramienta("npx"), "remotion", "render", "src/index.ts", "VslPalabra", os.path.join(c, a.salida), f"--props={pj}",
                    "--log=error", "--crf=16"], cwd=REM, env=env, check=True)
    print(json.dumps({"clips": len(orden), "final_s": a.total, "palabras": len(pal), "salida": os.path.join(c, a.salida)}))


if __name__ == "__main__":
    main()
