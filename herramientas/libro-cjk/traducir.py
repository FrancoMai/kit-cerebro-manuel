"""Extrae bloques de texto por pagina del libro EN y los traduce al neerlandes (nl-NL) con Gemini.
Salida: nl/<vol>_<pag>.json = [{"bbox":..,"en":..,"nl":..,"size":..,"color":..,"font":..,"align":..}]
Uso: py -3 traducir.py   (reanuda: salta paginas ya hechas)"""
import pymupdf, json, os, re, sys, time, urllib.request, concurrent.futures as cf
B = r"~\Downloads\TODO - Ecom Digital\Activos\Sabiduria Oculta\TODO - Creativos\Testeados - GLOBAL\Sabiduría Oculta\Sabiduría Oculta INGLÉS\Libros Principales"
LIB = {"I": "Sabiduria_Oculta_I en-US.pdf", "II": "Sabiduria_Oculta_II en-US.pdf"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nl")
os.makedirs(OUT, exist_ok=True)
KEYS = []
for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8"):
    m = re.match(r"\s*GEMINI_API_KEY(?:_\d+)?=(.*)", l)
    if m and m.group(1).strip(): KEYS.append(m.group(1).strip().strip("\"'"))
MODEL = os.environ.get("MODELO", "gemini-3.5-flash")
PROMPT = ("Translate each string of this JSON array from English to Dutch (Netherlands, nl-NL). It is a spiritual/esoteric book "
          "'Verborgen Wijsheid' (original English title 'Hidden Wisdom'). Keep the SAME number of items and order. Keep UPPERCASE if the source is uppercase. "
          "Keep numbers, symbols and proper names. If an item is only a number, symbol or a name, return it unchanged. "
          "Translate the title 'Hidden Wisdom' as 'Verborgen Wijsheid' and 'The Keys to the New Human' as 'De Sleutels tot de Nieuwe Mens'. "
          "Be concise: Dutch should not be much longer than the English. Return ONLY a JSON array of strings.\n\n")

def bloques(p):
    res = []
    for b in p.get_text("dict")["blocks"]:
        if b["type"] != 0: continue
        lines = [l for l in b["lines"] if "".join(s["text"] for s in l["spans"]).strip()]
        if not lines: continue
        txt = " ".join("".join(s["text"] for s in l["spans"]).strip() for l in lines)
        txt = re.sub(r"\s+", " ", txt).strip()
        if not re.search(r"[A-Za-z]{2,}", txt): continue
        spans = [s for l in lines for s in l["spans"] if s["text"].strip()]
        big = max(spans, key=lambda s: len(s["text"]))
        cx = [ (l["bbox"][0]+l["bbox"][2])/2 for l in lines]; x0 = [l["bbox"][0] for l in lines]
        align = 1 if len(lines) > 1 and (max(cx)-min(cx)) < 6 and (max(x0)-min(x0)) > 6 else (1 if len(lines) == 1 and False else 0)
        res.append({"bbox": list(b["bbox"]), "lines": [list(l["bbox"]) for l in lines], "en": txt, "size": big["size"],
                    "color": big["color"], "font": big["font"], "align": align})
    return res

def gemini(textos, ki):
    body = {"contents": [{"parts": [{"text": PROMPT + json.dumps(textos, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
    for intento in range(12):
        k = KEYS[(ki + intento) % len(KEYS)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                data=json.dumps(body).encode(), headers={"x-goog-api-key": k, "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=240))
            t = r["candidates"][0]["content"]["parts"][0]["text"]
            arr = json.loads(t)
            if isinstance(arr, list) and len(arr) == len(textos) and all(isinstance(x, str) for x in arr): return arr
            print("largo distinto", len(arr), len(textos), file=sys.stderr)
        except Exception as e:
            print("err", type(e).__name__, str(e)[:120], file=sys.stderr); time.sleep(4 + 3 * intento)
    return None

def hacer(vol, i, bl, ki):
    f = os.path.join(OUT, f"{vol}_{i:03d}.json")
    if os.path.exists(f): return
    if bl:
        # trozos de <=60 bloques
        nl = []
        for a in range(0, len(bl), 60):
            part = gemini([b["en"] for b in bl[a:a+60]], ki)
            if part is None: print("FALLO", vol, i); return
            nl += part
        for b, t in zip(bl, nl): b["nl"] = t
    json.dump(bl, open(f, "w", encoding="utf-8"), ensure_ascii=False)

if __name__ == "__main__":
    tareas = []
    for vol, t in LIB.items():
        d = pymupdf.open(os.path.join(B, t))
        for i, p in enumerate(d): tareas.append((vol, i, bloques(p)))
    with cf.ThreadPoolExecutor(int(os.environ.get("HILOS", "8"))) as ex:
        list(ex.map(lambda x: hacer(x[1][0], x[1][1], x[1][2], x[0]), enumerate(tareas)))
    hechos = len([x for x in os.listdir(OUT) if x.endswith(".json")])
    print("hechas", hechos, "de", len(tareas))
