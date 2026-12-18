#!/usr/bin/env python3
"""biblioteca_anuncios.py — "biblioteca de anuncios" dia por medio (dueno 20/11).

    python3 -I biblioteca_anuncios.py leer        Meta (Graph, solo lectura) -> logs/biblioteca/meta-FECHA.json
    python3 -I biblioteca_anuncios.py armar       meta + ventas de tienda (si hay) -> HTML + miniaturas
    python3 -I biblioteca_anuncios.py subir       copia al VPS (/var/www/biblioteca/FECHA/, Caddy con clave) e imprime el link
    (orquesta: biblioteca/correr.sh, launchd local.cerebro.biblioteca-anuncios, 10:00 dias pares)

QUE MUESTRA (modelo aprobado: _staging/ejemplo-mioferta-2026-11-19/biblioteca-ejemplo.html)
  Por oferta (campana "TIPO | MERCADO | PRODUCTO | ..."), una tarjeta por anuncio (agrupa copias A/B/C y
  el mismo nombre en varias CP): miniatura, gancho, gasto, CPC, visitas, costo por carrito, carritos,
  compras; tabla por pais con la CP; filas con venta en verde, rechazados en rojo. Orden: compras, carritos.
  Ventana: los ultimos 7 dias CERRADOS (hora Buenos Aires).
  Compras: de TIENDA por UTM (logs/biblioteca/ventas-FECHA.json, lo escribe el claude -p con
  impultienda_campanas_utm, regla 26); si la oferta no tiene ese dato, compras de Meta marcadas "segun Meta".
  Carritos = add_to_cart o, si no viene (Impultienda), pagos iniciados (igual que reporte_nuevas.py).

SI EL TOKEN PROPIO CAE (OAuthException 190 / checkpoint): `leer` sale con codigo 3 y correr.sh pide el
mismo JSON a un `claude -p` con el conector de Meta (prompt-meta.md). El formato es el mismo.
"""
import base64, glob, html, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(AQUI, "logs", "biblioteca")
GRAPH = "https://graph.facebook.com/v26.0"
BA = timezone(timedelta(hours=-3))
DIAS = 7
PAISES = {"US": "Estados Unidos", "GB": "Reino Unido", "CA": "Canada", "AU": "Australia", "NZ": "Nueva Zelanda",
          "IE": "Irlanda", "HU": "Hungria", "PL": "Polonia", "CZ": "Chequia", "SK": "Eslovaquia", "RS": "Serbia",
          "GR": "Grecia", "CY": "Chipre", "NL": "Paises Bajos", "BE": "Belgica", "DK": "Dinamarca", "SE": "Suecia",
          "NO": "Noruega", "FI": "Finlandia", "FR": "Francia", "CH": "Suiza", "LU": "Luxemburgo", "DE": "Alemania",
          "AT": "Austria", "IT": "Italia", "ES": "Espana", "PT": "Portugal", "RO": "Rumania", "BG": "Bulgaria",
          "HR": "Croacia", "SI": "Eslovenia", "IN": "India", "TR": "Turquia", "IL": "Israel", "MX": "Mexico",
          "AR": "Argentina", "CO": "Colombia", "CL": "Chile", "PE": "Peru", "EE": "Estonia", "LV": "Letonia",
          "LT": "Lituania", "BA": "Bosnia", "ME": "Montenegro", "MK": "Macedonia del Norte", "UA": "Ucrania",
          "ZA": "Sudafrica", "SG": "Singapur", "PH": "Filipinas", "AE": "Emiratos Arabes", "JP": "Japon"}


def fecha():
    return subprocess.run(["python3", os.path.expanduser("~/herramientas/hoy.py")], capture_output=True, text=True).stdout.strip()


def ventana():
    hoy = datetime.strptime(fecha(), "%Y-%m-%d")
    return (hoy - timedelta(days=DIAS)).strftime("%Y-%m-%d"), (hoy - timedelta(days=1)).strftime("%Y-%m-%d")


