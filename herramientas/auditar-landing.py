#!/usr/bin/env python3
"""Auditoria automatica de una landing clonada/traducida (sin tocar nada).
Uso: auditar-landing.py <url> <idioma: pl|fr|es|en> [url_original]
Revisa: restos de otros idiomas, boton a /checkout, precio renderizado, imagenes que cargan, contadores,
elementos del original (si se pasa url_original: mismas secciones h1/h2/imagenes), lenguaje enganoso conocido."""
import re, subprocess, sys, tempfile, urllib.request
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
def dom(url):
    r = subprocess.run([CH, "--headless=new", "--disable-gpu", f"--user-data-dir={tempfile.gettempdir()}/aud-chrome", "--virtual-time-budget=9000", "--dump-dom", url], capture_output=True, text=True, encoding="utf8", errors="ignore")
    return r.stdout
url, lang = sys.argv[1], sys.argv[2]; orig = sys.argv[3] if len(sys.argv) > 3 else None
h = dom(url); txt = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", h, flags=re.S))
OTROS = {"fr": r"\b(vous|votre|livre|sagesse|cadeaux|offre|seulement|aujourd)\b", "es": r"\b(libro|sabidur[ií]a|regalos|d[ií]as|devoluci[oó]n|descargas)\b", "en": r"\b(the|your|book|offer|free|only|today)\b", "pl": r"\b(jest|dla|tylko|dziś|książka)\b"}
bad = [(k, re.findall(v, txt, re.I)[:6]) for k, v in OTROS.items() if k != lang and re.findall(v, txt, re.I)]
res = []
def chk(ok, msg): res.append(("OK   " if ok else "ROJO ") + msg)
for k, w in bad: chk(False, f"restos de idioma '{k}': {sorted(set(x.lower() for x in w))}")
if not bad: chk(True, "sin restos de otros idiomas")
chk('href="/checkout"' in h or "data-checkout" in h, "hay boton de compra a /checkout")
chk("{{price}}" not in txt, "precio renderizado (sin {{price}} suelto)")
m = re.search(r"(\d[\d.,]*)\s?(zł|PLN|€|EUR|US\$|USD)|(?:zł|PLN|€|US\$)\s?\d[\d.,]*", txt)
chk(bool(m), f"hay un precio visible: {m.group(0) if m else 'NO'}")
imgs = re.findall(r'<img[^>]+src="([^"]+)"', h); roto = []
for s in imgs:
    if s.startswith("http"):
        try: urllib.request.urlopen(urllib.request.Request(s, headers={"User-Agent":"Mozilla/5.0"}), timeout=15).read(1)
        except Exception as e: roto.append(s[:70])
chk(not roto, f"{len(imgs)} imagenes; rotas: {roto or 'ninguna'}")
chk(len(re.findall(r"timer|countdown|pl-t1|pl-t2", h)) >= 2, "contadores presentes")
for pat, name in ((r"viewer-number|count\s*\+=\s*2", "contador de espectadores simulado"), (r"setInterval\([^)]*count", "intervalo que suma cifras")):
    chk(not re.search(pat, h), f"sin {name}")
if orig:
    ho = dom(orig)
    for tag in ("h1", "h2", "img", "details", "article"):
        a, b = len(re.findall(f"<{tag}[ >]", ho)), len(re.findall(f"<{tag}[ >]", h))
        chk(abs(a - b) <= max(2, a // 4), f"<{tag}>: original {a} vs copia {b}")
print("\n".join(res)); print("VEREDICTO:", "ENTREGABLE" if all(r.startswith("OK") for r in res) else "REVISAR (hay ROJO)")
