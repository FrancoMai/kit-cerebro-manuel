"""Línea de tiempo para un VSL SIN video de referencia (el caso normal): la arma con los propios clips.

  python ritmo_natural.py <carpeta> [--pal-min 160] [--pausa 0.22]

Transcribe cada clip (Whisper, idioma de idioma.json), acelera la voz pareja hasta las palabras por minuto pedidas
(un video humano de venta va acelerado ×1,25: el habla cruda de Omni sale a ~2,5 pal/s y un humano que vende habla a ~2,6-2,7) y pone los
clips uno detrás del otro con una pausa corta entre medio. Escribe <carpeta>/ritmo.json con el mismo formato que la
transcripción de una referencia, y devuelve el --total para montar_warp.py:

  python montar_warp.py <carpeta> --ref-json <carpeta>/ritmo.json --total <total> ...
"""
import argparse
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import vsl_cadena as vc  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("carpeta")
    p.add_argument("--pal-min", type=float, default=160, help="palabras por minuto del video final (humano que vende: 150-170)")
    p.add_argument("--pausa", type=float, default=0.22, help="segundos entre un clip y el siguiente")
    p.add_argument("--cola", type=float, default=0.6, help="segundos después de la última palabra")
    a = p.parse_args()
    c = os.path.abspath(a.carpeta)
    vc.configurar_idioma(c)
    g = json.load(open(os.path.join(c, "guion.json")))
    est = json.load(open(os.path.join(c, "clips", "estado.json")))["clips"]
    orden = [(f"t{n}-c{i + 1:02d}", f) for n, tr in enumerate(g["tramos"]) for i, f in enumerate(tr)]
    clips = []
    for o, f in orden:
        _, ws = vc.transcribir(est[o]["archivo"])
        ws = [w for w in ws if w[0].strip()]
        clips.append((o, f, ws))
    # velocidad pareja: palabras totales / segundos de habla cruda
    pal = sum(len(ws) for _, _, ws in clips)
    habla = sum(ws[-1][2] - ws[0][1] for _, _, ws in clips)
    cruda = pal / habla * 60
    vel = min(max(a.pal_min / cruda, 1.0), 1.35)  # más de 1,35 se nota acelerado
    segs, t = [], 0.0
    for o, f, ws in clips:
        s0 = ws[0][1]
        palabras = [[w, round(t + (s - s0) / vel, 3), round(t + (e - s0) / vel, 3)] for w, s, e in ws]
        n = len(f["escrito"].split())  # montar_warp toma tantas palabras como tiene el texto ESCRITO de cada clip
        if len(palabras) > n:
            palabras = palabras[:n]
        while len(palabras) < n:
            palabras.append(list(palabras[-1]))
        segs.append({"ini": palabras[0][1], "fin": palabras[-1][2], "texto": f["escrito"], "palabras": palabras, "clip": o})
        t = ws[-1][2] - s0
        t = segs[-1]["ini"] + t / vel + a.pausa
    total = round(segs[-1]["ini"] + (clips[-1][2][-1][2] - clips[-1][2][0][1]) / vel + a.cola, 2)
    json.dump(segs, open(os.path.join(c, "ritmo.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"habla_cruda_pal_min": round(cruda, 1), "velocidad": round(vel, 3), "total": total,
                      "pal_min_final": round(pal / total * 60, 1), "ritmo": os.path.join(c, "ritmo.json")}))


if __name__ == "__main__":
    main()
