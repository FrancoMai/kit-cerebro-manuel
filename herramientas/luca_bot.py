#!/usr/bin/env python3
"""luca_bot.py — el bot que EJECUTA lo que ensenó Luca (D32-D34, D38 y regla 29), 1 vez por dia de madrugada.

ORDEN: Franco, 2026-11-21 (chat): "tiene que haber un bot que corra todos los dias a la madrugada
y que ejecute, no solo que lea". Reemplaza para la operacion diaria a escala_madrugada.py (franjas
horarias) y guardia_anuncios.py (ROAS por anuncio), que quedan solo como referencia.

QUE HACE (reglas de Franco 2026-11-23; por CAMPANA, cuentas TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O (2026-12-18; historial de CP CEREBRO y CP CEREBRO 2 solo lectura); ventas REALES de Impultienda; nunca el dia en curso)
  EN PRUEBA  menos de 48 h: no se toca.
  APAGAR 1   48 h sin ninguna venta Y 40 USD gastados en total, CONTANDO HOY (Franco 2026-11-24; escalar sigue con dias cerrados) (si no llego a 40 USD, sigue corriendo).
             Con 1+ ventas: 48 h y 40 USD gastados, y la deja correr hasta 60 USD invertidos en total.
  APAGAR 2   4 dias con ROAS <= 1,12 y >= 40 USD. Si fue ganadora NO se apaga: BIDCAP (copia en pausa con su
             mejor anuncio, limite de puja = su costo por venta, 15 USD/dia; la publica ACTIVA el ejecutor 01:45).
  GANADORA   (Franco 2026-12-14) mercado con 8+ ventas y ROAS real >= 1,8 (pesan mas las ventas): aviso para replicar (una vez).
             Ya no existe la vara de Rumania ROAS >= 3 (ganadora_roas_ro_todos eliminado).
  SENAL      (Franco 2026-12-09, RETIRADA 2026-12-14): ya no se avisa.
             No toca presupuesto ni apaga.
  HUERFANAS  (Franco 2026-12-09) campana creada en los ultimos 4 dias, gasto total 0, en PAUSA o ACTIVA con todos sus
             conjuntos en pausa = "ARMADA EN PAUSA SIN PRENDER": linea en el reporte + Telegram. Solo avisa, nunca prende.
  PROTECCIONES (Franco 2026-12-09) dia con < 1 USD (pago caido, pausa) no cuenta como dia cerrado; ROAS real desde el
             lanzamiento >= 1,5 = no se apaga por 4 dias flojos (PROTEGIDA); apagada con 2+ ventas = VALE REPLICAR
             (Telegram + logs/ofertas-con-senal.md).
  ESCALAR    (Franco 2026-12-14) ROAS 4d sostenido con 5+ ventas: 4-5,5 -> 100 USD, 5,5-6,5 -> 250, 6,5+ -> 400; ROAS >= 1,8 -> +20%; debajo de 1,8 nunca sube; 48 h despues ROAS < 2,1 -> mitad. VIEJO: 48 h corriendo y ROAS > 4 (ultimo dia cerrado o ultimos 3) -> x2 con 5+ ventas (Franco 2026-12-14); ROAS >= 2 con 5+ ventas en 3 dias -> +20%; entre subidas 2 dias.
  BIDCAP     (Franco 2026-11-30) campana cuyo nombre termina en BIDCAP: los dias NO cuentan para apagar. Sin ventas: se apaga con 30 USD gastados en total (con hoy). Con ventas: como las normales (60 USD, 4 dias cerrados, ROAS <= 1,12). 4 dias cerrados con ROAS > 4 -> presupuesto x2, puja igual, repetible (espera 4 dias sin cambios).
  BIDCAP 0$  (Franco 2026-11-30) BIDCAP prendida 24 h+ sin invertir (<1 USD vivo) -> limite de puja +25% en sus conjuntos, presupuesto NO; cada madrugada hasta que gaste.
  Telegram   avisa APAGAR, ESCALAR, GANADORA, BIDCAP y si fallo Impultienda.
  CLAVAR (Franco 2026-12-14): ROAS 4d entre 1,12 y 1,5 -> 10 USD/dia fijo para siempre.
  1 VENTA (Franco 2026-12-14): 48 h y 50 USD con ROAS <= 1,12 -> se apaga. BIDCAP solo con 20+ ventas.
  Solo baja presupuesto al CLAVAR. Jamas borra (salvo los anuncios sobrantes de la copia BIDCAP). Jamas prende nada.

USO
  luca_bot.py                 simulacro: lee todo, decide, NO escribe
  luca_bot.py --vivo          ejecuta de verdad
Todo pasa por meta_ads._pedir (mismo freno, ritmo y libro). Cualquier error de Meta corta la corrida.
"""
import argparse
import re
import ventas_conciliadas as vc
import cuentas_meta as cm   # Franco 2026-12-18: 3 cuentas nuevas; viejas solo lectura (historial)
import datetime as dt
import json
from pathlib import Path
import os
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m  # noqa: E402


class g:  # lectores copiados de guardia_anuncios.py (retirado 2026-11-23)
    COMPRAS = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")

    @staticmethod
    def _paginar(ruta, params):
        """Todas las paginas de un listado de la Graph API, como dict por id."""
        out, pag = {}, dict(params)
        while True:
            res = m._pedir("GET", ruta, pag)
            for x in res.get("data", []):
                out[x.get("id") or x.get("ad_id")] = x
            sig = (res.get("paging") or {}).get("cursors", {}).get("after")
            if not sig or not (res.get("paging") or {}).get("next"):
                return out
            pag["after"] = sig


AR = ZoneInfo("America/Argentina/Buenos_Aires")
H = os.path.expanduser("~/herramientas")
PLAN = os.path.join(H, "luca-bot-plan.json")
ESTADO = os.path.join(m.LOGS, "bot-luca-estado.json")
LOG = os.path.join(m.LOGS, "bot-luca.jsonl")
REPORTE = os.path.join(m.LOGS, "bot-luca-ultimo.md")

DEFECTO = {
    "cuenta": cm.TESTEOS,               # Franco 2026-12-18: TESTEOS GLOBAL; ESCALA Winners y ESCALA GLOBAL S/O con --cuenta (escala-vuelta.ps1)
    "gana_roas": 1.12,                  # break-even o menos
    "horas_apagado": 48,                # APAGAR 1: 48 h sin ninguna venta
    "ventana_dias": 4,                  # Franco 2026-11-23: 4 dias cerrados
    "min_gasto": 40.0,                  # Franco 2026-11-23: 40 USD en esos 4 dias
    "min_gasto_sin_venta": 40.0,        # Franco 2026-11-23 (ajuste): sin ventas, apagar solo con 40 USD gastados en total
    "min_gasto_con_venta": 60.0,        # Franco 2026-11-23 (ajuste): con 1+ ventas, esperar hasta 60 USD invertidos en total
    "escala_roas": 2.0,                 # +20% con ROAS >= 2 (tambien > 4 con menos de 5 ventas)
    "escala_pct": 0.20,
    "escala_cada_dias": 2,              # Franco 2026-11-24: se mide con los ultimos 3 dias cerrados
    "escala_ventana": 3,                # Franco 2026-11-24: ESCALA = ultimos 3 dias, >= 5 ventas: ROAS>=4 x2, ROAS>=2 +20%
    "doble_roas": 4.0,                  # x2 con ROAS >= 4 y >= 5 ventas
    "doble_ventas": 5,
    "ganadora_roas": 1.8,               # Franco 2026-12-14: ganadora = 8+ ventas y ROAS real >= 1,8
    "ganadora_ventas": 8,               # Franco 2026-12-14: ganadora = MERCADO con 8+ ventas y ROAS real >= 1,8 (pesan mas las ventas); la replica la ejecuta replica_auto.py
    # "ganadora_roas_ro_todos" (Rumania ROAS >= 3) eliminado por Franco 2026-12-09
    "senal_min_ventas": 2,              # Franco 2026-12-09: SENAL = ROAS entre 1,12 y 1,8 con 2+ ventas en 4 dias cerrados
    "huerfana_dias": 4,                 # Franco 2026-12-09: campana armada en pausa en los ultimos 4 dias y sin gasto = aviso
    "bidcap_presupuesto_cent": 1500,    # campana con limite de puja: 15 USD/dia, publicada activa (ejecutor 01:45)
    "bidcap_apaga_dias": 3,             # sin uso desde 2026-11-30 (Franco: los dias no cuentan para apagar BIDCAP)
    "bidcap_sube_dias": 4,              # Franco 2026-11-30: BIDCAP con ROAS > 4 en 4 dias cerrados -> x2 presupuesto, puja igual
    "bidcap_sube_roas": 4.0,
    "bidcap_sube_pct": 1.00,            # Franco 2026-11-30: x2 presupuesto (antes +20% puja y presupuesto)
    "bidcap_apaga_sin_venta_usd": 30.0, # Franco 2026-11-30: BIDCAP sin ventas se apaga con 30 USD gastados, sin importar dias
    "bidcap_destrabe_pct": 0.25,        # Franco 2026-11-30: BIDCAP 24 h sin invertir -> puja +25% (presupuesto no)
    "bidcap_destrabe_min_usd": 1.0,
    "max_pausas": 6,
    "dia_activo_min_usd": 1.0,          # Franco 2026-12-09: dia con < 1 USD (pago caido, pausa) NO cuenta como dia cerrado
    "protege_roas_total": 1.5,          # Franco 2026-12-09: ROAS real desde el lanzamiento >= 1,5 = no se apaga por una mala racha
    "senal_ventas": 2,
    "sube20_roas": 1.8,                 # Franco 2026-12-14: +20% desde ROAS 1,8 (debajo, nunca se sube)
    "revisa_roas_min": 2.1,
    "mantiene_pct": 0.9,                # Franco 2026-12-14: "se mantiene o baja muy poquito" = ROAS 48 h >= 90% del ROAS con que se subio             # Franco 2026-12-14: 48 h tras una subida, ROAS de esas 48 h < 2,1 -> presupuesto a la mitad
    # Franco 2026-12-14: BIDCAP solo para campanas con 20+ ventas que caen a break-even o menos
    "bidcap_min_ventas": 20,
    # Franco 2026-12-14: 1 sola venta, 48 h desde el primer USD y 50 USD gastados con ROAS <= break-even = perdedora, se apaga
    "una_venta_min_usd": 50.0,
    # Franco 2026-12-14: CLAVAR = poca ganancia pero ganancia (ROAS 4d entre 1,12 y 1,5) -> 10 USD/dia fijo para siempre
    "clavar_roas_max": 1.5,
    "clavar_cent": 1000,
                  # Franco 2026-12-09: apagada con 2+ ventas = oferta con senal, vale replicar en otros mercados
}



