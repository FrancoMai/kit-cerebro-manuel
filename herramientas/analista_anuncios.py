#!/usr/bin/env python3
"""analista_anuncios.py — recolector + lectura numerica por ANUNCIO. SOLO LECTURA (Franco, 2026-11-10).

Baja de Meta TODAS las metricas por anuncio (entrega, video, embudo, rankings, tendencia diaria,
ubicaciones, edad/genero), las compara contra el resto de su campana (1 campana = 1 oferta),
mide si la diferencia es firme o ruido (z de dos proporciones) y marca el eslabon que se cae.
Lo deja en ~/herramientas/logs/analista/AAAA-MM-DD.json (todo) y AAAA-MM-DD-resumen.txt (compacto,
es lo que lee el agente analista-anuncios). NO pausa, NO prende, NO cambia nada (regla 45).

USO
  analista_anuncios.py --plan ~/herramientas/analista-plan.json [--dias 30]
Salida: ultima linea `HAY_DATOS=<n>` (anuncios con gasto en los ultimos 3 dias) para que la tarea
diaria decida si vale correr el agente.
"""
import argparse
import datetime as dt
import json
import math
import os
import sys
import time
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m  # noqa: E402

DIR = os.path.join(m.LOGS, "analista")
TZ = ZoneInfo("America/Argentina/Buenos_Aires")

COMPRAS = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")
CARRITO = ("omni_add_to_cart", "add_to_cart", "offsite_conversion.fb_pixel_add_to_cart")
PAGO = ("omni_initiated_checkout", "initiate_checkout", "offsite_conversion.fb_pixel_initiate_checkout")
LPV = ("omni_landing_page_view", "landing_page_view")
VIEW3S = ("video_view",)

CAMPOS_BASE = ("ad_id,ad_name,adset_id,adset_name,campaign_id,campaign_name,spend,impressions,reach,"
               "frequency,cpm,cpc,ctr,inline_link_clicks,inline_link_click_ctr,actions,action_values")
CAMPOS_VIDEO = ("video_play_actions,video_thruplay_watched_actions,video_p25_watched_actions,"
                "video_p50_watched_actions,video_p75_watched_actions,video_p95_watched_actions,"
                "video_p100_watched_actions,video_avg_time_watched_actions,video_30_sec_watched_actions")
CAMPOS_RANK = "quality_ranking,engagement_rate_ranking,conversion_rate_ranking"
CAMPOS_EXTRA = "outbound_clicks,cost_per_action_type"
GRUPOS = [CAMPOS_BASE, CAMPOS_VIDEO, CAMPOS_RANK, CAMPOS_EXTRA]


