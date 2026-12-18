#!/usr/bin/env python3
"""rompe_placebos.py — ¿esta URL es la página que recibe el dinero, o un placebo?

POR QUE EXISTE
  Los operadores que escalan esconden la landing real: la URL pública muestra
  una PLACEBO y la posta solo se alcanza desde los anuncios (caso típico,
  [[pagina-placebo-blindaje-y-espionaje]]). Quien espía desde afuera mide
  la placebo y aprende de una página que no cobra.

EL CRITERIO DURO
  La página que recibe el dinero es LA QUE APUNTAN LOS ANUNCIOS QUE ESTAN
  CORRIENDO. Todo lo demás (precio, checkout, idioma, moneda, flojedad) es
  inferencia y acá se reporta como señal secundaria, nunca como veredicto.

COMO LLEGA AL DESTINO DE LOS ANUNCIOS
  Abre la grilla de la Biblioteca de Anuncios en el Chrome de trabajo (CDP,
  reusa ojos.py) y extrae de cada tarjeta el link real de destino
  (l.facebook.com/l.php?u=...), la fecha de inicio y el copy. Si el destino
  usa un dominio intermedio, sigue la redirección hasta la URL final.
  El page_id sale del MCP de Meta (ads_library_search) o de la propia grilla;
  sin page_id intenta búsqueda por palabra clave con el dominio.

USO
  rompe_placebos.py <url> [--page-id <id>] [--json]

EXIT CODES (contrato: otro agente puede llamarlo)
  0  posta          — los anuncios activos apuntan a esta URL y la página cobra
  1  placebo        — los anuncios apuntan a otra URL, o esta página no cobra
  2  indeterminado  — no se pudo determinar (falta page_id, no hay anuncios,
                      Chrome apagado...). NUNCA se reporta como posta.

LA CAPA DE ARRIBA: cloaking.py
  Esto contesta ¿los anuncios apuntan a ESTA URL? — no contesta si el CONTENIDO
  que nos devuelven es el que recibe el comprador. Un operador puede servir otra
  página según dispositivo, procedencia, país o si parecemos un revisor: la URL
  da posta y lo que medimos igual es la vidriera. Esa pregunta la contesta
  `cloaking.py <url> [--desde <destino-del-anuncio>]` (skill cloaker-xray), que
  compara la misma URL pedida con varias identidades contra el piso de ruido de
  la propia página. Las dos pasadas son necesarias y ninguna reemplaza a la otra.

Solo lectura. No toca ninguna plataforma.
"""

import os
import argparse
import datetime
import json
import re
import subprocess
import sys
import time
import urllib.parse
from collections import Counter

sys.path.insert(0, os.path.expanduser("~/herramientas"))
import ojos  # noqa: E402  (cliente CDP sin dependencias)

UA = ("Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36")

MESES = {"ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7,
         "ago": 8, "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dic": 12,
         "jan": 1, "apr": 4, "aug": 8, "dec": 12, "fev": 2, "mai": 5, "out": 10, "dez": 12}

CHECKOUT_MARCAS = [
    "checkout", "/cart", "add to cart", "agregar al carrito", "añadir al carrito",
    "comprar ahora", "compra ahora", "buy now", "lo quiero", "quiero mi",
    "hotmart", "kiwify", "kirvano", "mercadopago", "mercado pago", "stripe",
    "paypal", "shopify", "product-form", 'name="add"', "descargar ahora",
    "obtener acceso", "acceso inmediato", "finalizar compra", "get instant access",
]

MONEDAS = [("US$", "USD"), ("USD", "USD"), ("R$", "BRL"), ("€", "EUR"),
           ("£", "GBP"), ("AR$", "ARS"), ("ARS", "ARS"), ("MXN", "MXN"),
           ("CLP", "CLP"), ("COP", "COP"), ("S/", "PEN"), ("EUR", "EUR")]

PRECIO_RE = re.compile(
    r"(?:US\$|USD|R\$|AR\$|MXN|CLP|COP|S/|€|£|\$)\s?\d{1,3}(?:[.,]\d{3})*(?:[.,]\d{2})?"
    r"|\d{1,3}(?:[.,]\d{2})?\s?(?:USD|€|£|dólares|dolares|reais|pesos|soles)", re.I)


# ─────────────────────────────────────────────────────────────── utilidades ──
def hoy_ar():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).date()
    except Exception:
        return datetime.date.today()