def token():
    for s in ("meta-token-sistema", "meta-token"):
        r = subprocess.run(["security", "find-generic-password", "-a", "cerebro", "-s", s, "-w"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    return open(os.path.expanduser("~/.config/cerebro/meta-token")).read().strip()


class TokenCaido(Exception):
    pass


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            cuerpo = e.read().decode(errors="ignore")
            if '"code":190' in cuerpo or "checkpoint" in cuerpo.lower():
                raise TokenCaido(cuerpo[:200])
            if i == 3 or e.code not in (400, 500, 503, 429) or '"code":100' in cuerpo:
                raise RuntimeError(cuerpo[:200])
            time.sleep(10 * (i + 1))


def todo(ruta, params, tk):
    out, d = [], get(f"{GRAPH}/{ruta}?{urllib.parse.urlencode(dict(params, access_token=tk))}")
    while True:
        out += d.get("data", [])
        n = d.get("paging", {}).get("next")
        if not n:
            return out
        d = get(n)


def acc(lst, *tipos):
    for t in tipos:
        for a in lst or []:
            if a.get("action_type") == t:
                return float(a.get("value", 0))
    return 0.0


def leer():
    tk = token()
    desde, hasta = ventana()
    try:
        cuentas = todo("me/adaccounts", {"fields": "name,account_id,account_status", "limit": 200}, tk)
    except TokenCaido as e:
        print("TOKEN CAIDO", e); sys.exit(3)
    filas, ads, sin_leer, por_cuenta = [], {}, [], []
    for c in cuentas:
        if c.get("account_status") not in (1, 3, 9):
            continue
        cp = c["name"].strip()
        try:
            ins = todo(f"act_{c['account_id']}/insights", {
                "level": "ad", "breakdowns": "country", "time_range": json.dumps({"since": desde, "until": hasta}),
                "fields": "ad_id,ad_name,campaign_name,adset_name,spend,inline_link_clicks,actions",
                "filtering": json.dumps([{"field": "spend", "operator": "GREATER_THAN", "value": 0}]), "limit": 500}, tk)
        except Exception as e:  # noqa: BLE001
            sin_leer.append({"cuenta": cp, "motivo": str(e)[:120]}); continue
        for i in ins:
            a = i.get("actions")
            filas.append({"cp": cp, "ad_id": i["ad_id"], "anuncio": i["ad_name"], "campana": i["campaign_name"],
                          "conjunto": i["adset_name"], "pais": i.get("country", "?"), "gasto": float(i["spend"]),
                          "clics": int(i.get("inline_link_clicks") or 0),
                          "visitas": int(acc(a, "landing_page_view")),
                          "carritos": int(acc(a, "add_to_cart", "offsite_conversion.fb_pixel_add_to_cart", "initiate_checkout")),
                          "compras_meta": int(acc(a, "purchase", "offsite_conversion.fb_pixel_purchase"))})
            ads.setdefault(i["ad_id"], {})
        por_cuenta.append((cp, f"act_{c['account_id']}", sorted({i['ad_id'] for i in ins})))
    for cp, act, lista in por_cuenta:
        for k in range(0, len(lista), 50):
            res = todo(f"{act}/ads", {"fields": "effective_status,creative.thumbnail_width(480).thumbnail_height(853){id,body,title,thumbnail_url,image_url,object_story_spec,asset_feed_spec}",
                                      "filtering": json.dumps([{"field": "ad.id", "operator": "IN", "value": lista[k:k+50]}]), "limit": 50}, tk)
            for v in res:
                cr = v.get("creative") or {}
                oss = cr.get("object_story_spec") or {}
                ld, vd = oss.get("link_data") or {}, oss.get("video_data") or {}
                afs = cr.get("asset_feed_spec") or {}
                gancho = cr.get("body") or ld.get("message") or vd.get("message") or ((afs.get("bodies") or [{}])[0].get("text")) or ""
                titulo = cr.get("title") or ld.get("name") or vd.get("title") or ((afs.get("titles") or [{}])[0].get("text")) or ""
                ads[v["id"]] = {"estado": v.get("effective_status"), "creative_id": cr.get("id"), "gancho": gancho, "titulo": titulo,
                                "video": bool(vd.get("video_id") or afs.get("videos")), "img": cr.get("image_url"), "thumb": cr.get("thumbnail_url")}
    os.makedirs(SAL, exist_ok=True)
    f = os.path.join(SAL, f"meta-{fecha()}.json")
    json.dump({"desde": desde, "hasta": hasta, "fuente": "graph", "filas": filas, "ads": ads, "cuentas_sin_leer": sin_leer},
              open(f, "w"), ensure_ascii=False)
    print(f"{f} | {len(filas)} filas | {len(ads)} anuncios | sin leer {len(sin_leer)}")


# ---------------------------------------------------------------- armar
def oferta_de(campana):
    p = [x.strip() for x in campana.split("|")]
    if len(p) >= 3:
        import unicodedata
        prod = "".join(ch for ch in unicodedata.normalize("NFKD", p[2]) if not unicodedata.combining(ch))
        return f"{prod.title()} · {p[1]}"
    return "Otras (nombre de campana sin formato)"


def base_nombre(n):
    n = re.sub(r"\s*-\s*Copia\b", "", n)
    n = re.sub(r"\s+REGLA-OK\b", "", n)
    n = n.split("|")[0].strip() if "|" in n else n
    return re.sub(r"\s+[A-D]$", "", n).strip()


def bajar(url, destino):
    if os.path.exists(destino):
        return True
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            open(destino, "wb").write(r.read())
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "70", "-Z", "720", destino, "--out", destino], capture_output=True)
        return True
    except Exception:  # noqa: BLE001
        return False


