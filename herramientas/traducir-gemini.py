"""Traduce libros (bloques JSON) con Gemini en la MENOR cantidad de pedidos.
Uso: py -3 traducir-gemini.py <dir_en> <dir_salida> <idioma> [--glosario "A=B;C=D"] [--max 60000] [--modelo X]
Entrada: <dir_en>/*.json = lista de {"en": texto} (formato de extraer.py). Salida: <dir_salida>/<mismo nombre> = lista de strings.
- Empaqueta MUCHAS paginas por pedido (hasta --max caracteres, default 20000: el cupo gratis por minuto corta paquetes mas grandes con 429) -> libro de 840k caracteres = ~42 pedidos.
- Rota TODAS las GEMINI_API_KEY* de ~/herramientas/.env (cada una de otra cuenta = cupo propio). 429 -> siguiente clave.
- Si un paquete falla o vuelve con otra cantidad, lo parte en 2 y reintenta (nunca pierde paginas). Reanuda: salta lo ya hecho.
- Claude NO traduce: es el ultimo recurso (Franco 2026-11-24).
"""
import json, os, re, sys, time, urllib.request, argparse
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("idioma")
ap.add_argument("--glosario", default=""); ap.add_argument("--max", type=int, default=20000)
ap.add_argument("--modelo", default=os.environ.get("MODELO", "gemini-flash-lite-latest"))
a = ap.parse_args()
KEYS = [m.group(1).strip().strip("\"'") for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8")
        if (m := re.match(r"\s*GEMINI_API_KEY(?:_\d+)?=(.*)", l)) and m.group(1).strip()]
ki = 0
# 2026-11-25 (clon SE): con 4 clones en paralelo las 11 claves dan 429 en un modelo; cada modelo tiene cupo propio -> rotar modelos.
MODELOS = list(dict.fromkeys([a.modelo, "gemini-3.1-flash-lite", "gemini-3-flash-preview", "gemini-flash-latest", "gemini-3.5-flash-lite"]))
PROMPT = (f"Translate every string of the JSON object values from English to natural, fluent {a.idioma} for native readers of a published book. "
          "Keep the SAME keys, the SAME number of strings per key and the same order. Keep numbers, symbols, page numbers. "
          "Keep the author's tone. " + (f"Glossary (use exactly): {a.glosario}. " if a.glosario else "") +
          "Return ONLY the JSON object.\n\n")
def pedir(obj):
    global ki
    body = {"contents": [{"parts": [{"text": PROMPT + json.dumps(obj, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2, "maxOutputTokens": 65536}}
    for it in range(len(KEYS) * len(MODELOS)):
        k = KEYS[ki % len(KEYS)]; mod = MODELOS[(ki // len(KEYS)) % len(MODELOS)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent",
                data=json.dumps(body).encode(), headers={"x-goog-api-key": k, "Content-Type": "application/json"})
            r = json.loads(json.load(urllib.request.urlopen(req, timeout=600))["candidates"][0]["content"]["parts"][0]["text"])
            if all(isinstance(r.get(f), list) and len(r[f]) == len(v) for f, v in obj.items()): return r
            print("cantidad distinta", file=sys.stderr); return None
        except urllib.error.HTTPError as e:
            print("clave", ki % len(KEYS) + 1, mod, e.code, file=sys.stderr); ki += 1
            if e.code != 429: time.sleep(5)
        except Exception as e:
            print("err", str(e)[:120], file=sys.stderr); return None
    return None
def hacer(obj, n=[0]):
    n[0] += 1; r = pedir(obj)
    if r is None and len(obj) > 1:
        ks = list(obj); h = len(ks) // 2
        r = (hacer({k: obj[k] for k in ks[:h]}) or {}) | (hacer({k: obj[k] for k in ks[h:]}) or {})
    for f, v in (r or {}).items(): json.dump(v, open(os.path.join(a.dst, f), "w", encoding="utf8"), ensure_ascii=False)
    return r
os.makedirs(a.dst, exist_ok=True)
pend = [f for f in sorted(os.listdir(a.src)) if f.endswith(".json") and not os.path.exists(os.path.join(a.dst, f))]
paq, tam, pedidos = {}, 0, 0
for f in pend + [None]:
    t = [b["en"] for b in json.load(open(os.path.join(a.src, f), encoding="utf8"))] if f else None
    c = sum(len(x) for x in t) if t else 0
    if paq and (f is None or tam + c > a.max): hacer(paq); pedidos += 1; paq, tam = {}, 0
    if f: paq[f] = t; tam += c
falta = [f for f in os.listdir(a.src) if not os.path.exists(os.path.join(a.dst, f))]
print(f"paquetes {pedidos} | claves {len(KEYS)} | modelo {a.modelo} | faltan {len(falta)}")