def norm_url(u):
    """(host, path) normalizados: sin www, sin query, sin barra final."""
    p = urllib.parse.urlsplit(u if "://" in u else "https://" + u)
    host = p.netloc.lower().removeprefix("www.")
    path = urllib.parse.unquote(p.path or "/").rstrip("/") or "/"
    return host, path.lower()


def curl(url, timeout=40):
    """(html, url_final) o (None, None)."""
    r = subprocess.run(
        ["curl", "-sL", "--max-time", str(timeout), "-A", UA,
         "-w", "\n===URL_EFECTIVA=== %{url_effective}", url],
        capture_output=True, text=True, errors="replace")
    out = r.stdout or ""
    if "===URL_EFECTIVA===" not in out:
        return None, None
    html, _, cola = out.rpartition("===URL_EFECTIVA===")
    return html.strip() or None, cola.strip() or url


def resolver(url, timeout=20):
    """Sigue redirecciones y devuelve la URL final (para dominios intermedios)."""
    r = subprocess.run(
        ["curl", "-sIL", "--max-time", str(timeout), "-A", UA,
         "-o", "/dev/null", "-w", "%{url_effective}", url],
        capture_output=True, text=True)
    return (r.stdout or "").strip() or url


def texto_visible(html):
    t = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", html,
               flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", urllib.parse.unquote(t)).strip()


def detectar_idioma(texto):
    t = " " + texto.lower()[:20000] + " "
    puntajes = {
        "es": sum(t.count(f" {w} ") for w in
                  ["que", "para", "con", "los", "las", "una", "este", "esta",
                   "más", "mas", "tu", "ya", "cómo", "como", "ahora"])
              + t.count("ñ") * 3 + t.count("¿") * 5 + t.count("¡") * 3,
        "en": sum(t.count(f" {w} ") for w in
                  ["the", "and", "your", "with", "you", "for", "this",
                   "get", "now", "our", "from", "how"]),
        "pt": sum(t.count(f" {w} ") for w in
                  ["você", "voce", "não", "nao", "uma", "mais", "seu", "sua",
                   "com", "para", "já"]) + t.count("ç") * 3 + t.count("ã") * 4,
        "de": sum(t.count(f" {w} ") for w in
                  ["und", "der", "die", "das", "für", "mit", "dein", "sie"]),
    }
    idioma, punt = max(puntajes.items(), key=lambda kv: kv[1])
    return idioma if punt >= 5 else "??"


def detectar_monedas(texto):
    vistas = set()
    for marca, cod in MONEDAS:
        if marca in texto:
            vistas.add(cod)
    if not vistas and re.search(r"\$\s?\d", texto):
        vistas.add("$?")  # símbolo ambiguo
    return sorted(vistas)


def analizar_landing(url):
    """Señales de la página: idioma, precio, moneda, checkout, palabras."""
    html, url_final = curl(url)
    origen = "curl"
    texto = texto_visible(html) if html else ""
    if not html or len(texto.split()) < 60:
        # JS-render: caer al Chrome de trabajo
        if ojos.vivo():
            texto = _texto_cdp(url) or texto
            html = html or texto
            origen = "cdp"
    if not html and not texto:
        return None
    base = (html or "") + " " + texto
    baja = base.lower()
    precios = list(dict.fromkeys(PRECIO_RE.findall(texto)))[:6]
    checkout = sorted({m for m in CHECKOUT_MARCAS if m in baja})[:8]
    return {
        "url_final": url_final or url,
        "idioma": detectar_idioma(texto),
        "palabras": len(texto.split()),
        "precios": precios,
        "monedas": detectar_monedas(texto),
        "checkout": checkout,
        "cobra": bool(checkout) and bool(precios),
        "origen": origen,
    }


def _texto_cdp(url, espera=10):
    cdp = ojos.CDP(ojos.http_json("/json/version")["webSocketDebuggerUrl"])
    tid = None
    try:
        _ctx = cdp.cmd("Target.createBrowserContext", {})["browserContextId"]  # SIN sesion de Facebook (Franco 2026-12-03)
        tid = cdp.cmd("Target.createTarget", {"url": url, "browserContextId": _ctx})["targetId"]
        ses = cdp.cmd("Target.attachToTarget",
                      {"targetId": tid, "flatten": True})["sessionId"]
        time.sleep(espera)
        r = cdp.cmd("Runtime.evaluate",
                    {"expression": "document.body ? document.body.innerText : ''",
                     "returnByValue": True}, sesion=ses)
        return r.get("result", {}).get("value") or ""
    except Exception:
        return ""
    finally:
        if tid:
            try:
                cdp.cmd("Target.closeTarget", {"targetId": tid})
            except Exception:
                pass
        cdp.cerrar()


