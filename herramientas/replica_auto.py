#!/usr/bin/env python3
"""replica_auto.py — REPLICA AUTOMATICA de ofertas que venden (Franco 2026-12-14, chat).

Orden: "cuando el bot detecte (Impultienda + Meta) que una oferta que aun no esta escalada en otros mercados
tiene minimo 8 ventas con ROAS real >= 1,80, que lance automaticamente la clonacion de esa oferta (con los ads
que mas vendieron) en los 5 mejores mercados, analizados con datos, sin preguntarme".

Como decide (todo por numeros, nada de opinion):
  1. VENTAS = Impultienda (verdad). Historico acumulado por tienda en logs/ventas-tienda-historico.json
     (se suma cada noche desde logs/impul-ventas.json; arranque con logs/impul-ventas-90d-analisis.json).
  2. GASTO = Meta, toda la vida de cada campana, 3 cuentas. Campana -> tienda por subdominio de la URL del anuncio.
  3. OFERTA = nombre de la tienda/campana sin pais, fecha ni "RENOVACIONES" (S/O excluida: ya es ganadora escalada).
  4. CONDICION (Franco 2026-12-14, manda): UN MERCADO de la oferta (su tienda/campana) con 8+ ventas Impultienda y ROAS real >= 1,8.
     Pesan mas las ventas. No importa como fueron los otros mercados. Una ola por oferta y mercado ganador (replica-auto-hechas.json).
  5. MERCADOS: con historial (20+ ventas, ROAS Meta >= 1,1) ordenados por ganancia, sin los ya usados; el trabajador elige
     dentro de ese pool por afinidad oferta-publico (cultura, idioma, interes) y lo deja escrito.
  6. EJECUTA: encola 5 clones ("clona X en <pais>") en la COLA (cola-ofertas.py, de a 3, replicas no cuentan para el tope 10 de TESTEOS GLOBAL,
     inicio 00:00 AR del dia siguiente, 15 USD, ESCALA Winners act_<CUENTA_META> (Franco 2026-12-18; S/O = ESCALA GLOBAL S/O)). El clon usa los anuncios con mas ventas Impultienda.
Uso: py -3 replica_auto.py analizar [--json]   (solo lee)
     py -3 replica_auto.py vivo                (acumula, detecta y encola; lo corre escala-vuelta.ps1 tras luca_bot)
Fuente de la regla: 02-notas/ficha-regla-bot-escala.md (REPLICA AUTOMATICA).
"""
import datetime as dt, json, os, re, subprocess, sys, tempfile, unicodedata
from zoneinfo import ZoneInfo
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import meta_ads as m

AR = ZoneInfo("America/Argentina/Buenos_Aires")
LOGS = os.path.join(H, "logs")
HIST = os.path.join(LOGS, "ventas-tienda-historico.json")
HECHAS = os.path.join(LOGS, "replica-auto-hechas.json")
CUENTAS = ["act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>"]   # Franco 2026-12-18: 3 nuevas + historial (solo lectura) CP CEREBRO, CP CEREBRO 2, francia
MIN_VENTAS, MIN_ROAS, ESCALADA_MERCADOS, N_MERCADOS, USADO_MIN = 8, 1.8, 5, 5, 10.0
COMPRAS = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")

