#!/usr/bin/env python3
"""chequeo-lanzamiento.py — mapa y candado de lanzamiento (Franco 2026-11-17, regla 67).

Uso:
  py -3 chequeo-lanzamiento.py <oferta>            # revisa; exit 0 solo si TODO esta en verde
  py -3 chequeo-lanzamiento.py mapa                # imprime las etapas obligatorias
  py -3 chequeo-lanzamiento.py entidad <id_meta>   # a que oferta pertenece una campana/conjunto/anuncio (por estado.md)
  py -3 chequeo-lanzamiento.py metricas            # % de chequeos que pasaron a la primera
  py -3 chequeo-lanzamiento.py compuertas <oferta> # solo las compuertas mecanicas (copy + landing), sin sellos

Compuertas mecanicas (Franco 2026-11-30, error repetido = falta script), ofertas nuevas/modeladas (no clones):
  copy:    videos/copy-anuncios.md -> Titulo y Descripcion CON emoji y la oferta de hoy (-75%/%),
           texto principal de cada V con mas de 6 lineas (largo).
  landing: landing/publicada.html (HTML publicado, impultienda_leer_html) -> bloque PRESENTACION con >=1 <img>
           (portada) y bloque BONOS con 1 <img> por bono; emoji usado como portada = ROJO. Con y sin quiz.
  meta:    lee Meta EN VIVO con payload-meta.py vivo --campana <ids de estado.md> (2026-12-02; la frase META-VERIF ya no cuenta).

Principio: FALLA CERRADO. Lo que no se pudo leer o no tiene sello vigente cuenta como falla.
Cada corrida se anota en _staging/<oferta>/chequeo-log.jsonl y en _staging/metricas-lanzamiento.jsonl.
Lo que esta en Meta en vivo lo lee meta-auditor por el conector y lo sella con `sellos.py sellar <oferta> meta APROBAR --ext <ids>`.
"""
import datetime
import glob
import json
import os
import re
import subprocess
import sys

BASE = "~/cerebro/_staging/"
HERR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERR)
import sellos  # noqa: E402

ETAPAS = [
    ("ficha", "ficha maestra de la oferta (promesa, precio, avatar)"),
    ("portada", "portada del libro con la promesa exacta (portada-auditor)"),
    ("ebook", "ebook completo ilustrado (ebook-auditor)"),
    ("landing", "landing de estructura fija, contador, cero testimonios (landing-auditor)"),
    ("checkout", "checkout + EXACTAMENTE 5 order bump pre-compra (D52) + pixel/CAPI"),
    ("upsells", "postcompra HTML con juego y A/B (postcompra-auditor)"),
    ("dominio", "dominio/tienda viva"),
    ("videos", "3 videos aprobados por video-auditor (el ULTIMO render)"),
    ("meta", "1-1-3 en Meta: config cerrada, URL, Ver detalles, simple, solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero)) (meta-auditor)"),
]


def ahora():
    tz = datetime.timezone(datetime.timedelta(hours=-3))
    return datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M")