def armar():
    f = sorted(glob.glob(os.path.join(SAL, "meta-*.json")))[-1]
    M = json.load(open(f))
    fe = os.path.basename(f)[5:15]
    vf = os.path.join(SAL, f"ventas-{fe}.json")
    V = json.load(open(vf)) if os.path.exists(vf) else {"filas": [], "tiendas_leidas": [], "sin_leer": ["no se leyeron tiendas"]}
    # ventas de tienda por (utm_campaign, utm_content), comparando sin espacios ni "|" (la tienda los come)
    nz = lambda x: re.sub(r"[^0-9a-z]+", "", (x or "").lower())
    vt, camp_con_tienda = {}, set()
    for v in V.get("filas", []):
        camp_con_tienda.add(nz(v.get("utm_campaign")))
        k = (nz(v.get("utm_campaign")), nz(v.get("anuncio") or v.get("utm_content")))
        vt[k] = vt.get(k, 0) + int(v.get("ventas") or 0)
    ad_key = {}
    for r in M["filas"]:
        ad_key[r["ad_id"]] = (nz(r["campana"]), nz(r["anuncio"]))
    completo = bool(V.get("tiendas_leidas")) and not V.get("sin_leer")
    dest = os.path.join(SAL, f"web-{fe}")
    os.makedirs(os.path.join(dest, "img"), exist_ok=True)
    ofertas = {}
    for r in M["filas"]:
        of = ofertas.setdefault(oferta_de(r["campana"]), {})
        t = of.setdefault(base_nombre(r["anuncio"]), {"ads": set(), "filas": {}, "camps": set()})
        t["ads"].add(r["ad_id"]); t["camps"].add(r["campana"])
        fk = (r["pais"], r["cp"])
        x = t["filas"].setdefault(fk, {"gasto": 0, "clics": 0, "visitas": 0, "carritos": 0, "compras_meta": 0, "rech": False})
        for k in ("gasto", "clics", "visitas", "carritos", "compras_meta"):
            x[k] += r[k]
        if (M["ads"].get(r["ad_id"]) or {}).get("estado") in ("DISAPPROVED", "WITH_ISSUES"):
            x["rech"] = True
    # compras de tienda: por anuncio (campana+nombre); se reparte en el pais con mas compras de Meta o mas carritos
    usadas = set()
    for of in ofertas.values():
        for nom, t in of.items():
            tienda = None
            if completo or any(nz(c) in camp_con_tienda for c in t["camps"]):
                tienda = 0
                for aid in t["ads"]:
                    k = ad_key[aid]
                    if k in vt and k not in usadas:
                        tienda += vt[k]; usadas.add(k)
            t["tienda"] = tienda
    sin_cruzar = sum(n for k, n in vt.items() if k not in usadas)
    f2 = lambda v: f"{v:.2f}" if v else "–"
    secciones, tot = [], {"gasto": 0, "carritos": 0, "compras": 0}
    for ofn, of in ofertas.items():
        cards = []
        for nom, t in of.items():
            g = sum(x["gasto"] for x in t["filas"].values())
            if g < 2:
                continue
            cl = sum(x["clics"] for x in t["filas"].values()); vis = sum(x["visitas"] for x in t["filas"].values())
            ca = sum(x["carritos"] for x in t["filas"].values()); cm = sum(x["compras_meta"] for x in t["filas"].values())
            co, segun = (t["tienda"], "tienda") if t["tienda"] is not None else (cm, "Meta")
            t.update(g=g, cl=cl, vis=vis, ca=ca, co=co, segun=segun, cm=cm)
            cards.append((nom, t))
        if not cards:
            continue
        cards.sort(key=lambda c: (-c[1]["co"], -c[1]["ca"], -c[1]["g"]))
        html_cards = []
        for rk, (nom, t) in enumerate(cards, 1):
            tot["gasto"] += t["g"]; tot["carritos"] += t["ca"]; tot["compras"] += t["co"]
            info = next((M["ads"][a] for a in t["ads"] if (M["ads"].get(a) or {}).get("thumb") or (M["ads"].get(a) or {}).get("img")), {})
            src = info.get("img") if (info.get("img") and not info.get("video")) else info.get("thumb")
            imgtag = "<div class='noimg'>sin miniatura</div>"
            if src:
                fn = re.sub(r"[^a-z0-9]+", "-", (ofn + nom).lower())[:80] + ".jpg"
                if bajar(src, os.path.join(dest, "img", fn)):
                    imgtag = f"<img loading='lazy' src='img/{fn}' alt=''>"
            filas = ""
            for (pais, cp), x in sorted(t["filas"].items(), key=lambda i: (-i[1]["compras_meta"], -i[1]["carritos"], -i[1]["gasto"])):
                cls = "rej" if x["rech"] else ("hit" if x["compras_meta"] else "")
                filas += (f"<tr class='{cls}'><td>{PAISES.get(pais, pais)}<small>{html.escape(cp)}{' · rechazado' if x['rech'] else ''}</small></td>"
                          f"<td>{x['gasto']:.2f}</td><td>{f2(x['gasto']/x['clics'] if x['clics'] else 0)}</td><td>{x['visitas']}</td>"
                          f"<td>{x['carritos'] or '–'}</td><td>{f2(x['gasto']/x['carritos'] if x['carritos'] else 0)}</td><td>{x['compras_meta'] or '–'}</td></tr>")
            filas += (f"<tr class='tot'><td>Total</td><td>{t['g']:.2f}</td><td>{f2(t['g']/t['cl'] if t['cl'] else 0)}</td><td>{t['vis']}</td>"
                      f"<td>{t['ca'] or '–'}</td><td>{f2(t['g']/t['ca'] if t['ca'] else 0)}</td><td>{t['cm'] or '–'}</td></tr>")
            rech = any(x["rech"] for x in t["filas"].values())
            badge = ("<span class='pill win'>Más compras</span>" if rk == 1 and t["co"] else "") + ("<span class='pill bad'>Rechazado</span>" if rech else "")
            gancho = html.escape((info.get("gancho") or info.get("titulo") or "").strip().split("\n")[0][:160])
            html_cards.append(f"""<article class="ad"><div class="media">{imgtag}<span class="fmt">{'video' if info.get('video') else 'imagen'}</span></div>
<div class="body"><div class="rk">#{rk}</div><h2>{html.escape(nom)}</h2>{f'<p class="hook">“{gancho}”</p>' if gancho else ''}<div class="badges">{badge}</div>
<dl class="kpi"><div><dt>Gasto</dt><dd>{t['g']:.2f} USD</dd></div><div><dt>CPC</dt><dd>{f2(t['g']/t['cl'] if t['cl'] else 0)}</dd></div><div><dt>Visitas</dt><dd>{t['vis']}</dd></div>
<div><dt>Costo por carrito</dt><dd>{f2(t['g']/t['ca']) if t['ca'] else 'sin carritos'}</dd></div><div><dt>Carritos</dt><dd>{t['ca']}</dd></div><div><dt>Compras ({t['segun']})</dt><dd>{t['co']}</dd></div></dl>
<details><summary>Por país y cuenta</summary><div class="tw"><table><thead><tr><th>País</th><th>Gasto</th><th>CPC</th><th>Visit.</th><th>Carr.</th><th>$/carr.</th><th>Compras Meta</th></tr></thead><tbody>{filas}</tbody></table></div></details></div></article>""")
        gof = sum(c[1]["g"] for c in cards); coof = sum(c[1]["co"] for c in cards)
        secciones.append((coof, gof, f"<section><h3>{html.escape(ofn)} <small>{len(cards)} anuncios · {gof:.0f} USD · {coof} compras</small></h3><div class='grid'>{''.join(html_cards)}</div></section>"))
    secciones.sort(key=lambda s: (-s[0], -s[1]))
    sinleer = M.get("cuentas_sin_leer", []) + [{"cuenta": s, "motivo": "tienda"} for s in V.get("sin_leer", [])]
    css = open(os.path.join(AQUI, "biblioteca", "estilo.css")).read()
    pagina = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Biblioteca de anuncios</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=swap"><style>{css}</style></head><body>