PAISES = {  # nombre en campana/tienda -> codigo ISO (para "mercados usados")
    "rumania": "RO", "romania": "RO", "grecia": "GR", "hungria": "HU", "italia": "IT", "portugal": "PT", "ucrania": "UA",
    "croacia": "HR", "chequia": "CZ", "suecia": "SE", "corea del sur": "KR", "corea": "KR", "japon": "JP", "polonia": "PL",
    "paises bajos": "NL", "dinamarca": "DK", "israel": "IL", "taiwan-hk": "TW", "taiwan": "TW", "eslovaquia": "SK",
    "letonia": "LV", "estonia": "EE", "lituania": "LT", "francia": "FR", "alemania": "DE", "espana": "ES", "bulgaria": "BG",
    "serbia": "RS", "turquia": "TR", "eslovenia": "SI", "finlandia": "FI", "noruega": "NO", "austria": "AT", "suiza": "CH",
    "belgica": "BE", "brasil": "BR", "mexico": "MX", "argentina": "AR", "chile": "CL", "colombia": "CO", "peru": "PE",
    "india": "IN", "filipinas": "PH", "chipre": "CY", "moldavia": "MD", "bosnia": "BA", "montenegro": "ME", "albania": "AL",
    "macedonia del norte": "MK", "georgia": "GE", "armenia": "AM", "tailandia": "TH", "vietnam": "VN", "indonesia": "ID",
    "malasia": "MY", "arabia saudita": "SA", "emiratos": "AE", "estados unidos": "US", "eeuu": "US", "reino unido": "GB",
    "irlanda": "IE", "canada": "CA", "australia": "AU", "sudafrica": "ZA", "nigeria": "NG", "kenia": "KE", "egipto": "EG",
    "marruecos": "MA", "islandia": "IS", "luxemburgo": "LU", "malta": "MT", "guadalupe": "GP", "martinica": "MQ",
    "reunion": "RE", "mayotte": "YT", "guayana francesa": "GF", "nueva caledonia": "NC", "polinesia francesa": "PF",
}
IDIOMA_PAIS = {"griego": "GR", "rumano": "RO", "japones": "JP", "hebreo": "IL", "frances": "FR", "espanol": "ES",
               "portugues": "PT", "italiano": "IT", "hungaro": "HU", "aleman": "DE", "polaco": "PL", "checo": "CZ"}


def plano(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower().strip()


def es_so(n):
    n = plano(n)
    return "s/o" in n or "sabidur" in n or "saggezza" in n or "sagesse" in n or "wijsheid" in n


def pais_y_oferta(nombre):
    """('RO', 'tablas y bocados para las fiestas') desde 'Rumania Tablas y Bocados para las Fiestas - RENOVACIONES - 13/12/26'."""
    n = plano(nombre)
    n = re.sub(r"\s*-\s*\d{1,2}/\d{1,2}(/\d{2,4})?.*$", "", n)
    n = re.sub(r"\s*-\s*(renovaciones|variaciones.*|bidcap|copia|r\d+).*$", "", n)
    n = re.sub(r"\s*-?\s*pagina nueva.*$", "", n)
    n = n.replace(" - ", " ").strip()
    pais = None
    mi = re.match(r"idioma (\w+) (.*)", n)
    if mi:
        return IDIOMA_PAIS.get(mi.group(1)), mi.group(2).strip()
    for nom in sorted(PAISES, key=len, reverse=True):
        if n.startswith(nom + " "):
            pais, n = PAISES[nom], n[len(nom):].strip()
            break
    return pais, re.sub(r"\s+", " ", n)


def _paginar(ruta, params):
    out, pag = [], dict(params)
    for _ in range(80):
        r = m._pedir("GET", ruta, pag) or {}
        out += r.get("data", [])
        nx = (r.get("paging") or {}).get("cursors", {}).get("after")
        if not nx or not (r.get("paging") or {}).get("next"):
            break
        pag["after"] = nx
    return out


CACHE = os.path.join(LOGS, "meta-vida-campanas.json")


def meta_campanas():
    """Lee Meta; si Meta frena o falla la red, usa la ultima foto guardada (nunca frenar, Franco 2026-12-12)."""
    try:
        c = _meta_campanas()
        json.dump({k: dict(v, subs=sorted(v["subs"])) for k, v in c.items()}, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
        return c
    except Exception as ex:
        print("Meta no respondio, uso foto guardada:", str(ex)[:100])
        d = json.load(open(CACHE, encoding="utf-8"))
        return {k: dict(v, subs=set(v.get("subs", [])), activa=v.get("activa", False)) for k, v in d.items()}


def _meta_campanas():
    """{campaign_id: {act,name,spend,subs,activa,paises}} toda la vida, 3 cuentas."""
    camps = {}
    for act in CUENTAS:
        for f in _paginar(f"{act}/insights", {"level": "campaign", "fields": "campaign_id,campaign_name,spend",
                                               "date_preset": "maximum", "limit": 500}):
            camps[f["campaign_id"]] = {"act": act, "name": f["campaign_name"], "spend": float(f.get("spend") or 0), "subs": set(), "activa": False}
        for ad in _paginar(f"{act}/ads", {"fields": "campaign_id,effective_status,creative{object_story_spec,asset_feed_spec}", "limit": 50}):
            c = camps.get(ad["campaign_id"])
            if not c:
                continue
            txt = json.dumps(ad.get("creative") or {}).lower().replace("\\/", "/")
            c["subs"] |= set(re.findall(r"//(?:www\.)?([a-z0-9-]+)\.impultienda\.ar", txt))
            c["subs"] |= {h for h in re.findall(r"https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", txt)
                          if not any(x in h for x in ("impultienda", "facebook", "fb.", "instagram", "fbcdn"))}
            c["activa"] = c["activa"] or ad.get("effective_status") == "ACTIVE"
    return camps


def acumular():
    """Suma al historico por tienda los dias de logs/impul-ventas.json (y del arranque de 90 dias si existe)."""
    h = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {"dias": {}, "tiendas": {}}
    for f in ("impul-ventas-90d-analisis.json", "impul-ventas.json"):
        p = os.path.join(LOGS, f)
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding="utf-8"))
        h["tiendas"].update(d.get("tiendas", {}))
        for dia, por in (d.get("dias_tienda") or {}).items():
            for sid, camps in por.items():
                v = sum(x[0] for x in camps.values()); i = sum(x[1] for x in camps.values())
                h["dias"].setdefault(sid, {})[dia] = [v, round(i, 2)]   # el dato mas nuevo de ese dia pisa al viejo
    json.dump(h, open(HIST, "w", encoding="utf-8"), ensure_ascii=False)
    return h


