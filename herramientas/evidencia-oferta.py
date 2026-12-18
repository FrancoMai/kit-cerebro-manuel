#!/usr/bin/env python3
"""Paquete de evidencia para auditores (2026-11-17). Uso: py -3 evidencia-oferta.py <oferta> <url> [<url>...]
Vuelca a _staging/<oferta>/evidencia.md: estado HTTP, titulo, H1, precios/monedas, pixel, imagenes y
contador de cada URL. Los auditores lo leen con grep y no pierden vueltas pidiendo datos."""
import sys, re, urllib.request, datetime, pathlib
def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(r, timeout=25) as x:
        return x.status, x.read().decode("utf-8", "replace")
def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    of, urls = sys.argv[1], sys.argv[2:]
    out = [f"# Evidencia {of} ({datetime.datetime.now():%Y-%m-%d %H:%M})\n"]
    for u in urls:
        try:
            st, h = get(u)
        except Exception as e:
            out.append(f"## {u}\n- ERROR {e} (ADVERTENCIA: usar firecrawl_scrape)\n"); continue
        t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
        pr = sorted(set(re.findall(r"(?:€|\$|USD|EUR|zł|PLN)\s?\d[\d.,]*|\d[\d.,]*\s?(?:€|\$|USD|EUR|zł|PLN)", h)))[:12]
        strip = lambda s: re.sub(r"<[^>]+>|\s+", " ", s or "").strip()[:160]
        out.append(f"## {u}\n- HTTP {st}, {len(h)} bytes\n- title: {strip(t and t.group(1))}\n- h1: {strip(h1 and h1.group(1))}\n"
                   f"- precios: {', '.join(pr) or 'ninguno en HTML (render JS: usar firecrawl_scrape)'}\n"
                   f"- pixel fbq: {'si' if 'fbq(' in h else 'no'} | imgs: {len(re.findall(r'<img', h, re.I))} | contador: {'si' if re.search(r'countdown|contador|timer', h, re.I) else 'no'}\n"
                   f"- bump/order: {len(re.findall(r'bump', h, re.I))} menciones (el conteo exacto de 3 lo da impultienda_bloques_checkout)\n")
    d = pathlib.Path(r"~\cerebro\_staging") / of
    d.mkdir(parents=True, exist_ok=True)
    (d / "evidencia.md").write_text("\n".join(out), encoding="utf-8")
    print(d / "evidencia.md")
main()