def sin_subir_hoy(P, c, hoy):
    """Bloqueo de subidas: dia entero (sin_subir_presupuesto) o por oferta
    (sin_subir_ofertas: [{"fecha": "YYYY-MM-DD", "patrones": ["S/O", ...]}], Franco 2026-12-11)."""
    if P.get("sin_subir_presupuesto") == hoy.isoformat():
        return True
    nom = (c.get("name") or "").lower()
    for b in P.get("sin_subir_ofertas") or []:
        if b.get("fecha") == hoy.isoformat() and any(x.lower() in nom for x in b.get("patrones", [])):
            return True
    return False

def cargar_plan():
    p = dict(DEFECTO)
    if os.path.exists(PLAN):
        p.update(json.load(open(PLAN, encoding="utf-8")))
    return p


def cargar_estado():
    if os.path.exists(ESTADO):
        return json.load(open(ESTADO, encoding="utf-8"))
    return {}


def guardar_estado(e):
    os.makedirs(m.LOGS, exist_ok=True)
    tmp = ESTADO + ".tmp"
    json.dump(e, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    os.replace(tmp, ESTADO)


def parse_t(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z").astimezone(AR)


def valor(x):
    """Valor de un action con atribucion 7d_click si viene, si no el total."""
    return float(x.get("7d_click", x["value"]))


def suma(lista, tipos):
    for t in tipos:
        for x in (lista or []):
            if x.get("action_type") == t:
                return valor(x)
    return 0.0


def leer(act, hoy):
    camps = g._paginar(f"{act}/campaigns", {
        "fields": "name,effective_status,daily_budget,lifetime_budget,start_time,created_time",
        "limit": 200, "effective_status": json.dumps(["ACTIVE"])})
    sets = g._paginar(f"{act}/adsets", {
        "fields": "name,campaign_id,effective_status,daily_budget,start_time,bid_amount,bid_strategy", "limit": 200,
        "effective_status": json.dumps(["ACTIVE"])})
    return camps, sets


# HISTORIAL DE CUENTAS VIEJAS (Franco 2026-12-18): las campanas migradas a las cuentas nuevas tienen EL MISMO nombre
# que en CP CEREBRO / CP CEREBRO 2 (deshabilitadas). Su vida, gasto y ventas siguen: se leen (solo GET) las campanas
# viejas de igual nombre y se suman. Nunca se escribe en una cuenta vieja.
VIEJAS_DE = {}   # cid nuevo -> [(cid viejo, inicio viejo)]


def mapa_viejas():
    out = {}
    for act in cm.VIEJAS:
        try:
            for x in _lista(f"{act}/campaigns", {"fields": "name,start_time,created_time", "limit": 500}):
                t = x.get("start_time") or x.get("created_time")
                out.setdefault(cm.norm_nombre(x.get("name")), []).append((x["id"], parse_t(t) if t else None))
        except Exception as ex:
            print(f"historial {cm.VIEJAS[act]}: no pude leer", str(ex)[:120])
    return out


def dias_campana(act, cid, desde, ayer):
    """Fila por dia cerrado: {fecha: (gasto, compras, valor)} de esa campana (+ su gemela vieja, misma fecha sumada)."""
    out = _dias_uno(cid, desde, ayer)
    for vid, _ in VIEJAS_DE.get(cid, []):
        try:
            for d, f in _dias_uno(vid, desde, ayer).items():
                a0 = out.get(d, (0, 0, 0))
                out[d] = (a0[0] + f[0], a0[1] + f[1], a0[2] + f[2])
        except Exception as ex:
            print("historial viejo", vid, str(ex)[:100])
    return out


def _dias_uno(cid, desde, ayer):
    res = m._pedir("GET", f"{cid}/insights", {
        "time_increment": 1, "limit": 100, "fields": "spend,actions,action_values",
        "action_attribution_windows": json.dumps(["7d_click"]),
        "time_range": json.dumps({"since": desde.isoformat(), "until": ayer.isoformat()})})
    out = {}
    for f in res.get("data", []):
        d = dt.date.fromisoformat(f["date_start"])
        out[d] = (float(f.get("spend", 0)),
                  suma(f.get("actions"), g.COMPRAS), suma(f.get("action_values"), g.COMPRAS))
    return out


def primera_hora(cid, dia):
    """Hora (0-23) del primer gasto del dia indicado (campana nueva o su gemela vieja), o None."""
    for x in [cid] + [v for v, _ in VIEJAS_DE.get(cid, [])]:
        h = _primera_hora_uno(x, dia)
        if h is not None:
            return h
    return None


def _primera_hora_uno(cid, dia):
    try:
        res = m._pedir("GET", f"{cid}/insights", {
            "breakdowns": "hourly_stats_aggregated_by_advertiser_time_zone", "limit": 30,
            "fields": "spend", "time_range": json.dumps({"since": dia.isoformat(), "until": dia.isoformat()})})
        horas = sorted(int(f["hourly_stats_aggregated_by_advertiser_time_zone"][:2])
                       for f in res.get("data", []) if float(f.get("spend", 0)) > 0)
        return horas[0] if horas else None
    except m.ErrorMeta:
        return None


def agrega(filas, fechas):
    g_ = sum(filas.get(d, (0, 0, 0))[0] for d in fechas)
    c_ = sum(filas.get(d, (0, 0, 0))[1] for d in fechas)
    v_ = sum(filas.get(d, (0, 0, 0))[2] for d in fechas)
    return g_, c_, (v_ / g_ if g_ else 0.0)


IMPUL = os.environ.get("IMPUL_VENTAS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "impul-ventas.json")


def _lista(ruta, params):
    """Todas las paginas de un listado de la Graph API, como LISTA (insights no traen id)."""
    out, pag = [], dict(params)
    for _ in range(60):
        res = m._pedir("GET", ruta, pag) or {}
        out += res.get("data", [])
        sig = (res.get("paging") or {}).get("cursors", {}).get("after")
        if not sig or not (res.get("paging") or {}).get("next"):
            break
        pag["after"] = sig
    return out


def tienda_campanas(act, impul, ayer):
    """(camp_subs, meta_dia, alias): subdominios/dominios de las URLs de los anuncios de cada campana, y compras/gasto de Meta
    por campana y dia (para repartir una tienda entre varias campanas). Franco 2026-12-12."""
    subs, md, alias = {}, {}, {}
    try:
        for ad in _lista(f"{act}/ads", {"fields": "name,campaign_id,creative{object_story_spec,asset_feed_spec,link_url,object_url}", "limit": 200}):
            # Franco 2026-12-12: el nombre del anuncio guarda el nombre VIEJO de la campana (renombradas, posts sin URL)
            an = re.sub(r"^\s*P[SC]\s*-\s*", "", ad.get("name") or "")
            an = re.sub(r"\s*-\s*V\d+\s*$", "", an).strip()
            if an:
                alias.setdefault(ad["campaign_id"], set()).add(an)
            txt = json.dumps(ad.get("creative") or {}).lower()
            hs = set(re.findall(r"//(?:www\.)?([a-z0-9-]+)\.impultienda\.ar", txt))
            hs |= {h for h in re.findall(r"https?://(?:www\.)?([a-z0-9.-]+\.[a-z]{2,})", txt)
                   if not any(x in h for x in ("impultienda", "facebook", "fb.", "instagram", "fbcdn"))}
            if hs:
                subs.setdefault(ad["campaign_id"], set()).update(hs)
    except Exception as ex:
        print("anuncios para tienda<->campana: no pude leer", str(ex)[:120])
    try:
        for f in _lista(f"{act}/insights", {"level": "campaign", "time_increment": 1, "limit": 500,
                                                 "fields": "campaign_id,spend,actions,action_values", "action_attribution_windows": json.dumps(["7d_click"]),
                                                 "time_range": json.dumps({"since": impul["desde"], "until": ayer.isoformat()})}):
            md[(f["campaign_id"], f["date_start"])] = (suma(f.get("actions"), g.COMPRAS), float(f.get("spend") or 0),
                                                       suma(f.get("action_values"), g.COMPRAS))
    except Exception as ex:
        print("insights por dia: no pude leer", str(ex)[:120])
    viejo_a_nuevo = {v: n for n, l in VIEJAS_DE.items() for v, _ in l}
    for actv in (cm.VIEJAS if viejo_a_nuevo else []):   # Franco 2026-12-18: historial de la gemela vieja (solo lectura)
        try:
            for f in _lista(f"{actv}/insights", {"level": "campaign", "time_increment": 1, "limit": 500,
                                                  "fields": "campaign_id,spend,actions,action_values", "action_attribution_windows": json.dumps(["7d_click"]),
                                                  "time_range": json.dumps({"since": impul["desde"], "until": ayer.isoformat()})}):
                nid = viejo_a_nuevo.get(f["campaign_id"])
                if not nid:
                    continue
                k = (nid, f["date_start"]); a0 = md.get(k, (0, 0, 0))
                md[k] = (a0[0] + suma(f.get("actions"), g.COMPRAS), a0[1] + float(f.get("spend") or 0),
                         a0[2] + suma(f.get("action_values"), g.COMPRAS))
        except Exception as ex:
            print("historial viejo insights", actv, str(ex)[:100])
    return subs, md, alias


def cargar_impul(hoy):
    """Ventas REALES de Impultienda (impul_ventas.py). None si falta o es vieja: sin ella no se apaga ni escala."""
    try:
        with open(IMPUL, encoding="utf-8") as fh:
            d = json.load(fh)
        gen = dt.datetime.fromisoformat(d["generado"])
        if (dt.datetime.now(dt.timezone.utc) - gen).total_seconds() > 20 * 3600:
            return None
        return d
    except Exception:
        return None


def con_impul(filas, impul, c, emp=None):
    """Reemplaza compras y valor de Meta por las ventas de Impultienda (utm_campaign emparejado con
    ventas_conciliadas.Emparejador: id, nombre normalizado, prefijo unico o tienda; Franco 2026-12-12).
    Devuelve (filas, ventas_impul_total, compras_meta_total, ingresos_impul, valor_meta, notas_emparejado)."""
    if emp is None:
        emp = vc.Emparejador({c["id"]: c["name"]}, impul)
    out, ti, tm, ii, vm, notas = {}, 0, 0, 0.0, 0.0, set()
    for d, (gasto, comp, val) in filas.items():
        if d.isoformat() < impul["desde"]:
            out[d] = (gasto, comp, val)   # fuera de lo leido en Impultienda: queda el dato de Meta
            continue
        o = emp.dia(d.isoformat())[0].get(c["id"]) or [0, 0.0, set()]
        out[d] = (gasto, float(o[0]), float(o[1]))
        notas |= o[2]
        ti += o[0]; ii += o[1]
        tm += comp; vm += val
    return out, ti, tm, ii, vm, sorted(notas)


def cambios_presupuesto(act, ahora):
    """Ultimo cambio de presupuesto (fecha AR) por objeto en los ultimos 8 dias, leido del historial
    de la cuenta: asi el bot respeta lo que Franco o Claude subieron a mano."""
    desde = (ahora - dt.timedelta(days=8)).strftime("%Y-%m-%d")
    out, params, paginas = {}, {"limit": 200, "fields": "event_type,object_id,date_time_in_timezone,event_time",
                                "since": desde}, 0
    while paginas < 6:
        res = m._pedir("GET", f"{act}/activities", params)
        for x in res.get("data", []):
            if "budget" in x.get("event_type", ""):
                t = dt.datetime.fromisoformat(x["event_time"].replace("Z", "+00:00")).astimezone(AR).date()                     if "event_time" in x else None
                if t and (x["object_id"] not in out or t > out[x["object_id"]]):
                    out[x["object_id"]] = t
        sig = (res.get("paging") or {}).get("cursors", {}).get("after")
        if not sig or not (res.get("paging") or {}).get("next"):
            break
        params["after"] = sig
        paginas += 1
    return out


def objeto_presupuesto(c, sets):
    if c.get("daily_budget"):
        return c["id"], int(c["daily_budget"])
    hijos = [s for s in sets.values() if s["campaign_id"] == c["id"] and s.get("daily_budget")]
    if len(hijos) == 1:
        return hijos[0]["id"], int(hijos[0]["daily_budget"])
    return None, None


def gasto_total_vivo(cid):
    """(gasto total desde siempre INCLUYENDO hoy, compras de Meta) de una campana + su gemela vieja; (None, 0) si falla."""
    g0, c0 = _gasto_uno(cid)
    if g0 is None:
        return None, 0
    for vid, _ in VIEJAS_DE.get(cid, []):
        g1, c1 = _gasto_uno(vid)
        g0 += g1 or 0.0; c0 += c1 or 0.0
    return g0, c0


def _gasto_uno(cid):
    try:
        d = m._pedir("GET", f"{cid}/insights", {"fields": "spend,actions", "date_preset": "maximum"}).get("data", [])
        if not d:
            return 0.0, 0.0
        comp = sum(float(a["value"]) for a in d[0].get("actions", []) if a["action_type"] in g.COMPRAS)
        return float(d[0]["spend"]), comp
    except Exception:
        return None, 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--vivo", action="store_true")
    ap.add_argument("--cuenta", help="otra cuenta (Franco 2026-12-18: ESCALA Winners act_<CUENTA_META>, ESCALA GLOBAL S/O act_<CUENTA_META>)")
    ap.add_argument("--avisar", action="store_true", help="en simulacro, igual manda el Telegram")
    a = ap.parse_args()
    P = cargar_plan()
    global REPORTE
    if a.cuenta:
        P["cuenta"] = a.cuenta
        REPORTE = REPORTE.replace(".md", "-" + a.cuenta.replace("act_", "") + ".md")
    m.SIMULACRO[0] = not a.vivo
    m._tomar_cerrojo()
    ahora = dt.datetime.now(AR)
    hoy = ahora.date()
    ayer = hoy - dt.timedelta(days=1)
    estado = cargar_estado()
    impul = cargar_impul(hoy)
    if impul is None:   # Franco 2026-12-12: si la fuente falla se reintenta (lectura nueva por el conector) antes de rendirse
        try:
            import subprocess
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "impul_ventas_v2.py"),
                            "--salida", IMPUL], timeout=3000)
        except Exception as ex:
            print("reintento Impultienda fallo:", ex)
        impul = cargar_impul(hoy)
    act = m._cuenta(P["cuenta"])
    lineas = [f"# Bot de Luca · {ahora:%Y-%m-%d %H:%M} · modo {'VIVO' if a.vivo else 'SIMULACRO'} · cuenta {act}", ""]
    pausadas = 0
    avisos = []
    FUENTES = {}
   # cid -> texto con la cifra de cada fuente (Franco 2026-12-12: cada numero dice de donde sale)

    def anotar(c, veredicto, motivo, accion="nada", extra=None):
        reg = {"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "campana": c["id"],
               "nombre": c["name"], "veredicto": veredicto, "motivo": motivo, "accion": accion,
               "modo": "vivo" if a.vivo else "simulacro", **(extra or {})}
        os.makedirs(m.LOGS, exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(reg, ensure_ascii=False) + "\n")
        fu = FUENTES.get(c["id"])
        if fu:
            reg["fuentes"] = fu
        linea = f"- **{veredicto}** {c['name'][:46]}: {motivo}" + (f" -> {accion}" if accion != "nada" else "") + (f" [fuentes: {fu}]" if fu else "")
        lineas.append(linea)
        print(linea)
        if veredicto in ("APAGAR", "ESCALAR", "GANADORA", "BIDCAP"):
            avisos.append(linea)


    def armar_bidcap(c, e, cerrados, g_tot, c_tot, detalle):
        """Ex ganadora en break-even: su mejor anuncio va a una copia de la campana con limite de puja,
        15 USD/dia, publicada ACTIVA por el ejecutor 01:45 (Franco 2026-11-26: no se deja en borrador). La original no se toca."""
        cid = c["id"]
        puja = max(100, int(round(g_tot / max(c_tot, 1) * 100)))   # costo por venta real de su historia
        filas = m._pedir("GET", f"{cid}/insights", {
            "level": "ad", "limit": 100, "fields": "ad_id,ad_name,spend,actions",
            "action_attribution_windows": json.dumps(["7d_click"]),
            "time_range": json.dumps({"since": cerrados[0].isoformat(), "until": cerrados[-1].isoformat()})}).get("data", [])
        if not filas:
            anotar(c, "BIDCAP", f"ex ganadora en break-even pero no pude leer sus anuncios: lo arma Claude. {detalle}")
            return
        def clave(f):
            v = suma(f.get("actions"), g.COMPRAS)
            return (v, -(float(f.get("spend", 0)) / v) if v else -1e9)
        mejor = max(filas, key=clave)
        txt = f"mejor anuncio '{mejor['ad_name'][:40]}', limite de puja {puja/100:.2f} USD, 15 USD/dia, ACTIVA desde manana 00:00"
        if not a.vivo:
            anotar(c, "BIDCAP", f"armaria campana con limite de puja: {txt}. {detalle}")
            return
        # (Franco 2026-11-28, "nunca mas"): el token del bot NO puede crear anuncios (app en modo desarrollo,
        # error 1885183, y sin permiso de anunciante en la pagina, 1885499). El bot NO copia nada por API:
        # deja la orden en logs/bidcap-pendiente.json y la arma el ejecutor 01:45 por el conector
        # (bidcap-ejecutor.ps1, receta 02-notas/procedimiento-armar-bidcap-copia-campana.md).
        ruta = Path(__file__).parent / "logs" / "bidcap-pendiente.json"
        try:
            pend = json.loads(ruta.read_text(encoding="utf8")) if ruta.exists() else []
        except Exception:
            pend = []
        if not any(x.get("campana_origen") == cid for x in pend):
            pend.append({"campana_origen": cid, "nombre": c["name"], "mejor_anuncio": mejor["ad_id"],
                         "puja_cent": puja, "presupuesto_cent": P["bidcap_presupuesto_cent"], "fecha": hoy.isoformat()})
            ruta.write_text(json.dumps(pend, ensure_ascii=False, indent=1), encoding="utf8")
        e["bidcap"] = "PENDIENTE-EJECUTOR"
        anotar(c, "BIDCAP", f"ex ganadora en break-even: orden dejada al ejecutor 01:45 (conector) para armar la campana con limite de puja ({txt}). {detalle}")

    if impul is None:
        avisos.append("- SIN IMPULTIENDA: fallo la lectura de ventas reales; hoy el bot no apago ni escalo nada. Claude lo revisa.")
    emp = None
    try:
        camps, sets = leer(act, hoy)
        if act in cm.VIEJAS:
            raise SystemExit(f"FRENADO: {act} es una cuenta vieja deshabilitada (solo lectura, Franco 2026-12-18)")
        hist = mapa_viejas()
        for cid_, c_ in camps.items():
            vs = [x for x in hist.get(cm.norm_nombre(c_["name"]), []) if x[0] != cid_]
            if vs:
                VIEJAS_DE[cid_] = vs
                ev = next((estado[v] for v, _ in vs if v in estado), None)
                if cid_ not in estado and ev:
                    estado[cid_] = dict(ev)   # subida/CLAVAR/BIDCAP de la vieja siguen en la nueva
        print(f"historial: {len(VIEJAS_DE)} campanas con gemela en CP CEREBRO/CP CEREBRO 2 (solo lectura)")
        try:   # todas las campanas de la cuenta (pausadas incluidas) para que el prefijo unico no se confunda
            nombres = {x["id"]: x["name"] for x in _lista(f"{act}/campaigns", {"fields": "name", "limit": 500})}
        except Exception:
            nombres = {}
        nombres.update({k: v["name"] for k, v in camps.items()})
        emp = vc.Emparejador(nombres, impul, *tienda_campanas(act, impul, ayer)) if impul else None   # subs, meta_dia, alias
        cambios = cambios_presupuesto(act, ahora)
        print(f"{len(camps)} campanas activas en {act}")
        for cid, c in camps.items():
            c["id"] = cid
            inicios = [parse_t(s["start_time"]) for s in sets.values()
                       if s["campaign_id"] == cid and s.get("start_time")]
            inicio = min(inicios) if inicios else parse_t(c.get("start_time") or c["created_time"])
            ini_v = [t for _, t in VIEJAS_DE.get(cid, []) if t]
            if ini_v:   # Franco 2026-12-18: migrada = su vida empieza en la campana vieja
                inicio = min([inicio] + ini_v)
            # Franco 2026-11-24: campana relanzada = su vida empieza en esa fecha (plan "reinicios": {id: "YYYY-MM-DD"})
            rein = (P.get("reinicios") or {}).get(cid)
            if rein:
                ri = dt.datetime.combine(dt.date.fromisoformat(rein), dt.time(0, 0), AR)
                inicio = max(inicio, ri)
            # ---- ORDENES PUNTUALES DE FRANCO (2026-12-02): plan "ordenes": [{fecha, nombre, accion: "x2"|"fijar_usd", usd}]
            # Se ejecutan UNA vez, el dia indicado, aunque la campana no tenga dias cerrados. Pisan el resto de las reglas ese dia.
            ord_ = [o for o in (P.get("ordenes") or []) if o.get("fecha") == hoy.isoformat()
                    and c["name"].strip().startswith(o["nombre"]) and not estado.get(cid, {}).get("orden_" + o["fecha"])]
            if ord_:
                o = ord_[0]
                if sin_subir_hoy(P, c, hoy):
                    anotar(c, "ORDEN", f"orden {o['accion']} NO aplicada (Franco 2026-12-08: el bot NO sube presupuestos; solo apaga y amplia idioma)")
                    continue
                obj_o, cent_o = objeto_presupuesto(c, sets)
                if not obj_o:
                    anotar(c, "ORDEN", f"orden de Franco {o['accion']}: presupuesto no diario/ambiguo, revisar a mano")
                    continue
                nuevo_o = cent_o * 2 if o["accion"] == "x2" else int(round(float(o["usd"]) * 100))
                if nuevo_o > cent_o:   # jamas baja
                    m._pedir("POST", obj_o, cuerpo={"daily_budget": nuevo_o})
                    if a.vivo:
                        rel = int(m._pedir("GET", obj_o, {"fields": "daily_budget"}).get("daily_budget", 0))
                        if rel != nuevo_o:
                            raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {nuevo_o} en {obj_o}")
                        eo = estado.setdefault(cid, {})
                        eo.update({"ultimo_cambio": hoy.isoformat(), "presupuesto_cent": nuevo_o, "orden_" + o["fecha"]: True})
                    anotar(c, "ESCALAR", f"ORDEN DE FRANCO {o['fecha']} ({o['accion']})", f"presupuesto {cent_o/100:.2f} -> {nuevo_o/100:.2f} USD/dia",
                           {"objeto": obj_o, "antes_cent": cent_o, "despues_cent": nuevo_o})
                    avisos.append(f"- **ORDEN DE FRANCO** {c['name'][:46]}: {cent_o/100:.0f} -> {nuevo_o/100:.0f} USD/dia")
                else:
                    anotar(c, "ORDEN", f"orden de Franco no aplicada: presupuesto actual {cent_o/100:.2f} ya es >= {nuevo_o/100:.2f}")
                continue
            # ---- BIDCAP SIN ARRANCAR (Franco 2026-11-30): 24 h prendida y no invierte -> limite de puja +25%
            # en sus conjuntos, NUNCA el presupuesto. Se repite cada madrugada (24 h entre subidas) hasta que gaste.
            if c["name"].strip().upper().endswith("BIDCAP") and (ahora - inicio).total_seconds() >= 24 * 3600:
                g_v, _ = gasto_total_vivo(cid)
                if g_v is not None and g_v < P["bidcap_destrabe_min_usd"]:
                    e0 = estado.setdefault(cid, {})
                    ult = e0.get("bid_destrabe")
                    if ult and (hoy - dt.date.fromisoformat(ult)).days < 1:
                        anotar(c, "BIDCAP", f"sin invertir ({g_v:.2f} USD); la puja ya se subio hoy, espera 24 h")
                        continue
                    hijos = [(i_, s_) for i_, s_ in sets.items() if s_["campaign_id"] == cid and s_.get("bid_amount")]
                    if not hijos:
                        anotar(c, "BIDCAP", f"sin invertir ({g_v:.2f} USD) y no encuentro conjunto con limite de puja: revisar")
                        continue
                    f_d = 1 + P["bidcap_destrabe_pct"]
                    txt = []
                    for i_, s_ in hijos:
                        vieja = int(s_["bid_amount"])
                        nueva = int(round(vieja * f_d))
                        m._pedir("POST", i_, cuerpo={"bid_amount": nueva})
                        if a.vivo:
                            rel = m._pedir("GET", i_, {"fields": "bid_amount,effective_status"})
                            if int(rel.get("bid_amount", 0)) != nueva:
                                raise m.ErrorMeta(f"BIDCAP destrabe: releido {rel} != {nueva} en {i_}")
                        txt.append(f"puja {vieja/100:.2f}->{nueva/100:.2f} USD")
                    if a.vivo:
                        e0["bid_destrabe"] = hoy.isoformat()
                    anotar(c, "BIDCAP", f"24 h+ sin invertir ({g_v:.2f} USD): limite de puja +{int(P['bidcap_destrabe_pct']*100)}%, presupuesto sin tocar",
                           "; ".join(txt))
                    continue
            if inicio > ahora or inicio.date() > ayer:
                anotar(c, "ESPERAR", f"todavia no tiene dias cerrados (arranca {inicio:%d/%m %H:%M})")
                continue
            # primer dia con gasto real (por si se prendio despues de la hora programada)
            filas_todas = dias_campana(act, cid, inicio.date(), ayer) if inicio.date() <= ayer else {}
            con_gasto = sorted(d for d, f in filas_todas.items() if f[0] > 0)
            if not con_gasto:
                anotar(c, "ESPERAR", "sin gasto en dias cerrados todavia (si sigue asi, revisar aprobacion de anuncios)")
                continue
            # ---- Franco 2026-11-23: decide con las ventas REALES de Impultienda, Meta solo corrobora.
            if impul is None:
                anotar(c, "SIN IMPULTIENDA", "fallo la lectura de ventas reales: hoy no se apaga ni se escala")
                continue
            # VENTAS REALES (Franco 2026-12-12, "siempre", nunca frena por datos faltantes): total de la TIENDA de Impultienda,
            # emparejada tienda<->campana por subdominio de la URL del anuncio; Utmiflow (utm_campaign) y compras de Meta
            # solo reparten entre campanas de la misma tienda y cruzan. ROAS real = ventas de la tienda / gasto Meta.
            filas_todas, v_impul, c_meta, i_impul, val_meta, notas_emp = con_impul(filas_todas, impul, c, emp)
            FUENTES[cid] = (f"Impultienda {v_impul:.1f} ventas {i_impul:.2f} USD desde {impul['desde']} ("
                            + (", ".join(notas_emp)[:90] or "utm exacto") + f"); Meta 7d_click {c_meta:.0f} compras {val_meta:.2f} USD (cruce)")
            d0 = con_gasto[0]
            h0 = primera_hora(cid, d0)
            arranque = dt.datetime.combine(d0, dt.time(h0 or 0), AR)
            if inicio > arranque:
                arranque = inicio
            horas = (ahora - arranque).total_seconds() / 3600
            cerrados = [d0 + dt.timedelta(days=i) for i in range((ayer - d0).days + 1)]
            # Franco 2026-12-09 (Platouri RO): dia sin gasto real (pago caido, pausada) no cuenta en ninguna ventana
            cerrados = [d for d in cerrados if d == d0 or filas_todas.get(d, (0, 0, 0))[0] >= P["dia_activo_min_usd"]]
            n = len(cerrados)
            minimo_dias = 2 if h0 is not None else 3
            if horas < P["horas_apagado"] or n < minimo_dias:
                anotar(c, "EN PRUEBA", f"{horas:.0f} h de {P['horas_apagado']} ({n} dias cerrados): no se toca")
                continue
            g_tot, c_tot, r_tot = agrega(filas_todas, cerrados)
            e = estado.setdefault(cid, {})
            # REVISION 48 h (Franco 2026-12-14): toda subida se vigila; pasadas 48 h se mira SOLO el ROAS de esas 48 h:
            # < 2,1 -> el presupuesto que se le puso va a la mitad (100->50, 250->125, 400->200). Se anota siempre.
            sub = e.get("subida")
            if sub and not sub.get("revisada"):
                f0 = dt.date.fromisoformat(sub["fecha"])
                if ayer >= f0 + dt.timedelta(days=1):
                    d48 = [f0, f0 + dt.timedelta(days=1)]
                    g48, c48, r48 = agrega(filas_todas, d48)
                    obj_r, cent_r = objeto_presupuesto(c, sets)
                    txt48 = f"48 h tras subir a {sub['cent']/100:.0f} USD: gasto {g48:.2f} USD, {c48:.0f} ventas Impultienda, ROAS {r48:.2f}"
                    if r48 < P["revisa_roas_min"] and obj_r:
                        mitad = sub["cent"] // 2
                        m._pedir("POST", obj_r, cuerpo={"daily_budget": mitad})
                        if a.vivo:
                            rel = int(m._pedir("GET", obj_r, {"fields": "daily_budget"}).get("daily_budget", 0))
                            if rel != mitad:
                                raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {mitad} en {obj_r}")
                            e.update({"ultimo_cambio": hoy.isoformat(), "presupuesto_cent": mitad})
                        anotar(c, "BAJAR MITAD", f"{txt48} < {P['revisa_roas_min']}: presupuesto a la mitad",
                               f"presupuesto {cent_r/100:.2f} -> {mitad/100:.2f} USD/dia", {"objeto": obj_r, "antes_cent": cent_r, "despues_cent": mitad})
                        res = f"BAJADA A LA MITAD {mitad/100:.2f}"
                    elif obj_r and r48 >= P["mantiene_pct"] * float(sub.get("roas_ref") or 0) and not sin_subir_hoy(P, c, hoy):
                        # CADENA (Franco 2026-12-14): el ROAS se mantiene (o baja muy poco) en las 48 h -> se vuelve a subir, sin minimo
                        # de ventas: tipo "20" -> +20% otra vez; tipo "fuerte" (ROAS 4+) -> x2. Y asi cada 48 h hasta que el ROAS baje.
                        fuerte = sub.get("tipo") == "fuerte"
                        nuevo_r = int(round(cent_r * (2.0 if fuerte else 1 + P["escala_pct"])))
                        m._pedir("POST", obj_r, cuerpo={"daily_budget": nuevo_r})
                        mot_r = ("x2" if fuerte else "+20%") + " en cadena"
                        if a.vivo:
                            rel = int(m._pedir("GET", obj_r, {"fields": "daily_budget"}).get("daily_budget", 0))
                            if rel != nuevo_r:
                                raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {nuevo_r} en {obj_r}")
                            sub["revisada"] = hoy.isoformat()
                            with open(os.path.join(m.LOGS, "subidas-presupuesto.md"), "a", encoding="utf-8") as fh:
                                fh.write(f"- {hoy.isoformat()} REVISION {c['name'][:60]} | {txt48} | SE MANTIENE -> {mot_r} {cent_r/100:.2f} -> {nuevo_r/100:.2f}\n")
                            e.update({"ultimo_cambio": hoy.isoformat(), "presupuesto_cent": nuevo_r,
                                      "subida": {"fecha": hoy.isoformat(), "antes_cent": cent_r, "cent": nuevo_r, "motivo": mot_r,
                                                 "revisada": False, "tipo": sub.get("tipo"), "roas_ref": round(r48, 2)}})
                        anotar(c, "ESCALAR", f"{txt48}: el ROAS se mantiene -> {mot_r}", f"presupuesto {cent_r/100:.2f} -> {nuevo_r/100:.2f} USD/dia",
                               {"objeto": obj_r, "antes_cent": cent_r, "despues_cent": nuevo_r})
                        continue
                    else:
                        anotar(c, "SUBIDA OK", txt48 + " (bajo pero sobre 2,1: se mantiene el presupuesto; siguen las reglas normales)")
                        res = "SE MANTIENE"
                    if a.vivo:
                        sub["revisada"] = hoy.isoformat()
                        with open(os.path.join(m.LOGS, "subidas-presupuesto.md"), "a", encoding="utf-8") as fh:
                            fh.write(f"- {hoy.isoformat()} REVISION {c['name'][:60]} | {txt48} | {res}\n")

            def apagar(motivo):
                nonlocal pausadas
                # Franco 2026-12-14 (Mente Estoica JP casi apagada con ROAS 3,3): si Meta ve MAS compras que las ventas
                # de Impultienda que el bot le pudo asignar, el cruce esta roto (nombre viejo, tienda sin URL). NUNCA se apaga asi:
                # queda REVISAR CRUCE y avisa, hasta que el cruce cierre.
                if c_meta > c_tot:
                    anotar(c, "REVISAR CRUCE", motivo + f" -> NO se apaga: Meta ve {c_meta:.0f} compras y Impultienda asignadas {c_tot:.0f}; revisar a que tienda/utm caen")
                    avisos.append(f"- **REVISAR CRUCE** {c['name'][:46]}: Meta {c_meta:.0f} compras vs Impultienda {c_tot:.0f}. No se apago")
                    return
                if pausadas >= P["max_pausas"]:
                    anotar(c, "APAGAR", motivo + " (tope de pausas de la corrida; sigue en la proxima)")
                    return
                m._pedir("POST", cid, cuerpo={"status": "PAUSED"})
                pausadas += 1
                eff = None
                if a.vivo:
                    eff = m._pedir("GET", cid, {"fields": "effective_status"}).get("effective_status")
                anotar(c, "APAGAR", motivo, "pausada" + (f" (releido: {eff})" if eff else ""))
                if c_tot >= P["senal_ventas"]:   # Franco 2026-12-09: lo que vendio no se olvida
                    lin = f"- {hoy.isoformat()} {c['name'][:60]} | {c_tot:.0f} ventas, ROAS real total {r_tot:.2f}, gasto {g_tot:.2f} USD"
                    avisos.append(f"- **VALE REPLICAR** {c['name'][:46]}: {c_tot:.0f} ventas, ROAS total {r_tot:.2f}. Apagada aca, probar en otros mercados")
                    with open(os.path.join(m.LOGS, "ofertas-con-senal.md"), "a", encoding="utf-8") as fh:
                        fh.write(lin + chr(10))

            # ---- BIDCAP (Franco 2026-11-26, "solo eso"): campana con limite de puja = nombre termina en BIDCAP.
            # (1) 3 dias cerrados con ROAS <= break-even -> se apaga. (2) 4 dias cerrados con ROAS > 4 -> puja y
            # presupuesto del conjunto +20%, y asi sucesivamente (cada subida espera 4 dias cerrados sin cambios,
            # para medir solo con datos posteriores). Nada mas: sin x2, sin aviso GANADORA, sin 60 USD.
            if c["name"].strip().upper().endswith("BIDCAP"):
                # APAGAR BIDCAP (Franco 2026-11-30): los dias NO cuentan (con puja baja casi no gasta).
                # Sin ventas: se apaga recien con 30 USD gastados en total (con hoy).
                # Con ventas: igual que las normales: 60 USD invertidos, 4 dias cerrados, 40 USD en esos 4, ROAS <= 1,12.
                if c_tot == 0:
                    g_vb, compras_hoy_b = gasto_total_vivo(cid)
                    if g_vb is None:
                        g_vb = g_tot
                    # Franco 2026-12-12: Meta NUNCA suma ventas (regla vieja "Meta >0 = ESPERAR" retirada); decide Impultienda
                    if g_vb >= P["bidcap_apaga_sin_venta_usd"]:
                        apagar(f"BIDCAP sin ninguna venta y {g_vb:.2f} USD gastados en total (con hoy)")
                    else:
                        anotar(c, "ESPERAR", f"BIDCAP sin ventas; se apaga recien con {P['bidcap_apaga_sin_venta_usd']:.0f} USD gastados (va {g_vb:.2f} USD con hoy)")
                    continue
                if g_tot >= P["min_gasto_con_venta"]:
                    vent_b = cerrados[-P["ventana_dias"]:]
                    g3, c3, r3 = agrega(filas_todas, vent_b)
                    if len(vent_b) >= P["ventana_dias"] and g3 >= P["min_gasto"] and r3 <= P["gana_roas"]:
                        apagar(f"BIDCAP sin ganancia (ROAS <= {P['gana_roas']}). {len(vent_b)}d: gasto {g3:.2f} USD, {c3:.0f} ventas Impultienda, ROAS real {r3:.2f}")
                        continue
                det3 = f"BIDCAP total: gasto {g_tot:.2f} USD, {c_tot:.0f} ventas Impultienda"
                v4 = cerrados[-P["bidcap_sube_dias"]:]
                g4, c4, r4 = agrega(filas_todas, v4)
                det4 = f"BIDCAP 4d: gasto {g4:.2f} USD, {c4:.0f} ventas Impultienda, ROAS real {r4:.2f}"
                if len(v4) < P["bidcap_sube_dias"] or r4 <= P["bidcap_sube_roas"]:
                    anotar(c, "BIDCAP", f"sigue sin tocar (sube x2 con ROAS > {P['bidcap_sube_roas']:g} en 4 dias). {det3}; {det4}")
                    continue
                hijos_b = [(i_, s_) for i_, s_ in sets.items() if s_["campaign_id"] == cid and s_.get("daily_budget")]
                if not hijos_b:
                    anotar(c, "BIDCAP", f"ROAS {r4:.2f} en 4 dias pero no encuentro conjunto con presupuesto diario: no se sube solo. {det4}")
                    continue
                ult_b = [dt.date.fromisoformat(e["ultimo_cambio"])] if e.get("ultimo_cambio") else []
                ult_b += [cambios[k] for k in [cid] + [i_ for i_, _ in hijos_b] if k in cambios]
                sin_b = (ayer - max(ult_b)).days if ult_b else n
                if sin_b < P["bidcap_sube_dias"]:
                    anotar(c, "BIDCAP", f"ROAS {r4:.2f} en 4 dias; ultimo cambio hace {sin_b} dias, espera {P['bidcap_sube_dias']} dias cerrados sin cambios para medir. {det4}")
                    continue
                if sin_subir_hoy(P, c, hoy):
                    anotar(c, "GANA", f"BIDCAP ROAS {r4:.2f}: subida bloqueada (Franco 2026-12-08: el bot NO sube presupuestos; solo apaga y amplia idioma). {det4}")
                    continue
                f_b = 1 + P["bidcap_sube_pct"]
                cambios_txt = []
                for i_, s_ in hijos_b:
                    pres = int(s_["daily_budget"])
                    nuevo_p = int(round(pres * f_b))
                    cuerpo = {"daily_budget": nuevo_p}
                    nueva_puja = None  # Franco 2026-11-30: la puja NO se toca al escalar, solo presupuesto x2
                    m._pedir("POST", i_, cuerpo=cuerpo)
                    if a.vivo:
                        rel = m._pedir("GET", i_, {"fields": "daily_budget,bid_amount"})
                        if int(rel.get("daily_budget", 0)) != nuevo_p or (nueva_puja and int(rel.get("bid_amount", 0)) != nueva_puja):
                            raise m.ErrorMeta(f"BIDCAP: releido {rel} != pedido {cuerpo} en {i_}")
                    cambios_txt.append(f"presupuesto {pres/100:.2f}->{nuevo_p/100:.2f} USD" + (f", puja {int(s_['bid_amount'])/100:.2f}->{nueva_puja/100:.2f} USD" if nueva_puja else ""))
                if a.vivo:
                    e.update({"ultimo_cambio": hoy.isoformat()})
                anotar(c, "ESCALAR", f"BIDCAP ROAS {r4:.2f} en 4 dias: presupuesto x2, puja igual. {det4}",
                       "; ".join(cambios_txt))
                continue
            # APAGAR 1 (Franco 2026-11-23): 48 h sin ninguna venta
            if c_tot == 0:
                # Franco 2026-11-24: para APAGAR sin ventas el gasto cuenta HOY tambien (perdida real); escalar sigue con dias cerrados
                g_vivo, compras_hoy = gasto_total_vivo(cid)
                if g_vivo is None:
                    g_vivo = g_tot
                # ORDEN DE FRANCO 2026-12-12 (regla madre): Ventas = solo Impultienda (no falla); Meta = gasto y pista;
                # incongruencia = reasignar con matematica a la campana correcta (ventas_conciliadas.reasignar); nunca frenar.
                # Retirada la regla vieja "Impultienda 0 y Meta >0 = ESPERAR".
                if g_vivo < P["min_gasto_sin_venta"]:
                    anotar(c, "ESPERAR", f"sin ventas a {horas:.0f} h; sigue hasta {P['min_gasto_sin_venta']:.0f} USD gastados "
                                         f"(va {g_vivo:.2f} USD con hoy)")
                    continue
                apagar(f"sin ninguna venta a {horas:.0f} h y {g_vivo:.2f} USD gastados (con hoy)")
                continue
            # UNA SOLA VENTA (Franco 2026-12-14): 48 h desde el primer USD (ya medido en 'horas') y 50 USD gastados
            # con hoy, ROAS real <= break-even -> oferta perdedora, se apaga.
            if c_tot == 1 and r_tot <= P["gana_roas"]:
                g_v1, _ = gasto_total_vivo(cid)
                if g_v1 is None:
                    g_v1 = g_tot
                if g_v1 >= P["una_venta_min_usd"]:
                    apagar(f"1 sola venta y {g_v1:.2f} USD gastados (con hoy), ROAS real {r_tot:.2f} <= {P['gana_roas']}: oferta perdedora")
                    continue
            # ESCALA (Franco 2026-12-14, reemplaza x2 a 48 h): ROAS sostenido en los ultimos 4 dias cerrados con 5+ ventas:
            # 4-5.5 -> 100 USD/dia; 5.5-6.5 -> 250; 6.5+ -> 400 (solo si sube). ROAS 3d >= 1,8 con 5+ ventas -> +20%.
            # ROAS 4d entre break-even y 1,8 -> NUNCA se sube. Clavadas no se tocan. Toda subida se anota en logs/subidas-presupuesto.md.
            if n >= 1 and not e.get("clavada"):
                v3 = cerrados[-P["escala_ventana"]:]
                g3, c3, r3 = agrega(filas_todas, v3)
                v4e = cerrados[-4:]
                g4e, c4e, r4e = agrega(filas_todas, v4e)
                escalon = None
                if len(v4e) >= 4 and c4e >= P["doble_ventas"]:
                    escalon = 40000 if r4e >= 6.5 else 25000 if r4e >= 5.5 else 10000 if r4e >= 4 else None
                sube20 = c3 >= P["doble_ventas"] and r3 >= P["sube20_roas"] and not (len(v4e) >= 4 and r4e < P["sube20_roas"])
                if escalon or sube20:
                    det3 = f"4d: gasto {g4e:.2f} USD, {c4e:.0f} ventas Impultienda, ROAS real {r4e:.2f}; 3d: {c3:.0f} ventas, ROAS {r3:.2f}"
                    e["fue_ganadora"] = True
                    obj3, cent3 = objeto_presupuesto(c, sets)
                    if not obj3:
                        anotar(c, "GANA", det3 + " (presupuesto no diario/ambiguo: no se escala solo)")
                        continue
                    u3 = [dt.date.fromisoformat(e["ultimo_cambio"])] if e.get("ultimo_cambio") else []
                    u3 += [cambios[k] for k in (cid, obj3) if k in cambios]
                    sin3 = (ayer - max(u3)).days if u3 else n
                    if sin3 < P["escala_cada_dias"]:
                        anotar(c, "GANA", det3 + f" (ultimo cambio hace {sin3} dias; se mide cada {P['escala_cada_dias']})")
                        continue
                    if sin_subir_hoy(P, c, hoy):
                        anotar(c, "GANA", f"subida bloqueada por plan (sin_subir). {det3}")
                        continue
                    if escalon and escalon > cent3:
                        nuevo, motivo = escalon, f"escalon ROAS 4d {r4e:.2f} -> {escalon/100:.0f} USD"
                    elif sube20:
                        nuevo, motivo = int(round(cent3 * (1 + P["escala_pct"]))), "+20%"
                    else:
                        anotar(c, "GANA", det3 + " (ya esta en o sobre su escalon)")
                        continue
                    m._pedir("POST", obj3, cuerpo={"daily_budget": nuevo})
                    if a.vivo:
                        rel = int(m._pedir("GET", obj3, {"fields": "daily_budget"}).get("daily_budget", 0))
                        if rel != nuevo:
                            raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {nuevo} en {obj3}")
                        e.update({"ultimo_cambio": hoy.isoformat(), "presupuesto_cent": nuevo,
                                  "subida": {"fecha": hoy.isoformat(), "antes_cent": cent3, "cent": nuevo, "motivo": motivo, "revisada": False,
                                             "tipo": "fuerte" if escalon and nuevo == escalon else "20", "roas_ref": round(r4e if escalon else r3, 2)}})
                        with open(os.path.join(m.LOGS, "subidas-presupuesto.md"), "a", encoding="utf-8") as fh:
                            fh.write(f"- {hoy.isoformat()} SUBIDA {c['name'][:60]} | {cent3/100:.2f} -> {nuevo/100:.2f} USD/dia | {motivo} | {det3}\n")
                    anotar(c, "ESCALAR", f"{motivo}. {det3}", f"presupuesto {cent3/100:.2f} -> {nuevo/100:.2f} USD/dia",
                           {"objeto": obj3, "antes_cent": cent3, "despues_cent": nuevo})
                    continue
            # con 1+ ventas (Franco 2026-11-23, ajuste): sigue hasta 60 USD invertidos en total
            if g_tot < P["min_gasto_con_venta"]:
                anotar(c, "ESPERAR", f"{c_tot:.0f} ventas: sigue hasta {P['min_gasto_con_venta']:.0f} USD invertidos "
                                     f"(va {g_tot:.2f} USD)")
                continue
            # con 1+ ventas sigue hasta tener 4 dias cerrados y 40 USD en esos 4 dias
            ventana = cerrados[-P["ventana_dias"]:]
            gasto, compras, roas = agrega(filas_todas, ventana)
            detalle = f"{len(ventana)}d: gasto {gasto:.2f} USD, {compras:.0f} ventas Impultienda, ROAS real {roas:.2f}"
            if n < P["ventana_dias"] or gasto < P["min_gasto"]:
                anotar(c, "ESPERAR", f"{c_tot:.0f} ventas: sigue hasta {P['ventana_dias']} dias cerrados y "
                                     f"{P['min_gasto']:.0f} USD ({n} dias, {gasto:.2f} USD). {detalle}")
                continue
            # APAGAR 2 / BIDCAP: 4 dias en break-even o menos
            if roas <= P["gana_roas"]:
                if c_tot >= P["bidcap_min_ventas"]:   # Franco 2026-12-14: BIDCAP solo con 20+ ventas
                    if e.get("bidcap"):
                        anotar(c, "BIDCAP", f"ex ganadora en break-even; su campana con limite de puja ya esta armada ({e['bidcap']}). {detalle}")
                    else:
                        armar_bidcap(c, e, cerrados, g_tot, c_tot, detalle)
                elif r_tot >= P["protege_roas_total"] and not e.get("clavada"):
                    anotar(c, "PROTEGIDA", f"4 dias flojos pero ROAS real desde el lanzamiento {r_tot:.2f} ({c_tot:.0f} ventas, {g_tot:.2f} USD): no se apaga. {detalle}")
                else:
                    apagar(f"sin ganancia (ROAS <= {P['gana_roas']}; total {r_tot:.2f}). {detalle}")
                continue

            # SENAL retirada (Franco 2026-12-14): ya no se avisa 'probar en 2 mercados mas'
            # GANADORA: aviso para replicar (una vez)
            if roas >= P["ganadora_roas"] and compras >= P["ganadora_ventas"]:
                e["fue_ganadora"] = True
                if not e.get("avisada_ganadora"):
                    e["avisada_ganadora"] = hoy.isoformat()
                    anotar(c, "GANADORA", f"{_texto_replicar(act, c['name'], roas)} {detalle}")

            obj, cent = objeto_presupuesto(c, sets)
            # CLAVADA (Franco 2026-12-14): ya clavada a 10 USD = no se toca nunca mas; solo se apaga (o BIDCAP con 20+ ventas)
            if e.get("clavada"):
                anotar(c, "CLAVADA", f"fija en 10 USD desde {e['clavada']}; no se sube ni se toca, se apaga en break-even. {detalle}")
                continue
            if not obj:
                anotar(c, "GANA", detalle + " (presupuesto no diario/ambiguo: no se escala solo)")
                continue
            ult0 = [dt.date.fromisoformat(e["ultimo_cambio"])] if e.get("ultimo_cambio") else []
            ult0 += [cambios[k] for k in (cid, obj) if k in cambios]
            quieta = ((ayer - max(ult0)).days if ult0 else n) >= P["escala_cada_dias"]
            # CLAVAR (Franco 2026-12-14): da poca plata pero da plata (ROAS 4d entre 1,12 y 1,5) -> 10 USD/dia para siempre
            if P["gana_roas"] < roas < P["clavar_roas_max"] and quieta:
                nuevo = min(cent, P["clavar_cent"])
                if cent > nuevo:
                    m._pedir("POST", obj, cuerpo={"daily_budget": nuevo})
                    if a.vivo:
                        rel = int(m._pedir("GET", obj, {"fields": "daily_budget"}).get("daily_budget", 0))
                        if rel != nuevo:
                            raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {nuevo} en {obj}")
                if a.vivo:
                    e.update({"clavada": hoy.isoformat(), "ultimo_cambio": hoy.isoformat(), "presupuesto_cent": nuevo})
                anotar(c, "CLAVAR", f"ROAS {roas:.2f} entre {P['gana_roas']} y {P['clavar_roas_max']}: queda fija en 10 USD hasta que muera. {detalle}",
                       f"presupuesto {cent/100:.2f} -> {nuevo/100:.2f} USD/dia", {"objeto": obj, "antes_cent": cent, "despues_cent": nuevo})
                continue

            def subir(factor, motivo, marca):
                if sin_subir_hoy(P, c, hoy):
                    anotar(c, "GANA", f"{motivo}: subida bloqueada (Franco 2026-12-08: el bot NO sube presupuestos; solo apaga y amplia idioma). {detalle}")
                    return
                nuevo = int(round(cent * factor))
                m._pedir("POST", obj, cuerpo={"daily_budget": nuevo})
                if a.vivo:
                    rel = int(m._pedir("GET", obj, {"fields": "daily_budget"}).get("daily_budget", 0))
                    if rel != nuevo:
                        raise m.ErrorMeta(f"presupuesto releido {rel} != pedido {nuevo} en {obj}")
                    e.update({"ultimo_cambio": hoy.isoformat(), "presupuesto_cent": nuevo, "fue_ganadora": True})
                    if marca == "x2":
                        e["doble_el"] = hoy.isoformat()
                    else:
                        e.pop("doble_el", None)
                anotar(c, "ESCALAR", f"{motivo}. {detalle}", f"presupuesto {cent/100:.2f} -> {nuevo/100:.2f} USD/dia",
                       {"objeto": obj, "antes_cent": cent, "despues_cent": nuevo})

            ult = [dt.date.fromisoformat(e["ultimo_cambio"])] if e.get("ultimo_cambio") else []
            ult += [cambios[k] for k in (cid, obj) if k in cambios]
            dias_sin_cambio = (ayer - max(ult)).days if ult else n
            if dias_sin_cambio < P["escala_cada_dias"]:
                anotar(c, "GANA", detalle + f" (ultimo cambio hace {dias_sin_cambio} dias; se mide cada {P['escala_cada_dias']})")
                continue
            # tras un x2 se mide con los 4 dias posteriores: >=4 x2 otra vez, 2-4 pasa a +20%, menos queda quieta
            # la escala ya se decidio arriba con los ultimos 3 dias (Franco 2026-11-24)
            anotar(c, "GANA", detalle + " (sin 5 ventas y ROAS 2 en los ultimos 3 dias: presupuesto quieto)")
    except m.Enfriando as ex:
        lineas.append(f"\nFRENO de Meta: {ex}")
        _cerrar(a, estado, lineas, avisos)
        sys.exit(f"FRENO: {ex}")
    except m.ErrorMeta as ex:
        lineas.append(f"\nMeta dijo: {ex}. Corrida cortada, sin reintentos.")
        _cerrar(a, estado, lineas, avisos)
        sys.exit(f"Meta dijo: {ex}\nCorrida cortada. Sin reintentos.")
    # HUERFANAS (Franco 2026-12-09): armadas en pausa y nunca prendidas. Solo avisa.
    try:
        for ln in huerfanas(act, ahora, P):
            lineas.append(ln); avisos.append(ln); print(ln)
    except Exception as ex:
        lineas.append(f"- huerfanas: no pude leer ({str(ex)[:80]})")
    # AMPLIACION DE IDIOMA (Franco 2026-11-27; 2026-12-10: solo con 15-20 mercados nuevos (referencia), filtra ampliacion_idioma.py): Luca deja la orden; la ejecuta Cerebro-Ampliacion-Idioma 01:45
    try:
        import ampliacion_idioma as amp
        for p in amp.detectar(emp):
            ln = (f"- **AMPLIAR IDIOMA** {p['nombre_origen'][:46]}: 3d ROAS {p['roas_3d']} con {p['ventas_3d']:.0f} ventas"
                  f" -> campana 'Idioma {p['idioma']}' (la arma el ejecutor 01:45)")
            lineas.append(ln); avisos.append(ln)
    except Exception as ex:
        lineas.append(f"- ampliacion de idioma: no pude detectar ({str(ex)[:80]})")
    lineas.append(f"\npausas: {pausadas}")
    _cerrar(a, estado, lineas, avisos)
    print(f"\npausas: {pausadas}")