<div class="wrap"><header><h1>Biblioteca de anuncios</h1><p>Del {M['desde']} al {M['hasta']} (7 días cerrados, hora Buenos Aires). Por oferta, una tarjeta por anuncio (junta las copias A/B y el mismo anuncio en varias cuentas), ordenadas por compras y después carritos. Compras de la tienda por UTM cuando se pudo leer; si no, dice "Meta". La tabla de adentro es de Meta por país: en verde las filas con compra, en rojo los rechazados. Solo anuncios con 2 USD o más.</p></header>
<div class="sum"><div>Gasto<b>{tot['gasto']:.0f} USD</b></div><div>Carritos<b>{tot['carritos']}</b></div><div>Compras<b>{tot['compras']}</b></div><div>Ofertas<b>{len(secciones)}</b></div></div>
{''.join(s[2] for s in secciones)}
<p class="foot">Sin leer: {html.escape(', '.join(f"{s['cuenta']} ({s['motivo'][:60]})" for s in sinleer) or 'nada')}. Fuente de Meta: {M.get('fuente')}. Ventas de tienda que no se pudieron atar a un anuncio de estas cuentas (cuentas ya inhabilitadas o UTM sin completar): {sin_cruzar}. Generado {fecha()}.</p></div></body></html>"""
    open(os.path.join(dest, "index.html"), "w").write(pagina)
    print(dest, len(secciones), "ofertas", f"{tot['gasto']:.0f} USD", tot["compras"], "compras")


def subir():
    d = sorted(glob.glob(os.path.join(SAL, "web-*")))[-1]
    fe = d[-10:]
    subprocess.run(["ssh", "vps", f"sudo mkdir -p /var/www/biblioteca/{fe} && sudo chown -R agente /var/www/biblioteca"], check=True)
    subprocess.run(["rsync", "-a", d + "/", f"vps:/var/www/biblioteca/{fe}/"], check=True)
    print(f"<URL>")


if __name__ == "__main__":
    {"leer": leer, "armar": armar, "subir": subir}[sys.argv[1]]()
