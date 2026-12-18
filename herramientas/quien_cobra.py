#!/usr/bin/env python3
"""quien_cobra.py — a quién le cae la plata de una oferta ajena.

QUE RESUELVE
  "¿De quién es esta oferta?" no se contesta por WHOIS: desde que Cloudflare
  anonimiza por defecto, el titular del dominio es siempre una pared. Lo que sí
  queda expuesto es la CAPA DE COBRO: el checkout tiene que decirle al navegador
  a qué cuenta cobrar, así que el identificador del vendedor viaja en el HTML.

EL SALTO CONCEPTUAL
  No preguntes "¿quién registró el dominio?". Preguntá "¿a qué cuenta cae la
  plata?", y después buscá esa misma cuenta en el resto de las tiendas de la
  plataforma. Un identificador aislado no identifica a nadie. El mismo
  identificador repetido en DOS tiendas te da la otra tienda del mismo dueño —
  y esa segunda tienda casi siempre tiene marca, píxel y BM conocidos.

LA REGLA QUE ESTA HERRAMIENTA HACE CUMPLIR (piso de ruido)
  Antes de usar un identificador como huella hay que medir en cuántos inquilinos
  de la plataforma aparece. Si está en todos, es ruido de plataforma y no dice
  nada — en un censo real el Clarity ID de la plataforma estaba en todas las
  tiendas. Si está en dos,
  es firma. Por eso el comando `cruzar` nunca te devuelve coincidencias sueltas:
  te devuelve la CARDINALIDAD de cada valor. Es la misma lógica con la que
  cloaker-xray mide el piso de ruido de una página antes de gritar "cloaking".

COMO SE USA
  quien_cobra.py huellas <url>            # identificadores de una sola página
  quien_cobra.py censo <dominio>          # todos los inquilinos de una plataforma (CT logs)
  quien_cobra.py cruzar <url>             # pipeline completo: cadena -> censo -> huellas -> cardinalidad

LIMITES HONESTOS
  Sirve cuando la pasarela pone su identificador del lado del cliente (Stripe,
  Mercado Pago, PayPal, Kiwify, Hotmart). Si el checkout arma la sesión del lado
  del servidor no hay nada que grepear: ahí se cae al píxel de Meta y a la ficha
  pública de la página. Ver la skill /quien-cobra.

ETICA (dura)
  Solo lee lo que el servidor entrega a cualquier visitante. Jamás usa una clave
  anon/pública ajena para consultar su backend, ni enumera su base, ni inicia un
  pago. Sin dependencias: stdlib.
"""

import argparse
import concurrent.futures as cf
import json
import os
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


# ---------------------------------------------------------------- red

def bajar(url, timeout=20):
    """Devuelve el HTML o '' si no se pudo. Nunca explota."""
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               "Accept-Language": "es-AR,es;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.read(3_000_000).decode("utf-8", "ignore")
    except Exception:
        return ""


def dig(tipo, host):
    try:
        out = subprocess.run(["dig", "+short", tipo, host],
                             capture_output=True, text=True, timeout=15).stdout
        return [l.strip().rstrip(".") for l in out.splitlines() if l.strip()]
    except Exception:
        return []


def cadena(host):
    """Sigue los CNAME hasta el final. Devuelve (saltos, plataforma_probable)."""
    saltos, visto = [], set()
    actual = host
    for _ in range(8):
        if actual in visto:
            break
        visto.add(actual)
        cn = [x for x in dig("CNAME", actual) if not re.match(r"^[\d.]+$", x)]
        if not cn:
            break
        saltos.append((actual, cn[0]))
        actual = cn[0]
    plataforma = ""
    if saltos:
        ultimo = saltos[-1][1]
        partes = ultimo.split(".")
        # dominio registrable aproximado: last2, o last3 para .com.ar / .co.uk
        plataforma = ".".join(partes[-3:]) if partes[-2] in ("com", "co", "net", "org") and len(partes) >= 3 \
            else ".".join(partes[-2:])
    return saltos, plataforma


CACHE = os.path.expanduser("~/.cache/quien-cobra")


def censo(dominio, timeout=60, usar_cache=True):
    """Hostnames vistos en Certificate Transparency para *.dominio.

    crt.sh corta por rate-limit sin avisar y devuelve vacío. Un censo vacío NO
    es "no hay inquilinos": es "no pude ver". Por eso cacheamos en disco y, si
    la consulta falla, se recupera el último censo bueno en vez de seguir con
    una población de cero (que produciría un falso negativo con cara de
    conclusión).
    """
    os.makedirs(CACHE, exist_ok=True)
    ruta = os.path.join(CACHE, dominio.replace("/", "_") + ".txt")

    hosts = set()
    for q in (f"%25.{dominio}", dominio):
        url = f"<URL>"
        for intento in range(4):          # backoff: crt.sh tira 502/vacío bajo carga
            cuerpo = bajar(url, timeout=timeout)
            if cuerpo.strip().startswith("["):
                try:
                    for fila in json.loads(cuerpo):
                        for n in fila.get("name_value", "").split("\n"):
                            n = n.strip().lower()
                            if n.endswith(dominio) and "*" not in n:
                                hosts.add(n)
                except Exception:
                    pass
                break
            time.sleep(2 * (intento + 1))

    if hosts:
        with open(ruta, "w") as f:
            f.write("\n".join(sorted(hosts)))
        return sorted(hosts), "crt.sh"

    if usar_cache and os.path.exists(ruta):
        with open(ruta) as f:
            previos = [l.strip() for l in f if l.strip()]
        if previos:
            return previos, f"CACHE {ruta} (crt.sh no respondió)"

    return [], "FALLO"