VIDA = os.path.join(LOGS, "impul-vida-tiendas.json")  # base: totales por tienda 2026-09-01..2026-12-14 (impultienda_estadisticas)


def ventas_tienda(h, sid):
    """Ventas e ingresos USD de la tienda: total de la base de vida + dias posteriores del historico nocturno."""
    v = i = 0.0; corte = ""
    if os.path.exists(VIDA):
        B = h.setdefault("_vida", json.load(open(VIDA, encoding="utf-8")))
        t = B["tiendas"].get(sid)
        corte = B["generado"]
        if t:
            v = t["ventas"]
            i = sum(x["total"] for x in t["ingresos"] if x["moneda"] == "USD")
    for dia, x in h["dias"].get(sid, {}).items():
        if dia > corte:
            v += x[0]; i += x[1]
    return v, i


def analizar(h=None, camps=None):
    h = h or acumular()
    camps = camps if camps is not None else meta_campanas()
    if os.path.exists(VIDA):
        for sid, t in json.load(open(VIDA, encoding="utf-8"))["tiendas"].items():
            h["tiendas"].setdefault(sid, {"nombre": t["nombre"], "subdominio": t["subdominio"], "dominio_propio": t.get("dominio_propio")})
    sub2sid = {}
    for sid, t in h["tiendas"].items():
        for k in ("subdominio", "dominio_propio"):
            if t.get(k):
                sub2sid[t[k].lower().replace("www.", "")] = sid
    of = {}
    def O(k):
        return of.setdefault(k, {"oferta": k, "ventas": 0, "ingresos": 0.0, "gasto": 0.0, "tiendas": {}, "campanas": [], "paises_gasto": {}, "activas": 0})
    # la OFERTA sale del nombre de la CAMPANA (en espanol); la tienda hereda la oferta de las campanas que apuntan a ella
    tienda_oferta, so_tiendas, gasto_tienda, pais_tienda = {}, set(), {}, {}
    for cid, c in camps.items():
        sids = {sub2sid[s] for s in c["subs"] if s in sub2sid}
        if es_so(c["name"]):
            so_tiendas |= sids
            continue
        _, k = pais_y_oferta(c["name"])
        for s in sids:
            tienda_oferta.setdefault(s, k)
    for cid, c in camps.items():
        if es_so(c["name"]) or c["spend"] <= 0:
            continue
        sids = {sub2sid[s] for s in c["subs"] if s in sub2sid}
        p, k = pais_y_oferta(c["name"])
        k = next((tienda_oferta[s] for s in sids if s in tienda_oferta), k)
        if not k:
            continue
        o = O(k); o["gasto"] += c["spend"]; o["activas"] += int(c["activa"])
        for sd in sids:
            gasto_tienda[sd] = gasto_tienda.get(sd, 0) + c["spend"] / len(sids)
            pais_tienda.setdefault(sd, p)
        o["campanas"].append({"id": cid, "nombre": c["name"], "gasto": round(c["spend"], 2), "activa": c["activa"]})
        if p:
            o["paises_gasto"][p] = round(o["paises_gasto"].get(p, 0) + c["spend"], 2)
    for sid, t in h["tiendas"].items():
        if sid in so_tiendas or es_so(t.get("nombre")):
            continue
        k = tienda_oferta.get(sid) or pais_y_oferta(t.get("nombre", ""))[1]
        if not k:
            continue
        v, i = ventas_tienda(h, sid)
        o = O(k); o["ventas"] += v; o["ingresos"] += i
        g = gasto_tienda.get(sid, 0)
        o["tiendas"][t.get("subdominio")] = {"nombre": t.get("nombre"), "pais": pais_tienda.get(sid), "ventas": v, "ingresos": round(i, 2),
                                             "gasto": round(g, 2), "roas": round(i / g, 2) if g else None, "por_campana": sid in tienda_oferta}
    # mismo producto con nombre corto ("tablas y bocados" = "tablas y bocados para las fiestas"): se fusiona en el largo
    for k in sorted(list(of), key=len):
        largo = [x for x in of if x != k and x.startswith(k + " ")]
        if len(largo) == 1:
            d, o = of[largo[0]], of.pop(k)
            for c in ("ventas", "ingresos", "gasto", "activas"):
                d[c] += o[c]
            d["tiendas"].update(o["tiendas"]); d["campanas"] += o["campanas"]
            for pp, g in o["paises_gasto"].items():
                d["paises_gasto"][pp] = round(d["paises_gasto"].get(pp, 0) + g, 2)
    res = []
    for o in of.values():
        # tienda sin campana atada por URL y oferta en un solo mercado: el gasto de la oferta es el de esa tienda
        sin = [t for t in o["tiendas"].values() if t["ventas"] and not t["gasto"]]
        if len(sin) == 1 and not any(t["gasto"] for t in o["tiendas"].values()) and o["gasto"]:
            sin[0]["gasto"] = round(o["gasto"], 2); sin[0]["roas"] = round(sin[0]["ingresos"] / o["gasto"], 2)
            sin[0]["pais"] = sin[0]["pais"] or (o["mercados_usados"][:1] or [None])[0] if "mercados_usados" in o else sin[0]["pais"]
            if not sin[0]["pais"] and o["paises_gasto"]:
                sin[0]["pais"] = max(o["paises_gasto"], key=o["paises_gasto"].get)
        o["roas"] = round(o["ingresos"] / o["gasto"], 2) if o["gasto"] else None
        o["mercados_usados"] = sorted(p for p, g in o["paises_gasto"].items() if g >= USADO_MIN)
        o["ganancia"] = round(o["ingresos"] * 0.948 - o["gasto"], 2)
        # Franco 2026-12-14 (manda): GANADORA = un MERCADO (la tienda/campana de testeo) con 8+ ventas Impultienda y ROAS real >= 1,8;
        # pesan mas las VENTAS que el ROAS. No importa como fueron los otros mercados ni cuantos haya.
        gan = [(sd, t) for sd, t in o["tiendas"].items() if t["ventas"] >= MIN_VENTAS and (t["roas"] or 0) >= MIN_ROAS]
        o["mercado_ganador"] = max(gan, key=lambda x: (x[1]["ventas"], x[1]["roas"]))[0] if gan else None
        o["cumple"] = bool(gan)
        res.append(o)
    res.sort(key=lambda o: (not o["cumple"], -o["ventas"], -(o["ganancia"])))
    return res


