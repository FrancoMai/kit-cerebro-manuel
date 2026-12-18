"""Traduce en/<vol>_<pag>.json (bloques del libro EN) al japones con Gemini -> ja/<vol>_<pag>.json (lista de strings). Reanuda."""
import json, os, re, sys, time, urllib.request, concurrent.futures as cf
KEYS = []
for l in open(os.path.expanduser("~/herramientas/.env"), encoding="utf-8"):
    m = re.match(r"\s*GEMINI_API_KEY(?:_\d+)?=(.*)", l)
    if m and m.group(1).strip(): KEYS.append(m.group(1).strip().strip("\"'"))
MODEL = os.environ.get("MODELO", "gemini-3.5-flash")
PROMPT = ("Translate each string of this JSON array from English to natural Traditional Chinese (zh-TW, Taiwan/Hong Kong usage, Traditional characters only, never Simplified). It is a spiritual/esoteric book "
          "'隱藏的智慧' (English 'Hidden Wisdom'). Keep the SAME number of items and order. Keep numbers, symbols and page numbers. "
          "Proper names in usual Chinese transliteration. Translate 'Hidden Wisdom' as '隱藏的智慧' and 'The Keys to the New Human' as '通往新人類的鑰匙'. "
          "Be concise. Return ONLY a JSON array of strings.\n\n")
def gemini(textos, ki):
    body = {"contents": [{"parts": [{"text": PROMPT + json.dumps(textos, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
    for it in range(14):
        k = KEYS[(ki + it) % len(KEYS)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                data=json.dumps(body).encode(), headers={"x-goog-api-key": k, "Content-Type": "application/json"})
            arr = json.loads(json.load(urllib.request.urlopen(req, timeout=240))["candidates"][0]["content"]["parts"][0]["text"])
            if isinstance(arr, list) and len(arr) == len(textos) and all(isinstance(x, str) for x in arr): return arr
        except Exception as e:
            print("err", type(e).__name__, str(e)[:100], file=sys.stderr)
        time.sleep(3 + 3 * it)
    return None
def hacer(ki, fn):
    o = os.path.join("zh", fn)
    if os.path.exists(o): return
    en = json.load(open(os.path.join("en", fn), encoding="utf8")); res = []
    for a in range(0, len(en), 1):
        p = gemini([b["en"] for b in en[a:a+1]], ki)
        if p is None: print("FALLO", fn); return
        res += p
    json.dump(res, open(o, "w", encoding="utf8"), ensure_ascii=False)
os.makedirs("zh", exist_ok=True)
fs = sorted(os.listdir("en"))
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(lambda x: hacer(*x), enumerate(fs)))
print("hechas", len(os.listdir("zh")), "de", len(fs))