def _texto_replicar(act, nombre, roas=None):
    """Regla Franco 2026-11-26: nunca sugerir escalar una oferta sin mirar donde YA corre o corrio (cualquier estado).
    La oferta y sus mercados salen de logs/mercados-tabla.json (mercados_tabla.py, Meta por pais, 10+ USD = usado)."""
    try:
        import mercados_tabla as mt
        fam = mt.familia(nombre)
        T = json.load(open(os.path.join(m.LOGS, "mercados-tabla.json"), encoding="utf-8"))
        usados = {p for p, v in T["ofertas"].get(fam, {}).items() if v["gasto"] >= T["usado_min"]}
        rank = sorted([x for x in T["mercados"] if x["gasto"] >= T["min_gasto"] and x["ventas"] > 0 and x["pais"] not in usados],
                      key=lambda x: -x["roas"])
        if len(usados) >= 2:
            cand = ", ".join(f"{x['pais']} {x['roas']}/{x['cpm']}" for x in rank[:3]) or "ninguno con datos"
            return (f"oferta {fam} YA corre/corrio en {len(usados)} mercados ({', '.join(sorted(usados))}): NO sugerir escalarla ni esos mercados. "
                    f"Solo mercados nuevos de la tabla (pais ROAS/CPM): {cand}.")
        # Franco 2026-12-09: se elimino la vara de Rumania (ROAS >= 3 todos / 2-3 solo GR-HU-CZ): ganadora = ROAS >= 1,8
        cand = ", ".join(f"{x['pais']} {x['roas']}/{x['cpm']}" for x in rank[:5])
        return (f"oferta NUEVA ({fam}, solo en {', '.join(sorted(usados)) or 'este mercado'}): replicar en los 5 mercados de mejor rendimiento "
                f"historico (pais ROAS/CPM): {cand}.")
    except Exception as ex:
        return f"no pude leer la tabla de mercados ({type(ex).__name__}): Claude revisa donde ya corre antes de sugerir."