# ──────────────────────────────────────────── la grilla de la Biblioteca ─────
JS_TARJETAS = r"""
(() => {
  const hojas = [...document.querySelectorAll('div,span')].filter(
    e => e.childElementCount === 0 &&
         /(Identificador de la biblioteca|Library ID|Identifica|ID da biblioteca)\s*:?\s*\d{6,}/
           .test(e.textContent||''));
  const vistos = new Set(); const out = [];
  for (const h of hojas) {
    const m = (h.textContent||'').match(/\d{6,}/);
    if (!m || vistos.has(m[0])) continue;
    vistos.add(m[0]);
    let card = h;
    for (let i = 0; i < 14 && card.parentElement; i++) {
      card = card.parentElement;
      if ((card.innerText||'').length > 150 &&
          card.querySelectorAll('a[href]').length > 0) break;
    }
    const links = [...card.querySelectorAll('a[href]')].map(a => a.href)
      .filter(u => u && u.includes('l.facebook.com/l.php'));
    out.push({id: m[0],
              texto: (card.innerText||'').slice(0, 3000),
              links: [...new Set(links)].slice(0, 8)});
  }
  return JSON.stringify(out);
})()
"""


def grilla_url(page_id=None, q=None):
    base = ("https://www.facebook.com/ads/library/?active_status=active"
            "&ad_type=all&country=ALL&media_type=all")
    if page_id:
        return f"{base}&view_all_page_id={page_id}&search_type=page"
    return f"{base}&q={urllib.parse.quote(q)}&search_type=keyword_unordered"


def leer_grilla(url, espera=9, scrolls=3):
    """Tarjetas de la grilla: [{id, texto, links}]. None si el Chrome no está."""
    if not ojos.vivo():
        return None
    cdp = ojos.CDP(ojos.http_json("/json/version")["webSocketDebuggerUrl"])
    tid = None
    try:
        _ctx = cdp.cmd("Target.createBrowserContext", {})["browserContextId"]  # SIN sesion de Facebook (Franco 2026-12-03)
        tid = cdp.cmd("Target.createTarget", {"url": url, "browserContextId": _ctx})["targetId"]
        ses = cdp.cmd("Target.attachToTarget",
                      {"targetId": tid, "flatten": True})["sessionId"]
        time.sleep(espera)
        for _ in range(scrolls):
            cdp.cmd("Runtime.evaluate",
                    {"expression": "window.scrollTo(0, document.body.scrollHeight); 1",
                     "returnByValue": True}, sesion=ses)
            time.sleep(3)
        r = cdp.cmd("Runtime.evaluate",
                    {"expression": JS_TARJETAS, "returnByValue": True},
                    sesion=ses, espera=45)
        return json.loads(r.get("result", {}).get("value") or "[]")
    except Exception:
        return None
    finally:
        if tid:
            try:
                cdp.cmd("Target.closeTarget", {"targetId": tid})
            except Exception:
                pass
        cdp.cerrar()


def destino_de(link):
    """Decodifica l.facebook.com/l.php?u=... → URL real de destino, sin tracking."""
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(link).query)
    u = (q.get("u") or [None])[0]
    if not u:
        return None
    p = urllib.parse.urlsplit(urllib.parse.unquote(u))
    pares = [(k, v) for k, v in urllib.parse.parse_qsl(p.query)
             if k != "fbclid" and not k.startswith("utm_")]
    return urllib.parse.urlunsplit(
        (p.scheme or "https", p.netloc, p.path, urllib.parse.urlencode(pares), ""))


def dias_activos(texto):
    """Parsea 'En circulación desde el 28 jul 2026' (es/en/pt) → días."""
    t = texto.lower()
    m = (re.search(r"desde el (\d{1,2})\.? (?:de )?(\w{3,5})\.?,? (?:de )?(\d{4})", t)
         or re.search(r"iniciada em (\d{1,2}) de (\w{3,5})\.? de (\d{4})", t))
    if m:
        d, mes, a = int(m.group(1)), m.group(2)[:4].rstrip("."), int(m.group(3))
    else:
        m = re.search(r"running on (\w{3,4})\.? (\d{1,2}), (\d{4})", t)
        if not m:
            return None
        mes, d, a = m.group(1), int(m.group(2)), int(m.group(3))
    n = MESES.get(mes[:4]) or MESES.get(mes[:3])
    if not n:
        return None
    try:
        return (hoy_ar() - datetime.date(a, n, d)).days
    except ValueError:
        return None


