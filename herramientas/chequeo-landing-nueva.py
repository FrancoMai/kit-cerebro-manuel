#!/usr/bin/env python3
"""Autochequeo de landing de OFERTA NUEVA (no clones). Corre el CONSTRUCTOR antes de pedir landing-auditor.
Uso: py -3 chequeo-landing-nueva.py <url_o_archivo.html> [--idioma it|es|en|pl|fr|de|nl|pt]
Sale con codigo 1 si hay algun ROJO. Lee el HTML publicado (no el local), cuenta y greppea; el auditor juzga criterio.
Revisa los errores repetidos en Pressione Alta y Notti Fresche (2026-11-19):
 H1 con plazo, portada sin fondo, carrusel automatico, rotulo de beneficios, bonos con tachado + GRATIS x3,
 garantia 7 dias, contador 15 min, barra flotante, portadas de bonos != fotos, cero testimonios, nunca 'PDF'."""
import re, sys, urllib.request

PLAZO = r"\b\d{1,3}\s*(giorni|settimane|days|weeks|d[ií]as|semanas|dni|tygodni|jours|semaines|tagen|wochen|dagen|weken|dias|zile|saptamani)\b"
ROTULO = r"(otterrai|con questa guida|you will get|with this guide|obtendr[aá]s|con esta gu[ií]a|otrzymasz|vous obtiendrez|du erh[aä]ltst|je krijgt|vai obter|vei ob[tț]ine|cu acest ghid)"
GRATIS = r"\b(gratis|gratuit[oaes]*|free|za darmo|kostenlos|gr[aá]tis|omaggio)\b"
GARANT = r"(garanzia|guarantee|garant[ií]a|gwarancj|garantie|garan[tț]i)"
TESTIM = r"(recensioni|testimonial|opinioni dei clienti|reviews|rese[nñ]as|opinie|avis clients|bewertungen|★★★★★)"

def leer(src):
    if src.startswith("http"):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    return open(src, encoding="utf-8", errors="ignore").read()

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    h = leer(sys.argv[1])
    txt = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", h, flags=re.S | re.I))
    res = []
    def chk(ok, msg, nivel="ROJO"):
        res.append(("OK    " if ok else f"{nivel:6}") + msg)

    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    h1t = re.sub(r"<[^>]+>", " ", h1.group(1)).strip() if h1 else ""
    chk(bool(h1t) and re.search(PLAZO, h1t, re.I), f"H1 con dolor + plazo: '{h1t[:90]}'")

    imgs = re.findall(r'<img[^>]+src="([^"]+)"', h, re.I)
    imgs = [s for s in imgs if "facebook.com/tr" not in s]
    hero = imgs[0] if imgs else ""
    chk("nobg" in hero.lower() or re.search(r"\.(png|webp)(\?|$)", hero, re.I),
        f"portada del hero sin fondo (png/webp o 'nobg'): {hero[-45:]}")

    auto = re.search(r"(SEG\s*=|setInterval\([^)]{0,200}scroll|@keyframes[^{]*(car|slide|scroll))", h, re.I)
    chk(bool(auto), "carrusel que se desliza solo (SEG= / setInterval scroll / keyframes)")

    chk(bool(re.search(ROTULO, txt, re.I)), "rotulo de beneficios ('Con questa guida otterrai' o equivalente)")

    tach = len(re.findall(r"<s>|<del>|<strike>|line-through", h, re.I))
    chk(tach >= 4, f"tachados: {tach} (minimo 4 = front + 3 bonos)")
    gr = len(re.findall(GRATIS, txt, re.I))
    chk(gr >= 3, f"palabra GRATIS (o equivalente) {gr} veces (minimo 3, una por bono)")

    g = re.search(GARANT + r".{0,120}?\b7\b|\b7\b.{0,60}?" + GARANT, txt, re.I)
    chk(bool(g), "garantia de 7 dias escrita")

    cont = re.search(r"15:00|\b900\b|15\s*\*\s*60", h)
    chk(bool(cont), "contador de 15 minutos (15:00 / 900 s)")
    chk("9:00" not in re.sub(r"\d9:00", "", h) or bool(cont), "sin contador viejo de 9 min", "AVISO")

    flot = re.search(r"position\s*:\s*(fixed|sticky)[^}]{0,300}bottom|bottom[^}]{0,300}position\s*:\s*(fixed|sticky)", h, re.I)
    chk(bool(flot), "barra flotante de compra (position fixed/sticky abajo)")

    bon = [s for s in imgs if re.search(r"bon|bonus|regalo|gift", s, re.I)]
    fotos = [s for s in bon if re.search(r"\.jpe?g|foto|photo|stock|tiktok", s, re.I) and not re.search(r"portada|cover|copertina|libro|book", s, re.I)]
    chk(len(bon) >= 3, f"3 imagenes de bonos detectadas por nombre: {len(bon)}", "AVISO")
    chk(not fotos, f"portadas de bonos = tapa de libro, no foto suelta (sospechosas: {fotos[:3]}) -> abrir miniatura", "AVISO")
    rep = {s for s in bon if imgs.count(s) > 1 and s in imgs[:max(1, len(imgs)//3)]}
    chk(not rep, "imagen de bono no repetida del hero/carrusel", "AVISO")

    chk(not re.search(TESTIM, txt, re.I), "cero testimonios")
    chk(not re.search(r"\bPDF\b", txt), "nunca dice 'PDF'")
    chk(not re.search(r"descargo|consulta a tu m[eé]dico|consulta il tuo medico|disclaimer", txt, re.I), "cero descargos medicos")

    print("\n".join(res))
    rojos = sum(r.startswith("ROJO") for r in res)
    print(f"--- {rojos} ROJO, {sum(r.startswith('AVISO') for r in res)} AVISO. {'NO pasar al auditor' if rojos else 'Listo para landing-auditor'}")
    sys.exit(1 if rojos else 0)

if __name__ == "__main__":
    main()
