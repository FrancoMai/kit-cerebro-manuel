"""ofertas_datos.py - los numeros de TODAS las ofertas desde el dia 1, para la torre (sin IA, solo lectura). Franco 2026-12-10.
Lee Meta (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O + historial CP CEREBRO/CP2: campanas + insights) y las ventas REALES de Impultienda (logs/impul-ventas.json, que
arma el bot cada madrugada) y arma _staging/torre/ofertas.json: por oferta y por mercado, gasto, ventas, ROAS real, tendencia,
desgaste, etapa (testeando / escalada / apagada) y sugerencias por regla (replicar, renovar, senal). Nunca escribe en Meta.
    py -3 ofertas_datos.py            arma y escribe
    py -3 ofertas_datos.py --ver      ademas imprime resumen y las campanas sin clasificar
Las ventas de Impultienda solo existen para los ultimos dias: se van acumulando en ofertas-ventas-historial.json; para los
dias anteriores vale la compra que registro Meta (7d_click) y la fila lo dice ("fuente": "meta")."""
import os, sys, re, json, time, datetime as dt, unicodedata
HERR = r"~\herramientas"
sys.path.insert(0, HERR)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m
import ventas_conciliadas as vc

TORRE = r"~\cerebro\_staging\torre"
SALIDA = os.path.join(TORRE, "ofertas.json")
HIST = os.path.join(TORRE, "ofertas-ventas-historial.json")
ALIAS = os.path.join(TORRE, "ofertas-alias.json")
IMPUL = os.path.join(HERR, "logs", "impul-ventas.json")
MERCADOS = os.path.join(HERR, "logs", "mercados-tabla.json")
# Franco 2026-12-18: 3 cuentas nuevas; CP CEREBRO, CP CEREBRO 2 (deshabilitadas por Meta) y francia = solo historial
CUENTAS = {"act_<CUENTA_META>": "TESTEOS GLOBAL", "act_<CUENTA_META>": "ESCALA Winners", "act_<CUENTA_META>": "ESCALA GLOBAL S/O",
           "act_<CUENTA_META>": "CP CEREBRO", "act_<CUENTA_META>": "CP CEREBRO 2", "act_<CUENTA_META>": "francia"}
CUENTAS_BAJA = {"francia", "CP CEREBRO", "CP CEREBRO 2"}
AR = dt.timezone(dt.timedelta(hours=-3))
DESDE = "2025-01-01"
COMPRAS = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")
NETO = 0.948            # regla 29: venta real x 0,948
EQUILIBRIO = 1.12       # regla 45
GANADORA = 1.8          # Franco 2026-12-09
MIN_TEST = 40.0         # USD: con menos gasto el test todavia no dice nada (regla 45)

