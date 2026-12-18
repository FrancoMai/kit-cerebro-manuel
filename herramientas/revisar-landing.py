#!/usr/bin/env python3
"""Chequeo de una landing de Shopify ANTES de cargarle anuncios (solo lectura).

Uso:  python3 ~/herramientas/revisar-landing.py <url-del-producto> <pais> [idioma]
      ej: python3 ~/herramientas/revisar-landing.py <URL> DE de

Mira lo que ve un comprador de ese pais: precio del .js con el market del pais contra los
precios escritos en la pagina, titulo de la pestana, paginas legales, restos de otro idioma
y escasez falsa. Nace de la leccion 2026-10-12-landing-revisar-precio-y-restos-antes-de-anunciar
(recurrencia 3). Exit 1 si hay algun [ROJO].
"""
import json, re, sys, urllib.request, urllib.parse
from html.parser import HTMLParser

UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1"
RESTOS = {
    "es": ["para", "ahora", "niños", "descarga", "oferta", "pareja", "cartas", "juego", "acceso", "compra"],
    "fr": ["téléchargements", "téléchargement", "pour", "vous", "offre", "jeu", "couple", "accès"],
    "en": ["download now", "checkout", "add to cart", "launch", "deal", "lifetime access"],
    "it": ["scarica", "coppia", "offerta", "accesso", "gioco"],
    "de": ["herunterladen", "paare", "angebot", "zugang", "spiel"],
}
ESCASEZ = [r"\b(nur noch|solo quedan|plus que|solo \d+ posti|only \d+ left)\b", r"\d+\s*(personen|personas|personnes|persone|people)\s",
           r"(endet in|termina en|se termine|finisce tra|ends in)", r"\b\d{2}:\d{2}\b"]


class Txt(HTMLParser):
    def __init__(s):
        super().__init__(); s.o = []; s.skip = 0
    def handle_starttag(s, t, a):
        if t in ("script", "style", "noscript"): s.skip += 1
        s.o.append("\n")
    def handle_endtag(s, t):
        if t in ("script", "style", "noscript"): s.skip -= 1
    def handle_data(s, d):
        if not s.skip: s.o.append(d)


def get(url, pais):
    q = urllib.request.Request(url, headers={"User-Agent": UA, "Cookie": f"localization={pais}",
                                             "Accept-Language": pais.lower()})
    try:
        with urllib.request.urlopen(q, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    url, pais = sys.argv[1].split("?")[0], sys.argv[2].upper()
    idioma = (sys.argv[3] if len(sys.argv) > 3 else pais).lower()
    base = "{0.scheme}://{0.netloc}".format(urllib.parse.urlparse(url))
    rojo = 0

    def mal(m):
        nonlocal rojo; rojo += 1; print("  [ROJO] ", m)

    st, js = get(url + ".js?country=" + pais, pais)
    st2, html = get(url + "?country=" + pais, pais)
    if st != 200 or st2 != 200:
        print(f"no carga: .js {st}, pagina {st2}"); sys.exit(1)
    d = json.loads(js)
    precio = d["price"] / 100
    p = Txt(); p.feed(re.sub(r"<!--.*?-->", "", html, flags=re.S)); texto = re.sub(r"\s+", " ", "".join(p.o))
    print(f"== {url}  (market {pais})")
    print(f"  precio del .js: {precio:.2f}  tachado: {(d['compare_at_price'] or 0)/100:.2f}")
    if precio <= 0: mal("precio 0 en Shopify")
    escritos = sorted({m.replace(".", ",") for m in re.findall(r"(\d{1,3}[.,]\d{2})\s?(?:€|EUR|\$|USD|£|CHF)", texto)}
                      | {m.replace(".", ",") for m in re.findall(r"(?:€|\$|£)\s?(\d{1,3}[.,]\d{2})", texto)})
    print(f"  precios escritos en la pagina: {', '.join(escritos) or '-'}")
    ps = f"{precio:.2f}".replace(".", ",")
    otros = [e for e in escritos if e != ps and e != f"{(d['compare_at_price'] or 0)/100:.2f}".replace('.', ',')]
    if otros: mal(f"la pagina muestra precios distintos al que cobra el market {pais} ({ps}): {', '.join(otros)}")
    if re.search(r"(USD|\$)", texto) and pais not in ("US", "CA", "AU"): mal(f"aparece USD/$ en la pagina para {pais}")
    t = re.search(r"<title>\s*(.*?)\s*</title>", html, re.S)
    titulo = re.sub(r"\s+", " ", t.group(1)).replace("&ndash;", "–") if t else ""
    print(f"  titulo de la pestana: {titulo}")
    for pol in ("legal-notice", "privacy-policy", "refund-policy", "terms-of-service", "contact-information"):
        c, _ = get(f"{base}/policies/{pol}", pais)
        if c != 200:
            (mal if pais in ("DE", "AT", "CH", "IT", "FR", "ES", "NL", "BE", "PL", "PT") else print)(
                f"/policies/{pol} da {c}")
    bajo = texto.lower()
    for leng, palabras in RESTOS.items():
        if leng == idioma: continue
        hall = sorted({w for w in palabras if re.search(r"(?<![\wäöüéèàç])" + re.escape(w) + r"(?![\wäöüéèàç])", bajo)})
        if len(hall) >= 1 and leng in ("fr", "es") or len(hall) >= 3:
            mal(f"restos de '{leng}': {', '.join(hall)}")
    for pat in ESCASEZ:
        for m in sorted(set(re.findall(pat, bajo)))[:3]:
            print(f"  [aviso] escasez/urgencia: '{m if isinstance(m, str) else ' '.join(m)}' (en la UE, si no es real, es practica enganosa)")
    print(f"== {rojo} rojo(s)")
    sys.exit(1 if rojo else 0)


if __name__ == "__main__":
    main()
