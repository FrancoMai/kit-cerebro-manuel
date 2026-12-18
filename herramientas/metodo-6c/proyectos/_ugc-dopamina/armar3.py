"""V3: arma la capa dopaminica sobre UN proyecto del metodo 6C (el gancho es su primera frase), acelerado.

Uso: python3 armar3.py <plan> [--solo-props]
- Acelera la toma limpia (remotion/public/proyectos-<x>-warp.mp4) x velocidad con ffmpeg (video y voz juntos, sin
  cambiar el tono) y divide todos los tiempos por la velocidad.
- Insertos por palabra: "en": (frase, "palabra") toma la primera palabra de esa frase que empieza asi.
"""
import json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROY = os.path.dirname(AQUI)
PUB_M6 = os.path.join(PROY, "..", "remotion", "public")
sys.path.insert(0, AQUI)
from planes3 import PLANES  # noqa: E402


def limpio(w):
    return re.sub(r"[^\w']", "", w.lower().replace("’", "'"))


def main():
    nombre = sys.argv[1]
    pl = PLANES[nombre]
    V = pl.get("velocidad", 1.25)
    c = os.path.join(PROY, pl["proy"])
    props_m = json.load(open(os.path.join(c, "montaje", "props.json")))
    g = json.load(open(os.path.join(c, "guion.json")))
    ws = props_m["palabras"]
    frases, n = [], 0
    for cl in [x for t in g["tramos"] for x in t]:
        tk = cl["escrito"].split()
        seg = ws[n:n + len(tk)]
        assert len(seg) == len(tk), (nombre, cl["escrito"])
        frases.append([{"w": t, "ini": s["ini"] / V, "fin": s["fin"] / V} for t, s in zip(tk, seg)])
        n += len(tk)

    # toma limpia acelerada
    src = os.path.join(PUB_M6, props_m["video"])
    rapido = props_m["video"].replace(".mp4", f"-x{int(V * 100)}.mp4")
    dst = os.path.join(AQUI, "public", rapido)
    if not os.path.exists(dst):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex",
                        f"[0:v]setpts=PTS/{V},fps=30[v];[0:a]atempo={V}[a]", "-map", "[v]", "-map", "[a]",
                        "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", dst], check=True)
    fin_voz = frases[-1][-1]["fin"]
    dur = round(fin_voz + 0.8, 2)
    H = frases[0][-1]["fin"]

    def T(ref, campo="ini"):
        f, pal = ref
        for w in frases[f]:
            if limpio(w["w"]).startswith(limpio(pal)):
                return w[campo]
        raise ValueError(f"{nombre}: no encuentro '{pal}' en la frase {f}: {' '.join(w['w'] for w in frases[f])}")

    claves = set(limpio(x) for x in pl["claves"])
    emojis = {limpio(k): v for k, v in pl.get("emojis", {}).items()}
    palabras = []
    for fr in frases:
        for w in fr:
            k = limpio(w["w"])
            palabras.append({"w": re.sub(r"[,.;:…]+$", "", w["w"]).replace("...", ""), "ini": round(w["ini"], 3), "fin": round(w["fin"], 3),
                             "clave": k in claves, **({"emoji": emojis[k]} if k in emojis else {})})

    inserts, sfx, ocupado = [], [], []
    for ins in pl["inserts"]:
        a = T(ins["en"]) - 0.05
        b = (T(ins["hasta"], "fin") + ins.get("cola", 0.12)) if "hasta" in ins else a + ins["dur"]
        d = {k: v for k, v in ins.items() if k not in ("en", "hasta", "cola", "dur", "marcas")}
        d.update({"ini": round(a, 3), "fin": round(b, 3)})
        if ins["tipo"] in ("mazos", "mazosReal"):
            d["tiempos"] = [round(T(m), 3) for m in ins["marcas"]]
            sfx += [{"src": "sfx/pop.wav", "t": round(x, 3), "vol": 0.45} for x in d["tiempos"]]
        inserts.append(d)
        ocupado.append((a, b))
        sfx.append({"src": "sfx/whoosh.wav", "t": round(a - 0.1, 3), "vol": 0.4})

    # cortes con zoom (alternan cerca/lejos cada ~1,9 s de video ya acelerado)
    cuts, ult = [0.0], 0.0
    for fr in frases:
        for w in fr:
            if w["ini"] - ult >= pl.get("cada", 1.9):
                cuts.append(w["ini"] - 0.03); ult = w["ini"]
    cuts += [b for _, b in ocupado]
    cuts = sorted(set(round(x, 3) for x in cuts if x < dur)) + [dur]
    zooms, esc = [], pl.get("zoom_inicio", 1.2)
    ox, oy = pl.get("cara", [50, 30])
    for i in range(len(cuts) - 1):
        a, b = cuts[i], cuts[i + 1]
        zooms.append({"ini": a, "fin": b, "escala": esc, "ox": ox, "oy": oy})
        if i > 0 and not any(x <= a < y for x, y in ocupado):
            sfx.append({"src": "sfx/tick.wav", "t": a, "vol": 0.16})
        esc = 1.0 if esc > 1.05 else pl.get("zoom_cerca", 1.18)

    cta_ini = round(frases[-1][0]["ini"] - 0.1, 3)
    props = {
        "duracion": dur,
        "segmentos": [{"src": rapido, "desde": 0, "ini": 0, "fin": dur}],
        "voz": [{"src": rapido, "desde": 0, "ini": 0, "fin": dur}],
        "zooms": zooms, "palabras": palabras, "inserts": inserts,
        "banners": [{"texto": pl["banner_gancho"], "ini": -1, "fin": round(H + 0.3, 3)},
                    {"texto": pl["banner_cuerpo"], "ini": round(H + 0.9, 3), "fin": cta_ini}],
        "badge": {"texto": pl["badge"], "ini": round(H + 0.5, 3), "fin": cta_ini},
        "cta": {"linea1": pl["cta"][0], "linea2": pl["cta"][1], "ini": cta_ini, "fin": dur + 1},
        "flashes": [], "sacudidas": [0.0],
        "sfx": sfx + [{"src": "sfx/impacto.wav", "t": 0.0, "vol": 0.5}, {"src": "sfx/pop.wav", "t": round(H + 0.9, 3), "vol": 0.35},
                      {"src": "sfx/pop.wav", "t": round(H + 0.5, 3), "vol": 0.35}, {"src": "sfx/ding.wav", "t": cta_ini, "vol": 0.45}],
    }
    if "recordatorio" in pl:
        r = pl["recordatorio"]
        props["recordatorio"] = {"texto": r["texto"], "ini": round(T(r["en"]), 3), "fin": round(T(r["en"]) + r["dur"], 3)}
    if "timer" in pl:
        tm = pl["timer"]
        props["timer"] = {"ini": round(T(tm["en"]), 3), "fin": round(T(tm["hasta"], "fin"), 3), "desde": tm.get("desde", 30), "etiqueta": tm["etiqueta"]}
        props["sfx"].append({"src": "sfx/tick.wav", "t": props["timer"]["ini"], "vol": 0.4})
    os.makedirs(os.path.join(AQUI, "props"), exist_ok=True)
    pj = os.path.join(AQUI, "props", nombre + ".json")
    json.dump(props, open(pj, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"plan": nombre, "duracion": dur, "gancho_fin": round(H, 2), "inserts": [(i["tipo"], i["ini"], i["fin"]) for i in inserts]}))
    if "--solo-props" in sys.argv:
        return
    salida = os.path.join(AQUI, "salida", nombre + ".mp4")
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "Ugc", salida, f"--props={pj}", "--log=error", "--crf=17",
                    "--concurrency=" + os.environ.get("REMOTION_CONC", "2"), "--timeout=180000"], cwd=AQUI, check=True, timeout=1500)
    print("listo", salida)


if __name__ == "__main__":
    main()