# ---------------------------------------------------------------- huellas

PATRONES = {
    # pasarelas — lo que identifica al VENDEDOR
    "stripe_cuenta_conectada": r"acct_[A-Za-z0-9]{8,}",
    "stripe_clave_plataforma": r"pk_live_[A-Za-z0-9]{20,}",
    "mercadopago_public_key": r"APP_USR-[A-Za-z0-9-]{20,}",
    "mercadopago_collector": r"collector_id[\"'\s:=]+(\d{6,})",
    "paypal_client_id": r"paypal\.com/sdk/js\?client-id=([A-Za-z0-9_-]{20,})",
    "hotmart": r"(?:pay\.)?hotmart\.com/([A-Za-z0-9]{5,})",
    "kiwify": r"pay\.kiwify\.com(?:\.br)?/([A-Za-z0-9]{4,})",
    "whop": r"whop\.com/([A-Za-z0-9-]{3,})",
    # tracking — identifica al OPERADOR (ojo: puede ser de la plataforma)
    "meta_pixel": r"(?:fbq\(\s*['\"]init['\"]\s*,\s*['\"]?|pixelId\s*=\s*[\"']|facebook\.com/tr\?id=)(\d{12,})",
    "clarity": r"(?:clarity\.ms/tag/|clarityId\s*=\s*[\"'])([a-z0-9]{8,})",
    "ga4": r"\b(G-[A-Z0-9]{8,})\b",
    "google_ads": r"\b(AW-\d{9,})\b",
    "gtm": r"\b(GTM-[A-Z0-9]{5,})\b",
    "tiktok_pixel": r"ttq\.load\(\s*['\"]([A-Z0-9]{15,})",
    # infraestructura — identifica al TENANT dentro de la plataforma
    "store_id": r"store_id[\"'\s:=]+[\"']?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})",
    "supabase_proyecto": r"<URL>]{15,})\.supabase\.co",
}


def huellas(html):
    """Extrae identificadores. Devuelve {clave: set(valores)}."""
    fuera = defaultdict(set)
    if not html:
        return fuera
    for nombre, patron in PATRONES.items():
        for m in re.finditer(patron, html):
            fuera[nombre].add(m.group(1) if m.groups() else m.group(0))
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    if t:
        fuera["titulo"].add(re.sub(r"\s+", " ", t.group(1)).strip()[:80])
    return fuera


def es_tienda_real(html):
    return bool(html) and len(html) > 3000 and "Tienda no encontrada" not in html


# ---------------------------------------------------------------- salida

def imprimir_huellas(h, sangria=""):
    if not h:
        print(sangria + "(nada)")
        return
    for k in sorted(h):
        for v in sorted(h[k]):
            print(f"{sangria}{k:<28} {v}")


def cmd_huellas(args):
    html = bajar(args.url)
    if not html:
        sys.exit(f"No se pudo bajar {args.url}")
    print(f"# {args.url}  ({len(html)} bytes)\n")
    imprimir_huellas(huellas(html), "  ")


def cmd_censo(args):
    hs, fuente = censo(args.dominio)
    for h in hs:
        print(h)
    print(f"\nTOTAL: {len(hs)}  (fuente: {fuente})", file=sys.stderr)
    if not hs:
        sys.exit("CENSO VACIO — crt.sh no respondió. NO concluyas nada con esto.")