def huerfanas(act, ahora, P):
    """Franco 2026-12-09: campanas creadas en los ultimos N dias, sin gasto, en PAUSA o ACTIVAS con todos los
    conjuntos en pausa (caso Tablas Japon/Eslovaquia 08/12). Devuelve lineas de aviso. Nunca prende nada."""
    desde = ahora - dt.timedelta(days=P["huerfana_dias"])
    camps = g._paginar(f"{act}/campaigns", {"fields": "name,effective_status,created_time", "limit": 200,
                       "effective_status": json.dumps(["ACTIVE", "PAUSED"])})
    out = []
    for cid, c in camps.items():
        if parse_t(c["created_time"]) < desde:
            continue
        est = c.get("effective_status")
        if est == "ACTIVE":
            hijos = m._pedir("GET", f"{cid}/adsets", {"fields": "effective_status", "limit": 100}).get("data", [])
            if not hijos or any(h.get("effective_status") == "ACTIVE" for h in hijos):
                continue
            tipo = "activa con todos los conjuntos en pausa"
        else:
            tipo = "en pausa"
        ins = m._pedir("GET", f"{cid}/insights", {"fields": "spend", "date_preset": "maximum"}).get("data", [])
        if sum(float(x.get("spend", 0)) for x in ins) > 0:
            continue
        out.append(f"- **ARMADA EN PAUSA SIN PRENDER** Campana armada en pausa y nunca prendida: {c['name'][:60]} "
                   f"({tipo}, creada {parse_t(c['created_time']):%d/%m}). Resolver el bloqueo y prenderla hoy")
    return out