# ---------------------------------------------------------------- utilidades
def num(x, d=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


def acc(lista, tipos):
    """Primer action_type que exista (Meta repite el mismo evento con varios nombres)."""
    for t in tipos:
        for x in (lista or []):
            if x.get("action_type") == t:
                return num(x.get("value"))
    return 0.0


def vid(f, clave):
    """Metricas de video vienen como lista [{action_type, value}]: se toma el primer valor."""
    v = f.get(clave)
    return num(v[0].get("value")) if v else 0.0


def div(a, b):
    return a / b if b else 0.0


def listar(ruta, params):
    """Todas las paginas de un edge de la Graph API, como LISTA (admite filas repetidas por ad)."""
    out, pag = [], dict(params)
    while True:
        res = m._pedir("GET", ruta, pag)
        out.extend(res.get("data", []))
        sig = (res.get("paging") or {}).get("cursors", {}).get("after")
        if not sig or not (res.get("paging") or {}).get("next"):
            return out
        pag["after"] = sig


def insights(act, nivel, campos, rango, extra=None):
    p = {"level": nivel, "limit": 500, "fields": campos, "time_range": json.dumps(rango)}
    p.update(extra or {})
    return listar(f"{act}/insights", p)


def insights_con_respaldo(act, rango):
    """Pide todos los campos; si Meta rechaza alguno, prueba sin los grupos opcionales y lo anota."""
    for n in (4, 3, 2, 1):
        campos = ",".join(GRUPOS[:n])
        try:
            return insights(act, "ad", campos, rango), [g for g in GRUPOS[n:]]
        except m.Enfriando:
            raise
        except m.ErrorMeta as e:
            print(f"  (campos de {n} grupos rechazados: {str(e)[:120]})")
    return [], GRUPOS


# ---------------------------------------------------------------- estadistica
def z_dos_prop(x1, n1, x2, n2):
    """z de la diferencia entre p1=x1/n1 y p2=x2/n2. 0 si no hay muestra."""
    if n1 <= 0 or n2 <= 0:
        return 0.0
    p = (x1 + x2) / (n1 + n2)
    se = math.sqrt(max(p * (1 - p) * (1 / n1 + 1 / n2), 1e-12))
    return (x1 / n1 - x2 / n2) / se


def confianza(z):
    a = abs(z)
    return "firme" if a >= 1.96 else ("tendencia" if a >= 1.0 else "ruido")


# eslabon: (nombre, clave numerador, clave denominador, muestra minima del denominador)
ESLABONES = [
    ("gancho (vistas 3 s / impresiones)", "v3s", "impr", 300),
    ("clic en enlace / impresiones", "clics", "impr", 300),
    ("visita a la pagina / clics", "lpv", "clics", 30),
    ("carrito / visitas", "atc", "lpv", 25),
    ("pago iniciado / carritos", "ic", "atc", 10),
    ("compra / pagos iniciados", "compras", "ic", 8),
]


def metricas(f):
    """Todo lo medible de una fila de insights, en un dict plano."""
    a = f.get("actions")
    impr, gasto = num(f.get("impressions")), num(f.get("spend"))
    clics = num(f.get("inline_link_clicks")) or acc(a, ("link_click",))
    v3s = acc(a, VIEW3S)
    thru = vid(f, "video_thruplay_watched_actions")
    plays = vid(f, "video_play_actions")
    compras = acc(a, COMPRAS)
    valor = acc(f.get("action_values"), COMPRAS)
    mm = {
        "gasto": gasto, "impr": impr, "alcance": num(f.get("reach")), "frecuencia": num(f.get("frequency")),
        "cpm": num(f.get("cpm")), "ctr_todos": num(f.get("ctr")),
        "ctr_enlace": num(f.get("inline_link_click_ctr")) or 100 * div(clics, impr),
        "cpc_enlace": div(gasto, clics), "clics": clics, "lpv": acc(a, LPV), "atc": acc(a, CARRITO),
        "ic": acc(a, PAGO), "compras": compras, "valor": valor, "roas": div(valor, gasto),
        "v3s": v3s, "plays": plays, "thruplay": thru,
        "p25": vid(f, "video_p25_watched_actions"), "p50": vid(f, "video_p50_watched_actions"),
        "p75": vid(f, "video_p75_watched_actions"), "p95": vid(f, "video_p95_watched_actions"),
        "p100": vid(f, "video_p100_watched_actions"), "seg_prom": vid(f, "video_avg_time_watched_actions"),
        "v30s": vid(f, "video_30_sec_watched_actions"),
        "reacciones": acc(a, ("post_reaction",)), "comentarios": acc(a, ("comment",)),
        "compartidos": acc(a, ("post_share", "post")), "guardados": acc(a, ("post_save", "onsite_conversion.post_save")),
        "ranking_calidad": f.get("quality_ranking"), "ranking_engagement": f.get("engagement_rate_ranking"),
        "ranking_conversion": f.get("conversion_rate_ranking"),
    }
    mm["gancho_pct"] = 100 * div(v3s, impr)
    mm["retencion_pct"] = 100 * div(thru, v3s)          # de los que vieron 3 s, cuantos llegan a ThruPlay
    mm["p50_sobre_3s_pct"] = 100 * div(mm["p50"], v3s)
    mm["cpa"] = div(gasto, compras)
    mm["costo_lpv"] = div(gasto, mm["lpv"])
    mm["costo_carrito"] = div(gasto, mm["atc"])
    mm["costo_pago"] = div(gasto, mm["ic"])
    mm["tasa_lpv"] = 100 * div(mm["lpv"], clics)
    mm["tasa_carrito"] = 100 * div(mm["atc"], mm["lpv"])
    mm["tasa_pago"] = 100 * div(mm["ic"], mm["atc"])
    mm["tasa_compra"] = 100 * div(compras, mm["ic"])
    mm["conv_clic_a_compra_pct"] = 100 * div(compras, clics)
    return mm


# ---------------------------------------------------------------- lectura del anuncio
def comparar_con_campana(ad, resto):
    """Compara cada eslabon del anuncio contra el resto de la campana. `resto` = sumas de los demas."""
    out = []
    for nombre, num_k, den_k, minimo in ESLABONES:
        n1, x1 = ad[den_k], ad[num_k]
        n2, x2 = resto.get(den_k, 0), resto.get(num_k, 0)
        fila = {"eslabon": nombre, "tasa_pct": round(100 * div(x1, n1), 2), "muestra": n1}
        if n1 < minimo or n2 < minimo:
            fila.update({"indice": None, "z": None, "lectura": "sin muestra"})
        else:
            tasa2 = div(x2, n2)
            idx = div(div(x1, n1), tasa2) if tasa2 else None
            z = z_dos_prop(x1, n1, x2, n2)
            fila.update({"tasa_resto_pct": round(100 * tasa2, 2),
                         "indice": round(idx, 2) if idx is not None else None,
                         "z": round(z, 2), "lectura": ("mejor" if z > 0 else "peor") + " (" + confianza(z) + ")"})
        out.append(fila)
    return out


def tendencia(filas_dia):
    """CTR de enlace y gancho por dia; marca caida >= 25 % entre la primera y la ultima mitad con muestra."""
    dias = []
    for f in sorted(filas_dia, key=lambda x: x.get("date_start", "")):
        mm = metricas(f)
        if mm["impr"] >= 200:
            dias.append({"dia": f.get("date_start"), "impr": mm["impr"], "gasto": round(mm["gasto"], 2),
                         "ctr_enlace": round(mm["ctr_enlace"], 2), "gancho_pct": round(mm["gancho_pct"], 1),
                         "compras": mm["compras"]})
    caida = None
    if len(dias) >= 4:
        mid = len(dias) // 2
        a = sum(d["ctr_enlace"] * d["impr"] for d in dias[:mid]) / sum(d["impr"] for d in dias[:mid])
        b = sum(d["ctr_enlace"] * d["impr"] for d in dias[mid:]) / sum(d["impr"] for d in dias[mid:])
        if a > 0 and (a - b) / a >= 0.25:
            caida = f"CTR enlace cae {100 * (a - b) / a:.0f} % ({a:.2f} -> {b:.2f}): fatiga"
    return {"dias": dias, "alerta": caida}


def senal_temprana(ad, comp, frec_alta, concentracion, reglas):
    """Lectura DESDE EL PRIMER DIA (Franco: el mentor decide a las 48 h). Reglas, no magia:
    suma puntos por señales firmes/tendencia contra el resto de la campana y contra los pisos de la regla 29.
    Devuelve (senal, razones). Las razones llevan el numero que las prueba."""
    razones, pts = [], 0
    if ad["impr"] < reglas["impr_minimas_lectura"]:
        return "SIN_LECTURA", [f"solo {ad['impr']:.0f} impresiones (<{reglas['impr_minimas_lectura']}): todavia no entrego"]
    # 1) compras reales: manda el ROAS contra el equilibrio (regla 29)
    eq = reglas["roas_equilibrio"]
    if ad["compras"] > 0:
        if ad["roas"] >= reglas["roas_gana"]:
            pts += 3
            razones.append(f"ROAS {ad['roas']:.2f} con {ad['compras']:.0f} compra(s): por encima de {reglas['roas_gana']}")
        elif ad["roas"] >= eq:
            pts += 1
            razones.append(f"ROAS {ad['roas']:.2f}: sobre el equilibrio ({eq}) pero sin colchon")
        else:
            pts -= 2
            razones.append(f"ROAS {ad['roas']:.2f} < equilibrio {eq} con {ad['compras']:.0f} compra(s)")
    elif ad["gasto"] >= reglas["cpa_equilibrio_usd"]:
        pts -= 3
        razones.append(f"gasto {ad['gasto']:.2f} USD >= 1 CPA de equilibrio ({reglas['cpa_equilibrio_usd']}) sin compras")
    # 2) piso absoluto de costo por carrito / CTR ("metricas que vuelan", regla 29)
    if ad["atc"] >= 2:
        if ad["costo_carrito"] <= reglas["carrito_vuela_usd"]:
            pts += 2
            razones.append(f"costo por carrito {ad['costo_carrito']:.2f} USD <= {reglas['carrito_vuela_usd']} (vuela)")
        elif ad["costo_carrito"] >= reglas["carrito_caro_usd"]:
            pts -= 1
            razones.append(f"costo por carrito {ad['costo_carrito']:.2f} USD >= {reglas['carrito_caro_usd']} (caro)")
    elif ad["gasto"] >= reglas["gasto_sin_carrito_usd"]:
        pts -= 1
        razones.append(f"{ad['gasto']:.2f} USD gastados y {ad['atc']:.0f} carritos")
    # 3) eslabones contra el resto de la campana (solo con muestra)
    for c in comp:
        if c["z"] is None:
            continue
        if abs(c["z"]) >= 1.96:
            pts += 1 if c["z"] > 0 else -1
            razones.append(f"{c['eslabon']}: {c['tasa_pct']}% vs {c['tasa_resto_pct']}% del resto ({c['lectura']})")
        elif abs(c["z"]) >= 1.0:
            razones.append(f"{c['eslabon']}: {c['tasa_pct']}% vs {c['tasa_resto_pct']}% del resto (solo tendencia)")
    if frec_alta:
        pts -= 1
        razones.append(f"frecuencia {ad['frecuencia']:.2f} >= {reglas['frecuencia_alta']}")
    if concentracion >= 0.8:
        razones.append(f"concentra {100 * concentracion:.0f} % del gasto de su campana")
    senal = ("GANADOR" if pts >= 4 else "PROMETE" if pts >= 2 else "DEBIL" if pts <= -2 else "NEUTRO")
    return senal, razones


def corte_regla29(ad, reglas):
    """Marca (no ejecuta) si ya paso el piso de perdida de la regla 29 con venta REAL de Meta (a confirmar con Impultienda)."""
    factor = reglas["factor_neto"]
    if ad["gasto"] > 15 and ad["gasto"] >= ad["valor"] * factor:
        return f"gasto {ad['gasto']:.2f} >= ingreso {ad['valor']:.2f} x {factor} y pasa de 15 USD"
    if ad["compras"] == 0 and ad["gasto"] >= reglas["cpa_equilibrio_usd"]:
        return f"gasto {ad['gasto']:.2f} >= 1 CPA de equilibrio ({reglas['cpa_equilibrio_usd']}) sin compras"
    return None


# ---------------------------------------------------------------- lectura de la cuenta
def creativos(act, ids):
    """Texto, titulo, video, miniatura, link y estado de cada anuncio (para abrir la pieza)."""
    out = {}
    ids = list(ids)
    for i in range(0, len(ids), 40):
        trozo = ids[i:i + 40]
        filas = listar(f"{act}/ads", {
            "limit": 100,
            "filtering": json.dumps([{"field": "id", "operator": "IN", "value": trozo}]),
            "fields": ("name,status,effective_status,created_time,"
                       "creative{id,name,title,body,video_id,image_url,thumbnail_url,call_to_action_type,"
                       "object_story_spec,url_tags,effective_object_story_id}")})
        for f in filas:
            c = f.get("creative") or {}
            oss = c.get("object_story_spec") or {}
            vd = oss.get("video_data") or {}
            ld = oss.get("link_data") or {}
            cta = (vd.get("call_to_action") or ld.get("call_to_action") or {}).get("value") or {}
            out[f["id"]] = {"estado": f.get("effective_status"), "creado": f.get("created_time"),
                            "video_id": c.get("video_id") or vd.get("video_id"),
                            "titulo": c.get("title") or vd.get("title") or ld.get("name"),
                            "texto": c.get("body") or vd.get("message") or ld.get("message"),
                            "cta": c.get("call_to_action_type"), "link": cta.get("link") or ld.get("link"),
                            "miniatura": c.get("thumbnail_url") or c.get("image_url"),
                            "url_tags": (c.get("url_tags") or "")[:120]}
    # El largo de un video no cambia: se guarda en cache (cada consulta cuesta 5 s de limitador).
    cache_f = os.path.join(DIR, "videos.json")
    try:
        cache = json.load(open(cache_f, encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    nuevos = 0
    for ad in out.values():
        vid_id = ad.get("video_id")
        if not vid_id:
            continue
        if vid_id not in cache and nuevos >= 40:   # tope por corrida: el resto entra manana
            ad["video_seg"] = None
            continue
        if vid_id not in cache:
            nuevos += 1
            try:
                v = m._pedir("GET", vid_id, {"fields": "length"})
                cache[vid_id] = num(v.get("length")) or None
            except m.Enfriando:
                raise
            except m.ErrorMeta:
                cache[vid_id] = None
        ad["video_seg"] = cache[vid_id]
    os.makedirs(DIR, exist_ok=True)
    json.dump(cache, open(cache_f, "w", encoding="utf-8"))
    return out


def desglose(act, rango, campos_bd, breakdowns, minimo_impr):
    """Una fila por (anuncio, corte). Se queda con los cortes con muestra y los ordena por gasto."""
    filas = insights(act, "ad", "ad_id,spend,impressions,inline_link_clicks,actions", rango,
                     {"breakdowns": breakdowns})
    por_ad = {}
    for f in filas:
        mm = metricas(f)
        if mm["impr"] < minimo_impr:
            continue
        corte = " / ".join(str(f.get(k, "?")) for k in campos_bd)
        por_ad.setdefault(f["ad_id"], []).append({
            "corte": corte, "gasto": round(mm["gasto"], 2), "impr": mm["impr"],
            "ctr_enlace": round(mm["ctr_enlace"], 2), "carritos": mm["atc"], "compras": mm["compras"],
            "costo_carrito": round(mm["costo_carrito"], 2) if mm["atc"] else None})
    return {k: sorted(v, key=lambda r: -r["gasto"])[:8] for k, v in por_ad.items()}


def analizar_cuenta(nombre, act_id, hoy, dias, reglas):
    act = m._cuenta(act_id)
    desde = hoy - dt.timedelta(days=dias - 1)
    rango = {"since": desde.isoformat(), "until": hoy.isoformat()}
    filas, omitidos = insights_con_respaldo(act, rango)
    filas = [f for f in filas if num(f.get("impressions")) > 0]
    if not filas:
        return {"cuenta": nombre, "id": act, "anuncios": [], "campanas": {}, "omitidos": omitidos}
    ids = [f["ad_id"] for f in filas]
    cre = creativos(act, ids)
    rango7 = {"since": (hoy - dt.timedelta(days=6)).isoformat(), "until": hoy.isoformat()}
    diario = {}
    for f in insights(act, "ad", "ad_id,impressions,spend,inline_link_clicks,actions", rango7, {"time_increment": 1}):
        diario.setdefault(f["ad_id"], []).append(f)
    ubic = desglose(act, rango, ["publisher_platform", "platform_position"], "publisher_platform,platform_position", 300)
    edad = desglose(act, rango, ["age", "gender"], "age,gender", 300)

    ads = {f["ad_id"]: {"id": f["ad_id"], "nombre": f.get("ad_name"), "adset": f.get("adset_name"),
                        "campana_id": f.get("campaign_id"), "campana": f.get("campaign_name"),
                        "m": metricas(f)} for f in filas}
    campanas = {}
    for ad in ads.values():
        c = campanas.setdefault(ad["campana_id"], {"nombre": ad["campana"], "suma": {}, "anuncios": []})
        c["anuncios"].append(ad["id"])
        for k, v in ad["m"].items():
            if isinstance(v, (int, float)):
                c["suma"][k] = c["suma"].get(k, 0) + v
    for ad in ads.values():
        c = campanas[ad["campana_id"]]
        mm = ad["m"]
        resto = {k: c["suma"].get(k, 0) - mm.get(k, 0) for k in ("impr", "v3s", "clics", "lpv", "atc", "ic", "compras")}
        ad["comparacion"] = comparar_con_campana(mm, resto) if len(c["anuncios"]) > 1 else []
        ad["creativo"] = cre.get(ad["id"], {})
        ad["tendencia"] = tendencia(diario.get(ad["id"], []))
        ad["ubicaciones"] = ubic.get(ad["id"], [])
        ad["edad_genero"] = edad.get(ad["id"], [])
        conc = div(mm["gasto"], c["suma"].get("gasto", 0))
        ad["participacion_gasto"] = round(conc, 3)
        senal, razones = senal_temprana(mm, ad["comparacion"], mm["frecuencia"] >= reglas["frecuencia_alta"], conc, reglas)
        if ad["tendencia"]["alerta"]:
            razones.append(ad["tendencia"]["alerta"])
        ad["senal"], ad["razones"] = senal, razones
        ad["corte_regla29"] = corte_regla29(mm, reglas)
        con_muestra = [x for x in ad["comparacion"] if x["z"] is not None]
        ad["eslabon_mas_flojo"] = min(con_muestra, key=lambda x: x["z"])["eslabon"] if con_muestra else None
        ad["eslabon_mas_fuerte"] = max(con_muestra, key=lambda x: x["z"])["eslabon"] if con_muestra else None
        # dias desde la creacion (lectura del primer dia en adelante)
        cr = (ad["creativo"] or {}).get("creado")
        ad["horas_de_vida"] = round((dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(cr.replace("Z", "+00:00"))).total_seconds() / 3600, 1) if cr else None
    resumen_c = {}
    for cid, c in campanas.items():
        s = c["suma"]
        resumen_c[cid] = {"nombre": c["nombre"], "anuncios": len(c["anuncios"]), "gasto": round(s.get("gasto", 0), 2),
                          "compras": s.get("compras", 0), "valor": round(s.get("valor", 0), 2),
                          "roas": round(div(s.get("valor", 0), s.get("gasto", 0)), 2),
                          "ctr_enlace": round(100 * div(s.get("clics", 0), s.get("impr", 0)), 2),
                          "gancho_pct": round(100 * div(s.get("v3s", 0), s.get("impr", 0)), 1),
                          "costo_carrito": round(div(s.get("gasto", 0), s.get("atc", 0)), 2),
                          "cpa": round(div(s.get("gasto", 0), s.get("compras", 0)), 2)}
    return {"cuenta": nombre, "id": act, "anuncios": list(ads.values()), "campanas": resumen_c, "omitidos": omitidos}


# ---------------------------------------------------------------- salida
def f2(x, d=2):
    return f"{x:.{d}f}"


def reciente(ad, fecha):
    lim = (dt.date.fromisoformat(fecha) - dt.timedelta(days=2)).isoformat()
    return any(d["dia"] >= lim and d["gasto"] > 0 for d in ad["tendencia"]["dias"])


def texto_resumen(corrida, previa):
    L = [f"ANALISTA DE ANUNCIOS · {corrida['fecha']} · ventana {corrida['dias']} dias (Meta, atribucion 7d_click)",
         "Compras/ROAS de Meta: la verdad de ventas es Impultienda (cruce por utm_content). Solo lectura.", ""]
    ayer = {}
    if previa:
        for c in previa.get("cuentas", []):
            for a in c["anuncios"]:
                ayer[a["id"]] = a["m"]
    for c in corrida["cuentas"]:
        if not c["anuncios"]:
            continue
        L.append(f"=== CUENTA {c['cuenta']} ({c['id']})")
        if c["omitidos"]:
            L.append("  campos que Meta no entrego: " + ", ".join(x[:30] for x in c["omitidos"]))
        for cid, cs in c["campanas"].items():
            L.append(f"-- CAMPANA {cs['nombre']} [{cid}] · {cs['anuncios']} anuncios · gasto {cs['gasto']} · compras {cs['compras']:.0f}"
                     f" · ROAS {cs['roas']} · CTR enlace {cs['ctr_enlace']}% · gancho {cs['gancho_pct']}% · costo/carrito {cs['costo_carrito']} · CPA {cs['cpa']}")
            for ad in sorted([a for a in c["anuncios"] if a["campana_id"] == cid], key=lambda a: -a["m"]["gasto"]):
                mm, cr = ad["m"], ad["creativo"] or {}
                if not reciente(ad, corrida["fecha"]):
                    L.append(f"  (historico, sin gasto en 3 dias) [{ad['senal']}] {ad['nombre']} · {cr.get('estado')} · gasto {f2(mm['gasto'])} · ROAS {f2(mm['roas'])} · compras {mm['compras']:.0f} · gancho {f2(mm['gancho_pct'], 1)}% · CTR {f2(mm['ctr_enlace'])}% · costo/carrito {f2(mm['costo_carrito'])}")
                    continue
                d = ""
                if ad["id"] in ayer:
                    d = f" | vs ayer: +{mm['gasto'] - ayer[ad['id']]['gasto']:.2f} USD, +{mm['compras'] - ayer[ad['id']]['compras']:.0f} compras"
                L.append(f"  [{ad['senal']}] {ad['nombre']} (id {ad['id']}) · {cr.get('estado')} · {ad['horas_de_vida']} h de vida · video {cr.get('video_seg')} s{d}")
                L.append(f"     entrega: gasto {f2(mm['gasto'])} ({100 * ad['participacion_gasto']:.0f}% de la campana) · impr {mm['impr']:.0f} · alcance {mm['alcance']:.0f} · frec {f2(mm['frecuencia'])} · CPM {f2(mm['cpm'])}")
                L.append(f"     video: gancho 3s {f2(mm['gancho_pct'], 1)}% · retencion a ThruPlay {f2(mm['retencion_pct'], 1)}% · p25 {mm['p25']:.0f} p50 {mm['p50']:.0f} p75 {mm['p75']:.0f} p95 {mm['p95']:.0f} p100 {mm['p100']:.0f} · prom {f2(mm['seg_prom'], 1)} s")
                L.append(f"     embudo: clics {mm['clics']:.0f} (CTR {f2(mm['ctr_enlace'])}%, CPC {f2(mm['cpc_enlace'])}) > visitas {mm['lpv']:.0f} ({f2(mm['tasa_lpv'], 0)}%) > carritos {mm['atc']:.0f} ({f2(mm['tasa_carrito'], 1)}%, {f2(mm['costo_carrito'])} USD c/u) > pagos {mm['ic']:.0f} ({f2(mm['tasa_pago'], 0)}%) > compras {mm['compras']:.0f} ({f2(mm['tasa_compra'], 0)}%) · CPA {f2(mm['cpa'])} · ROAS {f2(mm['roas'])}")
                L.append(f"     social: reacc {mm['reacciones']:.0f} coment {mm['comentarios']:.0f} guardados {mm['guardados']:.0f} · rankings: calidad {mm['ranking_calidad']} / engagement {mm['ranking_engagement']} / conversion {mm['ranking_conversion']}")
                if ad["comparacion"]:
                    L.append("     vs resto de la campana: " + " | ".join(
                        f"{x['eslabon'].split(' (')[0]} {x['tasa_pct']}% vs {x.get('tasa_resto_pct', '-')}% ({x['lectura']})" for x in ad["comparacion"]))
                L.append(f"     eslabon mas flojo: {ad['eslabon_mas_flojo']} · mas fuerte: {ad['eslabon_mas_fuerte']}")
                for r in ad["razones"]:
                    L.append(f"     - {r}")
                if ad["corte_regla29"]:
                    L.append(f"     ! CANDIDATO A CORTE (regla 29, el bot solo reporta): {ad['corte_regla29']}")
                if ad["tendencia"]["dias"]:
                    L.append("     dias: " + " ; ".join(f"{x['dia'][5:]} CTR {x['ctr_enlace']}% gancho {x['gancho_pct']}% gasto {x['gasto']} c {x['compras']:.0f}" for x in ad["tendencia"]["dias"]))
                if ad["ubicaciones"]:
                    L.append("     ubicaciones: " + " ; ".join(f"{x['corte']} g{x['gasto']} ctr{x['ctr_enlace']}% car{x['carritos']:.0f} c{x['compras']:.0f}" for x in ad["ubicaciones"][:5]))
                if ad["edad_genero"]:
                    L.append("     edad/genero: " + " ; ".join(f"{x['corte']} g{x['gasto']} ctr{x['ctr_enlace']}% car{x['carritos']:.0f} c{x['compras']:.0f}" for x in ad["edad_genero"][:5]))
                L.append(f"     pieza: titulo={cr.get('titulo')!r} · texto={str(cr.get('texto'))[:160]!r} · cta={cr.get('cta')} · link={cr.get('link')} · video_id={cr.get('video_id')} · miniatura={'si' if cr.get('miniatura') else 'no'}")
        L.append("")
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--plan", required=True)
    p.add_argument("--dias", type=int, default=30)
    a = p.parse_args()
    plan = json.load(open(os.path.expanduser(a.plan), encoding="utf-8"))
    reglas = plan["reglas"]
    m.SIMULACRO[0] = True      # nada de escritura, pase lo que pase
    for intento in range(10):  # el bot de las 09:00 usa el cerrojo: se espera, no se pisa
        try:
            m._tomar_cerrojo()
            break
        except m.ErrorMeta:
            time.sleep(60)
    hoy = dt.datetime.now(TZ).date()
    os.makedirs(DIR, exist_ok=True)
    cuentas = plan.get("cuentas") or {}
    try:
        if plan.get("descubrir", True):
            for c in m._pedir("GET", "me/adaccounts", {"fields": "id,name,account_status", "limit": 100}).get("data", []):
                if c.get("account_status") == 1 and c.get("name") not in plan.get("excluir", []):
                    cuentas.setdefault(c["name"], c["id"])
        corrida = {"fecha": hoy.isoformat(), "dias": a.dias, "cuentas": []}
        for nombre, act in cuentas.items():
            print(f"== {nombre} ({act})")
            corrida["cuentas"].append(analizar_cuenta(nombre, act, hoy, a.dias, reglas))
    except m.Enfriando as e:
        sys.exit(f"FRENO: {e}")
    except m.ErrorMeta as e:
        sys.exit(f"Meta dijo: {e}\nCorrida cortada. Sin reintentos.")
    previa = None
    prev_files = sorted(f for f in os.listdir(DIR) if f.endswith(".json") and f[:10] < hoy.isoformat())
    if prev_files:
        previa = json.load(open(os.path.join(DIR, prev_files[-1]), encoding="utf-8"))
    base = os.path.join(DIR, hoy.isoformat())
    json.dump(corrida, open(base + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    txt = texto_resumen(corrida, previa)
    open(base + "-resumen.txt", "w", encoding="utf-8").write(txt)
    print(txt[:3000])
    recientes = sum(1 for c in corrida["cuentas"] for ad in c["anuncios"]
                    if any(d["dia"] >= (hoy - dt.timedelta(days=2)).isoformat() and d["gasto"] > 0 for d in ad["tendencia"]["dias"]))
    total = sum(len(c["anuncios"]) for c in corrida["cuentas"])
    print(f"\nanuncios con entrega en 30d: {total} · con gasto en los ultimos 3 dias: {recientes}")
    print(f"HAY_DATOS={recientes}")


if __name__ == "__main__":
    main()