def cmd_cruzar(args):
    url = args.url if "://" in args.url else "https://" + args.url
    host = re.sub(r"^https?://", "", url).split("/")[0]

    print("=" * 72)
    print(f"OBJETIVO: {host}")
    print("=" * 72)

    saltos, plataforma = cadena(host)
    if saltos:
        for a, b in saltos:
            print(f"  CNAME  {a}  ->  {b}")
    else:
        print("  (sin CNAME: dominio propio o A directo)")
    plataforma = args.plataforma or plataforma
    if not plataforma:
        sys.exit("\nNo hay plataforma que censar. Pasala a mano con --plataforma.")
    print(f"\nPLATAFORMA: {plataforma}")

    objetivo = defaultdict(set)
    for ruta in args.rutas.split(","):
        objetivo_html = bajar(url.rstrip("/") + ruta)
        for k, v in huellas(objetivo_html).items():
            objetivo[k] |= v
    print("\n--- huellas del objetivo ---")
    imprimir_huellas(objetivo, "  ")

    print(f"\n--- censo de {plataforma} (Certificate Transparency) ---")
    if args.censo_archivo:
        with open(args.censo_archivo) as f:
            crudo = [l.strip() for l in f if l.strip()]
        fuente = args.censo_archivo
    else:
        crudo, fuente = censo(plataforma)
    hosts = [h for h in crudo
             if not re.match(r"^(www|api|checkout|email|mail|cdn|static|app|admin)$", h.split(".")[0])]
    if args.max:
        hosts = hosts[:args.max]
    print(f"  {len(hosts)} inquilinos a revisar   (fuente: {fuente})")

    # GUARDA DURA: sin población no hay cardinalidad, y sin cardinalidad no hay
    # atribución. Antes esto seguía de largo e imprimía "solo objetivo" para
    # todo — un falso negativo con cara de conclusión. Nunca más.
    if len(hosts) < 5:
        sys.exit(
            "\n*** ABORTADO: censo insuficiente ***\n"
            f"  Solo {len(hosts)} inquilinos. crt.sh corta por rate-limit sin avisar.\n"
            "  NO se puede medir el piso de ruido, así que NO se puede atribuir nada.\n"
            "  Esperá un par de minutos y reintentá, o pasá el padrón a mano:\n"
            f"    quien_cobra.py censo {plataforma} > /tmp/censo.txt\n"
            f"    quien_cobra.py cruzar {args.url} --censo-archivo /tmp/censo.txt\n"
        )

    poblacion = {}

    def uno(h):
        for ruta in args.rutas.split(","):
            html = bajar(f"<URL>", timeout=18)
            if es_tienda_real(html):
                return h, huellas(html)
        return h, None

    with cf.ThreadPoolExecutor(max_workers=args.hilos) as ex:
        for h, hu in ex.map(uno, hosts):
            if hu:
                poblacion[h] = hu
    print(f"  {len(poblacion)} con checkout vivo\n")

    if len(poblacion) < 5:
        sys.exit("*** ABORTADO: menos de 5 tiendas vivas. Población insuficiente "
                 "para medir ruido; cualquier 'firma' sería casualidad. ***")

    # ---- cardinalidad: la regla del piso de ruido, hecha cumplir
    print("=" * 72)
    print("CARDINALIDAD — cuántas tiendas AJENAS comparten cada huella")
    print("  0     = único del objetivo: todavía no discrimina")
    print("  1-3   = FIRMA: mismo dueño. La respuesta está en esas tiendas")
    print("  muchas= ruido de plataforma: descartala y ni la menciones")
    print("=" * 72)
    for clave in sorted(objetivo):
        if clave == "titulo":
            continue
        for valor in sorted(objetivo[clave]):
            # OJO: el objetivo casi nunca está en la población (vive en su propio
            # dominio, no en un subdominio de la plataforma). Así que n cuenta
            # tiendas AJENAS que comparten el valor: n=1 ya es firma, no ruido.
            comparten = [h for h, hu in poblacion.items() if valor in hu.get(clave, set())]
            n = len(comparten)
            umbral = max(3, len(poblacion) // 20)
            if n == 0:
                etiqueta = "único del objetivo — no discrimina todavía"
            elif n <= umbral:
                etiqueta = ">>> FIRMA: mismo dueño <<<"
            else:
                etiqueta = "ruido de plataforma — descartar"
            print(f"\n  {clave} = {valor}")
            print(f"    lo comparten {n} de {len(poblacion)} tiendas   [{etiqueta}]")
            if 0 < n <= 8:
                for h in comparten:
                    ti = next(iter(poblacion[h].get("titulo", {""})))
                    print(f"      - {h:<45} {ti}")

    print("\n" + "=" * 72)
    print("SIGUIENTE PASO (no lo hace esta herramienta)")
    print("  1. Tomá el píxel de las tiendas marcadas FIRMA y pasalo por")
    print("     ads_get_dataset_details -> te da el business_id dueño.")
    print("  2. Si ese business es uno al que ya tenés acceso, cerrado.")
    print("  3. Ficha pública de la página de FB (mail/dirección declarados):")
    print("     ojos.py ver --url <pagina> ; ojos.py pestanias ; ojos.py ver --buscar <titulo>")
    print("=" * 72)


def main():
    p = argparse.ArgumentParser(description="A quién le cae la plata de una oferta ajena.")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("huellas", help="identificadores de una sola URL")
    a.add_argument("url")
    a.set_defaults(func=cmd_huellas)

    b = sub.add_parser("censo", help="inquilinos de una plataforma via CT logs")
    b.add_argument("dominio")
    b.set_defaults(func=cmd_censo)

    c = sub.add_parser("cruzar", help="pipeline completo con cardinalidad")
    c.add_argument("url")
    c.add_argument("--plataforma", default="", help="forzar el dominio de la plataforma")
    c.add_argument("--rutas", default="/checkout,/", help="rutas a mirar (coma)")
    c.add_argument("--hilos", type=int, default=10)
    c.add_argument("--max", type=int, default=0, help="límite de inquilinos (0 = todos)")
    c.add_argument("--censo-archivo", default="", dest="censo_archivo",
                   help="padrón ya calculado (una línea por host), por si crt.sh corta")
    c.set_defaults(func=cmd_cruzar)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
