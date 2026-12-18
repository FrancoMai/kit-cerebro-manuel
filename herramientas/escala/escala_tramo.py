#!/usr/bin/env python3
"""escala_tramo.py — BOT DE ESCALA POR TRAMO, cada 15 min, con VENTAS REALES POR UTM (metodo Lucas, LBDP School).

POR QUE EXISTE
  13/11 el dueno vio el video de Lucas ("Te regalo mi BOT de ESCALA") y paso el instructivo del School (mas nuevo que el
  video): "urgentemente apliquemos... tiene que estar funcionando exactamente como lo dice Lucas". Hasta hoy las CBO se
  subian cada hora con el ROAS de Meta x un factor por oferta (que a la manana iba de 0,35 a 3,65) y las bajas esperaban
  1,5 T del dia. Este bot decide cada 15 min por el TRAMO (lo que paso desde el ultimo cambio de presupuesto) y cuenta
  las ventas COBRADAS de Impultienda atribuidas a cada anuncio por su utm_id (el 90 % de los pedidos lo trae, 06-13/11).

QUE TOCA
  Solo el presupuesto diario de las CBO de volumen ACTIVE (tipo "cbo") y las VENECIA que se escalan (VENECIA_ESCALA).
  Nunca prende ni apaga nada, nunca toca testeos, VENECIA comunes, descorches, BIDCAP/COSTCAP (sus pujas siguen en
  escala_subas.py con la escalera de Juampi) ni nada dentro de la CBO. Mientras corre deja logs/escala-tramo/vivo.json:
  freno_cbo.py y escala_subas.py no tocan esas CBO; si este bot deja de correr 40 min, las retoman solos.

LAS REGLAS (en el orden en que las mira; T = ticket del mercado, auditor_testeos.T)
  0. 23:00 CIERRE: lo que este arriba de su base vuelve a la base. 00-04 DESCANSO: no toca nada.
  1. Freno sin ventas: el tramo gasto >= 1 T sin ninguna venta -> mitad (nunca bajo la base).
     Lucas: 45 USD con ticket ~45 (2 ventas de costo con CPA 20). Dueno 13/11: "bajemos un poquito... con nuestro
     ticket": 1 T = 23 USD en Polonia, 31 en Hungria, 40 en Paises Bajos. Chance de frenar mal una sana ~ e^(-2) = 13 %.
  2. Freno por rendimiento: el tramo gasto >= 2,2 T (Lucas: 100 USD con T 45) con ROAS < 1,5 -> mitad (nunca bajo la base).
  3. Regla 50 del cerebro (dueno 07-08/11, sigue): gasto del dia >= 1,5 T y ROAS del dia < 1,0 -> x0,6; < 1,15 -> x0,8;
     piso 20, una cada 2 h. Esta SI puede bajar de la base (y la base queda ahi si el dia cierra con ROAS < 1,3).
  4. Subida x2 (x1,5 desde 600), solo si: ventas nuevas que pide el modo (normal 2, agresivo 1) con ROAS >= 2 en la
     ventana; 30 min desde la ultima suba; la ventana gasto >= 15 USD (Meta informa con ~30 min de atraso); no esta en el
     techo. Ventana = desde el ultimo cambio, pero como mucho las ultimas 3 h; si esas 3 h no juntan 20 USD, todo el tramo.
  Modos por franja (ART): 00-04 descanso · 04-10 normal · 10-16 agresivo · 16-18 solo frenos · 18-20 extension (regla
  normal solo si el ROAS del dia de la campana >= 2) · 20-23 solo frenos · 23 cierre. Cada mercado (oferta) con >= 150 USD
  gastados en 14 dias en un bloque tiene el suyo: ROAS < 1,2 -> solo frenos; agresivo con ROAS < 1,5 -> normal; solo
  frenos con ROAS >= 2 -> extension. Se rehace cada noche (--mapa, 23:40) con 14 dias de gasto por hora y ventas al minuto.
  Techo por mercado (dueno 13/11: "no nos dejemos guiar solo por un dia... si 5 dias pasa lo mismo, ahi si"): un nivel
  de gasto diario es techo solo si los ultimos 5 dias que la oferta lo paso, lo que gasto arriba de el rindio ROAS < 1,2.
  Sin 5 intentos no hay techo (solo el limite de cada CP). Como el bot no pasa el techo, a los ~14 dias se vence solo.
  Ventas: Impultienda (tabla orders, Supabase, sesion del Chrome 9333). Pedido -> utm_id (id del anuncio) -> campana por
  la Graph API (cache). Post-compra: hereda la campana de su pedido padre. Lo que llega sin UTM (< 1 de cada 10) se
  reparte entre las campanas de su mercado segun su gasto. Shopify (MiOferta FR) no trae UTM aca: esas CBO quedan con
  escala_subas.py.
  Base: el presupuesto con el que la campana arranco el dia la primera vez que la vio el bot. Lucas la pone a mano cada
  noche; nuestra adaptacion en el cierre: dia con ROAS >= 2, 3+ ventas y que llego al doble de su base -> base x1,25.

LECTURAS por la Graph API con token propio (regla 30, excepcion 07/11). ESCRITURAS solo por el conector (`claude -p`,
un solo llamado por vuelta, con relectura). Bot de plata: corre en el VPS (cron cada 15 min, flock).

USO
  python3 escala_tramo.py            una vuelta (segun tramo.modo de escala-config.json: "seco" o "vivo")
  python3 escala_tramo.py --seco     lee y dice que haria, sin tocar, avisar ni reclamar las CBO
  python3 escala_tramo.py --mapa     rehace el mapa por mercado y los techos (14 dias)
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import escala_lector  # noqa: E402
import reporte_meta  # noqa: E402
from radar_escala import tipo_campana, MERCADO, num, cargar, guardar  # noqa: E402
from freno_cbo import oferta_de  # noqa: E402

ART = timezone(timedelta(hours=-3))
DIR = os.path.join(AQUI, "logs", "escala-tramo")
ESTADO = os.path.join(DIR, "estado.json")
VIVO = os.path.join(DIR, "vivo.json")
MAPA_MERCADOS = os.path.join(DIR, "mapa.json")
TECHOS = os.path.join(DIR, "techos.json")
ANUNCIOS = os.path.join(DIR, "anuncios.json")
TIENDAS = os.path.join(DIR, "tiendas.json")
LOG = os.path.join(AQUI, "logs", "escala-tramo.log")
SURF = os.path.join(AQUI, "logs", "surf-acciones.log")
PROTEGIDOS = os.path.join(AQUI, "logs", "protegidos.json")
MAPA = os.path.join(AQUI, "profit-mapa.json")
IMP_SB = os.path.join(AQUI, "pw", "imp-sb.mjs")
MODELO = "claude-haiku-5-5"
VIVO_MIN = 40  # minutos: si vivo.json es mas viejo, los otros bots retoman las CBO

DEF = {  # todo se puede pisar en escala-config.json > "tramo"
    "modo": "seco",
    "freno_sin_ventas_t": 1.0, "freno_rend_t": 2.2, "freno_rend_roas": 1.5,
    "suba_roas": 2.0, "suba_gasto_min": 15, "suba_cada_min": 30, "mira_atras_h": 3, "mira_atras_min": 20,
    "x2_hasta": 600, "mult": 2.0, "mult_alto": 1.5,
    "ventas_normal": 2, "ventas_agresivo": 1, "extension_roas_dia": 2.0,
    "r50_t": 1.5, "r50_mala": 1.0, "r50_media": 1.15, "r50_piso": 20, "r50_cada_h": 2, "r50_base_roas": 1.3,
    "base_sube_roas": 2.0, "base_sube_ventas": 3, "base_sube_x": 1.25,
    "cierre_hora": 23, "descanso_hasta": 4,
    "bloques": [[0, 4, "descanso"], [4, 10, "normal"], [10, 16, "agresivo"], [16, 18, "frenos"],
                [18, 20, "extension"], [20, 23, "frenos"]],
    "mapa_min_usd": 150, "mapa_dias": 14, "mapa_frenos_roas": 1.2, "mapa_agresivo_roas": 1.5, "mapa_ext_roas": 2.0,
    "techo_niveles": [300, 500, 800, 1200, 1600, 2000, 2500, 3000, 4000, 5000, 7000],
    "techo_intentos": 5, "techo_roas_malo": 1.2,
    "tope_cambios": 40,
}
VENECIA_ESCALA = {"<ID>", "<ID>", "<ID>", "<ID>"}


# ── utilidades ───────────────────────────────────────────────────────────────

def log(texto):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} tramo {texto}\n")


def surf(texto):
    with open(SURF, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} | BOT DE ESCALA TRAMO (VPS, escala_tramo.py) | {texto}\n")


def usd(x):
    x = num(x)
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",") if x % 1 else f"{x:.0f}"


def reglas(cfg):
    r = dict(DEF)
    r.update(cfg.get("tramo") or {})
    # 14/11 dueno: "hoy prioriza roas a tope, manana si le metemos". tramo_hoy pisa solo el dia que dice "dia" (se vence solo).
    th = cfg.get("tramo_hoy") or {}
    if th.get("dia") == datetime.now(ART).strftime("%Y-%m-%d"):
        r.update({k: v for k, v in th.items() if not k.startswith("_") and k != "dia"})
    return r


def dueno_de(id_campana):
    """Para freno_cbo.py y escala_subas.py: True si este bot maneja el presupuesto de esa CBO ahora."""
    v = cargar(VIVO, {})
    try:
        fresco = datetime.now(ART) - datetime.fromisoformat(v.get("hora", "2000-01-01T00:00:00-03:00")) < timedelta(minutes=VIVO_MIN)
    except ValueError:
        fresco = False
    return fresco and str(id_campana) in set(v.get("ids", []))


def ticket(mercado, oferta):
    import auditor_testeos
    m = (mercado or (oferta or "").split()[-1] or "").split("+")[0]
    return float(auditor_testeos.T.get(m, 28))


def mercado_de(nombre, oferta):
    m = MERCADO.search(nombre or "")
    return m.group(1) if m else (oferta or "").split()[-1]


# ── Graph API (solo lectura) ─────────────────────────────────────────────────

def _token():
    import reporte_profit as rp
    t = rp._token_meta()
    if not t:
        raise RuntimeError("sin token de lectura de Meta")
    return t


def _get(url):
    with urllib.request.urlopen(url, timeout=90) as r:
        return json.loads(r.read())


def graph_todo(ruta, params, token):
    import reporte_profit as rp
    url = f"{rp.GRAPH}/{ruta}?{urllib.parse.urlencode(dict(params, access_token=token))}"
    filas = []
    while url:
        d = _get(url)
        filas += d.get("data", [])
        url = d.get("paging", {}).get("next")
    return filas


def leer_meta(cuentas, token, dia):
    """Campanas ACTIVE (presupuesto) + gasto de hoy por hora (ART) de cada cuenta. Devuelve (camp, errores)."""
    import reporte_profit as rp
    camp, errores = [], []
    for nombre, c in cuentas.items():
        act = "act_" + str(c["act"]).replace("act_", "")
        try:
            off = float(rp._graph(act, {"fields": "timezone_offset_hours_utc"}, token).get("timezone_offset_hours_utc", -3))
            cs = graph_todo(f"{act}/campaigns", {"fields": "id,name,daily_budget,effective_status,bid_strategy,created_time",
                                                 "effective_status": json.dumps(["ACTIVE"]), "limit": 500}, token)
            ins = graph_todo(f"{act}/insights", {"fields": "campaign_id,spend", "level": "campaign", "date_preset": "today",
                                                 "breakdowns": "hourly_stats_aggregated_by_advertiser_time_zone",
                                                 "limit": 500}, token)
        except Exception as e:
            errores.append(f"{nombre}: {str(e)[:90]}")
            continue
        por_hora = defaultdict(lambda: defaultdict(float))
        for x in ins:
            h = int(x["hourly_stats_aggregated_by_advertiser_time_zone"][:2])
            h_art = int((h + (-3 - off)) % 24)
            por_hora[x["campaign_id"]][h_art] += num(x.get("spend"))
        for x in cs:
            ph = por_hora.get(x["id"], {})
            camp.append({"cuenta": nombre, "a": act.replace("act_", ""), "i": x["id"], "n": x.get("name") or "",
                         "s": x.get("effective_status"),
                         # la Graph API dice LOWEST_COST_WITHOUT_CAP en las CBO comunes: tipo_campana lo leia como "cap"
                         "e": None if (x.get("bid_strategy") or "").upper() in ("", "LOWEST_COST_WITHOUT_CAP") else x.get("bid_strategy"),
                         "p": num(x.get("daily_budget")) / 100 if x.get("daily_budget") else 0.0,
                         "t": x.get("created_time") or "", "gh": round(sum(ph.values()), 2), "horas": dict(ph),
                         "off": off})
        # gasto de hoy de campanas que ya no estan ACTIVE (para el gasto del mercado)
        activas = {x["id"] for x in cs}
        for cid, ph in por_hora.items():
            if cid not in activas:
                camp.append({"cuenta": nombre, "a": act.replace("act_", ""), "i": cid, "n": "", "s": "OTRA", "e": None,
                             "p": 0.0, "t": "", "gh": round(sum(ph.values()), 2), "horas": dict(ph), "off": off})
    return camp, errores


def campana_de_anuncios(ids, token):
    """{ad_id: campaign_id} con cache. Lo que el token no ve queda en None (se reintenta al dia siguiente)."""
    import reporte_profit as rp
    cache = cargar(ANUNCIOS, {})
    hoy = datetime.now(ART).strftime("%Y-%m-%d")
    faltan = [i for i in ids if not (i in cache and (cache[i].get("c") or cache[i].get("dia") == hoy))]
    for k in range(0, len(faltan), 50):
        lote = faltan[k:k + 50]
        try:
            d = rp._graph("", {"ids": ",".join(lote), "fields": "campaign_id"}, token)
        except Exception:
            d = {}
            for i in lote:  # un id que no se ve rompe el lote entero: de a uno
                try:
                    d[i] = rp._graph(i, {"fields": "campaign_id"}, token)
                except Exception:
                    pass
        for i in lote:
            cid = (d.get(i) or {}).get("campaign_id")
            cache[i] = {"c": cid, "dia": hoy}
    guardar(ANUNCIOS, cache)
    return {i: (cache.get(i) or {}).get("c") for i in ids}


# ── Impultienda (pedidos con UTM) ────────────────────────────────────────────

def leer_pedidos(desde_utc):
    """Pedidos aprobados de Impultienda desde esa hora UTC (ISO). Lectura por imp-sb.mjs (Chrome 9333)."""
    q = [{"k": "o", "path": "orders?select=id,store_id,created_at,total,utm_id,is_post_purchase,parent_order_id"
                            f"&created_at=gte.{desde_utc}&payment_status=eq.approved&order=created_at.asc&limit=20000"}]
    with tempfile.TemporaryDirectory() as tmp:
        qf, of = os.path.join(tmp, "q.json"), os.path.join(tmp, "o.json")
        json.dump(q, open(qf, "w"))
        r = subprocess.run(["node", IMP_SB, qf, of], capture_output=True, text=True, timeout=180, cwd=os.path.dirname(IMP_SB))
        if not os.path.exists(of):
            raise RuntimeError(f"imp-sb sin salida: {(r.stderr or r.stdout)[-160:]}")
        res = json.load(open(of)).get("o", {})
    if res.get("status") != 200 or not isinstance(res.get("data"), list):
        raise RuntimeError(f"orders {res.get('status')}: {str(res.get('data'))[:120]}")
    return res["data"]


def atribuir(pedidos, token):
    """Lista de ventas: {ts (datetime ART), c (campaign_id o None), tienda, v (USD), front (bool)}."""
    ids = sorted({p["utm_id"] for p in pedidos if re.fullmatch(r"\d{6,}", str(p.get("utm_id") or ""))})
    a2c = campana_de_anuncios(ids, token) if ids else {}
    por_id = {p["id"]: p for p in pedidos}

    def camp(p, prof=0):
        u = str(p.get("utm_id") or "")
        if p.get("is_post_purchase") and p.get("parent_order_id") in por_id and prof < 3:
            c = camp(por_id[p["parent_order_id"]], prof + 1)
            if c:
                return c
        return a2c.get(u) if re.fullmatch(r"\d{6,}", u) else None

    ventas = []
    for p in pedidos:
        ts = datetime.fromisoformat(p["created_at"].replace("Z", "+00:00")).astimezone(ART)
        padre = por_id.get(p.get("parent_order_id")) if p.get("is_post_purchase") else None
        ventas.append({"ts": ts, "c": camp(p), "tienda": (padre or p)["store_id"], "v": num(p.get("total")),
                       "front": not p.get("is_post_purchase")})
    return ventas


def tienda_a_oferta(ventas, c2o):
    """{store_id: oferta}: la oferta mayoritaria de las ventas atribuidas de cada tienda (cache acumulado)."""
    cache = cargar(TIENDAS, {})
    cuenta = defaultdict(Counter)
    for k, v in cache.items():
        cuenta[k].update(v)
    for x in ventas:
        o = c2o.get(x["c"]) if x["c"] else None
        if o:
            cuenta[x["tienda"]][o] += 1
    guardar(TIENDAS, {k: dict(v) for k, v in cuenta.items()})
    return {k: v.most_common(1)[0][0] for k, v in cuenta.items() if v}


# ── mapa por mercado y techos (nocturno) ─────────────────────────────────────

def modo_base(R, hora):
    for a, b, m in R["bloques"]:
        if a <= hora < b:
            return m, f"{a:02d}-{b:02d}"
    return "cierre", "23-24"


def modo_de(R, oferta, hora):
    m, blk = modo_base(R, hora)
    propio = cargar(MAPA_MERCADOS, {}).get("mercados", {}).get(oferta, {}).get(blk)
    if propio and m not in ("descanso", "cierre"):
        return propio["modo"], blk
    return m, blk


def armar_mapa(R, cfg, mapa_of, token):
    hoy = datetime.now(ART).date()
    desde = hoy - timedelta(days=R["mapa_dias"])
    hasta = hoy - timedelta(days=1)
    cuentas = {n: c for n, c in cfg["cuentas"].items() if c.get("familia") and n not in cfg.get("fuera", [])}
    import reporte_profit as rp
    gasto = defaultdict(lambda: defaultdict(float))       # oferta -> (dia_art, hora_art) -> USD
    c2o = {}
    for nombre, c in cuentas.items():
        act = "act_" + str(c["act"]).replace("act_", "")
        try:
            off = float(rp._graph(act, {"fields": "timezone_offset_hours_utc"}, token).get("timezone_offset_hours_utc", -3))
            filas = graph_todo(f"{act}/insights", {"fields": "campaign_id,campaign_name,spend", "level": "campaign",
                                                   "time_range": json.dumps({"since": str(desde), "until": str(hasta)}),
                                                   "time_increment": 1,
                                                   "breakdowns": "hourly_stats_aggregated_by_advertiser_time_zone",
                                                   "limit": 500}, token)
        except Exception as e:
            log(f"mapa: {nombre} sin leer: {str(e)[:90]}")
            continue
        for x in filas:
            o = oferta_de(nombre, x.get("campaign_name"), mapa_of)
            c2o[x["campaign_id"]] = o
            if not o:
                continue
            h = int(x["hourly_stats_aggregated_by_advertiser_time_zone"][:2])
            t = datetime.fromisoformat(x["date_start"]).replace(hour=h) + timedelta(hours=(-3 - off))
            gasto[o][(t.strftime("%Y-%m-%d"), t.hour)] += num(x.get("spend"))
    pedidos = leer_pedidos(f"{desde}T03:00:00Z")
    ventas = atribuir(pedidos, token)
    t2o = tienda_a_oferta(ventas, c2o)
    valor = defaultdict(lambda: defaultdict(float))
    for x in ventas:
        if x["ts"].date() > hasta:
            continue
        o = c2o.get(x["c"]) if x["c"] else None
        o = o or t2o.get(x["tienda"])
        if o:
            valor[o][(x["ts"].strftime("%Y-%m-%d"), x["ts"].hour)] += x["v"]
    # mapa
    mercados = {}
    for o in gasto:
        bl = {}
        for a, b, m in R["bloques"]:
            if m == "descanso":
                continue
            g = sum(v for (d, h), v in gasto[o].items() if a <= h < b)
            s = sum(v for (d, h), v in valor[o].items() if a <= h < b)
            if g < R["mapa_min_usd"]:
                continue
            roas = s / g if g else 0
            nm = m
            if roas < R["mapa_frenos_roas"]:
                nm = "frenos"
            elif m == "agresivo" and roas < R["mapa_agresivo_roas"]:
                nm = "normal"
            elif m == "frenos" and roas >= R["mapa_ext_roas"]:
                nm = "extension"
            bl[f"{a:02d}-{b:02d}"] = {"modo": nm, "roas": round(roas, 2), "gasto": round(g), "plantilla": m}
        if bl:
            mercados[o] = bl
    guardar(MAPA_MERCADOS, {"hecho": datetime.now(ART).isoformat(), "dias": f"{desde} a {hasta}", "mercados": mercados})
    # techos: por oferta, cada dia que su gasto paso un nivel, el ROAS de lo gastado arriba de ese nivel
    techos, detalle = {}, {}
    for o in gasto:
        dias = sorted({d for d, h in gasto[o]})
        for L in R["techo_niveles"]:
            intentos = []
            for d in dias:
                hs = sorted(h for dd, h in gasto[o] if dd == d)
                acum, cruce = 0.0, None
                for h in hs:
                    acum += gasto[o][(d, h)]
                    if acum >= L and cruce is None:
                        cruce = h
                if cruce is None or acum < L * 1.1:
                    continue
                g_arriba = sum(gasto[o][(d, h)] for h in hs if h > cruce)
                s_arriba = sum(v for (dd, h), v in valor[o].items() if dd == d and h > cruce)
                if g_arriba < 0.05 * L:
                    continue
                intentos.append({"dia": d, "gasto_dia": round(acum), "roas_arriba": round(s_arriba / g_arriba, 2)})
            ult = intentos[-R["techo_intentos"]:]
            if len(ult) >= R["techo_intentos"] and all(x["roas_arriba"] < R["techo_roas_malo"] for x in ult):
                techos[o] = L
                detalle[o] = ult
                break
            if intentos:
                detalle.setdefault(o + " (sin techo)", []).append({"nivel": L, "intentos": ult})
    guardar(TECHOS, {"hecho": datetime.now(ART).isoformat(), "techos": techos, "detalle": detalle})
    return mercados, techos


# ── escritura por el conector ────────────────────────────────────────────────

def escribir(cambios):
    from escala_subas import PROMPT_ESCRIBIR
    lineas = "\n".join(f"{x['act']}|campaign|{x['id']}|daily_budget|{x['antes']}|{x['nuevo']}" for x in cambios)
    entorno = dict(os.environ)
    entorno["PATH"] = os.pathsep.join([os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin", "/usr/local/bin",
                                       entorno.get("PATH", "/usr/bin:/bin")])
    for k in [k for k in entorno if k.startswith(("CLAUDE_CODE_", "CLAUDECODE"))]:
        del entorno[k]
    comando = ["claude", "-p", PROMPT_ESCRIBIR.format(lineas=lineas), "--model", MODELO, "--output-format", "json",
               "--permission-mode", "dontAsk", "--setting-sources", "local", "--max-turns", str(len(cambios) * 5 + 10),
               "--allowedTools", *reporte_meta.meta("ads_get_ad_entities", "ads_update_entity", "ads_activate_entity"),
               "--disallowedTools", *reporte_meta.SIN_HERRAMIENTAS]
    r = subprocess.run(comando, env=entorno, capture_output=True, text=True, timeout=reporte_meta.ESPERA_MAX,
                       stdin=subprocess.DEVNULL, cwd=os.path.join(AQUI, "logs"))
    try:
        res = reporte_meta.json_robusto(json.loads(r.stdout).get("result") or "", True)
    except Exception as e:
        log(f"escritura sin respuesta legible: {str(e)[:150]} {r.stderr[-200:]}")
        res = []
    por_id = {str(x.get("id")): x for x in res if isinstance(x, dict)}
    hechas, fallas = [], []
    for x in cambios:
        rr = por_id.get(str(x["id"]), {})
        ok = rr.get("resultado") == "ok" and abs(num(rr.get("valor")) - x["nuevo"]) < 0.06
        (hechas if ok else fallas).append(dict(x, leido=rr.get("valor"), error=rr.get("error") or rr.get("resultado")))
    return hechas, fallas


# ── vuelta ───────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--mapa", action="store_true")
    a = ap.parse_args()
    cfg = escala_lector.config()
    R = reglas(cfg)
    mapa_of = json.load(open(MAPA, encoding="utf-8"))
    token = _token()
    os.makedirs(DIR, exist_ok=True)
    if a.mapa:
        mercados, techos = armar_mapa(R, cfg, mapa_of, token)
        log(f"mapa: {len(mercados)} mercados con bloques propios, techos {techos}")
        print(json.dumps({"mercados": mercados, "techos": techos}, ensure_ascii=False, indent=1))
        return 0
    seco = a.seco or R["modo"] != "vivo"
    ahora = datetime.now(ART)
    dia = ahora.strftime("%Y-%m-%d")
    hm = ahora.hour * 60 + ahora.minute
    if 2 * 60 + 55 <= hm < 4 * 60 + 10:
        v = cargar(VIVO, {})
        if not seco and v.get("ids"):  # sigue siendo el dueno de sus CBO (freno_cbo restaura a las 03)
            guardar(VIVO, {"hora": ahora.isoformat(), "ids": v["ids"]})
        log("ventana de mantenimiento de Impultienda: no se toca nada")
        return 0
    cuentas = {n: c for n, c in cfg["cuentas"].items() if c.get("familia") and n not in cfg.get("fuera", [])}
    camp, errores = leer_meta(cuentas, token, dia)
    inicio = ahora.replace(hour=0, minute=0, second=0, microsecond=0)
    pedidos = leer_pedidos(inicio.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    ventas = atribuir(pedidos, token)
    for c in camp:
        c["oferta"] = oferta_de(c["cuenta"], c["n"], mapa_of) if c["n"] else None
    c2o = {c["i"]: c["oferta"] for c in camp if c.get("oferta")}
    t2o = tienda_a_oferta(ventas, c2o)
    # gasto del mercado y ventas sin campana -> valor por dolar a repartir (Lucas: segun gasto)
    gasto_of = defaultdict(float)
    for c in camp:
        if c.get("oferta"):
            gasto_of[c["oferta"]] += c["gh"]
    sin_c = defaultdict(float)
    for x in ventas:
        o = c2o.get(x["c"]) if x["c"] else None
        if not o:
            o2 = t2o.get(x["tienda"])
            if o2:
                sin_c[o2] += x["v"]
    r_sin = {o: (sin_c[o] / gasto_of[o]) if gasto_of.get(o) else 0.0 for o in sin_c}
    por_camp = defaultdict(list)
    for x in ventas:
        if x["c"]:
            por_camp[x["c"]].append(x)

    def medir(c, desde, g_desde=None):
        """(gasto, ventas front, valor) de c desde 'desde'. g_desde = gasto de hoy al momento 'desde' si se conoce."""
        if g_desde is not None:
            g = max(0.0, c["gh"] - g_desde)
        else:
            g = sum(v for h, v in c["horas"].items() if int(h) >= desde.hour)
        vs = [x for x in por_camp.get(c["i"], []) if x["ts"] >= desde]
        n = sum(1 for x in vs if x["front"])
        val = sum(x["v"] for x in vs) + r_sin.get(c.get("oferta"), 0.0) * g
        return g, n, val

    estado = cargar(ESTADO, {"camp": {}})
    est = estado.setdefault("camp", {})
    viejo = cargar(os.path.join(AQUI, "logs", "escala-subas-estado.json"), {"subas": []})
    # 20/11 auditoria: protegidos vencidos no cuentan; los "solo_sin_subas" (CBO fijas) siguen recibiendo bajas y frenos
    import protegidos_vig
    protegidos = protegidos_vig.sin_bajas(dia)
    prot_sin_subas = protegidos_vig.sin_subas(dia)
    techos = cargar(TECHOS, {}).get("techos", {})
    shopify = {o["oferta"] for o in mapa_of["ofertas"] if o.get("shopify") and not o.get("impultienda")}

    # plan de gasto por cuenta (limite diario de Meta) y por oferta (techo)
    plan_cuenta, plan_of = defaultdict(float), defaultdict(float)
    for c in camp:
        tp = tipo_campana(c) if c["s"] == "ACTIVE" else "otra"
        if tp in ("bidcap", "costcap"):
            fr = max(0.2, (ahora.hour + ahora.minute / 60) / 24)
            proy = min(c["p"], c["gh"] / fr) if c["p"] else c["gh"] / fr
        elif c["s"] == "ACTIVE" and c["p"]:
            proy = c["p"]
        else:
            proy = c["gh"]
        plan_cuenta[c["cuenta"]] += proy
        if c.get("oferta"):
            plan_of[c["oferta"]] += proy

    mias, cambios, notas = [], [], []
    for c in camp:
        if c["s"] != "ACTIVE" or not c.get("oferta") or c["oferta"] in shopify:
            continue
        tp = "cbo" if c["i"] in VENECIA_ESCALA else tipo_campana(c)
        # 20/11 auditoria (regla 50 + 90): testeos CBO y Venecias con presupuesto de campana entran a las BAJAS y frenos,
        # nunca a subas (las subas de testeo/Venecia las decide el chat desde el dia 3 / dia 2). Bid/cost cap no.
        no_sube = c["i"] in prot_sin_subas
        if tp in ("test", "venecia") and c["p"] > 0 and not any(x in (c.get("e") or "").lower() for x in ("cap", "bid", "goal")):
            tp, no_sube = "cbo", True
        if tp != "cbo" or c["p"] <= 0 or c["i"] in protegidos:
            continue
        mias.append(c["i"])
        e = est.get(c["i"])
        if not e or e.get("dia") != dia:
            # base: el presupuesto con que arranco el dia (primer "antes" de hoy en el bot viejo) o el de ahora
            base = (e or {}).get("base")
            if not base:
                prim = next((s for s in viejo.get("subas", []) if s.get("id") == c["i"] and s.get("dia") == dia), None)
                base = num(prim["antes"]) if prim else c["p"]
            # 13/11: lo que el bot viejo (escala_subas) ya subio o bajo hoy cuenta para las esperas (30 min / 2 h)
            subas_v = [s["hora"] for s in viejo.get("subas", []) if s.get("id") == c["i"] and s.get("dia") == dia and num(s.get("nuevo")) > num(s.get("antes"))]
            bajas_v = [s["hora"] for s in viejo.get("bajas", []) if s.get("id") == c["i"] and s.get("dia") == dia]
            e = {"base": base, "dia": dia, "t0": inicio.isoformat(), "g0": 0.0, "p": c["p"], "ult_suba": max(subas_v) if subas_v else None,
                 "ult_r50": max(bajas_v) if bajas_v else None, "max_p": c["p"], "r50_bajo_base": False, "cierre": None}
            est[c["i"]] = e
        if abs(num(e.get("p")) - c["p"]) > 1:  # cambio de otro (dueno, chat): tramo nuevo, base igual
            notas.append(f"{c['cuenta']} {c['n'][:40]}: presupuesto cambiado afuera {usd(e.get('p'))} -> {usd(c['p'])}, tramo nuevo")
            e.update(t0=ahora.isoformat(), g0=c["gh"], p=c["p"])
        e["max_p"] = max(num(e.get("max_p")), c["p"])
        mercado = mercado_de(c["n"], c["oferta"])
        T = ticket(mercado, c["oferta"])
        modo, blk = modo_de(R, c["oferta"], ahora.hour)
        t0 = datetime.fromisoformat(e["t0"])
        gt, nt, vt = medir(c, t0, num(e.get("g0")))
        gd, nd, vd = medir(c, inicio, 0.0)
        roas_t = vt / gt if gt else 0
        roas_d = vd / gd if gd else 0
        base, p = num(e["base"]), c["p"]
        c.update(T=T, modo=modo, blk=blk, gt=gt, nt=nt, roas_t=roas_t, gd=gd, nd=nd, roas_d=roas_d, base=base)
        nuevo, porque, clase = None, "", ""

        if modo == "descanso":
            continue
        if modo == "cierre":
            if e.get("cierre") == dia:
                continue
            nb = base
            if e.get("r50_bajo_base"):  # 20/11 dueno: lo bajado por regla 50 queda bajo (antes volvia si ROAS >= 1,3)
                nb = min(base, p)
            elif roas_d >= R["base_sube_roas"] and nd >= R["base_sube_ventas"] and num(e.get("max_p")) >= 2 * base and not no_sube:
                nb = round(base * R["base_sube_x"])
            # 20/11 auditoria: el cierre no devuelve a la base (no sube) una CBO con ROAS del dia < 1,3 ni una sin subas
            if (no_sube or roas_d < R.get("cierre_min_roas", 1.3)) and nb > p:
                nb = p
            e["base_nueva"] = nb
            if abs(p - nb) > 1:
                nuevo, clase = nb, "cierre"
                porque = (f"cierre 23:00: a la base {usd(nb)}" + (f" (era {usd(base)})" if nb != base else "") +
                          f"; dia ROAS {roas_d:.2f}, {nd} ventas, {gd:.0f} USD")
            else:
                e["cierre"] = dia
                e["base"] = nb
                continue
        else:
            # 1. freno sin ventas
            if gt >= R["freno_sin_ventas_t"] * T and nt == 0 and vt - r_sin.get(c["oferta"], 0) * gt <= 0 and p > base + 1:
                nuevo, clase = max(base, round(p / 2)), "freno"
                porque = f"freno: tramo {gt:.0f} USD ({gt / T:.1f} T) sin ventas -> mitad"
            # 2. freno por rendimiento
            elif gt >= R["freno_rend_t"] * T and roas_t < R["freno_rend_roas"] and p > base + 1:
                nuevo, clase = max(base, round(p / 2)), "freno"
                porque = f"freno: tramo {gt:.0f} USD con ROAS {roas_t:.2f} < {R['freno_rend_roas']} -> mitad"
            # 3. regla 50 (bajas del dia por su ROAS)
            if nuevo is None and gd >= R["r50_t"] * T and p > R["r50_piso"]:
                ur = e.get("ult_r50")
                if not ur or ahora - datetime.fromisoformat(ur) >= timedelta(hours=R["r50_cada_h"]):
                    k = 0.6 if roas_d < R["r50_mala"] else 0.8 if roas_d < R["r50_media"] else None
                    if k:
                        nuevo, clase = max(R["r50_piso"], round(p * k)), "r50"
                        porque = f"regla 50: dia {gd:.0f} USD ({gd / T:.1f} T) con ROAS {roas_d:.2f} -> x{k}"
            # 4. subida
            if nuevo is None and modo in ("normal", "agresivo", "extension") and not no_sube:
                req = R["ventas_agresivo"] if modo == "agresivo" else R["ventas_normal"]
                us = e.get("ult_suba")
                espera_ok = not us or ahora - datetime.fromisoformat(us) >= timedelta(minutes=R["suba_cada_min"])
                desde3 = max(t0, ahora - timedelta(hours=R["mira_atras_h"]))
                if desde3 > t0:
                    desde3 = desde3.replace(minute=0, second=0, microsecond=0)
                    gw, nw, vw = medir(c, desde3)
                    if gw < R["mira_atras_min"]:
                        gw, nw, vw = gt, nt, vt
                else:
                    gw, nw, vw = gt, nt, vt
                roas_w = vw / gw if gw else 0
                nueva_hoy = c["t"][:10] == dia and gd < T
                ext_ok = modo != "extension" or roas_d >= R["extension_roas_dia"]
                if (espera_ok and ext_ok and not nueva_hoy and nw >= req and gw >= R["suba_gasto_min"]
                        and roas_w >= R["suba_roas"]):
                    mult = R["mult"] if p < R["x2_hasta"] else R["mult_alto"]
                    obj = round(p * mult)
                    tope = []
                    lim = cuentas.get(c["cuenta"], {}).get("limite")
                    if lim:
                        lugar = lim * 0.95 - plan_cuenta[c["cuenta"]]
                        obj = min(obj, round(p + max(0, lugar)))
                        tope.append(f"limite CP {lim}")
                    tch = techos.get(c["oferta"])
                    if tch:
                        lugar = tch - plan_of[c["oferta"]]
                        obj = min(obj, round(p + max(0, lugar)))
                        tope.append(f"techo {c['oferta']} {tch}")
                    # 15/11 dueno ("no tengo mucha liquidez... no podemos gastar 6.000, vamos a poder gastar 2.000-3.000"):
                    # tope_dia = gasto total proyectado del dia (todas las cuentas); con el plan en el tope no hay subas.
                    if R.get("tope_dia"):
                        lugar = R["tope_dia"] - sum(plan_cuenta.values())
                        obj = min(obj, round(p + max(0, lugar)))
                        tope.append(f"tope del dia {R['tope_dia']}")
                    if obj >= p + max(5, 0.1 * p):
                        nuevo, clase = obj, "suba"
                        porque = (f"suba ({modo} {blk}): {nw} ventas, ROAS {roas_w:.2f} en {gw:.0f} USD -> x{mult:g}"
                                  + (f" (hasta {', '.join(tope)})" if obj < round(p * mult) else ""))
                        plan_cuenta[c["cuenta"]] += obj - p
                        plan_of[c["oferta"]] += obj - p
                    elif tope:
                        notas.append(f"{c['cuenta']} {c['n'][:40]} merece subir (ROAS {roas_w:.2f}) pero esta en {', '.join(tope)}")
        if nuevo is not None and abs(nuevo - p) >= 1:
            cambios.append({"act": c["a"], "id": c["i"], "antes": p, "nuevo": nuevo, "cuenta": c["cuenta"],
                            "oferta": c["oferta"], "nombre": c["n"], "porque": porque, "clase": clase})

    orden = {"cierre": 0, "freno": 1, "r50": 2, "suba": 3}
    cambios.sort(key=lambda x: orden.get(x["clase"], 9))
    cambios = cambios[:R["tope_cambios"]]
    sin_utm = sum(1 for x in ventas if not x["c"])
    log(f"{'SECO ' if seco else ''}{len(camp)} campanas, {len(mias)} CBO mias, {len(ventas)} ventas hoy ({sin_utm} sin campana), "
        f"{len(cambios)} cambios, errores {errores}")
    if seco:
        for c in camp:
            if c["i"] in mias and "modo" in c:
                print(f"  {c['cuenta']:<10} {c['oferta']:<12} {c['n'][:42]:<42} p {usd(c['p']):>5} base {usd(c['base']):>5} "
                      f"{c['modo']:<9} tramo {c['gt']:>5.0f} USD {c['nt']} v ROAS {c['roas_t']:.2f} | dia {c['gd']:>5.0f} {c['nd']} v ROAS {c['roas_d']:.2f}")
        for x in cambios:
            print(f"- {x['cuenta']} {x['oferta']} {x['nombre'][:55]}: {usd(x['antes'])} -> {usd(x['nuevo'])} ({x['porque']})")
        for n in notas:
            print("OJO", n)
        print("errores:", errores)
        guardar(ESTADO, estado)  # el estado (bases, tramos) se arma igual: al pasar a vivo arranca con historia
        return 0

    guardar(VIVO, {"hora": ahora.isoformat(), "ids": mias})
    if not cambios:
        guardar(ESTADO, estado)
        return 0
    hechas, fallas = escribir(cambios)
    for x in hechas:
        e = est[x["id"]]
        cc = next(c for c in camp if c["i"] == x["id"])
        e.update(p=x["nuevo"], t0=ahora.isoformat(), g0=cc["gh"])
        if x["clase"] == "suba":
            e["ult_suba"] = ahora.isoformat()
        if x["clase"] == "r50":
            e["ult_r50"] = ahora.isoformat()
            if x["nuevo"] < num(e["base"]):
                e["r50_bajo_base"] = True
        if x["clase"] == "cierre":
            e["cierre"] = dia
            e["base"] = e.get("base_nueva", x["nuevo"])
    estado["camp"] = {k: v for k, v in est.items() if v.get("dia", "") >= (ahora - timedelta(days=10)).strftime("%Y-%m-%d")}
    guardar(ESTADO, estado)
    if hechas:
        surf("VERIFICADAS: " + " · ".join(f"{x['cuenta']} {x['nombre'][:45]} {x['id']} daily_budget {x['antes']}->{x['nuevo']} ({x['porque']})" for x in hechas))
    if fallas:
        surf("NO SALIERON: " + " · ".join(f"{x['cuenta']} {x['id']} {x['antes']}->{x['nuevo']}: {x['error']}" for x in fallas))
    log(f"hechas {len(hechas)}, fallas {len(fallas)}")
    from telegram import enviar
    bloques = []
    for x in hechas:
        port = cuentas.get(x["cuenta"], {}).get("portfolio", "")
        bloques.append(f"{x['cuenta']} · {x['oferta']} · {port}\n{x['nombre'][:70]}: presupuesto {usd(x['antes'])} - {usd(x['nuevo'])}\n{x['porque']}")
    texto = "BOT DE ESCALA (tramo)\n\n" + "\n\n".join(bloques)
    if fallas:
        texto += f"\n\nNo salieron {len(fallas)} (quedan en surf-acciones.log)."
    if notas:
        texto += "\n\n" + "\n".join(notas[:4])
    enviar(texto, silencioso=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