# ──────────────────────────────────────────────────────────────── veredicto ──
def main():
    ap = argparse.ArgumentParser(
        description="¿Esta URL es la página que recibe el dinero?")
    ap.add_argument("url")
    ap.add_argument("--page-id", help="page_id del anunciante (lo da ads_library_search del MCP)")
    ap.add_argument("--json", action="store_true", dest="como_json")
    args = ap.parse_args()

    host, path = norm_url(args.url)
    R = {"url": args.url, "page_id": args.page_id, "veredicto": None, "motivo": None,
         "url_posta": None, "destinos": [], "landing": None,
         "anuncios": {"n": 0, "con_link": 0, "dias_activos_max": None,
                      "idiomas": [], "monedas": [], "fuente": None},
         "avisos": []}

    # 1 · la landing misma (señales secundarias; jamás alcanzan solas para "posta")
    R["landing"] = analizar_landing(args.url)
    if R["landing"] is None:
        R["avisos"].append("la landing no respondió: sin señales de página")

    # 2 · los anuncios que están corriendo (el criterio duro)
    tarjetas = None
    if not ojos.vivo():
        R["avisos"].append("Chrome de trabajo apagado (ojos.py abrir): "
                           "no se pudo mirar la Biblioteca")
    else:
        if args.page_id:
            R["anuncios"]["fuente"] = f"grilla por page_id {args.page_id}"
            tarjetas = leer_grilla(grilla_url(page_id=args.page_id))
        else:
            for q in (host, host.split(".")[0]):
                R["anuncios"]["fuente"] = f"grilla por palabra clave '{q}' (sin page_id)"
                tarjetas = leer_grilla(grilla_url(q=q))
                if tarjetas:
                    break

    destinos = Counter()
    if tarjetas:
        R["anuncios"]["n"] = len(tarjetas)
        dias, idiomas, monedas = [], set(), set()
        for t in tarjetas:
            d = dias_activos(t.get("texto", ""))
            if d is not None:
                dias.append(d)
            idiomas.add(detectar_idioma(t.get("texto", "")))
            monedas.update(detectar_monedas(t.get("texto", "")))
            for ln in t.get("links", []):
                dest = destino_de(ln)
                if dest:
                    destinos[norm_url(dest)] += 1
        R["anuncios"]["con_link"] = sum(destinos.values())
        R["anuncios"]["dias_activos_max"] = max(dias) if dias else None
        R["anuncios"]["idiomas"] = sorted(idiomas - {"??"})
        R["anuncios"]["monedas"] = sorted(monedas)

    # dominios intermedios: si ningún destino pisa el host, seguí la redirección
    if destinos and host not in {h for h, _ in destinos}:
        for (dh, dp), k in list(destinos.most_common(5)):
            final = resolver(f"<URL>")
            fh, fp = norm_url(final)
            if (fh, fp) != (dh, dp):
                destinos[(fh, fp)] += k
    R["destinos"] = [{"url": f"<URL>", "anuncios": k}
                     for (h2, p2), k in destinos.most_common(10)]

    L = R["landing"]

    # 3 · veredicto — solo el destino de los anuncios da posta/placebo
    if destinos:
        exacto = any(h2 == host and p2 == path for (h2, p2) in destinos)
        mismo_dominio = any(h2 == host for (h2, p2) in destinos)
        top = destinos.most_common(1)[0][0]
        if exacto:
            if L and not L["cobra"]:
                R["veredicto"], codigo = "placebo", 1
                R["motivo"] = ("los anuncios llegan acá pero la página no cobra "
                               f"(checkout: {L['checkout'] or 'no'} · precio: "
                               f"{L['precios'] or 'no'}): es un puente, no la posta")
            else:
                R["veredicto"], codigo = "posta", 0
                R["motivo"] = (f"{R['anuncios']['con_link']} link(s) de anuncios "
                               "activos apuntan exactamente a esta URL y la página cobra")
        elif mismo_dominio:
            R["veredicto"], codigo = "placebo", 1
            R["url_posta"] = f"<URL>]}{top[1]}"
            R["motivo"] = ("mismo dominio pero los anuncios corren a OTRA ruta — "
                           f"la que cobra es {R['url_posta']}")
        else:
            R["veredicto"], codigo = "placebo", 1
            R["url_posta"] = f"<URL>]}{top[1]}"
            R["motivo"] = ("los anuncios activos apuntan a otro dominio — "
                           f"la que cobra es {R['url_posta']}")
        # señales que no cierran = aviso, nunca cambian el veredicto duro
        if L and R["anuncios"]["idiomas"] and L["idioma"] != "??" \
                and L["idioma"] not in R["anuncios"]["idiomas"]:
            R["avisos"].append(f"idioma anuncios {R['anuncios']['idiomas']} ≠ "
                               f"landing '{L['idioma']}'")
        if L and R["anuncios"]["monedas"] and L["monedas"] \
                and not set(R["anuncios"]["monedas"]) & set(L["monedas"]) \
                and "$?" not in L["monedas"]:
            R["avisos"].append(f"moneda anuncios {R['anuncios']['monedas']} ≠ "
                               f"landing {L['monedas']}")
    elif L and not L["cobra"]:
        # sin destino conocido, pero el artefacto mismo dice que no puede cobrar
        R["veredicto"], codigo = "placebo", 1
        R["motivo"] = (f"sin checkout ({L['checkout'] or 'ninguno'}) ni precio "
                       f"({L['precios'] or 'ninguno'}): esta página no puede "
                       "recibir dinero, sea o no la oficial")
    else:
        R["veredicto"], codigo = "indeterminado", 2
        if tarjetas is None and not args.page_id:
            R["motivo"] = ("no llegué a los anuncios: falta el page_id "
                           "(ads_library_search del MCP lo da) y la búsqueda "
                           "por palabra clave no devolvió tarjetas")
        elif tarjetas is None:
            R["motivo"] = "no pude leer la grilla de la Biblioteca (Chrome/CDP)"
        elif not tarjetas:
            R["motivo"] = "la Biblioteca no muestra anuncios activos para esa búsqueda"
        else:
            R["motivo"] = (f"hay {R['anuncios']['n']} anuncio(s) pero ninguno "
                           "expuso su link de destino en la grilla")
        # patrón placebo documentado: landing floja para los días que lleva activa
        d = R["anuncios"]["dias_activos_max"]
        if L and d and d >= 30 and (L["palabras"] < 500 or not L["cobra"]):
            R["avisos"].append(f"SOSPECHA: landing floja ({L['palabras']} palabras, "
                               f"cobra: {'sí' if L['cobra'] else 'no'}) para {d} días "
                               "de anuncios activos — patrón placebo")

    # 4 · salida
    if args.como_json:
        R["exit"] = codigo
        print(json.dumps(R, ensure_ascii=False, indent=1))
        return codigo

    print(f"\n  {args.url}")
    if L:
        print(f"  landing · idioma {L['idioma']} · {L['palabras']} palabras · "
              f"precio {', '.join(L['precios'][:3]) or 'NO'} · "
              f"checkout {'sí (' + ', '.join(L['checkout'][:3]) + ')' if L['checkout'] else 'NO'} · "
              f"[{L['origen']}]")
    A = R["anuncios"]
    if A["fuente"]:
        print(f"  anuncios · {A['n']} tarjeta(s) vía {A['fuente']} · "
              f"{A['con_link']} link(s) de destino · "
              f"días activos máx: {A['dias_activos_max'] if A['dias_activos_max'] is not None else '?'}")
    for dst in R["destinos"][:5]:
        print(f"     destino: {dst['url']}  ({dst['anuncios']} anuncio/s)")
    for a in R["avisos"]:
        print(f"  [aviso] {a}")
    marca = {"posta": "[posta]", "placebo": "[placebo]",
             "indeterminado": "[indeterminado]"}[R["veredicto"]]
    print(f"\n  {marca} {R['motivo']}")
    if R["url_posta"]:
        print(f"  URL POSTA → {R['url_posta']}")
    if codigo == 2:
        print("  Indeterminado NO es posta. Siguiente paso: page_id vía "
              "ads_library_search (MCP) o mirar la grilla:")
        print(f"    ojos.py foto --escritorio --max 8 --url '{grilla_url(q=host)}'")
    # confirmar la URL no es confirmar el contenido: falta la capa de arriba
    if codigo != 1:
        top = R["destinos"][0]["url"] if R["destinos"] else None
        print("  Falta la otra mitad — que el CONTENIDO que nos sirven sea el que "
              "recibe el comprador:")
        print(f"    cloaking.py '{args.url}'" + (f" --desde '{top}'" if top else ""))
    print()
    return codigo


if __name__ == "__main__":
    sys.exit(main())