MIN_VENTAS_MERCADO = 20   # Franco 2026-12-14: mercados con historial (Japon 77 ventas > Polinesia 5)
OLAS = os.path.join(LOGS, "replica-olas.json")
FUNCIONA_VENTAS, FUNCIONA_ROAS = 3, 1.8   # mercado de una ola que "funciona" (Franco 2026-12-14): 3+ ventas y ROAS real >= 1,8


def usados_de(o, T=None, olas=None):
    """Franco 2026-12-14 (manda, todas las ofertas): NUNCA pisar un mercado donde la oferta ya corrio, se escalo o esta encolada.
    Cuenta cualquier gasto > 0 en Meta (nombre de campana o desglose por pais), cualquier tienda del pais y toda ola ya encolada."""
    T = T or json.load(open(os.path.join(LOGS, "mercados-tabla.json"), encoding="utf-8"))
    u = set(o["paises_gasto"]) | {t.get("pais") for t in o["tiendas"].values() if t.get("pais")}
    for fam, por in T.get("ofertas", {}).items():
        k2 = pais_y_oferta(fam)[1]
        if k2 and len(k2) >= 8 and (k2 == o["oferta"] or o["oferta"] in k2 or k2 in o["oferta"]):
            u |= {p for p, v in por.items() if v.get("gasto", 0) > 0}
    olas = olas if olas is not None else (json.load(open(OLAS, encoding="utf-8")) if os.path.exists(OLAS) else {})
    for ola in olas.get(o["oferta"], {}).get("olas", []):
        u |= set(ola["paises"])
    u |= set(json.load(open(os.path.join(LOGS, "replica-encolados.json"), encoding="utf-8")).get(o["oferta"], [])) if os.path.exists(os.path.join(LOGS, "replica-encolados.json")) else set()
    return {x for x in u if x}