FAMILIAS = [  # (regex sobre el nombre en minusculas sin acentos, oferta en espanol)
    (r"s/o|sabidur|saggezza|skryt|wisdom", "Sabiduria Oculta"),
    (r"fegato|higado|watroby|wątroby|leber|foie", "Higado Sano"),
    (r"bibli[ae] eti", "Biblia Etiope de 88 libros"),
    (r"platouri|πιατελες|tablas|bocados|aperitiv|fiestas|sarbatori", "Tablas y Bocados para las Fiestas"),
    (r"suflet|alma gemela", "Alma Gemela"),
    (r"pesebre|betlem|crochet", "Pesebre de Navidad a Crochet"),
    (r"estoic|stoic", "La Mente Estoica"),
    (r"30 noi|30 noches", "30 Noches"),
    (r"carpeta|emergenc", "Carpeta de Emergencia Familiar"),
    (r"apego|atasament", "Tipo de Apego"),
    (r"rodilla|ginocchio", "Rodilla"),
    (r"esqueje", "La Biblia del Esqueje"),
    (r"calma canina", "Calma Canina"),
    (r"gluten", "Pan sin Gluten"),
    (r"ieslea", "Pesebre de Navidad a Crochet"),
    (r"benzi desenate", "Biblia en Historieta"),
    (r"200 de ritual", "El Libro de los 200 Rituales"),
    (r"spiteria", "La Botica Olvidada de la Abuela"),
    (r"rugaciuni", "Oraciones Ortodoxas"),
    (r"lumanari", "Velas Comestibles de Navidad"),
    (r"numerele ingerilor", "Numeros de los Angeles"),
    (r"somn bebe", "Bebe que Duerme Toda la Noche"),
    (r"psihologia intunecata", "Psicologia Oscura"),
    (r"dinamici terapeutice", "Dinamicas Terapeuticas"),
    # campanas de la primera etapa (sep-oct 2026): se nombraban con el numero de video; todas eran Sabiduria Oculta
    (r"^(bidcap|bid cap|pocket|cbo|costcap|roascap|venecia|francia [|])|[|] *bidcap|^[0-9, ]+$", "Sabiduria Oculta", "Francia"),
]
PAISES = {  # nombre en espanol sin acentos -> (codigo, nombre lindo)
    "argentina": "AR", "alemania": "DE", "austria": "AT", "belgica": "BE", "brasil": "BR", "bulgaria": "BG", "canada": "CA",
    "chequia": "CZ", "republica checa": "CZ", "chile": "CL", "chipre": "CY", "colombia": "CO", "corea del sur": "KR", "corea": "KR",
    "croacia": "HR", "dinamarca": "DK", "egipto": "EG", "eslovaquia": "SK", "eslovenia": "SI", "espana": "ES", "estados unidos": "US",
    "estonia": "EE", "filipinas": "PH", "finlandia": "FI", "francia": "FR", "grecia": "GR", "hong kong": "HK", "hungria": "HU",
    "india": "IN", "indonesia": "ID", "irlanda": "IE", "israel": "IL", "italia": "IT", "japon": "JP", "letonia": "LV", "lituania": "LT",
    "malasia": "MY", "mexico": "MX", "noruega": "NO", "paises bajos": "NL", "holanda": "NL", "peru": "PE", "polonia": "PL",
    "portugal": "PT", "reino unido": "GB", "rumania": "RO", "serbia": "RS", "singapur": "SG", "sudafrica": "ZA", "suecia": "SE",
    "suiza": "CH", "tailandia": "TH", "taiwan": "TW", "turquia": "TR", "ucrania": "UA", "australia": "AU", "nueva zelanda": "NZ", "emiratos": "AE", "vietnam": "VN", "balticos": "LT+LV+EE",
    "golfo": "GOLFO", "arabe": "ARABE", "romania": "RO", "esp": "ES", "mex": "MX", "usa": "US", "arg": "AR", "global": "GLOBAL", "quebec": "CA-QC", "luxemburgo": "LU", "kuwait": "KW", "arabia": "SA", "marruecos": "MA",
}
NOMBRE = {"AR": "Argentina", "DE": "Alemania", "AT": "Austria", "BE": "Belgica", "BR": "Brasil", "BG": "Bulgaria", "CA": "Canada",
          "CZ": "Chequia", "CL": "Chile", "CY": "Chipre", "CO": "Colombia", "KR": "Corea del Sur", "HR": "Croacia", "DK": "Dinamarca",
          "EG": "Egipto", "SK": "Eslovaquia", "SI": "Eslovenia", "ES": "Espana", "US": "Estados Unidos", "EE": "Estonia", "PH": "Filipinas",
          "FI": "Finlandia", "FR": "Francia", "GR": "Grecia", "HK": "Hong Kong", "HU": "Hungria", "IN": "India", "ID": "Indonesia",
          "IE": "Irlanda", "IL": "Israel", "IT": "Italia", "JP": "Japon", "LV": "Letonia", "LT": "Lituania", "MY": "Malasia", "MX": "Mexico",
          "NO": "Noruega", "NL": "Paises Bajos", "PE": "Peru", "PL": "Polonia", "PT": "Portugal", "GB": "Reino Unido", "RO": "Rumania",
          "RS": "Serbia", "SG": "Singapur", "ZA": "Sudafrica", "SE": "Suecia", "CH": "Suiza", "TH": "Tailandia", "TW": "Taiwan",
          "TR": "Turquia", "UA": "Ucrania", "VN": "Vietnam", "AU": "Australia", "NZ": "Nueva Zelanda", "AE": "Emiratos Arabes", "QA": "Qatar", "LU": "Luxemburgo", "KW": "Kuwait", "SA": "Arabia Saudita", "MA": "Marruecos",
          "LT+LV+EE": "Balticos", "GLOBAL": "Global", "GOLFO": "Golfo Arabe", "ARABE": "Paises arabes", "CA-QC": "Quebec"}
ISO = set(NOMBRE) - {"IN", "NO", "ES", "ID", "AR", "SE", "DE", "LA", "CA", "PE", "MA", "SA", "SI", "LU", "AT", "MY", "CO", "CL", "EE", "PH", "TH", "LT", "LV"}  # tokens ambiguos fuera


