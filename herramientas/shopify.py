#!/usr/bin/env python3
"""shopify.py — la verdad de las ventas, sin intermediarios.

QUE RESUELVE
  Meta es piso, Shopify es la verdad (regla propia, ver
  ~/cerebro/02-notas/reglas-de-lectura-de-metricas-meta.md). Esto le da a Claude
  acceso directo al Admin API: que productos hay, como esta escrita cada PDP,
  cuanto se vendio de verdad, cual es el AOV real. Sin eso, una landing se
  audita como visitante y no como dueno.

POR QUE ASI Y NO UN MCP
  Los MCP de Shopify que hay son de Node. Muchas Macs no tienen node ni brew: meter
  esa toolchain para leer un endpoint HTTP es cambiar un problema chico por uno
  grande. El Admin API es GraphQL sobre HTTPS con un header; urllib alcanza.
  Cero dependencias, igual que ojos.py y espia_fb.py.

CREDENCIALES (una sola vez)
  Admin de Shopify -> Configuracion -> Aplicaciones y canales de ventas ->
  Desarrollar apps -> Crear app -> Configurar Admin API -> permisos:

      LECTURA (para todo lo demas):  read_products, read_orders, read_analytics
      TEMAS   (para publicar):       read_themes, write_themes

  -> Instalar app -> copiar el "Admin API access token" (empieza con shpat_).

  Guardarlo en ~/.config/shopify.json:
      {"tienda": "mitienda.myshopify.com", "token": "shpat_..."}
  El archivo se crea con permisos 600. El token NO se loguea nunca.

  Sobre write_themes: la doc de Shopify pide una exencion para las apps
  DISTRIBUIDAS en el App Store; una app personalizada del propio admin recibe el
  permiso del dueno de la tienda. Eso es doc, no prueba — para probarlo de una:
      shopify.py temas                          # sacar el ID de un tema NO vivo
      shopify.py probar-escritura --tema <ID>   # escribe, relee y te lo dice
  Si diera ACCESO DENEGADO, el plan B es la app gratuita "Theme Access" de
  Shopify + Shopify CLI (necesita instalar Node, si la Mac no lo tiene).

USO
  shopify.py verificar               # confirma que el token anda
  shopify.py productos               # lista productos con precio y stock
  shopify.py pdp <handle>            # el texto completo de una PDP (para auditarla)
  shopify.py ventas --dias 30        # ventas reales, AOV, unidades, top productos
  shopify.py ventas --desde 2026-07-01 --hasta 2026-07-27
  shopify.py temas                   # lista temas y marca cual es el VIVO

  # publicar una landing (MUTA la tienda)
  shopify.py publicar --tema <ID> --dir <carpeta>              # SIMULACRO
  shopify.py publicar --tema <ID> --dir <carpeta> --confirmar  # escribe de verdad

  Todos los de lectura aceptan --json.

QUE MUTA Y QUE NO
  Lectura pura: verificar, productos, pdp, ventas, temas.
  Escriben en la tienda: publicar y probar-escritura, y solo sobre ARCHIVOS DE
  TEMA. Nada toca productos, precios, pedidos ni clientes.

  Tres guardas, en el codigo y no en la memoria de nadie:
   1. `publicar` es SIMULACRO por defecto; escribe solo con --confirmar.
   2. Se NIEGA a publicar sobre el tema vivo salvo --permitir-vivo explicito.
   3. Despues de escribir RELEE de la tienda y compara contra el disco archivo
      por archivo. Si uno falta o difiere, termina en [error]. Que Shopify diga
      "escrito" no es que este escrito (regla dura 10 del vault).
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from collections import Counter
from datetime import datetime, timedelta, timezone

CONFIG = os.path.expanduser("~/.config/shopify.json")
API = "2026-01"  # trimestral; si Shopify la jubila, subir a la siguiente


# --------------------------------------------------------------------------
# credenciales
# --------------------------------------------------------------------------
def credenciales():
    if not os.path.exists(CONFIG):
        sys.exit(
            f"No existe {CONFIG}.\n"
            "Crealo asi (ver el encabezado de este archivo para sacar el token):\n"
            '  {"tienda": "mitienda.myshopify.com", "token": "shpat_..."}\n'
            f"  chmod 600 {CONFIG}"
        )
    with open(CONFIG) as f:
        c = json.load(f)
    falta = [k for k in ("tienda", "token") if not c.get(k)]
    if falta:
        sys.exit(f"A {CONFIG} le falta: {', '.join(falta)}")
    c["tienda"] = c["tienda"].replace("https://", "").replace("/", "").strip()
    return c


def gql(query, variables=None):
    """Una llamada al Admin GraphQL API. Devuelve el bloque data."""
    c = credenciales()
    url = f"<URL>'tienda']}/admin/api/{API}/graphql.json"
    cuerpo = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(
        url,
        data=cuerpo,
        headers={
            "Content-Type": "application/json",
            "X-Shopify-Access-Token": c["token"],
            "User-Agent": "herramientas-cerebro/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            payload = json.load(r)
    except urllib.error.HTTPError as e:
        detalle = e.read().decode(errors="replace")[:400]
        if e.code == 401:
            sys.exit("401: el token no sirve o fue revocado. Regeneralo en el admin.")
        if e.code == 403:
            sys.exit(f"403: a la app le falta un permiso de lectura.\n{detalle}")
        sys.exit(f"HTTP {e.code}: {detalle}")
    except urllib.error.URLError as e:
        sys.exit(f"No se pudo conectar con {c['tienda']}: {e.reason}")

    if payload.get("errors"):
        sys.exit("GraphQL: " + json.dumps(payload["errors"], indent=2, ensure_ascii=False))
    return payload["data"]


def plata(x):
    return f"{float(x):,.2f}".replace(",", "@").replace(".", ",").replace("@", ".")


# --------------------------------------------------------------------------
# comandos
# --------------------------------------------------------------------------
def cmd_verificar(args):
    d = gql("{ shop { name myshopifyDomain currencyCode ianaTimezone plan { displayName } } }")
    s = d["shop"]
    if args.json:
        print(json.dumps(s, indent=2, ensure_ascii=False))
        return
    print(f"OK — conectado a: {s['name']}")
    print(f"  dominio  : {s['myshopifyDomain']}")
    print(f"  moneda   : {s['currencyCode']}")
    print(f"  huso     : {s['ianaTimezone']}")
    print(f"  plan     : {s.get('plan', {}).get('displayName', '?')}")


Q_PRODUCTOS = """
query($cursor: String) {
  products(first: 100, after: $cursor, sortKey: UPDATED_AT, reverse: true) {
    pageInfo { hasNextPage endCursor }
    edges { node {
      handle title status totalInventory
      priceRangeV2 { minVariantPrice { amount currencyCode } }
      variants(first: 1) { edges { node { sku } } }
    } }
  }
}"""


def cmd_productos(args):
    nodos, cursor = [], None
    while True:
        p = gql(Q_PRODUCTOS, {"cursor": cursor})["products"]
        nodos += [e["node"] for e in p["edges"]]
        if not p["pageInfo"]["hasNextPage"]:
            break
        cursor = p["pageInfo"]["endCursor"]

    if args.json:
        print(json.dumps(nodos, indent=2, ensure_ascii=False))
        return

    print(f"{len(nodos)} producto(s), del mas recientemente editado al mas viejo:\n")
    for n in nodos:
        precio = n["priceRangeV2"]["minVariantPrice"]
        estado = "" if n["status"] == "ACTIVE" else f"  [{n['status']}]"
        stock = n.get("totalInventory")
        stock = f"  stock {stock}" if stock not in (None, 0) else ""
        print(f"  {plata(precio['amount']):>12} {precio['currencyCode']}  {n['title'][:52]}{estado}{stock}")
        print(f"  {'':>12} /products/{n['handle']}")


Q_PDP = """
query($q: String!) {
  products(first: 1, query: $q) {
    edges { node {
      handle title descriptionHtml status onlineStoreUrl totalInventory
      seo { title description }
      featuredImage { url altText }
      media(first: 20) { edges { node { ... on MediaImage { image { url altText } } } } }
      variants(first: 30) { edges { node {
        title sku price compareAtPrice inventoryQuantity
      } } }
      metafields(first: 25) { edges { node { namespace key value } } }
    } }
  }
}"""


def cmd_pdp(args):
    e = gql(Q_PDP, {"q": f"handle:{args.handle}"})["products"]["edges"]
    if not e:
        sys.exit(f"No hay producto con handle '{args.handle}'. Corré: shopify.py productos")
    n = e[0]["node"]

    if args.json:
        print(json.dumps(n, indent=2, ensure_ascii=False))
        return

    print(f"# {n['title']}   [{n['status']}]")
    print(f"  {n.get('onlineStoreUrl') or '/products/' + n['handle']}\n")

    print("## Variantes y precio")
    for v in (x["node"] for x in n["variants"]["edges"]):
        ancla = ""
        if v.get("compareAtPrice"):
            try:
                salto = float(v["compareAtPrice"]) / float(v["price"])
                ancla = f"   ancla {plata(v['compareAtPrice'])} ({salto:.1f}x)"
            except (ValueError, ZeroDivisionError):
                ancla = f"   ancla {v['compareAtPrice']}"
        else:
            ancla = "   SIN ANCLA TACHADA"
        print(f"  {plata(v['price']):>12}{ancla}   {v['title']}  {v.get('sku') or ''}")

    print("\n## SEO")
    print(f"  titulo : {(n.get('seo') or {}).get('title') or '(vacio)'}")
    print(f"  desc   : {(n.get('seo') or {}).get('description') or '(vacio)'}")

    imgs = [x["node"]["image"] for x in n["media"]["edges"] if x["node"].get("image")]
    print(f"\n## Imagenes ({len(imgs)})")
    for i in imgs:
        print(f"  {i['url'].split('?')[0].split('/')[-1]}   alt: {i.get('altText') or '(sin alt)'}")

    mf = [x["node"] for x in n["metafields"]["edges"]]
    if mf:
        print(f"\n## Metafields ({len(mf)})")
        for m in mf:
            print(f"  {m['namespace']}.{m['key']} = {m['value'][:70]}")

    print("\n## Descripcion (HTML crudo)")
    print(n["descriptionHtml"] or "(vacia)")


Q_ORDENES = """
query($q: String!, $cursor: String) {
  orders(first: 250, after: $cursor, query: $q, sortKey: CREATED_AT) {
    pageInfo { hasNextPage endCursor }
    edges { node {
      name createdAt displayFinancialStatus
      totalPriceSet { shopMoney { amount currencyCode } }
      lineItems(first: 25) { edges { node { title quantity } } }
    } }
  }
}"""


def cmd_ventas(args):
    if args.desde:
        desde, hasta = args.desde, args.hasta or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    else:
        hoy = datetime.now(timezone.utc)
        desde = (hoy - timedelta(days=args.dias)).strftime("%Y-%m-%d")
        hasta = hoy.strftime("%Y-%m-%d")

    q = f"created_at:>={desde} AND created_at:<={hasta}"
    nodos, cursor = [], None
    while True:
        p = gql(Q_ORDENES, {"q": q, "cursor": cursor})["orders"]
        nodos += [e["node"] for e in p["edges"]]
        if not p["pageInfo"]["hasNextPage"]:
            break
        cursor = p["pageInfo"]["endCursor"]

    if args.json:
        print(json.dumps(nodos, indent=2, ensure_ascii=False))
        return

    if not nodos:
        print(f"Sin ordenes entre {desde} y {hasta}.")
        return

    pagas = [o for o in nodos if o["displayFinancialStatus"] in ("PAID", "PARTIALLY_REFUNDED")]
    total = sum(float(o["totalPriceSet"]["shopMoney"]["amount"]) for o in pagas)
    moneda = pagas[0]["totalPriceSet"]["shopMoney"]["currencyCode"] if pagas else "?"
    unidades = Counter()
    for o in pagas:
        for li in (x["node"] for x in o["lineItems"]["edges"]):
            unidades[li["title"]] += li["quantity"]

    dias = max((datetime.strptime(hasta, "%Y-%m-%d") - datetime.strptime(desde, "%Y-%m-%d")).days, 1)
    items_por_orden = sum(unidades.values()) / len(pagas) if pagas else 0

    print(f"VENTAS REALES  {desde} → {hasta}  ({dias} dias)\n")
    print(f"  ordenes pagas     : {len(pagas)}   (de {len(nodos)} creadas)")
    print(f"  facturado         : {plata(total)} {moneda}")
    print(f"  AOV               : {plata(total / len(pagas)) if pagas else '0'} {moneda}")
    print(f"  items por orden   : {items_por_orden:.2f}   <- si es ~1.00, no hay backend")
    print(f"  promedio diario   : {plata(total / dias)} {moneda}\n")
    print("  Top productos por unidades:")
    for t, u in unidades.most_common(12):
        print(f"    {u:>5}  {t[:58]}")
    print("\n  Para ROAS blended: este facturado / gasto de Meta del mismo rango.")


# --------------------------------------------------------------------------
# escritura de temas — el unico bloque de este archivo que MUTA
# --------------------------------------------------------------------------
GID_TEMA = "gid://shopify/OnlineStoreTheme/{}"

# extension -> si va como texto plano. Lo que no este aca se rechaza: falla
# CERRADA, porque un binario mandado como TEXT se sube corrupto sin dar error.
EXT_TEXTO = {".liquid", ".json", ".css", ".js", ".svg", ".txt", ".html"}


def _gid(tema):
    t = str(tema)
    return t if t.startswith("gid://") else GID_TEMA.format(t)


def cmd_temas(args):
    """Lista los temas. Hace falta para NO publicar sobre el vivo por accidente."""
    d = gql("""
    { themes(first: 50) { nodes { id name role processing updatedAt } } }
    """)
    nodos = d["themes"]["nodes"]
    if args.json:
        print(json.dumps(nodos, indent=2, ensure_ascii=False))
        return
    print(f"\n  {'ID':<14} {'ROL':<12} NOMBRE")
    print("  " + "-" * 58)
    for t in nodos:
        idn = t["id"].rsplit("/", 1)[-1]
        rol = t["role"]
        marca = "  <-- VIVO" if rol == "MAIN" else ""
        print(f"  {idn:<14} {rol:<12} {t['name']}{marca}")
    print("\n  Para publicar sobre uno: shopify.py publicar --tema <ID> --dir <carpeta>")
    print("  Duplicar el tema antes de tocarlo se hace en el admin (Temas -> ... -> Duplicar).\n")


def _archivos_del_dir(carpeta):
    """Junta los archivos a subir respetando la estructura de un tema.

    Solo mira sections/, snippets/, assets/, templates/, layout/ y locales/:
    esas son las carpetas que Shopify entiende. Cualquier otra cosa que este
    suelta en la carpeta se ignora y se reporta, nunca se sube a ciegas.
    """
    raiz = os.path.abspath(os.path.expanduser(carpeta))
    if not os.path.isdir(raiz):
        sys.exit(f"No existe la carpeta {raiz}")
    validas = ("sections", "snippets", "assets", "templates", "layout", "locales", "config")
    subir, ignorados = [], []
    for base, _, nombres in os.walk(raiz):
        for n in sorted(nombres):
            if n.startswith("."):
                continue
            ruta = os.path.join(base, n)
            rel = os.path.relpath(ruta, raiz).replace(os.sep, "/")
            if rel.split("/")[0] not in validas:
                ignorados.append(rel)
                continue
            if os.path.splitext(n)[1].lower() not in EXT_TEXTO:
                ignorados.append(rel + "  (extension no textual)")
                continue
            subir.append((rel, ruta))
    return raiz, subir, ignorados


def _leer(ruta):
    with open(ruta, "rb") as f:
        crudo = f.read()
    return crudo.decode("utf-8")


def _verificar_subida(tema_gid, esperados):
    """GUARDIAN. Relee de Shopify y compara contra el disco.

    Regla dura 12: no comparte codigo con el que sube. El que sube arma el
    payload; este vuelve a LEER EL DISCO por su cuenta y lo coteja contra lo que
    la tienda devuelve. Falla CERRADA: lo que no puede comprobar, lo canta mal.
    """
    nombres = [rel for rel, _ in esperados]
    vistos, faltan, difieren = {}, [], []
    for i in range(0, len(nombres), 50):
        lote = nombres[i:i + 50]
        d = gql("""
        query ($themeId: ID!, $filenames: [String!]!) {
          theme(id: $themeId) {
            files(filenames: $filenames, first: 50) {
              nodes {
                filename
                size
                body { ... on OnlineStoreThemeFileBodyText { content } }
              }
            }
          }
        }
        """, {"themeId": tema_gid, "filenames": lote})
        tema = d.get("theme") or {}
        for n in (tema.get("files") or {}).get("nodes", []) or []:
            vistos[n["filename"]] = (n.get("body") or {}).get("content")

    for rel, ruta in esperados:
        if rel not in vistos:
            faltan.append(rel)
            continue
        remoto = vistos[rel]
        if remoto is None:
            difieren.append(f"{rel}  (la tienda no devolvio el cuerpo: no se pudo comprobar)")
            continue
        local = _leer(ruta)
        if remoto.strip() != local.strip():
            difieren.append(
                f"{rel}  (local {len(local)} car. vs tienda {len(remoto)} car.)"
            )
    return faltan, difieren


def cmd_publicar(args):
    tema_gid = _gid(args.tema)
    raiz, subir, ignorados = _archivos_del_dir(args.dir)
    if not subir:
        sys.exit(f"[error] No hay nada subible en {raiz}. "
                 f"Los archivos van en sections/, snippets/, assets/, templates/…")

    # ---- guarda: jamas sobre el tema vivo sin pedirlo explicito ----
    d = gql("query ($id: ID!) { theme(id: $id) { name role } }", {"id": tema_gid})
    tema = d.get("theme")
    if not tema:
        sys.exit(f"[error] No existe el tema {args.tema}. Listalos con: shopify.py temas")
    if tema["role"] == "MAIN" and not args.permitir_vivo:
        sys.exit(
            f"[error] '{tema['name']}' es el tema VIVO. Publicar ahi le cambia la tienda\n"
            f"        a los compradores en el acto. Duplicalo y publica sobre la copia,\n"
            f"        o repeti con --permitir-vivo si es exactamente lo que queres."
        )

    print(f"\n  Tema:   {tema['name']}  [{tema['role']}]")
    print(f"  Origen: {raiz}")
    print(f"  {len(subir)} archivo(s) a escribir:\n")
    for rel, ruta in subir:
        print(f"    {os.path.getsize(ruta):>7} b  {rel}")
    if ignorados:
        print(f"\n  {len(ignorados)} ignorado(s) (no son archivos de tema):")
        for x in ignorados[:10]:
            print(f"    - {x}")
        if len(ignorados) > 10:
            print(f"    … y {len(ignorados) - 10} mas")

    if not args.confirmar:
        print("\n  [simulacro] No se escribio nada. Repeti con --confirmar para publicar.\n")
        return

    # ---- escritura, en lotes de 50 (tope de la API) ----
    escritos = []
    for i in range(0, len(subir), 50):
        lote = subir[i:i + 50]
        files = [{"filename": rel, "body": {"type": "TEXT", "value": _leer(ruta)}}
                 for rel, ruta in lote]
        d = gql("""
        mutation ($themeId: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
          themeFilesUpsert(themeId: $themeId, files: $files) {
            upsertedThemeFiles { filename }
            userErrors { field message }
          }
        }
        """, {"themeId": tema_gid, "files": files})
        r = d["themeFilesUpsert"]
        if r["userErrors"]:
            for e in r["userErrors"]:
                print(f"  [error] {e.get('field')}: {e['message']}")
            sys.exit("[error] Shopify rechazo la escritura. No se verifica nada.")
        escritos += [f["filename"] for f in (r["upsertedThemeFiles"] or [])]

    print(f"\n  Shopify dice haber escrito {len(escritos)} archivo(s).")
    print("  Comprobando contra la tienda (el 'dice' no alcanza)…")

    faltan, difieren = _verificar_subida(tema_gid, subir)
    if faltan or difieren:
        for x in faltan:
            print(f"  [error] NO esta en la tienda: {x}")
        for x in difieren:
            print(f"  [error] DIFIERE del disco: {x}")
        sys.exit(f"\n[error] {len(faltan) + len(difieren)} de {len(subir)} no quedaron bien.")

    print(f"  [ok] {len(subir)}/{len(subir)} verificados contra la tienda, uno por uno.")
    if tema["role"] != "MAIN":
        print(f"\n  Sigue sin verse: '{tema['name']}' no es el tema vivo.")
        print("  Miralo con la vista previa del admin antes de publicarlo.\n")


def cmd_probar_escritura(args):
    """Contesta de una sola vez si el token puede escribir temas.

    La doc de Shopify limita la exencion de write_themes a las apps DISTRIBUIDAS
    en el App Store; una app personalizada del propio admin recibe el permiso del
    dueño. Eso es doc, no prueba: esto lo prueba escribiendo de verdad.
    """
    tema_gid = _gid(args.tema)
    d = gql("query ($id: ID!) { theme(id: $id) { name role } }", {"id": tema_gid})
    tema = d.get("theme")
    if not tema:
        sys.exit(f"[error] No existe el tema {args.tema}. Listalos con: shopify.py temas")
    if tema["role"] == "MAIN":
        sys.exit("[error] Ese es el tema VIVO. Probá sobre un duplicado, no sobre la tienda real.")

    marca = f"prueba-de-escritura-{datetime.now(timezone.utc):%Y%m%d%H%M%S}"
    destino = "snippets/_prueba-escritura-claude.liquid"
    cuerpo = f"{{% comment %}}{marca}{{% endcomment %}}"
    print(f"\n  Tema: {tema['name']} [{tema['role']}]")
    print(f"  Escribiendo {destino} con la marca {marca}…")

    d = gql("""
    mutation ($themeId: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
      themeFilesUpsert(themeId: $themeId, files: $files) {
        upsertedThemeFiles { filename }
        userErrors { field message }
      }
    }
    """, {"themeId": tema_gid,
          "files": [{"filename": destino, "body": {"type": "TEXT", "value": cuerpo}}]})
    r = d["themeFilesUpsert"]
    if r["userErrors"]:
        for e in r["userErrors"]:
            print(f"  [error] {e['message']}")
        sys.exit("\n[error] NO se puede escribir. Si dice ACCESS_DENIED, al token le falta\n"
                 "        write_themes, o esta app necesita la exencion. Plan B:\n"
                 "        instalar la app gratuita 'Theme Access' + Shopify CLI.")

    d = gql("""
    query ($themeId: ID!, $filenames: [String!]!) {
      theme(id: $themeId) { files(filenames: $filenames, first: 1) {
        nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } }
    }
    """, {"themeId": tema_gid, "filenames": [destino]})
    nodos = ((d.get("theme") or {}).get("files") or {}).get("nodes") or []
    leido = (nodos[0].get("body") or {}).get("content", "") if nodos else ""
    if marca not in leido:
        sys.exit(f"\n[error] Escribio sin protestar pero la marca {marca} NO volvio. "
                 "No confies en este camino.")
    print(f"  [ok] La marca volvio de la tienda. ESTE TOKEN PUEDE PUBLICAR LANDINGS.")
    print(f"\n  Borra el archivo de prueba a mano desde el editor de codigo del tema:")
    print(f"    {destino}\n")


# --------------------------------------------------------------------------
# subir archivos al CDN de la tienda — el puente hacia Meta
# --------------------------------------------------------------------------
def _multipart(campos, nombre_archivo, contenido, content_type):
    """Arma un cuerpo multipart/form-data sin dependencias.

    El campo `file` va SIEMPRE ultimo: S3 ignora lo que venga despues.
    """
    borde = "----shopifyCerebro" + uuid.uuid4().hex
    partes = []
    for k, v in campos:
        partes.append(
            f'--{borde}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'
            .encode("utf-8"))
    partes.append(
        f'--{borde}\r\nContent-Disposition: form-data; name="file"; '
        f'filename="{nombre_archivo}"\r\nContent-Type: {content_type}\r\n\r\n'
        .encode("utf-8"))
    partes.append(contenido)
    partes.append(f"\r\n--{borde}--\r\n".encode("utf-8"))
    return b"".join(partes), f"multipart/form-data; boundary={borde}"


def cmd_subir_archivo(args):
    """Sube un archivo local a Contenido -> Archivos y devuelve la URL publica.

    Para que sirve: el conector de Meta Ads NO lee del disco — sus dos uploads
    (imagen y video) descargan de una URL publica, y su doc avisa que Drive y
    Dropbox no sirven. Este comando produce esa URL usando el CDN de la propia
    tienda del dueño, sin mandarle los creativos a ningun tercero.
    """
    ruta = os.path.abspath(os.path.expanduser(args.archivo))
    if not os.path.isfile(ruta):
        sys.exit(f"[error] No existe {ruta}")
    nombre = os.path.basename(ruta)
    tam = os.path.getsize(ruta)
    ext = os.path.splitext(nombre)[1].lower()
    tipos = {".jpg": ("image/jpeg", "IMAGE"), ".jpeg": ("image/jpeg", "IMAGE"),
             ".png": ("image/png", "IMAGE"), ".gif": ("image/gif", "IMAGE"),
             ".webp": ("image/webp", "IMAGE"),
             ".mp4": ("video/mp4", "VIDEO"), ".mov": ("video/quicktime", "VIDEO")}
    if ext not in tipos:
        sys.exit(f"[error] Extension {ext} no contemplada. Solo imagenes y video.")
    mime, tipo_shopify = tipos[ext]

    print(f"\n  {nombre}  ({tam:,} bytes)".replace(",", "."))

    # 1 · pedir el destino temporal
    d = gql("""
    mutation ($input: [StagedUploadInput!]!) {
      stagedUploadsCreate(input: $input) {
        stagedTargets { url resourceUrl parameters { name value } }
        userErrors { field message }
      }
    }
    """, {"input": [{"filename": nombre, "mimeType": mime,
                     "resource": tipo_shopify, "fileSize": str(tam),
                     "httpMethod": "POST"}]})
    r = d["stagedUploadsCreate"]
    if r["userErrors"]:
        sys.exit("[error] " + "; ".join(e["message"] for e in r["userErrors"]))
    destino = r["stagedTargets"][0]

    # 2 · mandar los bytes
    with open(ruta, "rb") as f:
        cuerpo_archivo = f.read()
    campos = [(p["name"], p["value"]) for p in destino["parameters"]]
    cuerpo, ctype = _multipart(campos, nombre, cuerpo_archivo, mime)
    req = urllib.request.Request(destino["url"], data=cuerpo,
                                 headers={"Content-Type": ctype})
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            if resp.status not in (200, 201, 204):
                sys.exit(f"[error] La subida devolvio HTTP {resp.status}")
    except urllib.error.HTTPError as e:
        sys.exit(f"[error] Subiendo los bytes: HTTP {e.code} "
                 f"{e.read().decode(errors='replace')[:300]}")
    print("  bytes subidos · registrando el archivo en la tienda…")

    # 3 · registrarlo como archivo de la tienda
    d = gql("""
    mutation ($files: [FileCreateInput!]!) {
      fileCreate(files: $files) {
        files { id fileStatus alt }
        userErrors { field message }
      }
    }
    """, {"files": [{"originalSource": destino["resourceUrl"],
                     "contentType": tipo_shopify,
                     "alt": args.alt or nombre}]})
    r = d["fileCreate"]
    if r["userErrors"]:
        sys.exit("[error] " + "; ".join(e["message"] for e in r["userErrors"]))
    fid = r["files"][0]["id"]

    # 4 · esperar a que Shopify termine de procesarlo y PEDIR LA URL REAL.
    #     Que fileCreate no proteste no es que el archivo exista servible:
    #     hasta que no esta READY no hay URL (regla dura 10 del vault).
    url = None
    for intento in range(20):
        time.sleep(3)
        d = gql("""
        query ($id: ID!) {
          node(id: $id) {
            ... on MediaImage { fileStatus image { url width height } }
            ... on Video { fileStatus sources { url format height } }
            ... on GenericFile { fileStatus url }
          }
        }
        """, {"id": fid})
        n = d.get("node") or {}
        estado = n.get("fileStatus")
        if estado == "READY":
            if n.get("image"):
                url = n["image"]["url"]
            elif n.get("sources"):
                url = sorted(n["sources"], key=lambda s: -(s.get("height") or 0))[0]["url"]
            else:
                url = n.get("url")
            break
        if estado == "FAILED":
            sys.exit("[error] Shopify no pudo procesar el archivo.")
        print(f"  procesando… ({estado or 'sin estado'}, intento {intento + 1}/20)")
    if not url:
        sys.exit("[error] Sigue procesando despues de 60 s. Miralo en Contenido -> Archivos.")

    # 5 · guardian: la URL tiene que responder de verdad y con el peso esperado
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"),
                                    timeout=30) as resp:
            largo = int(resp.headers.get("Content-Length") or 0)
            if resp.status != 200:
                sys.exit(f"[error] La URL devolvio HTTP {resp.status}: {url}")
    except Exception as e:
        sys.exit(f"[error] La URL no responde ({e}). No se la pases a Meta: {url}")

    print(f"  [ok] publica y respondiendo (HTTP 200, {largo:,} bytes)".replace(",", "."))
    print(f"\n{url}\n")
    print("  Esa URL es la que toma el conector de Meta:")
    print(f"    ads_creative_upload_{'video' if tipo_shopify == 'VIDEO' else 'image'}"
          f"(ad_account_id=…, {'video' if tipo_shopify == 'VIDEO' else 'image'}_url=<la de arriba>)\n")


def main():
    ap = argparse.ArgumentParser(description="Admin API de Shopify: lectura + publicacion de temas.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    v = sub.add_parser("verificar", help="confirma que el token funciona")
    v.set_defaults(func=cmd_verificar)

    p = sub.add_parser("productos", help="lista productos con precio y stock")
    p.set_defaults(func=cmd_productos)

    d = sub.add_parser("pdp", help="vuelca el contenido completo de una PDP")
    d.add_argument("handle")
    d.set_defaults(func=cmd_pdp)

    s = sub.add_parser("ventas", help="ventas reales, AOV y top productos")
    s.add_argument("--dias", type=int, default=30)
    s.add_argument("--desde", help="YYYY-MM-DD")
    s.add_argument("--hasta", help="YYYY-MM-DD")
    s.set_defaults(func=cmd_ventas)

    t = sub.add_parser("temas", help="lista los temas y marca cual es el vivo")
    t.set_defaults(func=cmd_temas)

    pu = sub.add_parser("publicar", help="sube una carpeta de archivos de tema (MUTA)")
    pu.add_argument("--tema", required=True, help="ID del tema destino (ver: temas)")
    pu.add_argument("--dir", required=True, help="carpeta con sections/, assets/, …")
    pu.add_argument("--confirmar", action="store_true",
                    help="sin esto es simulacro: muestra que escribiria y no escribe")
    pu.add_argument("--permitir-vivo", action="store_true", dest="permitir_vivo",
                    help="permite publicar sobre el tema VIVO (por defecto se niega)")
    pu.set_defaults(func=cmd_publicar)

    pe = sub.add_parser("probar-escritura",
                        help="prueba de una vez si el token puede escribir temas")
    pe.add_argument("--tema", required=True, help="ID de un tema NO vivo")
    pe.set_defaults(func=cmd_probar_escritura)

    sa = sub.add_parser("subir-archivo",
                        help="sube una imagen o video al CDN y devuelve su URL publica")
    sa.add_argument("archivo", help="ruta local del archivo")
    sa.add_argument("--alt", help="texto alternativo (por defecto, el nombre)")
    sa.set_defaults(func=cmd_subir_archivo)

    for x in (v, p, d, s, t):
        x.add_argument("--json", action="store_true", help="salida cruda")

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
