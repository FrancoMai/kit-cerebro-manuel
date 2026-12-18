"""Montaje en TOMA CONTINUA sincronizado palabra a palabra con la referencia (time-warp por anclas).

  python montar_warp.py <carpeta> --ref-json ritmo.json --total 60.07 [opciones de acabado de montar_sincro.py]

- Cada clip encadenado se usa ENTERO hasta su cuadro de corte (fin de voz + 0,15 s), que es el cuadro 0 del
  siguiente: no hay salto de pose en los empalmes (si la cola se estira, aparece un salto en cada uno).
- Dentro de cada clip, el tiempo se deforma por tramos entre anclas: el inicio de cada palabra-ancla propia cae
  en el instante de la misma palabra en la referencia. Las anclas se toman cada ~3 palabras y en cada inicio de
  oración, con la velocidad de cada tramo limitada (0,9-1,9) para que nada se vea acelerado.
- El color de cada clip se iguala al promedio de todos antes de la LUT general.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import compat  # noqa: E402,F401 — Windows/Mac: ffmpeg, node y rutas con acentos
import montar_sincro as MS  # noqa: E402
import vsl_cadena as vc  # noqa: E402

FF = MS.FF


def norm(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def leer_frames(ruta):
    w, h = 1080, 1920
    raw = subprocess.run([FF, "-loglevel", "error", "-i", ruta, "-vf", f"scale={w}:{h}:flags=lanczos", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3), 24.0


def arranque_limpio(ruta):
    """Omni a veces arranca con un golpe de boca (0-0,1 s), un hueco y recién la palabra; Whisper lo pega a la
    primera palabra (se oye una sílaba de más). Devuelve el fin del hueco (o 0 si no hay golpe)."""
    raw = subprocess.run([FF, "-loglevel", "error", "-i", ruta, "-t", "0.45", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    db = np.array([20 * np.log10(np.sqrt((x[i:i + 400] ** 2).mean()) + 1e-9) for i in range(0, len(x) - 400, 400)])  # 25 ms
    if len(db) < 4 or db[:3].max() < -35:
        return 0.0
    k = int(np.argmin(db[2:12])) + 2
    return (k + 1) * 0.025 if db[k] < -42 else 0.0  # un hueco de -40 puede estar dentro de una palabra (no es golpe)


def subtitulo_del_guion(escrito, ws):
    """El subtítulo dice el GUION ESCRITO (nunca lo que Whisper cree oír) con los tiempos de la transcripción.
    Whisper a veces se come palabras («$39» por «treinta y nueve dólares»: «dólares» faltaba en pantalla): las que no
    alinean reparten el tiempo de su tramo."""
    import difflib
    def lim(w):
        return re.sub(r"[^\w-]", "", w)
    gw = [lim(w) for w in escrito.split() if lim(w)]
    tw = [(lim(w), s, e) for w, s, e in ws if lim(w)]
    sm = difflib.SequenceMatcher(None, [w.lower() for w in gw], [w.lower() for w, _, _ in tw], autojunk=False)
    t = [None] * len(gw)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                t[i1 + k] = (tw[j1 + k][1], tw[j1 + k][2])
        elif op == "delete" and i1 > 0 and t[i1 - 1] and j1 < len(tw) and tw[j1][1] - t[i1 - 1][1] < 0.1:
            # sin hueco: la palabra anterior se la comió («$39» = «treinta y nueve dólares»): comparten su tiempo
            a0, a1 = t[i1 - 1]
            paso = (a1 - a0) / (i2 - i1 + 1)
            t[i1 - 1] = (a0, a0 + paso)
            for k in range(i2 - i1):
                t[i1 + k] = (a0 + (k + 1) * paso, a0 + (k + 2) * paso)
        elif op in ("replace", "delete"):
            ini = tw[j1][1] if j1 < len(tw) and op == "replace" else (tw[j1 - 1][2] if j1 > 0 else 0.0)
            fin = tw[j2 - 1][2] if op == "replace" else (tw[j1][1] if j1 < len(tw) else ini + 0.3 * (i2 - i1))
            paso = max(fin - ini, 0.05 * (i2 - i1)) / (i2 - i1)
            for k in range(i2 - i1):
                t[i1 + k] = (ini + k * paso, ini + (k + 1) * paso)
    # una palabra comida por la anterior («$39» se quedó con el tiempo de «dólares»): partir el tramo en dos
    for k in range(1, len(t)):
        if t[k] and t[k - 1] and t[k][0] < t[k - 1][1]:
            mid = (t[k - 1][0] + t[k][1]) / 2
            t[k - 1], t[k] = (t[k - 1][0], mid), (mid, t[k][1])
    return [{"w": w.lower() if not w.isupper() else w, "ini": round(a, 3), "fin": round(b, 3)} for w, (a, b) in zip(gw, t)]


def fin_real(ruta, desde, hasta):
    """Fin de la voz por ENERGÍA (Whisper corta las colas: «diecinueve» se cortaba en el empalme): primer tramo de
    25 ms bajo −40 dB a partir de `desde`, sin pasar de `hasta`."""
    raw = subprocess.run([FF, "-loglevel", "error", "-ss", f"{desde:.3f}", "-to", f"{hasta:.3f}", "-i", ruta, "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    for i in range(0, max(0, len(x) - 400), 400):
        if 20 * np.log10(np.sqrt((x[i:i + 400] ** 2).mean()) + 1e-9) < -40:
            return desde + i / 16000
    return hasta


OJOS = None


def ojos(fr):
    """apertura media de los dos ojos / alto de la cara (None si no hay cara)"""
    global OJOS
    import mediapipe as mp
    if OJOS is None:
        import boca as B
        OJOS = B.LM
    r = OJOS.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(cv2.resize(fr, (540, 960)))))
    if not r.face_landmarks:
        return None
    q = r.face_landmarks[0]
    return (abs(q[159].y - q[145].y) + abs(q[386].y - q[374].y)) / 2 / max(abs(q[152].y - q[10].y), 1e-3)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("carpeta")
    p.add_argument("--ref-json", required=True)
    p.add_argument("--total", type=float, required=True)
    p.add_argument("--cada", type=int, default=3, help="una palabra-ancla cada N palabras")
    p.add_argument("--lut")
    p.add_argument("--enfoque", type=float, default=0.0)
    p.add_argument("--grano", type=float, default=0.6)
    p.add_argument("--audio-limpio", action="store_true")
    p.add_argument("--nr", type=float, default=8)
    p.add_argument("--brillo-voz", type=float, default=0.0)
    p.add_argument("--zoom", nargs=3, type=float)
    p.add_argument("--zoom-destino", nargs=2, type=float)
    p.add_argument("--dientes-hacia", nargs=3, type=float)
    p.add_argument("--labios-hacia", nargs=3, type=float)
    p.add_argument("--sub-tamano", type=float, default=89)
    p.add_argument("--sub-top", type=float, default=74.4)
    p.add_argument("--retraso-audio", type=float, default=0.0)
    p.add_argument("--fundido-base", type=int, default=8)
    p.add_argument("--ambiente", type=float, default=0.004, help="amplitud del tono de ambiente (0 = sin ambiente)")
    p.add_argument("--lufs", type=float, default=-14.0, help="objetivo de loudnorm (Remotion baja ~0,8: para -14 final, pedir -13,2)")
    p.add_argument("--salida", default="final.mp4")
    a = p.parse_args()
    c = os.path.abspath(a.carpeta)
    tmp = os.path.join(c, "montaje")
    os.makedirs(tmp, exist_ok=True)
    g = json.load(open(os.path.join(c, "guion.json")))
    vc.configurar_idioma(c)
    est = json.load(open(os.path.join(c, "clips", "estado.json")))["clips"]
    orden = [(f"t{n}-c{i + 1:02d}", f) for n, tr in enumerate(g["tramos"]) for i, f in enumerate(tr)]
    segs = [x for x in json.load(open(a.ref_json)) if x["texto"].strip()]
    jw = [w for x in segs for w in x["palabras"]]
    # palabras propias de cada clip (transcripción literal, tiempos dentro del clip)
    cuenta = 0
    planes = []
    for k, (o, f) in enumerate(orden):
        n = len(f["escrito"].split())
        ref_words = jw[cuenta:cuenta + n]
        cuenta += n
        _, ws = vc.transcribir(est[o]["archivo"])
        ws = [w for w in ws if norm(w[0])]
        m = min(len(ws), len(ref_words))
        planes.append((o, f, ws[:m], ref_words[:m]))
    # inicio de cada clip en la línea final: su primera palabra cae en la de la referencia
    sig_base = [o.endswith("-c01") or bool(f.get("reanclar")) for o, f in orden]  # arranca en la foto base: pase por flujo óptico
    partes_audio, cuadros_finales = [], []
    cols = []
    for k, (o, f, ws, rw) in enumerate(planes):
        e = est[o]
        siguiente_base = k + 1 < len(planes) and sig_base[k + 1]
        ultimo = k + 1 == len(planes)
        # anclas (tiempo propio, tiempo referencia)
        ini_src = max(0.0, ws[0][1] - 0.05)
        ini_dst = max(0.0, rw[0][1] - 0.05) if k else 0.0
        anc = [(ini_src, ini_dst)]
        for i in range(len(ws)):
            frase_nueva = i > 0 and re.search(r"[.?!]$", ws[i - 1][0].strip())
            # ancla también el FINAL de la palabra que precede a una pausa de la referencia: la pausa queda igual de larga
            if i > 0 and (rw[i][1] - rw[i - 1][2]) > 0.22 and ws[i - 1][2] > anc[-1][0] + 0.05:
                anc.append((ws[i - 1][2], rw[i - 1][2]))
            if i > 0 and (i % a.cada == 0 or frase_nueva) and ws[i][1] > anc[-1][0] + 0.05:
                anc.append((ws[i][1], rw[i][1]))
        # fin: el corte del clip (o hasta el arranque del clip siguiente)
        if ultimo:
            fin_src = min(e["corte"] + 0.6, 7.95)
            fin_dst = a.total
        else:
            fin_dst = max(0.0, planes[k + 1][3][0][1] - 0.05)
            fin_src = e["corte"] if not siguiente_base else min(e["corte"] + min(fin_dst - anc[-1][1], 0.35), 7.9)  # estirada ×1,3 trae ojos cerrados y ruidos
        anc.append((fin_src, fin_dst))
        # limitar la velocidad de cada tramo: si una ancla exige demasiado, se descarta
        limp = [anc[0]]
        for s, d in anc[1:]:
            v = (s - limp[-1][0]) / max(d - limp[-1][1], 1e-3)
            if (0.9 <= v <= 1.9) or (s, d) == anc[-1]:
                limp.append((s, d))
        anc = limp
        frames, fps = leer_frames(e["archivo"])
        cols.append(cv2.cvtColor(np.ascontiguousarray(frames[min(len(frames) - 1, int((ini_src + 1) * fps)), :1300:4, ::4]),
                                 cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float64).mean(0))
        n_out = int(round((anc[-1][1] - anc[0][1]) * 30))
        t_dst = anc[0][1] + np.arange(n_out) / 30
        t_src = np.interp(t_dst, [x[1] for x in anc], [x[0] for x in anc])
        pos = np.clip(t_src * fps, 0, len(frames) - 1)
        idx = np.clip(np.round(pos).astype(int), 0, len(frames) - 1)
        cuadros_finales.append((frames, idx, pos))
        # audio: cada tramo entre anclas con su atempo
        piezas = []
        for (s0, d0), (s1, d1) in zip(anc[:-1], anc[1:]):
            v = (s1 - s0) / max(d1 - d0, 1e-3)
            pz = os.path.join(tmp, f"a-{k:02d}-{len(piezas):03d}.wav")
            extra = ""
            if (s0, d0) == anc[0]:
                # clip que arranca en la base: Omni trae un ruido de boca antes de la 1.ª palabra (a veces)
                st0 = max(0.0, (arranque_limpio(e["archivo"]) - s0) / max(0.5, v))  # en todos los clips (el golpe aparece en cualquiera)
                extra += f",afade=t=in:st={st0:.4f}:d=0.015"
            s1a, largo = s1, d1 - d0
            if (s1, d1) == anc[-1] and not ultimo:
                fr_ = fin_real(e["archivo"], max(s0, e["corte"] - 0.06), e["corte"] + 0.3)  # la voz sigue un poco después del corte
                s1a = max(s0 + 0.01, fr_ + 0.02)
                largo = (s1a - s0) / max(0.5, v)
                extra += f",afade=t=out:st={max(0.0, largo - 0.03):.4f}:d=0.03"
            elif s1 > e["corte"]:
                st = max(0.0, (e["corte"] - s0) / max(0.5, v))
                extra += f",afade=t=out:st={st:.4f}:d=0.03"
            MS.run(FF, "-loglevel", "error", "-y", "-ss", f"{s0:.4f}", "-to", f"{s1a:.4f}", "-i", e["archivo"], "-vn",
                   "-af", f"aresample=48000,atempo={max(0.5, v):.5f},apad,atrim=0:{largo:.6f}{extra}", "-ac", "1", pz)
            piezas.append(pz)
        partes_audio.append((piezas, anc[0][1], anc[-1][1]))
        print(f"{o}: {anc[0][1]:6.2f}-{anc[-1][1]:6.2f}s  anclas {len(anc)}  vel {np.round(np.diff([x[0] for x in anc]) / np.maximum(np.diff([x[1] for x in anc]), 1e-3), 2).tolist()}", flush=True)
    # igualar color por clip
    objetivo = np.median(np.array(cols), 0)
    total_n = int(round(a.total * 30))
    vid = os.path.join(tmp, "crudo-video.mp4")
    w, h = 1080, 1920
    enc = subprocess.Popen([FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "30",
                            "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", vid],
                           stdin=subprocess.PIPE)
    escritos = 0
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    gxy = None

    def intermedio(frames, pos):
        """cuadro entre dos cuadros de Omni por flujo óptico (en vez de repetir uno: tramos lentos)"""
        nonlocal_gxy = gxy
        i0 = int(np.floor(pos))
        i1 = min(i0 + 1, len(frames) - 1)
        fr_ = np.float32(pos - i0)
        A_, B_ = frames[i0], frames[i1]
        ga_ = cv2.cvtColor(cv2.resize(A_, (540, 960)), cv2.COLOR_RGB2GRAY)
        gb_ = cv2.cvtColor(cv2.resize(B_, (540, 960)), cv2.COLOR_RGB2GRAY)
        fab_ = cv2.resize(dis.calc(ga_, gb_, None), (1080, 1920)) * 2
        fba_ = cv2.resize(dis.calc(gb_, ga_, None), (1080, 1920)) * 2
        gx_, gy_ = np.meshgrid(np.arange(1080, dtype=np.float32), np.arange(1920, dtype=np.float32))
        wa_ = cv2.remap(A_, (gx_ + fr_ * fba_[..., 0]).astype(np.float32), (gy_ + fr_ * fba_[..., 1]).astype(np.float32), cv2.INTER_LINEAR)
        wb_ = cv2.remap(B_, (gx_ + (1 - fr_) * fab_[..., 0]).astype(np.float32), (gy_ + (1 - fr_) * fab_[..., 1]).astype(np.float32), cv2.INTER_LINEAR)
        return ((1 - fr_) * wa_.astype(np.float32) + fr_ * wb_.astype(np.float32)).astype(np.uint8)

    interp_n = 0
    for k, (frames, idx, pos) in enumerate(cuadros_finales):
        d = (objetivo - cols[k]).astype(np.float32)
        ini_n = int(round(partes_audio[k][1] * 30))
        sig_ini_n = int(round(partes_audio[k + 1][1] * 30)) if k + 1 < len(cuadros_finales) else total_n
        fundir = (k + 1 < len(cuadros_finales)) and sig_base[k + 1]
        morph = None
        ini_morph = sig_ini_n - a.fundido_base
        if fundir:
            fr2_ = cuadros_finales[k + 1][0][cuadros_finales[k + 1][1][0]]
            ref_ojo = ojos(fr2_) or 0.0
            for t_ in range(sig_ini_n - a.fundido_base, max(ini_n, sig_ini_n - a.fundido_base - 18), -1):
                o_ = ojos(frames[idx[min(len(idx) - 1, t_ - ini_n)]])
                if o_ and o_ >= 0.8 * ref_ojo:
                    ini_morph = t_
                    break
            print(f"  pase a la base: morph de {sig_ini_n - ini_morph} cuadros (ojos abiertos en el origen)", flush=True)
        for j, i in enumerate(idx):
            t = ini_n + j
            if t < escritos or t >= sig_ini_n:
                continue
            fr = frames[i]
            if j > 0 and idx[j] == idx[j - 1] and 0.15 < (pos[j] - np.floor(pos[j])) < 0.85:
                fr = intermedio(frames, pos[j])  # tramo lento: cuadro intermedio, no repetido
                interp_n += 1
            if np.any(d):
                lab = cv2.cvtColor(fr, cv2.COLOR_RGB2LAB).astype(np.float32) + d
                fr = cv2.cvtColor(lab.clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)
            if fundir and t >= ini_morph:
                # transición por flujo óptico (morph de pose), no superposición: sin cara doble
                if morph is None:
                    fr2 = cuadros_finales[k + 1][0][cuadros_finales[k + 1][1][0]]
                    d2 = (objetivo - cols[k + 1]).astype(np.float32)
                    lab2 = cv2.cvtColor(fr2, cv2.COLOR_RGB2LAB).astype(np.float32) + d2
                    B_ = cv2.cvtColor(lab2.clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)
                    A_ = fr
                    ga, gb = cv2.cvtColor(A_, cv2.COLOR_RGB2GRAY), cv2.cvtColor(B_, cv2.COLOR_RGB2GRAY)
                    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
                    fab, fba = dis.calc(ga, gb, None), dis.calc(gb, ga, None)
                    hh_, ww_ = ga.shape
                    gx, gy = np.meshgrid(np.arange(ww_, dtype=np.float32), np.arange(hh_, dtype=np.float32))
                    morph = []
                    n_m = sig_ini_n - ini_morph
                    for i_ in range(n_m):
                        tt = (i_ + 1) / (n_m + 1)
                        wa = cv2.remap(A_, gx + tt * fba[..., 0], gy + tt * fba[..., 1], cv2.INTER_LINEAR)
                        wb = cv2.remap(B_, gx + (1 - tt) * fab[..., 0], gy + (1 - tt) * fab[..., 1], cv2.INTER_LINEAR)
                        morph.append(((1 - tt) * wa.astype(np.float32) + tt * wb.astype(np.float32)).astype(np.uint8))
                fr = morph[min(len(morph) - 1, t - ini_morph)]
            while escritos < t:  # hueco (no debería haber): repetir
                enc.stdin.write(fr.tobytes())
                escritos += 1
            enc.stdin.write(fr.tobytes())
            escritos += 1
    while escritos < total_n:
        enc.stdin.write(fr.tobytes())
        escritos += 1
    enc.stdin.close()
    enc.wait()
    print("cuadros intermedios por flujo óptico:", interp_n, flush=True)
    # audio: cada clip en su lugar exacto, mezclado sobre silencio
    lst = []
    for piezas, t0, t1 in partes_audio:
        cat = os.path.join(tmp, f"a-{len(lst):02d}.wav")
        listado = os.path.join(tmp, f"a-{len(lst):02d}.txt")
        open(listado, "w").write("".join(f"file '{x}'\n" for x in piezas))
        MS.run(FF, "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", listado, "-c", "copy", cat)
        lst.append((cat, t0))
    entradas, filtros = [], []
    for i, (cat, t0) in enumerate(lst):
        entradas += ["-i", cat]
        filtros.append(f"[{i}:a]adelay={int(t0 * 1000)}:all=1[a{i}]")
    # tono de ambiente continuo debajo de todo: sin él, los cortes y fundidos dejan ceros absolutos (se oyen con auriculares)
    entradas += ["-f", "lavfi", "-i", f"anoisesrc=color=brown:amplitude={a.ambiente:g}:sample_rate=48000:duration={a.total + 1:.2f}"]
    filtros.append(f"[{len(lst)}:a]lowpass=f=3000,highpass=f=80[amb]")
    filtros.append("".join(f"[a{i}]" for i in range(len(lst))) + f"[amb]amix=inputs={len(lst) + 1}:normalize=0,atrim=0:{a.total:.3f}[a]")
    aud = os.path.join(tmp, "crudo-audio.wav")
    MS.run(FF, "-loglevel", "error", "-y", *entradas, "-filter_complex", ";".join(filtros), "-map", "[a]", "-ar", "48000", aud)
    crudo = os.path.join(tmp, "crudo.mov")
    MS.run(FF, "-loglevel", "error", "-y", "-i", vid, "-i", aud, "-c:v", "copy", "-c:a", "pcm_s16le", "-shortest", crudo)
    print("crudo listo", flush=True)
    # acabado y subtítulos: reusa montar_sincro desde el crudo
    sys.argv = [sys.argv[0]]
    acabar(a, c, tmp, crudo)


def acabar(a, c, tmp, crudo):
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
    med = subprocess.run([FF, "-hide_banner", "-nostats", "-i", crudo, "-af", f"{retraso}{audio_extra}loudnorm=I={a.lufs:g}:TP=-1.5:LRA=7:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
    ln = (f"loudnorm=I={a.lufs:g}:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    lut = f"lut3d=file={compat.ruta_filtro(a.lut)}," if a.lut else ""
    enf = f"unsharp=5:5:{a.enfoque}," if a.enfoque else ""
    acab = os.path.join(tmp, "acabado.mp4")
    MS.run(FF, "-loglevel", "error", "-y", "-i", crudo, "-filter_complex",
           f"[0:v]{lut}{enf}noise=alls={a.grano:g}:allf=t+u{zoom}[v];[0:a]{retraso}{audio_extra}{ln},atrim=0:{a.total:.3f}[a]",
           "-map", "[v]", "-map", "[a]", "-t", f"{a.total:.3f}", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", acab)
    if a.dientes_hacia:
        ret = os.path.join(tmp, "acabado-boca.mp4")
        MS.run(sys.executable, os.path.join(AQUI, "retoque_dientes.py"), acab, ret, "--hacia", *[str(x) for x in a.dientes_hacia],
               *(["--labios-hacia", *[str(x) for x in a.labios_hacia]] if a.labios_hacia else []))
        acab = ret
    _, ws = vc.transcribir(acab)
    g = json.load(open(os.path.join(c, "guion.json")))
    pal = subtitulo_del_guion(" ".join(f["escrito"] for tr in g["tramos"] for f in tr), ws)
    nombre = os.path.basename(os.path.dirname(c)) + "-" + os.path.basename(c) + "-warp.mp4"
    shutil.copy(acab, os.path.join(MS.REM, "public", nombre))
    props = {"video": nombre, "palabras": pal, "duracion": round(a.total, 3), "tamano": a.sub_tamano, "top": a.sub_top}
    pj = os.path.join(tmp, "props.json")
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    env = compat.env_node()  # node de Homebrew o de winget aunque la Terminal no lo vea todavía
    subprocess.run([compat.herramienta("npx"), "remotion", "render", "src/index.ts", "VslPalabra", os.path.join(c, a.salida), f"--props={pj}",
                    "--log=error", "--crf=16"], cwd=MS.REM, env=env, check=True)
    print(json.dumps({"final_s": a.total, "palabras": len(pal), "salida": os.path.join(c, a.salida)}))


if __name__ == "__main__":
    main()