def revisar(oferta):
    fallas = []
    d = BASE + oferta
    if not os.path.isdir(d):
        return ["no existe _staging/" + oferta]
    es_clon = aprobacion_hook_clon(oferta)
    for f in ("estado.md", "ficha-maestra.md"):
        if es_clon and f == "ficha-maestra.md":
            continue
        if not os.path.isfile(d + "/" + f):
            fallas.append("falta " + f)
    # Candado 2026-11-19 (Franco): el script no lee Meta; meta-auditor deja la verificacion escrita.
    try:
        txt = open(d + "/estado.md", encoding="utf-8").read()
    except OSError:
        txt = ""
    # Auditoria 2026-12-02: la frase escrita era un proxy (cualquiera la escribe) y Secuencia/Lo mas destacado
    # se colaban. Ahora se LEE META EN VIVO: payload-meta.py vivo sobre cada campana nombrada en estado.md.
    camps = sorted(set(re.findall(r"(?:camp(?:ana)?\s*:?\s*|campaign[_ ]id\s*[:=]\s*)(\d{15,})", txt, re.I)))
    if not camps:
        fallas.append("meta: estado.md no nombra la campana (escribir 'campana <id>'): no se puede leer Meta en vivo")
    else:
        import subprocess, sys as _s
        r = subprocess.run([_s.executable, os.path.expanduser("~/herramientas/payload-meta.py"), "vivo", "--campana", *camps],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            fallas.append("meta EN VIVO: mejoras IA prohibidas o sin leer (arreglar con arreglar-mejoras-ia.py): "
                          + " / ".join(l.strip() for l in (r.stdout + r.stderr).splitlines()[-4:]))
    if not es_clon:
        fallas += compuertas(oferta)
    est = sellos.estado(oferta)
    origen = origen_de(oferta)
    for pieza, que in ETAPAS:
        if es_clon and pieza != "meta":
            continue  # clon aprobado por clon-auditor (regla 70)
        if pieza in est and est[pieza][2]:
            continue  # sello vigente (compatibilidad)
        if aprobacion_hook(pieza, oferta):
            continue  # APROBAR real del auditor, grabado por el hook
        if origen and heredado(pieza, oferta, origen):
            continue  # clon: mismas huellas que la pieza aprobada del origen
        if pieza in est:
            fallas.append("%s: sello EDITADO o no aprobado, reauditar (%s)" % (pieza, que))
        else:
            fallas.append("%s: SIN APROBAR de %s (%s)" % (pieza, AUDITOR_DE[pieza][0], que))
    return fallas


# Registro unico (2026-11-18, autorizado por Franco): la pieza vale si el hook grabo el APROBAR
# real de su auditor para ESTA oferta. Claude nunca sella a mano. Meta exige APROBAR fresco (6 h).
GATES = BASE + "_gates/"
AUDITOR_DE = {"ficha": ("congruencia-auditor", 7), "portada": ("portada-auditor", 7),
              "ebook": ("ebook-auditor", 7), "landing": ("landing-auditor", 7),
              "checkout": ("landing-auditor", 7), "dominio": ("landing-auditor", 7),
              "upsells": ("postcompra-auditor", 7), "videos": ("video-auditor", 7),
              "meta": ("meta-auditor", 0.25)}


def aprobacion_hook_clon(oferta):
    """Regla 70: un clon con APROBAR de clon-auditor (7 dias) no pide las etapas de oferta nueva."""
    try:
        with open(GATES + "aprobado-clon-auditor--%s.json" % oferta, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return False
    import time
    return d.get("oferta") == oferta and time.time() - float(d.get("ts", 0)) < 7 * 86400


def aprobacion_hook(pieza, oferta):
    ag, dias = AUDITOR_DE.get(pieza, (None, 0))
    if not ag:
        return False
    try:
        with open(GATES + "aprobado-%s--%s.json" % (ag, oferta), encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return False
    import time
    return d.get("oferta") == oferta and time.time() - float(d.get("ts", 0)) < dias * 86400


def origen_de(oferta):
    """Clon: estado.md declara 'origen: <carpeta>' (carpeta real en _staging)."""
    try:
        with open(BASE + oferta + "/estado.md", encoding="utf-8") as f:
            m = re.search(r"^origen:\s*([a-z0-9-]+)\s*$", f.read(), re.M)
    except OSError:
        return None
    if m and m.group(1) != oferta and os.path.isdir(BASE + m.group(1)):
        return m.group(1)
    return None


def heredado(pieza, oferta, origen):
    """Hereda SOLO si el origen tiene sello vigente con archivos locales y el clon tiene
    los mismos archivos con la MISMA huella. Una traduccion cambia la huella: no hereda."""
    so = sellos.cargar(origen).get(pieza) or {}
    if so.get("veredicto") != "APROBAR" or not sellos.estado(origen).get(pieza, (0, 0, False))[2]:
        return False
    hs = {k: v for k, v in (so.get("huellas") or {}).items() if not k.startswith("ext:")}
    if not hs:
        return False
    for ruta, h in hs.items():
        rc = ruta.replace("_staging/%s/" % origen, "_staging/%s/" % oferta)
        if rc == ruta or sellos.huella("~/cerebro/" + rc) != h:
            return False
    return True


EMOJI = re.compile("[🀀-🫿☀-➿⬀-⯿←-⇿⌀-⏿]")
OFERTA_RE = re.compile(r"\d+\s*%|%\s*\d+", re.I)
LINEAS_MIN = 7  # texto principal LARGO: mas de 6 lineas con texto


def _limpio(h):
    return re.sub(r"<!--(?!\s*B\d).*?-->|<script.*?</script>|<style.*?</style>", "", h, flags=re.S | re.I)


def _bloque(h, marca, alternativas):
    """Bloque por comentario <!-- Bn MARCA --> hasta el proximo <!-- B; si no, por <section> que matchee."""
    m = re.search(r"<!--\s*B\d+\s*" + marca, h, re.I)
    if m:
        f = re.search(r"<!--\s*(?:B\d|FAQ)", h[m.end():], re.I)
        return h[m.start(): m.end() + (f.start() if f else len(h))]
    for alt in alternativas:
        for sm in re.finditer(r"<section\b[^>]*>", h, re.I):
            e = h.find("</section>", sm.end())
            blk = h[sm.start(): e if e > 0 else len(h)]
            if re.search(alt, sm.group(0) + blk[:600], re.I | re.S):
                return blk
    return ""


def _imgs(blk):
    return len(re.findall(r"<img\b[^>]*\b(?:data-)?src=\"[^\"]+\"", blk, re.I))


def compuerta_landing(d):
    ruta = d + "/landing/publicada.html"
    if not os.path.isfile(ruta):
        return ["landing: falta landing/publicada.html (guardar el HTML publicado con impultienda_leer_html)"]
    h = _limpio(open(ruta, encoding="utf-8", errors="replace").read())
    out = []
    pres = _bloque(h, "PRESENTA", [r'id="oferta"', r'class="[^"]*\boffer\b'])
    if not pres:
        out.append("landing: no encuentro el bloque PRESENTACION (<!-- B6 PRESENTACION --> o section id=oferta)")
    elif _imgs(pres) < 1:
        out.append("landing: PRESENTACION sin <img> de portada del libro")
    bon = _bloque(h, "BONO", [r'class="[^"]*\bbon(?:us|os)?\b', r"<h2[^>]*>[^<]*bonus"])
    if not bon:
        out.append("landing: no encuentro el bloque BONOS (<!-- B8 BONOS --> o section de bonos)")
    else:
        items = len(re.findall(r'<div\s+class="(?:bon|bonus|bn|bc|bonus-item|bono)\b[^"]*"', bon, re.I))
        n = max(items, len(re.findall(r"<h3\b", bon, re.I)))
        im = _imgs(bon)
        if n != 3:
            out.append("landing: BONOS = %d bonos; van EXACTAMENTE 3 (Franco 2026-12-10, regla dura; clones: igual al original)" % n)
        if im == 0 or im < n:
            out.append("landing: BONOS con %d <img> para %d bonos (va 1 portada real por bono)" % (im, n))
        for em in re.findall(r'<(?:div|span)\s+class="(?:bk|ico|icon|emoji|bi)\b[^"]*"[^>]*>\s*([^<]{1,8})\s*</', bon, re.I):
            if EMOJI.search(em):
                out.append("landing: emoji '%s' usado como portada de bono (va <img> de portada/extras/)" % em.strip())
    return out


def compuerta_copy(d):
    cands = [d + "/videos/copy-anuncios.md", d + "/copy-anuncios.md"] + glob.glob(d + "/**/copy-anuncios.md", recursive=True)
    ruta = next((c for c in cands if os.path.isfile(c)), None)
    if not ruta:
        return ["copy: falta videos/copy-anuncios.md"]
    t = open(ruta, encoding="utf-8", errors="replace").read()
    out = []
    for campo in ("Titulo", "Descripcion"):
        m = re.search(r"^\**%s\b[^:\n]*:\s*(\S.+)$" % campo, t, re.M | re.I)
        if not m:  # formato '## Titulo' + linea 'XX: texto'
            m = re.search(r"^##\s*%s\b.*\n+(?:[A-Z]{2}:\s*)?(\S.+)$" % campo, t, re.M | re.I)
        if not m:
            out.append("copy: falta la linea '%s:'" % campo)
            continue
        v = m.group(1)
        if not EMOJI.search(v):
            out.append("copy: %s sin emoji: %s" % (campo, v[:60]))
        if not OFERTA_RE.search(v):
            out.append("copy: %s sin la oferta de hoy (-75%%): %s" % (campo, v[:60]))
    secciones = [x for x in re.split(r"^##\s+", t, flags=re.M)[1:]
                 if not re.match(r"(titulo|descripcion|control|notas?)\b", x, re.I)]
    if not secciones:
        out.append("copy: no hay secciones '## V1...' con el texto principal")
    for sec in secciones:
        nombre = sec.splitlines()[0][:30]
        cuerpo = re.split(r"^\(?ES:", sec, maxsplit=1, flags=re.M)[0]
        lineas = [l for l in cuerpo.splitlines()[1:] if l.strip() and not re.fullmatch(r"[A-Z]{2}:\s*", l.strip())]
        if len(lineas) < LINEAS_MIN:
            out.append("copy: texto principal corto en '%s' (%d lineas, va LARGO: %d+)" % (nombre, len(lineas), LINEAS_MIN))
    return out


def compuertas(oferta):
    d = BASE + oferta
    return compuerta_copy(d) + compuerta_landing(d)


def anotar(oferta, fallas):
    reg = {"fecha": ahora(), "oferta": oferta, "ok": not fallas, "fallas": fallas}
    try:
        for ruta in (BASE + oferta + "/chequeo-log.jsonl", BASE + "metricas-lanzamiento.jsonl"):
            with open(ruta, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(reg, ensure_ascii=False) + "\n")
    except OSError:
        pass


def oferta_de(entidad):
    if not re.fullmatch(r"\d{10,}", entidad):
        return ""
    for p in glob.glob(BASE + "*/estado.md"):
        try:
            if re.search(r"(?<!\d)%s(?!\d)" % re.escape(entidad), open(p, encoding="utf-8", errors="replace").read()):
                return os.path.basename(os.path.dirname(p))
        except OSError:
            continue
    return ""


def main(a):
    if not a:
        print(__doc__)
        return 2
    if a[0] == "mapa":
        for i, (p, q) in enumerate(ETAPAS, 1):
            print("%d. %-9s %s" % (i, p, q))
        return 0
    if a[0] == "entidad" and len(a) > 1:
        o = oferta_de(a[1])
        print(o)
        return 0 if o else 1
    if a[0] == "metricas":
        n = ok = 0
        try:
            for ln in open(BASE + "metricas-lanzamiento.jsonl", encoding="utf-8"):
                n += 1
                ok += 1 if json.loads(ln).get("ok") else 0
        except OSError:
            pass
        print("chequeos: %d, en verde: %d (%.1f%%)" % (n, ok, 100.0 * ok / n if n else 0))
        return 0
    if a[0] == "compuertas" and len(a) > 1:
        f = compuertas(a[1])
        for x in f:
            print("ROJO", x)
        print("VERDE compuertas mecanicas" if not f else "%d en ROJO" % len(f))
        return 1 if f else 0
    fallas = revisar(a[0])
    anotar(a[0], fallas)
    if fallas:
        print("NO LISTO (%d fallas):" % len(fallas))
        for f in fallas:
            print(" -", f)
        return 1
    print("TODO EN VERDE: %s" % a[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