def mercados_para(o, n=N_MERCADOS, olas=None):
    """Mercados sin pisar. Orden: 1) lista de afinidad elegida por Claude (replica-mercados-elegidos.json, la mejor para ESA oferta);
    2) mercados con historial (20+ ventas, ROAS Meta >= 1,1) por ganancia; 3) el resto con 30+ USD por ganancia (hasta cubrir todos)."""
    T = json.load(open(os.path.join(LOGS, "mercados-tabla.json"), encoding="utf-8"))
    if not T.get("mercados"):
        raise SystemExit("mercados-tabla.json vacia: no se elige mercado a ciegas")
    usados = usados_de(o, T, olas)
    todos = [dict(x, ganancia=round(x["ingresos"] * 0.948 - x["gasto"], 2)) for x in T["mercados"] if x["pais"] not in usados]
    hist = sorted([x for x in todos if x["ventas"] >= MIN_VENTAS_MERCADO and x["roas"] >= 1.1], key=lambda x: -x["ganancia"])
    resto = sorted([x for x in todos if x not in hist and x["gasto"] >= T["min_gasto"]], key=lambda x: -x["ganancia"])
    orden = hist + resto
    el = os.path.join(LOGS, "replica-mercados-elegidos.json")
    if os.path.exists(el):
        pick = [p for p in json.load(open(el, encoding="utf-8")).get(o["oferta"], []) if p not in usados]
        por = {x["pais"]: x for x in todos}
        orden = [por[p] for p in pick if p in por] + [x for x in orden if x["pais"] not in pick]
    return orden[:n]