def _telegram(avisos):
    """Avisa a Franco por Telegram con el mismo bot y chat que telegram-escucha.py (~/.claude/channels/telegram/.env).
    El token nunca se imprime ni se escribe en el log."""
    import urllib.parse, urllib.request
    # 2026-12-10 (Franco): Telegram solo lo importante; los avisos del bot van a la cola del resumen de las 06:00
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import telegram as _tg
        _tg.enviar("Bot de campanas (madrugada):" + chr(10) + chr(10).join(avisos))
        return True
    except Exception as ex:
        print(f"Cola Telegram fallo: {type(ex).__name__}")
    try:
        env = {}
        for l in open(os.path.expanduser("~/.claude/channels/telegram/.env"), encoding="utf-8"):
            if "=" in l:
                k, v = l.strip().split("=", 1)
                env[k] = v
        texto = "Bot de campanas (madrugada):" + chr(10) + chr(10).join(avisos)
        for i in range(0, len(texto), 3800):
            datos = urllib.parse.urlencode({"chat_id": env["TELEGRAM_CHAT_ID"], "text": texto[i:i + 3800]}).encode()
            urllib.request.urlopen(urllib.request.Request(
                f"https://api.telegram.org/bot{env['TELEGRAM_BOT_TOKEN']}/sendMessage", data=datos), timeout=30).read()
        return True
    except Exception as ex:
        print(f"Telegram fallo: {type(ex).__name__}")
        return False


def _cerrar(a, estado, lineas, avisos=()):
    if a.vivo:
        guardar_estado(estado)
    if avisos and (a.vivo or getattr(a, "avisar", False)):
        _telegram(list(avisos))
    os.makedirs(m.LOGS, exist_ok=True)
    with open(REPORTE, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas) + "\n")


if __name__ == "__main__":
    main()