def sin_acentos(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def leer_json(f, d=None):
    try:
        return json.load(open(f, encoding="utf-8"))
    except Exception:
        return {} if d is None else d


def clasificar(nombre, alias):
    """(oferta, mercado, tipo) a partir del nombre de la campana. El alias manda si el nombre figura ahi."""
    a = alias.get("campanas", {}).get(nombre)
    n = sin_acentos(nombre).lower()
    tipo = "principal"
    if "renovaci" in n: tipo = "renovacion"
    elif "bidcap" in n or "bid cap" in n: tipo = "bidcap"
    elif re.search(r"\bidioma\b", n): tipo = "idioma"
    elif "variacion" in n or re.search(r"\bv\d\b|\br\d\b|escala|copia", n): tipo = "variacion"
    if a:
        return a.get("oferta", "?"), a.get("mercado", "?"), a.get("tipo", tipo)
    oferta = defecto = None
    for fam in [tuple(x) for x in alias.get("familias", [])] + FAMILIAS:
        if re.search(fam[0], n):
            oferta = fam[1]; defecto = fam[2] if len(fam) > 2 else None; break
    mercado = None
    mi = re.search(r"\bidioma\s+([a-z]+)(\s+[A-Z]{2}\b)?", sin_acentos(nombre), re.I)
    if mi:
        mercado = "Idioma " + mi.group(1).capitalize()
    if not mercado:
        hall = [(n.find(k), k) for k in PAISES if re.search(r"\b" + re.escape(k) + r"\b", n)]
        if hall:
            hall.sort(); cods = []
            for _, k in hall:
                if PAISES[k] not in cods and not any(k in o and k != o for _, o in hall): cods.append(PAISES[k])
            mercado = " + ".join(NOMBRE.get(c, c) for c in cods[:3])
    if not mercado:
        tk = [t for t in re.findall(r"\b[A-Z]{2}\b", sin_acentos(nombre)) if t in ISO]
        if tk: mercado = " + ".join(dict.fromkeys(NOMBRE[t] for t in tk[:3]))
    mercado = mercado or defecto
    if not oferta:
        resto = re.sub(r"\d{1,4}[-/]\d{1,2}([-/]\d{2,4})?", " ", nombre)
        resto = re.sub(r"(?i)\b(bidcap|renovaciones?|variaciones pov|idioma \w+|copia|escala)\b", " ", resto)
        resto = " ".join(t for t in resto.split() if t not in NOMBRE)                    # fuera el codigo de pais (RO, GR...)
        oferta = re.sub(r"\s*[-|]\s*$|^\s*[-|]\s*", "", re.sub(r"\s{2,}", " ", resto)).strip(" -|") or nombre
    return oferta, mercado or "?", tipo


def paginar(ruta, params):
    out, p = [], dict(params)
    for _ in range(40):
        r = m._pedir("GET", ruta, p)
        out += r.get("data", [])
        pg = r.get("paging") or {}
        sig = (pg.get("cursors") or {}).get("after")
        if not sig or not pg.get("next"):
            break
        p["after"] = sig
    return out


def val(lst):
    d = {x["action_type"]: float(x.get("value", 0)) for x in (lst or [])}
    for t in COMPRAS:
        if t in d:
            return d[t]
    return 0.0


def fila(f):
    acc = {x["action_type"]: float(x.get("value", 0)) for x in (f.get("actions") or [])}
    ic = acc.get("offsite_conversion.fb_pixel_initiate_checkout", acc.get("initiate_checkout", 0.0))
    lpv = acc.get("landing_page_view", 0.0)
    v = val(f.get("actions"))
    return {"gasto": float(f.get("spend", 0)), "imp": float(f.get("impressions", 0)), "clk": float(f.get("inline_link_clicks", 0) or 0),
            "ventas": v, "ing": val(f.get("action_values")), "ic": ic, "lpv": lpv, "meta_v": v}


def suma(a, b):
    for k in ("gasto", "imp", "clk", "ventas", "ing", "ic", "lpv", "meta_v"):
        a[k] = a.get(k, 0) + b.get(k, 0)
    return a


def metr(a):
    g = a.get("gasto", 0); i = a.get("ing", 0)
    return {"gasto": round(g, 2), "ventas": int(round(a.get("ventas", 0))), "ingresos": round(i, 2),
            "roas": round(i / g, 2) if g > 0.5 else None, "ganancia": round(i * NETO - g, 2),
            "cpm": round(g / a["imp"] * 1000, 2) if a.get("imp") else None,
            "ctr": round(a["clk"] / a["imp"] * 100, 2) if a.get("imp") else None,
            "costo_venta": round(g / a["ventas"], 2) if a.get("ventas") else None}


def historial_impul():
    """Acumula las ventas reales por dia y campana (el archivo del bot solo trae la ultima semana)."""
    h = leer_json(HIST, {"dias": {}})
    i = leer_json(IMPUL)
    # 2026-12-12: si la lectura trae tiendas en "fallas", esas campanas faltan del dia; se FUSIONA (no se pisa el dia
    # entero) para no borrar ventas ya leidas en una corrida buena. Las fallas quedan registradas (se reintentan en la proxima lectura).
    for d, v in (i.get("dias") or {}).items():
        if i.get("fallas"):
            h["dias"].setdefault(d, {}).update(v)
        else:
            h["dias"][d] = v
    h["fallas"] = i.get("fallas") or []
    h["actualizado"] = dt.datetime.now(AR).isoformat(timespec="seconds")
    h["impul_generado"] = i.get("generado", "")
    os.makedirs(TORRE, exist_ok=True)
    json.dump(h, open(HIST + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
    os.replace(HIST + ".tmp", HIST)
    return h["dias"]


def fallas_impul():
    return leer_json(IMPUL).get("fallas") or []


def diagnostico(c):
    """P5 (Franco 2026-12-12, recomendacion, no regla dura): por que perdio una oferta, con sus dias cerrados.
    "no interesó" = CTR o clics bajos; "precio/checkout no cerró" = iniciaron pago sin comprar;
    "landing no convenció" = clics/visitas sin ventas (mirar Clarity)."""
    g, imp, clk, ic, v = c.get("gasto", 0), c.get("imp", 0), c.get("clk", 0), c.get("ic", 0), c.get("ventas", 0)
    if g < 1:
        return None
    ctr = clk / imp * 100 if imp else 0
    if ctr < 1.0 or clk < 30:
        return {"etiqueta": "no interesó", "por": f"CTR {ctr:.2f}% y {int(clk)} clics con {g:.0f} USD"}
    if ic >= 3 and v <= ic * 0.2:
        return {"etiqueta": "precio/checkout no cerró", "por": f"{int(ic)} iniciaron pago y {int(v)} compraron"}
    return {"etiqueta": "landing no convenció", "por": f"{int(clk)} clics, {int(ic)} pagos iniciados, {int(v)} ventas: mirar Clarity"}


def real(dias_impul, nombre, cid, dia):
    """(ventas, ingresos) reales de Impultienda de esa campana ese dia, o None si ese dia no esta leido."""
    d = dias_impul.get(dia)
    if d is None:
        return None
    claves = {nombre, nombre.replace(" ", "+"), cid}
    return (sum(x[0] for k, x in d.items() if k in claves), sum(x[1] for k, x in d.items() if k in claves))


def main():
    hoy = dt.datetime.now(AR).date()
    ayer = hoy - dt.timedelta(days=1)
    alias = leer_json(ALIAS)
    impul = historial_impul()
    primer_real = min(impul) if impul else "9999"
    campanas, cuenta_dia, camp_subs = {}, {}, {}
    errores = []
    for act, cnom in CUENTAS.items():
        try:
            cs = paginar(f"{act}/campaigns", {"fields": "name,effective_status,status,daily_budget,start_time,created_time", "limit": 300})
            vida = paginar(f"{act}/insights", {"level": "campaign", "limit": 500, "fields": "campaign_id,campaign_name,spend,impressions,inline_link_clicks,actions,action_values",
                                                "action_attribution_windows": json.dumps(["7d_click"]),
                                                "time_range": json.dumps({"since": DESDE, "until": ayer.isoformat()})})
            d30 = paginar(f"{act}/insights", {"level": "campaign", "limit": 500, "time_increment": 1,
                                               "fields": "campaign_id,campaign_name,spend,impressions,inline_link_clicks,actions,action_values",
                                               "action_attribution_windows": json.dumps(["7d_click"]),
                                               "time_range": json.dumps({"since": (hoy - dt.timedelta(days=30)).isoformat(), "until": hoy.isoformat()})})
        except SystemExit as e:
            errores.append(f"{cnom}: Meta freno la lectura ({e})"); continue
        except Exception as e:
            errores.append(f"{cnom}: {type(e).__name__}: {str(e)[:160]}"); continue
        try:   # tienda<->campana por subdominio de la URL del anuncio (Franco 2026-12-12)
            for ad in paginar(f"{act}/ads", {"fields": "campaign_id,creative{object_story_spec,asset_feed_spec,link_url,object_url}", "limit": 200}):
                txt = json.dumps(ad.get("creative") or {}).lower()
                hs = set(re.findall(r"//(?:www\.)?([a-z0-9-]+)\.impultienda\.ar", txt))
                hs |= {h for h in re.findall(r"https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", txt)
                       if not any(x in h for x in ("impultienda", "facebook", "fb.", "instagram", "fbcdn"))}
                if hs:
                    camp_subs.setdefault(ad["campaign_id"], set()).update(hs)
        except Exception as e:
            errores.append(f"{cnom}: anuncios sin leer para tienda<->campana ({str(e)[:80]})")
        for c in cs:
            campanas[c["id"]] = {"id": c["id"], "nombre": c.get("name", ""), "cuenta": cnom, "estado": c.get("effective_status", ""),
                                 "presupuesto": round(int(c["daily_budget"]) / 100, 2) if c.get("daily_budget") else None,
                                 "inicio": (c.get("start_time") or c.get("created_time") or "")[:10],
                                 "vida": {}, "dias": {}}
        for f in vida:
            c = campanas.setdefault(f["campaign_id"], {"id": f["campaign_id"], "nombre": f.get("campaign_name", ""), "cuenta": cnom, "estado": "BORRADA",
                                                        "presupuesto": None, "inicio": "", "vida": {}, "dias": {}})
            c["vida"] = fila(f)
        for f in d30:
            c = campanas.get(f["campaign_id"])
            if c is not None:
                c["dias"][f["date_start"]] = fila(f)
    # --- ventas reales encima de las de Meta, dia por dia ---
    # 2026-12-12: emparejado robusto (ventas_conciliadas.py): nombre normalizado, prefijo unico ("Platouri") y tienda
    fresco = leer_json(IMPUL, {})
    meta_dia = {(c["id"], d): (x["ventas"], x["gasto"]) for c in campanas.values() for d, x in c["dias"].items()}
    emp = vc.Emparejador({c["id"]: c["nombre"] for c in campanas.values()},
                         {"dias": impul, "dias_tienda": fresco.get("dias_tienda"), "tiendas": fresco.get("tiendas"),
                          "tienda_total": fresco.get("tienda_total"), "tienda_dia": fresco.get("tienda_dia")},
                         camp_subs, meta_dia)
    for c in campanas.values():
        ajuste_v = ajuste_i = 0.0
        for d, x in c["dias"].items():
            r = emp.campana_dia(c["id"], d)
            if r is not None and d <= ayer.isoformat():
                ajuste_v += r[0] - x["ventas"]; ajuste_i += r[1] - x["ing"]
            if r is not None:
                x["meta_v"] = x["ventas"]
                x["ventas"], x["ing"], x["real"] = float(r[0]), float(r[1]), True
        if c["vida"]:
            c["vida"]["ventas"] = max(0.0, c["vida"]["ventas"] + ajuste_v); c["vida"]["ing"] = max(0.0, c["vida"]["ing"] + ajuste_i)
    # --- por campana: ventanas ---
    def ventana(c, desde_n, hasta_n):          # dias cerrados: hoy-desde_n .. hoy-hasta_n
        a = {}
        for k in range(hasta_n, desde_n + 1):
            d = (hoy - dt.timedelta(days=k)).isoformat()
            if d in c["dias"]: suma(a, c["dias"][d])
        return a
    filas = []
    sin_clasificar = []
    dias_datos = len({d for c in campanas.values() for d, x in c["dias"].items() if x["gasto"] >= 1 and d <= ayer.isoformat()})
    SEMANAL = dias_datos >= 14     # con menos historia se compara "ultimos 3 dias" contra "los 4 anteriores"
    for c in campanas.values():
        v = c["vida"] or {}
        hoy_f = c["dias"].get(hoy.isoformat(), {})
        if not v.get("gasto") and not hoy_f.get("gasto") and (c["estado"] not in ("ACTIVE",) or c["cuenta"] in CUENTAS_BAJA):
            continue                                              # nunca gasto y no esta activa: no es una oferta lanzada
        oferta, mercado, tipo = clasificar(c["nombre"], alias)
        if mercado == "?":
            sin_clasificar.append(c["nombre"])
        s7, p7, s3 = ventana(c, 7, 1), ventana(c, 14, 8), ventana(c, 3, 1)
        rec, ant = (s7, p7) if SEMANAL else (s3, ventana(c, 7, 4))
        dias_gasto = sorted(d for d, x in c["dias"].items() if x["gasto"] >= 1 and d <= ayer.isoformat())
        total = dict(v); suma(total, {}) if total else None
        f = {"id": c["id"], "nombre": c["nombre"], "cuenta": c["cuenta"], "estado": c["estado"], "presupuesto": c["presupuesto"],
             "inicio": c["inicio"], "oferta": oferta, "mercado": mercado, "tipo": tipo,
             "total": metr(v) if v else metr({}), "d7": metr(s7), "d7_prev": metr(p7), "d3": metr(s3), "rec": metr(rec), "ant": metr(ant),
             "hoy": metr(hoy_f) if hoy_f else None, "dias_con_gasto_30": len(dias_gasto),
             "ultimo_gasto": dias_gasto[-1] if dias_gasto else "",
             "serie": [[d[5:], round(c["dias"][d]["gasto"], 1), round(c["dias"][d]["ing"], 1)] for d in sorted(c["dias"]) if d <= ayer.isoformat()][-14:],
             "fuente": "impultienda" if (c["inicio"] or "0") >= primer_real else "impultienda desde " + primer_real[5:] + ", antes Meta"}
        g7 = f["d7"]["gasto"]
        grec, gp = f["rec"]["gasto"], f["ant"]["gasto"]
        r7, rp = f["rec"]["roas"] or 0, f["ant"]["roas"] or 0
        f["activa"] = c["estado"] == "ACTIVE" and c["cuenta"] not in CUENTAS_BAJA      # cuenta dada de baja: nada corre aunque figure activa
        f["gasta"] = g7 >= 1 or (hoy_f.get("gasto", 0) >= 1)
        rt, gt, vt = f["total"]["roas"] or 0, f["total"]["gasto"], f["total"]["ventas"]
        if not f["activa"]: f["salud"] = "apagada"
        elif not f["gasta"]: f["salud"] = "sin-gasto"
        elif gt < MIN_TEST and vt == 0: f["salud"] = "recien"
        elif rt >= GANADORA: f["salud"] = "ganadora"
        elif rt >= EQUILIBRIO and vt > 0: f["salud"] = "senal"
        elif vt > 0: f["salud"] = "perdida"
        else: f["salud"] = "sin-ventas"
        # desgaste: la ultima semana rinde claramente peor que la anterior
        d = 0
        if gp >= 30 and grec >= 30:
            if rp > 0 and r7 < rp * 0.8: d += 2 if r7 < rp * 0.6 else 1
            cp, c7 = f["ant"]["cpm"], f["rec"]["cpm"]
            if cp and c7 and c7 > cp * 1.25: d += 1
            tp, t7 = f["ant"]["ctr"], f["rec"]["ctr"]
            if tp and t7 and t7 < tp * 0.8: d += 1
        f["desgaste"] = d
        # Franco 2026-12-12 (manda): nunca DATOS INCOMPLETOS. Ventas = total de la tienda Impultienda emparejada por subdominio
        # del anuncio (ventas_conciliadas.py); Meta queda solo como cruce informativo.
        mv3, rv3 = s3.get("meta_v", 0), s3.get("ventas", 0)
        f["datos_incompletos"] = False
        f["meta_ventas_3d"], f["real_ventas_3d"] = int(mv3), int(rv3)
        f["_vida"] = dict(v)
        f["dias_cerrados"] = len(dias_gasto)
        filas.append(f)
    # --- por oferta ---
    mt = leer_json(MERCADOS)
    rank = [x["pais"] for x in sorted([x for x in mt.get("mercados", []) if x.get("gasto", 0) >= 30 and x.get("ventas", 0) > 0], key=lambda x: -x["roas"])]
    usados_bot = {}                # mercados donde el bot vio correr cada oferta (su libro incluye campanas que ya no estan en estas cuentas)
    try:
        for l in open(os.path.join(HERR, "logs", "bot-luca.jsonl"), encoding="utf-8", errors="ignore"):
            try: nm = json.loads(l).get("nombre", "")
            except Exception: continue
            if nm:
                o_, m_, _ = clasificar(nm, alias)
                if m_ != "?": usados_bot.setdefault(o_, set()).add(m_)
    except OSError:
        pass
    for extra in leer_json(ALIAS).get("mercados_usados", {}).items():
        usados_bot.setdefault(extra[0], set()).update(extra[1])
    ofertas = {}
    for f in filas:
        o = ofertas.setdefault(f["oferta"], {"nombre": f["oferta"], "campanas": []})
        o["campanas"].append(f)
    lista = []
    for nom, o in ofertas.items():
        cs = o["campanas"]
        tot, s7, p7, rc = {}, {}, {}, {}
        mercados = {}
        for f in cs:
            for acc, k in ((tot, "total"), (s7, "d7"), (p7, "ant"), (rc, "rec")):
                acc["gasto"] = acc.get("gasto", 0) + f[k]["gasto"]; acc["ventas"] = acc.get("ventas", 0) + f[k]["ventas"]; acc["ing"] = acc.get("ing", 0) + f[k]["ingresos"]
            mk = mercados.setdefault(f["mercado"], {"mercado": f["mercado"], "campanas": 0, "activas": 0, "gasto": 0, "ventas": 0, "ing": 0, "g7": 0, "i7": 0, "v7": 0,
                                                   "gp": 0, "ip": 0, "gr": 0, "ir": 0, "desgaste": 0, "inicio": f["inicio"] or "9999", "renovada": False, "salud": []})
            mk["campanas"] += 1; mk["activas"] += 1 if (f["activa"] and f["gasta"]) else 0
            mk["gasto"] += f["total"]["gasto"]; mk["ventas"] += f["total"]["ventas"]; mk["ing"] += f["total"]["ingresos"]
            mk["g7"] += f["d7"]["gasto"]; mk["i7"] += f["d7"]["ingresos"]; mk["v7"] += f["d7"]["ventas"]
            mk["gp"] += f["ant"]["gasto"]; mk["ip"] += f["ant"]["ingresos"]; mk["gr"] += f["rec"]["gasto"]; mk["ir"] += f["rec"]["ingresos"]
            mk["desgaste"] = max(mk["desgaste"], f["desgaste"] if f["activa"] else 0)
            mk["inicio"] = min(mk["inicio"], f["inicio"] or "9999")
            if f["tipo"] == "renovacion": mk["renovada"] = True
            mk["salud"].append(f["salud"])
        ml = []
        for mk in mercados.values():
            r = round(mk["ing"] / mk["gasto"], 2) if mk["gasto"] > 0.5 else None
            r7 = round(mk["i7"] / mk["g7"], 2) if mk["g7"] > 0.5 else None
            rp = round(mk["ip"] / mk["gp"], 2) if mk["gp"] >= 20 else None
            rr = round(mk["ir"] / mk["gr"], 2) if mk["gr"] >= 20 else None
            dias = (hoy - dt.date.fromisoformat(mk["inicio"])).days if mk["inicio"][:2] == "20" else None
            est = ("ganadora" if (r or 0) >= GANADORA and mk["gasto"] >= MIN_TEST else "senal" if (r or 0) >= EQUILIBRIO and mk["ventas"] > 0
                   else "recien" if mk["gasto"] < MIN_TEST else "perdida" if mk["ventas"] > 0 else "sin-ventas")
            renovar = bool(mk["activas"] and (dias or 0) >= 6 and ((r or 0) > EQUILIBRIO or mk["ventas"] >= 15) and mk["desgaste"] >= 1)
            ml.append({"mercado": mk["mercado"], "campanas": mk["campanas"], "activa": mk["activas"] > 0, "gasto": round(mk["gasto"], 2), "ventas": int(mk["ventas"]),
                       "ingresos": round(mk["ing"], 2), "roas": r, "roas7": r7, "roas_rec": rr, "roas_ant": rp, "gasto7": round(mk["g7"], 2), "ventas7": int(mk["v7"]),
                       "ganancia": round(mk["ing"] * NETO - mk["gasto"], 2), "dias": dias, "estado": est, "desgaste": mk["desgaste"],
                       "renovar": renovar, "renovada": mk["renovada"]})
        ml.sort(key=lambda x: (-x["activa"], -(x["gasto7"] or 0), -x["gasto"]))
        activos = [x for x in ml if x["activa"]]
        gan = [x for x in ml if x["estado"] == "ganadora"]
        sen = [x for x in ml if x["estado"] == "senal"]
        programadas = [f for f in cs if f["activa"] and not f["gasta"]]
        etapa = "escalada" if len(activos) >= 5 else "testeando" if (activos or programadas) else "apagada"
        usados = {x["mercado"] for x in ml if x["gasto"] >= 10} | usados_bot.get(nom, set())
        usados |= {NOMBRE.get(p, p) for p, v in (mt.get("ofertas", {}).get(nom) or {}).items() if v.get("gasto", 0) >= 10}
        usados = {u.strip() for x in usados for u in x.split("+")}
        if "Francia" in usados: usados |= {"Suiza", "Luxemburgo", "Belgica", "Quebec"}       # GEO FRANCIA: FR + LU + CH + Quebec
        if "Paises Bajos" in usados: usados.add("Belgica")                                   # NL siempre con BE
        libres = [NOMBRE[p] for p in rank if p in NOMBRE and NOMBRE[p] not in usados][:5]
        sug = []
        ren = sorted([x for x in ml if x["renovar"]], key=lambda x: (-x["desgaste"], (x["roas_rec"] or 0) - (x["roas_ant"] or 0)))
        if etapa == "escalada" and ren:
            sug.append({"tipo": "renovar", "texto": "Renovar creativos primero en: " + ", ".join(x["mercado"] for x in ren[:5]) + " (los ultimos dias rinden peor que los anteriores)."})
        if gan and libres:
            sug.append({"tipo": "ampliar", "texto": f"Ganadora en {', '.join(x['mercado'] for x in gan[:3])}: clonarla en mercados nuevos: " + ", ".join(libres[:5]) + "."})
        elif sen and libres and etapa != "apagada":
            sug.append({"tipo": "senal", "texto": f"Con senal en {', '.join(x['mercado'] for x in sen[:3])}: probarla en 2 mercados mas: " + ", ".join(libres[:2]) + "."})
        elif etapa == "apagada" and tot.get("ventas", 0) >= 2 and libres:
            sug.append({"tipo": "senal", "texto": f"Apagada pero vendio {int(tot['ventas'])}: vale probarla en otro mercado: " + ", ".join(libres[:2]) + "."})
        if programadas and not activos:
            sug.append({"tipo": "aviso", "texto": f"{len(programadas)} campana(s) activa(s) que todavia no gastan."})
        primer = min([f["inicio"] for f in cs if f["inicio"]] or [""])
        mejor = max([x for x in ml if x["gasto"] >= MIN_TEST], key=lambda x: x["roas"] or 0, default=None)
        g = tot.get("gasto", 0)
        inc = [f["nombre"] for f in cs if f.get("datos_incompletos") and f["activa"]]
        diag = None
        if g >= MIN_TEST and not gan and not sen and max([f["dias_cerrados"] for f in cs] or [0]) >= 3:
            agg = {}
            for f in cs: suma(agg, f["_vida"])
            diag = diagnostico(agg)
        lista.append({"datos_incompletos": inc, "diagnostico": diag,"nombre": nom, "etapa": etapa, "inicio": primer, "mercados": ml, "n_mercados": len(ml), "n_activos": len(activos),
                      "gasto": round(g, 2), "ventas": int(tot.get("ventas", 0)), "ingresos": round(tot.get("ing", 0), 2),
                      "roas": round(tot.get("ing", 0) / g, 2) if g > 0.5 else None, "ganancia": round(tot.get("ing", 0) * NETO - g, 2),
                      "gasto7": round(s7.get("gasto", 0), 2), "ventas7": int(s7.get("ventas", 0)),
                      "roas7": round(s7.get("ing", 0) / s7["gasto"], 2) if s7.get("gasto", 0) > 0.5 else None,
                      "roas_ant": round(p7.get("ing", 0) / p7["gasto"], 2) if p7.get("gasto", 0) >= 20 else None,
                      "roas_rec": round(rc.get("ing", 0) / rc["gasto"], 2) if rc.get("gasto", 0) >= 20 else None,
                      "ganancia7": round(s7.get("ing", 0) * NETO - s7.get("gasto", 0), 2),
                      "es_ganadora": bool(gan), "tiene_senal": bool(sen), "test_cerrado": g >= MIN_TEST,
                      "mejor_mercado": {"mercado": mejor["mercado"], "roas": mejor["roas"]} if mejor else None,
                      "sugerencias": sug,
                      "campanas": sorted([{k: f[k] for k in ("id", "nombre", "cuenta", "estado", "presupuesto", "inicio", "mercado", "tipo", "total", "d7", "d3", "hoy", "salud", "desgaste", "serie", "fuente")}
                                          for f in cs], key=lambda f: (f["estado"] != "ACTIVE", -(f["d7"]["gasto"] or 0), -(f["total"]["gasto"] or 0)))})
    lista.sort(key=lambda o: ({"escalada": 0, "testeando": 1, "apagada": 2}[o["etapa"]], -(o["gasto7"] or 0), -(o["gasto"] or 0)))
    # --- negocio por dia (30 dias) ---
    por_dia = {}
    for c in campanas.values():
        for d, x in c["dias"].items():
            a = por_dia.setdefault(d, {"gasto": 0.0, "ing": 0.0, "ventas": 0.0})
            a["gasto"] += x["gasto"]; a["ing"] += x["ing"]; a["ventas"] += x["ventas"]
    serie = [{"dia": d, "gasto": round(x["gasto"], 2), "ingresos": round(x["ing"], 2), "ventas": int(x["ventas"]),
              "ganancia": round(x["ing"] * NETO - x["gasto"], 2), "real": d >= primer_real} for d, x in sorted(por_dia.items()) if d <= ayer.isoformat()]
    def rango(n0, n1):
        a = {"gasto": 0.0, "ing": 0.0, "ventas": 0.0}
        for x in serie:
            k = (hoy - dt.date.fromisoformat(x["dia"])).days
            if n1 <= k <= n0: a["gasto"] += x["gasto"]; a["ing"] += x["ingresos"]; a["ventas"] += x["ventas"]
        return {"gasto": round(a["gasto"], 2), "ingresos": round(a["ing"], 2), "ventas": int(a["ventas"]), "ganancia": round(a["ing"] * NETO - a["gasto"], 2),
                "roas": round(a["ing"] / a["gasto"], 2) if a["gasto"] > 0.5 else None}
    mes = [x for x in serie if x["dia"][:7] == hoy.isoformat()[:7] and x["dia"] < hoy.isoformat()]
    gan_mes = round(sum(x["ganancia"] for x in mes), 2)
    dias_mes = len(mes) or 1
    import calendar
    proy = round(gan_mes / dias_mes * calendar.monthrange(hoy.year, hoy.month)[1], 2)
    # --- tasa de acierto: la meta n.1 de Franco (10 de 10 ganadoras) ---
    nuevas = sorted([o for o in lista if o["inicio"] and True], key=lambda o: o["inicio"], reverse=True)
    cerradas = [o for o in nuevas if o["test_cerrado"]]
    ult10 = cerradas[:10]
    acierto = {"ultimas": [{"nombre": o["nombre"], "inicio": o["inicio"], "ganadora": o["es_ganadora"], "senal": o["tiene_senal"], "roas": o["roas"],
                            "mejor": o["mejor_mercado"], "diagnostico": o.get("diagnostico"), "datos_incompletos": bool(o.get("datos_incompletos"))} for o in ult10],
               "ganadoras_ult10": sum(1 for o in ult10 if o["es_ganadora"]), "con_senal_ult10": sum(1 for o in ult10 if o["tiene_senal"] and not o["es_ganadora"]),
               "total_probadas": len(cerradas), "total_ganadoras": sum(1 for o in cerradas if o["es_ganadora"]),
               "en_testeo_sin_cerrar": sum(1 for o in nuevas if not o["test_cerrado"])}
    out = {"generado": dt.datetime.now(AR).strftime("%Y-%m-%d %H:%M"), "epoch": time.time(), "hasta": ayer.isoformat(), "cuentas": list(CUENTAS.values()),
           "ventas_reales_desde": primer_real, "errores": errores, "impul_fallas": fallas_impul(),
           "regla_ventas": "verdad = ventas Impultienda de la tienda (emparejada por subdominio del anuncio) / gasto Meta de sus campanas; Utmiflow y Meta solo reparten y cruzan (Franco 2026-12-12)",
           "comparacion": "ultimos 7 dias contra los 7 anteriores" if SEMANAL else "ultimos 3 dias contra los 4 anteriores", "datos_desde": min([c["inicio"] for c in campanas.values() if c["inicio"]] or [""]),
           "nota": "Suma TESTEOS GLOBAL, ESCALA Winners y ESCALA GLOBAL S/O + historial de CP CEREBRO, CP CEREBRO 2 (deshabilitadas 2026-12-18) y francia (solo lectura; campanas migradas con el mismo nombre).",
           "criterios": {"ganadora": GANADORA, "equilibrio": EQUILIBRIO, "neto": NETO, "min_test": MIN_TEST},
           "negocio": {"ayer": rango(1, 1), "d7": rango(7, 1), "d7_prev": rango(14, 8) if SEMANAL else None, "rec": rango(7, 1) if SEMANAL else rango(3, 1), "ant": rango(14, 8) if SEMANAL else rango(7, 4), "d30": rango(30, 1), "mes_ganancia": gan_mes, "mes_dias": dias_mes,
                       "mes_proyeccion": proy, "meta_mes": 100000, "serie": serie[-30:]},
           "acierto": acierto, "ofertas": lista, "sin_clasificar": sorted(set(sin_clasificar))}
    if errores and not lista and os.path.exists(SALIDA):
        print("Meta no respondio: dejo el archivo anterior. " + "; ".join(errores)); return 1
    json.dump(out, open(SALIDA + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
    os.replace(SALIDA + ".tmp", SALIDA)
    banco_diagnosticos(lista, hoy.isoformat())
    if "--ver" in sys.argv:
        n = out["negocio"]
        print(f"OFERTAS {out['generado']} | {len(lista)} ofertas, {len(filas)} campanas | ayer: gasto {n['ayer']['gasto']} ingresos {n['ayer']['ingresos']} | 7d ROAS {n['d7']['roas']} ganancia {n['d7']['ganancia']} | mes {gan_mes} (proyeccion {proy})")
        print(f"ACIERTO ultimas 10 probadas: {acierto['ganadoras_ult10']} ganadoras, {acierto['con_senal_ult10']} con senal | historico {acierto['total_ganadoras']}/{acierto['total_probadas']}")
        for o in lista:
            print(f"  [{o['etapa']:9}] {o['nombre'][:44]:44} | mercados {o['n_activos']}/{o['n_mercados']} | gasto {o['gasto']:>9} | ventas {o['ventas']:>4} | ROAS {o['roas']} | 7d {o['roas7']} | {'; '.join(s['tipo'] for s in o['sugerencias'])}")
        print("SIN CLASIFICAR (%d):" % len(out["sin_clasificar"]))
        for s in out["sin_clasificar"]: print("   ", s)
        for e in errores: print("ERROR", e)
    return 0


BANCO = os.path.join(r"~\cerebro", "02-notas", "banco-de-ideas-de-ofertas.md")
MARCA = "## Diagnostico automatico de ofertas perdidas (P5)"


def banco_diagnosticos(lista, hoy):
    """Escribe/actualiza en el banco de ideas una tabla con la etiqueta P5 de cada oferta perdida (la lee investiga-oferta).
    Reescribe solo su propia seccion (al final de la nota); nunca toca filas ni estados del banco."""
    filas = [o for o in lista if o.get("diagnostico")]
    try:
        s = open(BANCO, encoding="utf-8").read()
    except OSError:
        return
    sec = [MARCA, "", f"Generado por herramientas/gerente/ofertas_datos.py el {hoy} (Franco 2026-12-12; recomendacion, no regla dura). "
           "Fuente: gasto Meta + ventas Impultienda por tienda (subdominio del anuncio).", "",
           "| Oferta | Etiqueta | Por que (numeros) | Gasto USD | Ventas reales | Datos incompletos |", "|---|---|---|---|---|---|"]
    for o in filas:
        sec.append(f"| {o['nombre']} | {o['diagnostico']['etiqueta']} | {o['diagnostico']['por']} | {o['gasto']} | {o['ventas']} | {'si' if o.get('datos_incompletos') else 'no'} |")
    nuevo = "\n".join(sec) + "\n"
    i = s.find(MARCA)
    s = (s[:i].rstrip("\n") + "\n\n" + nuevo) if i >= 0 else (s.rstrip("\n") + "\n\n" + nuevo)
    open(BANCO + ".tmp", "w", encoding="utf-8").write(s)
    os.replace(BANCO + ".tmp", BANCO)


if __name__ == "__main__":
    sys.exit(main())