def encolar(o, mercados, inicio=None):
    hoy = dt.datetime.now(AR)
    inicio = inicio or (hoy + dt.timedelta(days=1)).date().isoformat()
    T = json.load(open(os.path.join(LOGS, "mercados-tabla.json"), encoding="utf-8"))
    pis = usados_de(o, T)
    mercados = [x for x in mercados if x["pais"] not in pis]   # doble candado: nunca pisar
    slug = re.sub(r"[^a-z0-9]+", "-", o["oferta"])[:40].strip("-")
    orig = max(o["tiendas"].items(), key=lambda kv: kv[1]["ventas"])[0]
    for x in mercados:
        prompt = (f"clona {o['oferta']} en {x['pais']}\n\n"
                  f"REPLICA AUTOMATICA (Franco 2026-12-14, replica_auto.py): la oferta tiene {o['ventas']:.0f} ventas Impultienda y ROAS real "
                  f"{o['roas']} (ingresos {o['ingresos']:.2f} USD / gasto Meta {o['gasto']:.2f} USD), corre en {len(o['mercados_usados'])} mercados "
                  f"({', '.join(o['mercados_usados']) or '-'}). Mercado elegido por datos (mercados-tabla.json): {x['pais']} ROAS {x['roas']}, "
                  f"CPM {x['cpm']}, {x['ventas']} ventas.\n"
                  f"- Original a clonar: la tienda del mercado ganador ({o['mercado_ganador'] or orig}).\n"
                  f"- ANUNCIOS: los que mas vendieron segun Impultienda (impultienda_campanas_utm nivel 'anuncio' de la tienda original, toda la vida); "
                  f"desempate por compras Meta 7d_click. Traducidos al idioma del mercado (regla 62 clon literal).\n"
                  f"- 15 USD/dia, CBO, cuenta de la cola, sin preguntar (orden de Franco). Todo lo demas = skill clonar-oferta.")
        f = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8"); f.write(prompt); f.close()
        car = f"oferta-replica-{slug}-{x['pais'].lower()}"
        subprocess.run(["py", "-3", os.path.join(H, "cola-ofertas.py"), "agregar", car, hoy.strftime("%Y-%m-%d %H:%M"), inicio, f.name])
        pe = os.path.join(LOGS, "replica-encolados.json")
        E = json.load(open(pe, encoding="utf-8")) if os.path.exists(pe) else {}
        E.setdefault(o["oferta"], []).append(x["pais"])
        json.dump(E, open(pe, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return [x["pais"] for x in mercados]


def funciona(o, paises):
    """Paises de la ola cuya tienda ya funciona (3+ ventas Impultienda y ROAS real >= 1,8)."""
    return [t["pais"] for t in o["tiendas"].values()
            if t.get("pais") in paises and t["ventas"] >= FUNCIONA_VENTAS and (t["roas"] or 0) >= FUNCIONA_ROAS]


def main():
    modo = (sys.argv[1:] or ["analizar"])[0]
    res = analizar()
    json.dump(res, open(os.path.join(LOGS, "replica-auto-analisis.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if "--json" in sys.argv:
        return
    olas = json.load(open(OLAS, encoding="utf-8")) if os.path.exists(OLAS) else {}
    hoy = dt.datetime.now(AR).date().isoformat()
    lineas = [f"# Replica automatica · {dt.datetime.now(AR):%Y-%m-%d %H:%M} · modo {modo}", ""]
    for o in res:
        r = olas.get(o["oferta"])
        if r is None and o["cumple"]:
            mk = mercados_para(o, olas=olas)
            txt = (f"- **REPLICAR** {o['oferta']}: mercado ganador {o['mercado_ganador']} "
                   f"({o['tiendas'][o['mercado_ganador']]['ventas']:.0f} ventas, ROAS real {o['tiendas'][o['mercado_ganador']]['roas']}) -> {', '.join(x['pais'] for x in mk)}")
            if modo == "vivo" and mk:
                hechos = encolar(o, mk)
                olas[o["oferta"]] = {"mercado_ganador": o["mercado_ganador"], "expansion": False,
                                     "olas": [{"fecha": hoy, "paises": hechos}]}
                txt += " -> ENCOLADA (ola 1)"
            lineas.append(txt)
        elif r:
            # EXPANSION (Franco 2026-12-14): si al menos 1 de los mercados replicados funciona, 5 mercados mas por dia hasta cubrir todos
            todos = [p for ola in r["olas"] for p in ola["paises"]]
            ok = funciona(o, todos)
            if ok:
                r["expansion"] = True
            ult = max(ola["fecha"] for ola in r["olas"])
            if r.get("expansion") and ult < hoy:
                mk = mercados_para(o, olas=olas)
                txt = f"- **EXPANDIR** {o['oferta']}: funciona en {', '.join(ok) or 'olas previas'} -> ola {len(r['olas'])+1}: {', '.join(x['pais'] for x in mk) or 'sin mercados libres (cubierto)'}"
                if modo == "vivo" and mk:
                    r["olas"].append({"fecha": hoy, "paises": encolar(o, mk)})
                    txt += " -> ENCOLADA"
                lineas.append(txt)
            else:
                lineas.append(f"- {o['oferta']}: {len(r['olas'])} olas ({', '.join(todos)}); funcionan: {', '.join(ok) or 'ninguno todavia'}")
    if modo == "vivo":
        json.dump(olas, open(OLAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(LOGS, "replica-auto-ultimo.md"), "w", encoding="utf-8").write("\n".join(lineas) + "\n")
    print("\n".join(lineas))


if __name__ == "__main__":
    main()
