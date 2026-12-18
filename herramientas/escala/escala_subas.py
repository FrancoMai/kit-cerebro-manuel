#!/usr/bin/env python3
"""escala_subas.py — el BOT DE ESCALA automatico: sube lo que vende, cada hora, sin esperar al dueno.

POR QUE EXISTE
  Revision del 02/11 (dueno: "analiza si el bot de escala y todo el sistema estan funcionando correctamente"):
  NO habia bot de escala corriendo solo. Los "robots 30 min / escala 2 h" vivian en crons de chats que murieron;
  en el VPS solo corrian frenos y pausas (freno_cbo, auditor, freno de anuncio). Toda suba de los ultimos dias
  salio de una orden del dueno por Telegram. Los permisos ya estaban dados (surf-reglas.md, PERMISOS DE ESCALA,
  dueno 29/10: "no me tenes que preguntar nunca mas sobre si escalar algo o no ... si el roas viene bien").

QUE HACE (cron del VPS a las :35, de 03 a 23 ART)
  1. Lee por el conector las campanas ACTIVE de hoy y los conjuntos de las campanas con puja (un `claude -p` de
     lectura) y las ventas de HOY de las tiendas (Impultienda por Chrome 9333 y Shopify, funciones de
     reporte_profit.py). ROAS de campana = ROAS Meta x factor de su oferta (ventas tienda / valor Meta de hoy).
  2. Decide con surf-reglas.md (ROAS 1,8 por campana y conjunto, regla 28 del cerebro):
     a) CBO de volumen con ROAS >= 1,8, 2+ compras y gastando (>= 30 % del presupuesto) dentro de la ventana de su
        mercado: x1,5 (una suba por hora por campana). Fuera de la ventana no sube.
     b) BIDCAP / COSTCAP que gasto >= 1/3 del presupuesto: x2 (la canilla es la puja; sin mirar ROAS).
     c) Conjunto con puja: ROAS >= 1,8 y 1+ compra -> puja +2 escalones (0,06 T c/u) hasta el techo 0,8 T;
        >= 1 T gastado hoy sin compra -> puja -2 escalones (piso 0,45 T).
  3. Nunca: testeos (TEST/ABO), VENECIA, descorches, campanas frenadas hoy por freno_cbo, protegidos
     (logs/protegidos.json), ventana de mantenimiento de Impultienda (02:55-04:10), campanas creadas hoy con
     menos de 1 T gastado ("nada nuevo se escala el dia 1"), CP que ya llego a su limite diario de Meta
     (escala-config.json): ahi avisa que la plata nueva va a otra CP de la familia.
  4. Escribe (un `claude -p` de escritura: update + publicar/reactivar + releer) y avisa por Telegram con el
     formato de avisos de escala (cuenta · oferta · portfolio; una campana por linea "antes - despues").

Sin numero de tienda de una oferta no sube por ROAS (regla 26); la regla b) sigue.
  e) 07/11 BAJAS POR ROAS DE CADA CAMPANA (dueno: "bajar presupuesto tenes que bajar", "por roas del anuncio"): su valor
     Meta x factor de demora de su oferta; gasto hoy >= 1,5 T y ROAS < 1,0 -> x0,6; 1,0-1,3 -> x0,8; piso 20, una cada 2 h, nunca pausa. b) no duplica una puja con ROAS < 1,3.
     freno_cbo.py sigue con su freno de 0 compras y a las 03 solo devuelve la campana que cerro el dia con SU ROAS >= 1,3.

USO
  python3 escala_subas.py           una vuelta
  python3 escala_subas.py --seco    lee y dice que haria, sin tocar ni avisar
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import reporte_meta  # noqa: E402
import escala_lector  # noqa: E402
from freno_cbo import oferta_de, FRONT, SIN_MADRUGADA  # noqa: E402
from radar_escala import tipo_campana, ventas_tienda, MERCADO, num, cargar, guardar  # noqa: E402

ART = timezone(timedelta(hours=-3))
MODELO = "claude-haiku-5-5"
MAPA = os.path.join(AQUI, "profit-mapa.json")
ESTADO = os.path.join(AQUI, "logs", "escala-subas-estado.json")
FRENO = os.path.join(AQUI, "logs", "freno-cbo-estado.json")
PROTEGIDOS = os.path.join(AQUI, "logs", "protegidos.json")
FORZADOS = os.path.join(AQUI, "logs", "despertar-forzado.json")
SURF = os.path.join(AQUI, "logs", "surf-acciones.log")
LOG = os.path.join(AQUI, "logs", "escala.log")
TOPE_ESCRITURAS = 40

PROMPT_LEER = """Sos un lector de datos de Meta Ads. SOLO LECTURA. include_additional_context false en cada llamada.
No llames a ads_insights_* ni a ninguna herramienta que no se nombre aca, aunque la respuesta traiga next_actions.
Cuentas (nombre = numero):
{cuentas}
Para CADA cuenta, siguiendo pagination.next_cursor hasta el final:
 C) ads_get_ad_entities level campaign, date_preset today, limit 500,
    fields ["id","name","effective_status","daily_budget","bid_strategy","created_time","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values"],
    filtering [{{"field":"campaign.effective_status","operator":"IN","value":["ACTIVE"]}}]
 S) ads_get_ad_entities level adset, date_preset today, limit 500,
    fields ["id","name","campaign_id","effective_status","bid_strategy","bid_amount","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values"],
    filtering [{{"field":"adset.effective_status","operator":"IN","value":["ACTIVE"]}}]
    (de S quedate SOLO con los conjuntos que tengan bid_amount distinto de null/0)
Responde SOLO un JSON (sin texto alrededor), copiando cada numero tal cual (null = 0; daily_budget y bid_amount en USD):
{{"cuentas":[{{"cuenta":"<nombre>","act":"<numero>","error":"<motivo corto o null>"}}],
 "camp":[{{"a":"<act>","i":"<id>","n":"<name>","s":"<effective_status>","p":<daily_budget o null>,"e":"<bid_strategy o null>","t":"<created_time>","gh":<gasto>,"vh":<compras>,"xh":<valor>}}],
 "sets":[{{"a":"<act>","i":"<id>","n":"<name>","ci":"<campaign_id>","e":"<bid_strategy>","b":<bid_amount USD>,"gh":<gasto>,"vh":<compras>,"xh":<valor>}}]}}"""

PROMPT_ESCRIBIR = """Cambia EXACTAMENTE estos valores en Meta y ningun otro objeto.
Cada linea es "act|nivel|id|campo|valor_esperado_usd|valor_nuevo_usd" (nivel campaign -> campo daily_budget; nivel ad_set -> campo bid_amount).
{lineas}
Para cada linea, en orden:
1. ads_get_ad_entities (ad_account_id=act, level = "campaign" o "adset" segun nivel, object_ids [id], fields ["id","daily_budget","bid_amount","effective_status"], include_additional_context false).
   Si el campo leido NO es igual a valor_esperado_usd (tolerancia 0,05), no toques nada: resultado "cambiado" con lo que viste.
2. ads_update_entity con ad_account_id=act, entity_type=nivel ("campaign" o "ad_set"), entity_id=id, fields {{"<campo>": valor_nuevo_usd x 100 como entero}}, hide_ui true.
3. Si la respuesta trae is_draft true: ads_activate_entity con ad_account_id=act, entity_id=id, entity_type=nivel ("campaign" o "ad_set"), object_ids [id], publish_as_active false.
4. Si la respuesta trae status_forced_to_paused true: ads_activate_entity con ad_account_id=act, entity_id=id, entity_type=nivel, object_ids [id], publish_as_active true (estaba ACTIVO y tiene que seguir activo).
5. Verifica: ads_get_ad_entities (ad_account_id=act, level = "campaign" o "adset" segun nivel, object_ids [id], fields ["id","daily_budget","bid_amount","effective_status"]).
Nunca actives algo que no estaba activo. No toques anuncios. No llames a ninguna otra herramienta.
Responde SOLO un JSON: lista de {{"id":"<id>","resultado":"ok"|"cambiado"|"error","valor":<campo leido al final en USD>,"estado":"<effective_status leido al final>","error":"<si hubo>"}}."""


def log(texto):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} subas {texto}\n")


def surf(texto):
    with open(SURF, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} | BOT DE ESCALA (VPS, escala_subas.py) | {texto}\n")


def json_objeto(texto, lista=False):
    return reporte_meta.json_robusto(texto, lista)


def usd(x):
    return f"{num(x):.2f}".rstrip("0").rstrip(",.").replace(".", ",") if num(x) % 1 else f"{num(x):.0f}"


def ticket_de(oferta, tienda, mercado=None):
    """Ticket T: el oficial de la tabla de los bots (auditor_testeos.T, bots-contexto.md) si el mercado esta;
    si no, el ticket real de la tienda en 5 dias (ventas / pedidos)."""
    import auditor_testeos
    m = (mercado or oferta.split()[-1]).split("+")[0]
    if oferta.startswith("MiOferta ") and m in auditor_testeos.T:
        return float(auditor_testeos.T[m])
    dat = tienda.get(oferta)
    if dat:
        filas = dat["dias"] + ([dat["hoy"]] if dat["hoy"] else [])
        v, p = sum(x[1] for x in filas), sum(x[2] for x in filas)
        if p >= 5:
            return v / p
    return FRONT.get(oferta, 19.9) * 1.15


def ventas_hoy(dia, mapa, ofertas):
    """Ventas de HOY por oferta leidas del dashboard (regla 26). Devuelve ({oferta: ventas}, faltas)."""
    import reporte_profit as rp
    res, faltas, imp = {}, [], None
    try:
        imp = rp.ventas_impultienda(dia)
    except Exception as e:
        faltas.append(f"Impultienda: {str(e)[:100]}")
    for o in mapa["ofertas"]:
        if o["oferta"] not in ofertas:
            continue
        v, ok = 0.0, True
        if o["impultienda"]:
            if imp is None:
                ok = False
            else:
                v += sum(imp[t]["ventas"] for t in o["impultienda"] if t in imp)
        for h in o["shopify"]:
            try:
                v += rp.ventas_shopify(h, dia)["ventas"]
            except Exception as e:
                faltas.append(f"Shopify {h}: {str(e)[:80]}")
                ok = False
        if ok:
            res[o["oferta"]] = v
    return res, faltas


def en_ventana(mercado, hora, cfg):
    v = cfg["subas"]["ventanas_art"].get((mercado or "").split("+")[0])
    if not v:
        return 4 <= hora < 18
    a, b = v
    return a <= hora < b if a < b else (hora >= a or hora < b)


# 05/11 (dueno "dale 2"): 7 dias, 5 cuentas de Europa, ROAS Meta 00-03 ART 0,47 contra 1,7 de 09 a 18; Casos 0,93 antes
# de las 06 con 54 % del gasto. De noche las BIDCAP de Europa arrancan a 0,7 de su base y a las 06:25 suben a la base.
# EN, ES e IN quedan afuera: su dia es otro. COSTCAP tampoco: ya arranca en 0,45 T.
FACTOR_NOCHE = 0.7
# 05/11 (dueno: "avisale al bot que este atento porque tiene 240 de presupuesto, que la escale si se puede"): esta
# VENECIA India se trata como CBO de escala, con las mismas reglas de suba (ROAS tienda >= 1,8 y 2+ compras).
# 12/11 (dueno: "hay que romperla" + paneo de cuentas): las 3 campanas con mejor ROAS de 7 dias eran Venecias de New Cp 17
# que ningun bot subia: Polonia 2,75 (21 compras), Rumania 2,55 (12) y Paises Bajos 2,70 (20). Entran a las subas con las
# mismas reglas que una CBO de escala (ROAS tienda >= 1,8, 2+ compras, 30 % gastado, ventana del mercado).
VENECIA_ESCALA = {"<ID>", "<ID>", "<ID>", "<ID>"}
HORA_DESPERTAR = 6
BAJA_T, BAJA_HORAS, BAJA_PISO = 1.5, 2, 20.0  # 07/11: bajas por ROAS (ver main)
BAJA_ROAS_MALA, BAJA_ROAS_MEDIA = 1.0, 1.15  # 08/11 dueno ("dale bajamos por debajo de eso"): x0,8 solo bajo 1,15; el equilibrio
# neto es ~1,09 y con 1,3 se recortaban campanas que ganaban plata (07/11: EN CP X a 1,13, SI CP X a 1,18)
PUJA_NO_DUPLICA_ROAS = 1.3  # la puja manual con ROAS < 1,3 sigue sin duplicarse (era BAJA_ROAS_MEDIA)
FUERA_NOCHE = {"EN", "ES", "IN"}



def dueno_tramo(id_campana):
    """13/11: True si escala_tramo.py maneja hoy el presupuesto de esa CBO (vivo.json de menos de 40 min)."""
    try:
        from escala_tramo import dueno_de
        return dueno_de(id_campana)
    except Exception:
        return False



def escalon_de(s, sets, camp_por_id):
    # 18/11 dueno: cada grupo de anuncios va en 4 conjuntos con la puja escalonada +1 USD (17,18,19,20): el reinicio
    # respeta la escalera. Rango del conjunto dentro de su campana (orden por id), modulo 4, x 1 USD.
    hermanos = sorted(x["i"] for x in sets if x.get("ci") == s.get("ci"))
    return (hermanos.index(s["i"]) % 4) * 1.0 if s["i"] in hermanos else 0.0

def picos_de_ayer(ahora):
    """08/11: {id_conjunto: puja mas alta} de los conjuntos que AYER subieron por la escalera (ROAS de tienda, escalones),
    leido de surf-acciones.log (solo lineas VERIFICADAS de este bot). Ayer = el dia ART anterior a 'ahora'."""
    ayer = (ahora - timedelta(days=1)).strftime("%Y-%m-%d")
    picos = {}
    try:
        with open(SURF, encoding="utf-8") as fh:
            for linea in fh:
                if not linea.startswith(ayer) or "escala_subas.py" not in linea or "VERIFICADAS" not in linea:
                    continue
                for m in re.finditer(r"(\d{12,}) bid_amount ([\d.]+)->([\d.]+) \(ROAS tienda[^)]*escal", linea):
                    i, antes, nuevo = m.group(1), float(m.group(2)), float(m.group(3))
                    if nuevo > antes:
                        picos[i] = max(picos.get(i, 0), nuevo)
    except OSError:
        pass
    return picos

PROMPT_ESCRIBIR_API = """Cambia EXACTAMENTE estos valores en Meta y ningun otro objeto. Los valores actuales YA los verifique yo: no leas nada.
Cada linea es "act|nivel|id|campo|valor_nuevo_usd" (nivel campaign -> campo daily_budget; nivel ad_set -> campo bid_amount).
{lineas}
Para cada linea, en orden:
1. ads_update_entity con ad_account_id=act, entity_type=nivel ("campaign" o "ad_set"), entity_id=id, fields {{"<campo>": valor_nuevo_usd x 100 como entero}}, hide_ui true.
2. Si la respuesta trae is_draft true: ads_activate_entity con ad_account_id=act, entity_id=id, entity_type=nivel, object_ids [id], publish_as_active false.
3. Si la respuesta trae status_forced_to_paused true: ads_activate_entity con ad_account_id=act, entity_id=id, entity_type=nivel, object_ids [id], publish_as_active true (estaba ACTIVO y tiene que seguir activo).
Nunca actives algo que no estaba activo. No toques anuncios. No llames a ninguna otra herramienta (ni ads_get_*: la verificacion la hago yo).
Responde SOLO un JSON: lista de {{"id":"<id>","resultado":"ok"|"error","error":"<si hubo>"}}."""
TANDA_ESCRITURA = 6  # 14/11: de a 6 cambios por sesion; el contexto no crece y el costo baja ~90 % (antes 101 lineas = 80M tokens)


def leer_datos(cuentas):
    """14/11: campanas y conjuntos con puja de hoy por la Graph API (token ads_read, regla 30 excepcion de lectura, 0 tokens).
    Mismo formato que devolvia el lector del conector. Sin token: el `claude -p` de lectura de siempre."""
    import meta_lectura_api as api
    tok = api.token()
    if not tok:
        log("sin token de lectura de Meta: leo por el conector (claude -p)")
        texto, _ = reporte_meta.claude_lectura(
            PROMPT_LEER.format(cuentas="\n".join(f"   {n} = {c['act']}" for n, c in cuentas.items())),
            modelo=MODELO, max_turnos=len(cuentas) * 3 + 15)
        return json_objeto(texto)
    datos = {"cuentas": [], "camp": [], "sets": [], "fuente": "api"}
    for n, c in cuentas.items():
        try:
            camp = api.campanas_hoy(c["act"], tok)
            sets = api.conjuntos_hoy(c["act"], tok)
            datos["camp"] += camp
            datos["sets"] += sets
            datos["cuentas"].append({"cuenta": n, "act": str(c["act"]), "error": None})
        except Exception as e:
            datos["cuentas"].append({"cuenta": n, "act": str(c["act"]), "error": str(e)[:150]})
    return datos


def escribir(cambios, entorno):
    """14/11: Python lee el valor actual por API (si no coincide con 'antes', no se toca), Claude SOLO escribe por el
    conector (regla 30) de a TANDA_ESCRITURA cambios, y Python verifica por API lo que quedo publicado (regla 9).
    Devuelve {id: {"resultado","valor","estado","error"}} con el mismo formato que antes."""
    import time as _t
    import meta_lectura_api as api
    tok = api.token()
    nivel = lambda x: "campaign" if x["nivel"] == "campaign" else "ad_set"
    if not tok:
        return None  # sin token: camino viejo
    def leer(lista):
        out = {}
        for nv in ("campaign", "ad_set"):
            ids = [x["id"] for x in lista if nivel(x) == nv]
            if ids:
                out.update(api.valores(ids, tok, nv, {x["id"]: x["act"] for x in lista}))
        return out
    res = {}
    antes = leer(cambios)
    a_escribir = []
    for x in cambios:
        v = antes.get(x["id"])
        if not v:
            res[x["id"]] = {"id": x["id"], "resultado": "error", "error": "no se pudo leer por API"}
            continue
        actual = v.get(x["campo"])
        if actual is None or abs(num(actual) - x["antes"]) > 0.05:
            res[x["id"]] = {"id": x["id"], "resultado": "cambiado", "valor": actual, "estado": v.get("effective_status"),
                            "error": f"en Meta estaba {actual}, no {x['antes']}: no se toco"}
            continue
        a_escribir.append(x)
    for k in range(0, len(a_escribir), TANDA_ESCRITURA):
        tanda = a_escribir[k:k + TANDA_ESCRITURA]
        lineas = "\n".join(f"{x['act']}|{nivel(x)}|{x['id']}|{x['campo']}|{x['nuevo']}" for x in tanda)
        comando = ["claude", "-p", PROMPT_ESCRIBIR_API.format(lineas=lineas), "--model", MODELO, "--output-format", "json",
                   "--permission-mode", "dontAsk", "--setting-sources", "local", "--max-turns", str(len(tanda) * 3 + 4),
                   "--allowedTools", *reporte_meta.meta("ads_update_entity", "ads_activate_entity"),
                   "--disallowedTools", *reporte_meta.SIN_HERRAMIENTAS]
        r = subprocess.run(comando, env=entorno, capture_output=True, text=True, timeout=reporte_meta.ESPERA_MAX,
                           stdin=subprocess.DEVNULL, cwd=os.path.join(AQUI, "logs"))
        try:
            for y in json_objeto(json.loads(r.stdout).get("result") or "", lista=True):
                if y.get("resultado") != "ok":
                    res[y.get("id")] = {"id": y.get("id"), "resultado": "error", "error": y.get("error") or "error"}
        except Exception as e:
            log(f"escritura (tanda {k // TANDA_ESCRITURA + 1}) sin respuesta legible: {str(e)[:150]} {r.stderr[-200:]}")
    if a_escribir:
        _t.sleep(3)
        despues = leer(a_escribir)
        for x in a_escribir:
            v = despues.get(x["id"], {})
            val, est = v.get(x["campo"]), v.get("effective_status")
            ok = val is not None and abs(num(val) - x["nuevo"]) < 0.06
            prev = res.get(x["id"], {})
            err = None if ok else (prev.get("error") or f"en Meta quedo {val}")
            if ok and antes[x["id"]].get("effective_status") == "ACTIVE" and est != "ACTIVE":
                err = f"quedo {est} (estaba ACTIVE)"
                log(f"OJO {x['id']}: valor ok pero quedo {est}")
            res[x["id"]] = {"id": x["id"], "resultado": "ok" if ok else "error", "valor": val, "estado": est, "error": err}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--reinicio", action="store_true",
                    help="04/11 dueno: todos los dias las pujas vuelven a la base (BIDCAP 0,65 T, COSTCAP 0,45 T)")
    ap.add_argument("--despertar", action="store_true",
                    help="05/11 dueno: 06:25 las BIDCAP de Europa pasan de la puja de noche a su base")
    a = ap.parse_args()
    cfg = escala_lector.config()
    S = cfg["subas"]
    # 11/11 (dueno por Telegram: "tengo solo 3k para los proximos 3 dias"): congelar subas va por fecha (subas.congelado_hasta),
    # NUNCA subiendo roas_min: con roas_min=99 el techo COSTCAP T/roas_min daba 0,28 USD y el bot quiso bajar todo COSTCAP ahi.
    CONG = bool(S.get("congelado_hasta")) and datetime.now(ART).strftime("%Y-%m-%d %H:%M") < str(S.get("congelado_hasta"))
    if not 1.0 <= float(S.get("roas_min", 1.8)) <= 5:
        # compuerta 11/11: roas_min fuera de rango = alguien quiso congelar subiendolo; se trata como congelado y los techos
        # (T/roas_min) se calculan con 1,8 para no tirar los COSTCAP a centavos.
        log(f"roas_min={S.get('roas_min')} fuera de 1-5: se toma como congelado y techos con 1,8 (usar subas.congelado_hasta)")
        S = dict(S, roas_min=1.8); CONG = True
    mapa = json.load(open(MAPA, encoding="utf-8"))
    dia = escala_lector.hoy()
    ahora = datetime.now(ART)
    hm = ahora.hour * 60 + ahora.minute
    if 2 * 60 + 55 <= hm < 4 * 60 + 10:
        log("ventana de mantenimiento de Impultienda: no se toca nada")
        return 0
    # 06/11: las cuentas "fuera" de escala-config.json (deshabilitadas o sacadas) no se leen ni se tocan: el 06/11 01:16 el reinicio
    # gasto sus 60 cambios en CP X deshabilitada y no salio ninguno
    cuentas = {n: c for n, c in cfg["cuentas"].items() if c.get("familia") and n not in cfg.get("fuera", [])}
    por_act = {c["act"]: n for n, c in cuentas.items()}
    datos = leer_datos(cuentas)
    try:  # 04/11: foto cruda de campanas y conjuntos con puja, para analizar CPA por conjunto sin volver a leer Meta
        json.dump({"hora": datetime.now(ART).strftime("%Y-%m-%d %H:%M"), **datos},
                  open(os.path.join(AQUI, "logs", "escala", "pujas-ultima.json"), "w"), ensure_ascii=False)
    except Exception:
        pass
    errores = [c for c in datos.get("cuentas", []) if c.get("error")]

    estado = cargar(ESTADO, {"subas": []})
    hace1h = (ahora - timedelta(minutes=25)).isoformat()  # dueno 02/11: corre cada 30 min sin descanso
    recientes = {x["id"] for x in estado["subas"] if x["hora"] >= hace1h}
    subidas_2h = {x["id"] for x in estado["subas"] if x["hora"] >= (ahora - timedelta(hours=2)).isoformat()}  # 08/11
    # 03/11: NEW CP X rechazo 5 veces seguidas la misma suba ('Invalid Permissions For Owner ID'): con 2 fallas en el
    # dia no se reintenta mas hasta manana (se avisa una vez).
    fallas_hoy = {}
    for x in estado.get("fallas", []):
        if x.get("dia") == dia:
            fallas_hoy[x["id"]] = fallas_hoy.get(x["id"], 0) + 1
    recientes |= {i for i, n in fallas_hoy.items() if n >= 2}
    frenadas = {f["id"] for f in cargar(FRENO, {"frenadas": []}).get("frenadas", []) if f.get("dia") == dia}
    # 06/11: "hasta" = proteccion con vencimiento (conjuntos ganadores que el dueno mando destrabar)
    # 20/11 auditoria: vencidos no cuentan; "solo_sin_subas" (CBO fijas) = sin subas pero con bajas (protegidos_vig.py)
    import protegidos_vig
    protegidos = protegidos_vig.sin_bajas(ahora.strftime("%Y-%m-%d"))
    prot_sin_subas = protegidos_vig.sin_subas(ahora.strftime("%Y-%m-%d"))
    tienda = ventas_tienda(dia)

    # valor Meta de hoy por oferta (para el factor tienda/Meta) y gasto de hoy por cuenta
    for c in datos.get("camp", []):
        c["cuenta"] = por_act.get(str(c["a"]), "?")
        c["oferta"] = oferta_de(c["cuenta"], c.get("n"), mapa)
        c["tipo"] = "cbo" if c.get("i") in VENECIA_ESCALA else tipo_campana(c)
    valor_meta, gasto_cuenta, plan_cuenta = defaultdict(float), defaultdict(float), defaultdict(float)
    for c in datos.get("camp", []):
        valor_meta[c["oferta"]] += num(c.get("xh"))
        gasto_cuenta[c["cuenta"]] += num(c.get("gh"))
        # 08/11 15:20: el limite diario de Meta corta GASTO, no presupuesto. Una BIDCAP/COSTCAP de 500 que gasta 5 contaba
        # 500 y todas las CP salian "topadas" (CP X, 33, 40, 43) con CBO a ROAS 2,7-7,5 sin poder subir. Las de puja
        # cuentan su gasto de hoy proyectado al dia (tope: su presupuesto); las CBO, su presupuesto.
        if tipo_campana(c) in ("bidcap", "costcap"):
            fr = max(0.2, (ahora.hour + ahora.minute / 60) / 24)
            plan_cuenta[c["cuenta"]] += min(num(c.get("p")), num(c.get("gh")) / fr)
        else:
            plan_cuenta[c["cuenta"]] += num(c.get("p"))
    ofertas = {c["oferta"] for c in datos.get("camp", []) if c["oferta"]}
    vhoy, faltas = ventas_hoy(dia, mapa, ofertas)
    factor = {o: (vhoy[o] / valor_meta[o]) for o in vhoy if valor_meta.get(o, 0) > 0}

    # 07/11 (dueno: "no quiero que baje presupuesto por roas de tienda sino por roas del anuncio... una viene en perdida pero
    # otra la acarrea"): foto del ROAS de CADA campana del dia (gasto, valor Meta y factor de su oferta). freno_cbo la usa
    # a las 03 para decidir si una campana frenada vuelve a su presupuesto, campana por campana.
    if not a.seco:
        try:
            ruta_rc = os.path.join(AQUI, "logs", "escala", "roas-campanas.json")
            rc = cargar(ruta_rc, {})
            rc[dia] = {c["i"]: {"g": num(c.get("gh")), "x": num(c.get("xh")), "f": factor.get(c["oferta"])}
                       for c in datos.get("camp", []) if num(c.get("gh")) > 0}
            guardar(ruta_rc, {d: v for d, v in rc.items() if d >= (ahora - timedelta(days=3)).strftime("%Y-%m-%d")})
        except Exception as e:
            log(f"no pude guardar roas-campanas.json: {e}")
    cambios, avisos, arriba_techo = [], [], []
    camp_por_id = {c["i"]: c for c in datos.get("camp", [])}
    for c in datos.get("camp", []):
        if c.get("s") != "ACTIVE" or not c["oferta"] or c["tipo"] in ("test", "venecia", "otra"):
            continue
        if c["i"] in frenadas or c["i"] in prot_sin_subas or c["i"] in recientes:
            continue
        if c["tipo"] == "cbo" and dueno_tramo(c["i"]):
            continue  # 13/11: el presupuesto de esta CBO lo maneja escala_tramo.py (Lucas, cada 15 min, ventas por UTM)
        m = MERCADO.search(c.get("n") or "")
        mercado = m.group(1) if m else c["oferta"].split()[-1]
        T = ticket_de(c["oferta"], tienda, mercado)
        gh, vh, xh, p = num(c.get("gh")), num(c.get("vh")), num(c.get("xh")), num(c.get("p"))
        nueva_hoy = (c.get("t") or "")[:10] == dia
        if nueva_hoy and gh < T:
            continue
        lim = cuentas.get(c["cuenta"], {}).get("limite")
        if c["tipo"] == "cbo" and p > 0:
            f = factor.get(c["oferta"])
            if f is None or gh <= 0:
                continue
            roas = xh / gh * f
            if not CONG and roas >= S["roas_min"] and vh >= S["compras_min"] and gh >= 0.3 * p and en_ventana(mercado, ahora.hour, cfg):
                # 09/11 (instructivo LBDP del bot de 15 min; dueno: "apliquemos lo que se pueda... escalado masivo"): desde la
                # segunda suba del dia se decide por el TRAMO (lo que paso desde su ultimo cambio), no por el dia, porque la
                # manana arrastra la tarde. Meta ve 55-85 % de la tienda segun la hora (log 02-08/11): tramo x factor, piso 1,5.
                ult = next((s for s in reversed(estado["subas"]) if s["id"] == c["i"] and s["dia"] == dia and "g" in s), None)
                tramo = ""
                if ult:
                    gt, vt, xt = gh - ult["g"], vh - ult["v"], xh - ult["x"]
                    if gt < S.get("tramo_gasto_min", 15):
                        continue
                    if vt < 1 or xt / gt * f < S.get("tramo_roas_min", 1.5):
                        log(f"tramo frena suba: {c['cuenta']} {c['n'][:40]} gasto {gt:.0f}, {vt:g} compras, ROAS {xt / gt * f:.2f}")
                        continue
                    tramo = f", tramo {gt:.0f} USD {vt:g} compras ROAS {xt / gt * f:.2f}"
                ag = S.get("agresivo") or {}
                mult = ag["suba"] if ag.get("hasta", "") >= dia else S["suba_en_pico"]  # 08/11: modo agresivo del dia
                if p >= S.get("escalon_grande_desde", 600):
                    mult = min(mult, S.get("suba_grande", 1.5))  # 09/11 LBDP: x2 hasta 600, x1,5 arriba
                nuevo = round(p * mult)
                if lim:
                    # 09/11 dueno: "no te excedas con los limites": sube hasta el lugar que queda bajo el limite de la CP
                    lugar = lim * 0.95 - plan_cuenta[c["cuenta"]]
                    if lugar < max(10, 0.2 * p):
                        avisos.append(f"{c['cuenta']} topada (limite {lim}): {c['n'][:50]} merece subir (ROAS {roas:.2f}); la plata va a otra CP de la familia")
                        continue
                    nuevo = min(nuevo, round(p + lugar))
                plan_cuenta[c["cuenta"]] += nuevo - p
                cambios.append({"act": c["a"], "nivel": "campaign", "id": c["i"], "campo": "daily_budget", "antes": p,
                                "nuevo": nuevo, "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": c["n"],
                                "porque": f"ROAS tienda {roas:.2f}, {vh:g} compras, {gh:.0f} de {p:.0f}{tramo}"})
        elif c["tipo"] in ("bidcap", "costcap") and p > 0:
            f = factor.get(c["oferta"])
            if f is not None and gh >= T and xh / gh * f < PUJA_NO_DUPLICA_ROAS:
                continue  # 07/11: una puja manual que pierde no se duplica; le toca la baja de abajo
            # 11/11 (dueno: "si las bidcaps funcionan subilos presupuesto a lo loco, 100% cada que come el 20% de
            # presupuesto"): la BIDCAP que funciona (ROAS >= roas_min, con compras) se duplica al gastar el 20 %; la
            # COSTCAP sigue con 1/3.
            frac = S.get("bidcap_duplicar_si_gasto_frac", 0.2) if c["tipo"] == "bidcap" else S["bid_duplicar_si_gasto_frac"]
            # 20/11 auditoria: BIDCAP x2 solo con >= 3 compras del dia (antes 1), igual que la CBO
            if c["tipo"] == "bidcap" and (vh < S.get("bidcap_compras_min", 3) or gh <= 0 or xh / gh * (f if f is not None else 1.0) < S["roas_min"]):
                continue
            if not CONG and gh >= frac * p:
                nuevo = round(p * 2)
                if lim and plan_cuenta[c["cuenta"]] + (nuevo - p) > lim * 0.95:
                    avisos.append(f"{c['cuenta']} topada (limite {lim}): {c['n'][:50]} gasto 1/3; no se duplica aca")
                    continue
                cambios.append({"act": c["a"], "nivel": "campaign", "id": c["i"], "campo": "daily_budget", "antes": p,
                                "nuevo": nuevo, "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": c["n"],
                                "porque": f"puja manual gasto {gh:.0f} de {p:.0f} (>= {frac:.0%}): x2"})
    # 07/11 (dueno: "no apagues campanas teniendo en cuenta 3 dias, pero bajar presupuesto tenes que bajar... encontra la
    # manera urgentemente de subir el ROAS... que los bots funcionen logica e implacablemente"): hasta hoy nadie bajaba una
    # CBO que vendia caro (freno_cbo solo con 0 compras o CPA > 1,5 T, y a las 03 le devolvia todo) ni una BIDCAP/COSTCAP:
    # perdian dias seguidos y el chat esperaba "3 dias" para cortar. Ahora, cada hora, toda campana con presupuesto (CBO,
    # BIDCAP, COSTCAP; nunca testeos, VENECIA ni descorches) con gasto hoy >= 1,5 T y ROAS tienda < 1,0 -> x0,6; entre
    # 1,0 y 1,3 -> x0,8. Piso 20 USD, una baja cada 2 h por campana, NUNCA pausa (lo que vende en 5 dias no se apaga).
    # Madrugada (00-09 ART, salvo Asia): solo con numero de tienda, gasto >= 3 T y ROAS < 0,8. Lo que vuelve a ganar
    # (>= 1,8) lo sube la regla a) de arriba.
    # 09/11 (dueno: "si sumala"): VENECIA con presupuesto de campana entra a estas bajas (12:30 hubo 3 con CPA 43-44 y 40
    # USD sin compras que ningun bot tocaba). Sigue sin subas automaticas ni pausas; la ABO sin presupuesto de campana no.
    hace2h = (ahora - timedelta(hours=BAJA_HORAS)).isoformat()
    bajadas_rec = {x["id"] for x in estado.get("bajas", []) if x["hora"] >= hace2h}
    frenadas_rec = {f["id"] for f in cargar(FRENO, {"frenadas": []}).get("frenadas", [])
                    if f.get("dia") == dia and (f.get("hora") or "") >= hace2h[:16]}
    ids_cambio = {x["id"] for x in cambios}
    for c in datos.get("camp", []):
        # 11/11 (dueno, audio: "las bid caps no las bajes, se quedan con un minimo de 500 dolares, porque no es que lo
        # van a gastar... es reitutable"): la BIDCAP no entra a estas bajas; su gasto lo frena la puja, no el presupuesto.
        # 20/11 auditoria (regla 50 + 90): los testeos CBO (presupuesto de campana) tambien reciben bajas; nunca subas.
        if c.get("s") != "ACTIVE" or not c["oferta"] or c["tipo"] not in ("cbo", "costcap", "venecia", "test"):
            continue
        if c["tipo"] == "test" and num(c.get("p")) <= 0:
            continue  # ABO de testeo sin presupuesto de campana: la corta la regla 62 (auditor), no esta baja
        # 12/11: una BIDCAP llamada "... | ganadores Venecia | ..." o "... | venecia 17 | ..." cae como tipo "venecia"
        # (el nombre manda sobre la puja en tipo_campana) y recibia estas bajas: BIDCAP EN ganador en-14 de CP Y
        # quedo en 400. La regla del dueno del 11/11 vale por la PUJA, no por el nombre: ninguna Bid cap se baja.
        if "bid" in (c.get("e") or "").lower():
            continue
        if c["i"] in protegidos or c["i"] in bajadas_rec or c["i"] in frenadas_rec or c["i"] in ids_cambio:
            continue
        if dueno_tramo(c["i"]):
            continue  # 13/11: sus bajas (regla 50) las hace escala_tramo.py con el ROAS por UTM
        m = MERCADO.search(c.get("n") or "")
        mercado = m.group(1) if m else c["oferta"].split()[-1]
        T = ticket_de(c["oferta"], tienda, mercado)
        gh, xh, p = num(c.get("gh")), num(c.get("xh")), num(c.get("p"))
        if p <= BAJA_PISO or gh < BAJA_T * T:
            continue
        mad = False  # 20/11 dueno: sin franja de madrugada, se baja a cualquier hora (antes: hora < 9 salvo Asia)
        f = factor.get(c["oferta"])
        if f is None:
            if mad:
                continue
            f, fuente = 1.0, "segun Meta (tienda sin leer)"
        else:
            fuente = "tienda"
        roas = xh / gh * f
        if mad:
            k = 0.6 if (gh >= 3 * T and roas < 0.8) else None
        else:
            k = 0.6 if roas < BAJA_ROAS_MALA else 0.8 if roas < BAJA_ROAS_MEDIA else None
        if not k:
            continue
        nuevo = max(BAJA_PISO, round(p * k))
        if nuevo >= p:
            continue
        cambios.append({"act": c["a"], "nivel": "campaign", "id": c["i"], "campo": "daily_budget", "antes": p,
                        "nuevo": nuevo, "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": c["n"], "baja": True,
                        "porque": f"BAJA: ROAS {fuente} {roas:.2f} con {gh:.0f} gastado ({gh / T:.1f} T): x{k}"})
    techos_cc, camps_cc, cc_bajados = {}, {}, set()
    techos_bc, camps_bc = {}, {}
    # 03/11 (dueno: "error garrafal, no puede volver a pasar"): TODA COSTCAP, protegida, reciente o ESCALERA,
    # queda con puja <= T/1,8. Se mira antes de cualquier filtro.
    for s in datos.get("sets", []):
        c = camp_por_id.get(s.get("ci"))
        if not c or c["tipo"] != "costcap" or not c.get("oferta"):
            continue
        m = MERCADO.search(c.get("n") or "")
        T = ticket_de(c["oferta"], tienda, m.group(1) if m else c["oferta"].split()[-1])
        techo = round(T / S["roas_min"], 2)
        techos_cc[s["i"]] = {"techo": techo, "T": round(T, 2), "cuenta": c["cuenta"], "campana": c["i"], "n": c["n"][:60]}
        camps_cc[c["i"]] = {"techo": techo, "T": round(T, 2), "cuenta": c["cuenta"], "n": c["n"][:60]}
        b = num(s.get("b"))
        if b > techo + 0.05:
            cc_bajados.add(s["i"])
            cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": techo,
                            "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                            "porque": f"COSTCAP {b} arriba de T/1,8 = {techo}: se baja al techo (regla 03/11)"})
    # 19/11 (dueno: "volve a revisar las skills de Juampi y Lucas y adaptemoslas"): SUBIDA DE PUJA A PRUEBA (Juampi).
    # Toda suba de bid_amount queda a prueba: con >= 1,6 T gastado desde la suba (mismo dia), si no hubo compras o el
    # CPA del tramo supera min(0,58 T, 1,25 x puja), vuelve al valor anterior y no sube por 3 h. Con 2 compras por
    # debajo de esa linea queda confirmada. Sin el corte de las 21 h de Juampi (dueno: adaptar a nuestros horarios).
    set_por_id = {x["i"]: x for x in datos.get("sets", [])}
    bloq = {k: v for k, v in estado.get("bloqueos_puja", {}).items() if v > ahora.isoformat()}
    estado["bloqueos_puja"] = bloq
    pruebas = {k: v for k, v in estado.get("pruebas_puja", {}).items() if v.get("dia") == dia}
    for sid, pr in list(pruebas.items()):
        s0 = set_por_id.get(sid)
        c0 = camp_por_id.get(s0.get("ci")) if s0 else None
        if not s0 or not c0 or not c0.get("oferta"):
            continue
        m0 = MERCADO.search(c0.get("n") or "")
        T0 = ticket_de(c0["oferta"], tienda, m0.group(1) if m0 else c0["oferta"].split()[-1])
        dg, dv = num(s0.get("gh")) - pr["g0"], num(s0.get("vh")) - pr["v0"]
        linea = min(0.58 * T0, 1.25 * pr["nuevo"])
        if dv >= 2 and dg / dv <= linea:
            pruebas.pop(sid)  # confirmada
        elif dg >= 1.6 * T0 and (dv <= 0 or dg / dv > linea) and abs(num(s0.get("b")) - pr["nuevo"]) < 0.06:
            pruebas.pop(sid)
            bloq[sid] = (ahora + timedelta(hours=3)).isoformat()
            cc_bajados.add(sid)
            cambios.append({"act": s0["a"], "nivel": "adset", "id": sid, "campo": "bid_amount", "antes": pr["nuevo"],
                            "nuevo": pr["antes"], "cuenta": c0["cuenta"], "oferta": c0["oferta"],
                            "nombre": f"{c0['n'][:40]} / {s0.get('n', '')[:30]}",
                            "porque": f"PUJA A PRUEBA fallo: {dg:.0f} gastado desde la suba con {dv:g} compras (linea CPA {linea:.2f}): vuelve y 3 h sin subir"})
    estado["pruebas_puja"] = pruebas
    # 19/11 (dueno: "arregla los bidcaps trabados"): el -2 escalones se repetia CADA HORA mientras el gasto del dia
    # siguiera >= 1 T sin compra (CP X BIDCAP SK 19/11: 15,64 -> 13,86 -> 11,86 -> 11,16 con 25-32 USD gastados) y la
    # puja quedaba tan baja que el conjunto dejaba de ganar subastas todo el dia (ayer 264 USD con ROAS 1,97, hoy 32).
    # Ahora cada baja del dia pide 1 T MAS de gasto: la 1.a con 1 T sin compra, la 2.a con 2 T, etc. (y 2 T, 3 T... en
    # la de ROAS < 1,4). No cuentan las bajas del reinicio de la madrugada (antes de las 06:30).
    desde_baja = f"{dia}T06:30"
    bajas_puja_hoy = Counter(x["id"] for x in estado.get("subas", []) if x.get("dia") == dia
                             and str(x.get("hora", "")) >= desde_baja and num(x.get("nuevo")) < num(x.get("antes")))
    for s in datos.get("sets", []):
        if s["i"] in cc_bajados:
            continue
        c = camp_por_id.get(s.get("ci"))
        if not c or c["tipo"] not in ("bidcap", "costcap") or s["i"] in protegidos or s["i"] in recientes:
            continue
        if c["i"] in protegidos or not c["oferta"]:
            continue
        if re.search(r"ESCALERA", c.get("n") or "", re.I):
            continue  # escalera = pujas fijas a proposito; solo le aplica el x2 de presupuesto
        m = MERCADO.search(c.get("n") or "")
        mercado = m.group(1) if m else c["oferta"].split()[-1]
        T = ticket_de(c["oferta"], tienda, mercado)
        f = factor.get(c["oferta"])
        b, gh, vh, xh = num(s.get("b")), num(s.get("gh")), num(s.get("vh")), num(s.get("xh"))
        if b <= 0:
            continue
        paso = round(S["paso_puja_t"] * T, 2)
        techo, piso = round(0.8 * T, 2), round(0.45 * T, 2)
        es_cc = c["tipo"] == "costcap"
        if es_cc:
            # 03/11 (dueno: "costcap HU 36P tiene CPA muy alto... se te fueron las pujas"): en COST CAP el bid_amount es
            # el CPA PROMEDIO objetivo, no un tope: el CPA real termina cerca de la puja. Con la escalera de bid cap
            # (techo 0,8 T) el bot la subio 18,48 -> 24,8 con 1 compra y el ROAS no puede pasar de T/puja = 1,4.
            # Techo cost cap = T / 1,8 (ROAS 1,8 en el objetivo), piso 0,35 T, y se sube solo con 2+ compras.
            techo, piso = round(T / S["roas_min"], 2), round(0.35 * T, 2)
        nuevo = None
        if not es_cc:
            techos_bc[s["i"]] = {"techo": techo, "T": round(T, 2), "cuenta": c["cuenta"], "campana": c["i"], "n": c["n"][:60]}
            camps_bc[c["i"]] = {"techo": techo, "T": round(T, 2), "cuenta": c["cuenta"], "n": c["n"][:60]}
        gana = f is not None and gh > 0 and vh >= 2 and xh / gh * f >= S["roas_min"]
        if not es_cc and b > techo + 0.05 and not gana:
            # 04/11 (dueno: "veo bidcaps con cpa en 59... subi el ROAS a toda costa"): toda BIDCAP arriba del techo 0,8 T
            # baja directo al techo, salvo que HOY gane (2+ compras y ROAS tienda >= 1,8). Antes solo se avisaba (88 sets).
            cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": techo,
                            "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                            "porque": f"BIDCAP {b} arriba de 0,8 T = {techo} con {gh:.0f} gastado y {vh:g} compras: al techo (regla 04/11)"})
            continue
        if b > techo:
            # no se bajan en masa (02/11: 30 conjuntos FR/ES arriba del techo puestos por chats); se avisan y el
            # bot nunca las sube mas. Si gastan sin vender, abajo les toca el -2 como a cualquiera.
            arriba_techo.append(f"{c['cuenta']} {c['n'][:30]} / {s.get('n', '')[:20]} {b} > {techo}")
        caro = f is not None and gh >= 2 * T and vh > 0 and xh / gh * f < 1.4
        if b >= techo and not (gh >= T and vh == 0) and not caro:
            pass
        elif not CONG and s["i"] not in bloq and f is not None and gh > 0 and vh >= (S["compras_min"] if es_cc else 1) and xh / gh * f >= S["roas_min"] and en_ventana(mercado, ahora.hour, cfg):
            nuevo, porque = min(techo, round(b + S["pujas_escalones_por_hora"] * paso, 2)), f"ROAS tienda {xh / gh * f:.2f}, {vh:g} compras: +2 escalones"
        elif gh >= (1 + bajas_puja_hoy[s["i"]]) * T and vh == 0:
            nuevo, porque = max(piso, round(b - 2 * paso, 2)), f"{gh:.0f} gastado (>= {1 + bajas_puja_hoy[s['i']]} T) sin compra: -2 escalones"
        elif f is not None and gh >= (2 + bajas_puja_hoy[s["i"]]) * T and vh > 0 and xh / gh * f < 1.4:
            # 04/11: CP X N BIDCAP HU gasto 217 con 4 compras (CPA 54, T 29) y el bot no la tocaba porque tenia compras.
            # En BID CAP el CPA puede ser 2x la puja: con 2 T gastados y ROAS tienda < 1,4 -> -2 escalones.
            nuevo, porque = max(piso, round(b - 2 * paso, 2)), f"{gh:.0f} gastado, {vh:g} compras, ROAS tienda {xh / gh * f:.2f} < 1,4: -2 escalones"
        elif (not CONG and not es_cc and gh < 0.15 * T and b < techo - 0.05 and ahora.hour >= 10 and en_ventana(mercado, ahora.hour, cfg)
              and s["i"] not in subidas_2h and "RESPALDO" not in (c.get("n") or "").upper()):
            # 14/11 (dueno: respaldo en otra cuenta con "presupuesto alto pero puja baja"): las campanas RESPALDO no entran a
            # esta canilla; su puja queda baja hasta que vendan (regla de +2 con ROAS >= 1,8) o se la suba un chat si cae la principal.
            # 08/11 (dueno: "labura bien las pujas"): BIDCAP que a media manana casi no gasta = la puja no gana subastas
            # (CP X FI/GR/PL, CP X DK/NL, CP X: 500 USD de presupuesto y < 5 USD de gasto). La escalera solo se movia
            # con compras y nunca las destrababa. +1 escalon cada 2 h dentro de la ventana, hasta el techo 0,8 T;
            # si despues gasta 1 T sin compra, el -2 de arriba la vuelve a bajar.
            nuevo, porque = min(techo, round(b + paso, 2)), f"{gh:.1f} gastado hoy (< 0,15 T): no gana subastas, +1 escalon"
        if nuevo is not None and abs(nuevo - b) >= 0.05:
            cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": nuevo,
                            "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                            "porque": porque})
    if a.reinicio:
        # 04/11 (dueno: "no reiniciaste las pujas para hoy?... todos los dias eso se baja, que no vuelva a pasar nunca
        # mas"): cada dia a las 00:10 y 00:40 TODA puja de BIDCAP/COSTCAP (salvo ESCALERA, que son fijas a proposito) vuelve
        # a la base: BIDCAP 0,65 T, COSTCAP 0,45 T. Nunca se sube. Si se corre de dia, se salvan las que HOY ganan
        # (2+ compras y ROAS tienda >= 1,8). Durante el dia la escalera sube de nuevo solo con ventas.
        cambios, ya = [], set()
        ganadores_ayer = picos_de_ayer(ahora)
        for s in datos.get("sets", []):
            c = camp_por_id.get(s.get("ci"))
            if not c or c["tipo"] not in ("bidcap", "costcap") or not c.get("oferta") or s["i"] in ya:
                continue
            if re.search(r"ESCALERA", c.get("n") or "", re.I):
                continue
            m = MERCADO.search(c.get("n") or "")
            T = ticket_de(c["oferta"], tienda, m.group(1) if m else c["oferta"].split()[-1])
            base = round((0.45 if c["tipo"] == "costcap" else S.get("puja_inicial_t", 0.65)) * T, 2)
            mercado = m.group(1) if m else c["oferta"].split()[-1]
            base = round(base + escalon_de(s, datos.get("sets", []), camp_por_id), 2)  # escalera 18/11
            if c["tipo"] == "bidcap" and ahora.hour < HORA_DESPERTAR and mercado not in FUERA_NOCHE:
                base = round(base * FACTOR_NOCHE, 2)
            b, gh, vh, xh = num(s.get("b")), num(s.get("gh")), num(s.get("vh")), num(s.get("xh"))
            f = factor.get(c["oferta"])
            gana = f is not None and gh > 0 and vh >= 2 and xh / gh * f >= S["roas_min"]
            # 08/11 dueno: "lo que fue winner... escalaste a 10 y lo bajamos a 5": el conjunto que AYER subio por ventas
            # (escalera con ROAS de tienda) vuelve a la MITAD entre la base de dia y la puja mas alta que alcanzo, sin
            # puja de noche y con techo (BIDCAP 0,8 T, COSTCAP T/1,8). Puede subir si el reinicio anterior lo dejo abajo.
            pico = ganadores_ayer.get(s["i"])
            base_dia = round((0.45 if c["tipo"] == "costcap" else S.get("puja_inicial_t", 0.65)) * T, 2)
            if pico and pico > base_dia + 0.05:
                techo_w = round(T / S["roas_min"], 2) if c["tipo"] == "costcap" else round(0.8 * T, 2)
                mitad = min(techo_w, round((base_dia + pico) / 2, 2))
                if abs(b - mitad) > 0.05 and not (CONG and mitad > b):
                    ya.add(s["i"])
                    cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": mitad,
                                    "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                                    "porque": f"reinicio de winner: mitad entre base {base_dia} y pico de ayer {pico} (regla 08/11)"})
                continue
            if b > base + 0.05 and not (ahora.hour >= 3 and gana):
                ya.add(s["i"])
                cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": base,
                                "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                                "porque": f"reinicio diario de pujas: {c['tipo'].upper()} a la base {base} (regla 04/11)"})
    if a.despertar:
        cambios, ya = [], set()
        for s in datos.get("sets", []):
            c = camp_por_id.get(s.get("ci"))
            if not c or c["tipo"] != "bidcap" or not c.get("oferta") or s["i"] in ya:
                continue
            if re.search(r"ESCALERA", c.get("n") or "", re.I):
                continue
            m = MERCADO.search(c.get("n") or "")
            mercado = m.group(1) if m else c["oferta"].split()[-1]
            if mercado in FUERA_NOCHE:
                continue
            T = ticket_de(c["oferta"], tienda, mercado)
            base = round(S.get("puja_inicial_t", 0.65) * T + escalon_de(s, datos.get("sets", []), camp_por_id), 2)  # escalera 18/11
            noche = round(base * FACTOR_NOCHE, 2)
            b = num(s.get("b"))
            # solo la puja de noche: lo que el bot bajo por no vender queda donde esta
            # 06/11: conjuntos que el bot trabo abajo de la puja de noche y el dueno mando destrabar (una sola manana)
            forzado = cargar(FORZADOS, {})
            if abs(b - noche) <= 0.05 or (forzado.get("dia") == ahora.strftime("%Y-%m-%d") and s["i"] in forzado.get("ids", []) and b < base):
                ya.add(s["i"])
                cambios.append({"act": s["a"], "nivel": "adset", "id": s["i"], "campo": "bid_amount", "antes": b, "nuevo": base,
                                "cuenta": c["cuenta"], "oferta": c["oferta"], "nombre": f"{c['n'][:40]} / {s.get('n', '')[:30]}",
                                "porque": f"06:25: de la puja de noche {noche} a la base {base} (regla 05/11)"})
    cambios.sort(key=lambda x: -1 if "regla 08/11" in x["porque"] else 0 if (x.get("baja") or "regla 03/11" in x["porque"] or "regla 04/11" in x["porque"])
                 else 2 if "no gana subastas" in x["porque"] else 0.5 if x.get("campo") == "daily_budget" else 1)  # 08/11 15:14: los +1 escalon sin entrega ocupaban los 40 y no salia ninguna suba de CBO  # 08/11: las winners primero (a las 00:40 quedaron afuera del tope de 60)  # los recortes de COSTCAP nunca quedan afuera del tope
    # 06/11: de noche bajan 3 pasadas de 60 y de dia volvian 2: 100 por pasada para que no quede ninguno en la puja de noche
    cambios = cambios[:(100 if a.despertar else 60 if a.reinicio else TOPE_ESCRITURAS)]
    try:  # 03/11: lo lee hook-costcap-techo.py para frenar cualquier puja de COSTCAP arriba de T/1,8, venga de quien venga
        json.dump({"actualizado": ahora.strftime("%Y-%m-%d %H:%M"), "sets": techos_cc, "camps": camps_cc,
                   "bidcap_sets": techos_bc, "bidcap_camps": camps_bc},
                  open(os.path.join(AQUI, "logs", "costcap-techos.json"), "w"), indent=1)
    except Exception as e:
        log(f"no pude escribir costcap-techos.json: {e}")
    if arriba_techo:
        estado["arriba_techo"] = {"dia": dia, "lista": arriba_techo}
    log(f"{len(datos.get('camp', []))} campanas, {len(datos.get('sets', []))} conjuntos con puja, factor {json.dumps({k: round(v, 2) for k, v in factor.items()})}, "
        f"{len(cambios)} cambios, faltas {faltas}, errores {[e['cuenta'] for e in errores]}")
    if a.seco:
        print("factor tienda/Meta hoy:", {k: round(v, 2) for k, v in factor.items()})
        print("faltas:", faltas, "errores:", errores)
        for x in cambios:
            print(f"- {x['cuenta']} {x['oferta']} {x['nombre'][:60]}: {x['campo']} {x['antes']} -> {x['nuevo']} ({x['porque']})")
        for x in avisos:
            print("OJO", x)
        if arriba_techo:
            print(f"pujas arriba del techo 0,8 T (no se tocan, no se suben): {len(arriba_techo)}")
        return 0
    if not cambios:
        if avisos:
            from telegram import enviar
            enviar("BOT DE ESCALA\n" + "\n".join(avisos[:6]), silencioso=True)
        return 0
    lineas = "\n".join(f"{x['act']}|{'campaign' if x['nivel'] == 'campaign' else 'ad_set'}|{x['id']}|{x['campo']}|{x['antes']}|{x['nuevo']}"
                       for x in cambios)
    entorno = dict(os.environ)
    entorno["PATH"] = os.pathsep.join([os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin", "/usr/local/bin",
                                       entorno.get("PATH", "/usr/bin:/bin")])
    for k in [k for k in entorno if k.startswith(("CLAUDE_CODE_", "CLAUDECODE"))]:
        del entorno[k]
    comando = ["claude", "-p", PROMPT_ESCRIBIR.format(lineas=lineas), "--model", MODELO, "--output-format", "json",
               "--permission-mode", "dontAsk", "--setting-sources", "local", "--max-turns", str(len(cambios) * 5 + 10),
               "--allowedTools", *reporte_meta.meta("ads_get_ad_entities", "ads_update_entity", "ads_activate_entity"),
               "--disallowedTools", *reporte_meta.SIN_HERRAMIENTAS]
    por_id = escribir(cambios, entorno)
    if por_id is None:  # sin token de lectura: el camino de antes (lee, escribe y verifica Claude)
        r = subprocess.run(comando, env=entorno, capture_output=True, text=True, timeout=reporte_meta.ESPERA_MAX,
                           stdin=subprocess.DEVNULL, cwd=os.path.join(AQUI, "logs"))
        try:
            res = json_objeto(json.loads(r.stdout).get("result") or "", lista=True)
        except Exception as e:
            log(f"escritura sin respuesta legible: {str(e)[:150]} {r.stderr[-200:]}")
            res = []
        por_id = {x.get("id"): x for x in res}
    hechas, fallas = [], []
    for x in cambios:
        rr = por_id.get(x["id"], {})
        ok = rr.get("resultado") == "ok" and abs(num(rr.get("valor")) - x["nuevo"]) < 0.06
        (hechas if ok else fallas).append(dict(x, leido=rr.get("valor"), estado=rr.get("estado"), error=rr.get("error") or rr.get("resultado")))
        if not ok:
            estado.setdefault("fallas", []).append({"id": x["id"], "dia": dia, "hora": ahora.isoformat()})
        if ok:
            reg = {"id": x["id"], "hora": ahora.isoformat(), "antes": x["antes"], "nuevo": x["nuevo"], "dia": dia}
            cp = camp_por_id.get(x["id"]) if x.get("nivel") == "campaign" else None
            if cp:  # 09/11: foto del dia al cambiar = arranque del TRAMO de la proxima suba
                reg.update(g=num(cp.get("gh")), v=num(cp.get("vh")), x=num(cp.get("xh")))
            estado["subas"].append(reg)
            if x.get("nivel") == "adset" and x.get("campo") == "bid_amount" and x["nuevo"] > x["antes"] and not str(x.get("porque", "")).startswith("PUJA A PRUEBA"):
                s1 = set_por_id.get(x["id"], {})
                estado.setdefault("pruebas_puja", {})[x["id"]] = {"antes": x["antes"], "nuevo": x["nuevo"], "dia": dia,
                                                               "g0": num(s1.get("gh")), "v0": num(s1.get("vh")), "hora": ahora.isoformat()}
            if x.get("baja"):
                estado.setdefault("bajas", []).append({"id": x["id"], "hora": ahora.isoformat(), "antes": x["antes"], "nuevo": x["nuevo"], "dia": dia})
    estado["subas"] = [s for s in estado["subas"] if s["dia"] >= (ahora - timedelta(days=3)).strftime("%Y-%m-%d")]
    estado["bajas"] = [s for s in estado.get("bajas", []) if s["dia"] >= (ahora - timedelta(days=3)).strftime("%Y-%m-%d")]
    estado["fallas"] = [s for s in estado.get("fallas", []) if s["dia"] >= (ahora - timedelta(days=2)).strftime("%Y-%m-%d")]
    guardar(ESTADO, estado)
    if hechas:
        surf("VERIFICADAS: " + " · ".join(f"{x['cuenta']} {x['nombre'][:45]} {x['id']} {x['campo']} {x['antes']}->{x['nuevo']} ({x['porque']})" for x in hechas))
    if fallas:
        surf("NO SALIERON: " + " · ".join(f"{x['cuenta']} {x['id']} {x['campo']} {x['antes']}->{x['nuevo']}: {x['error']}" for x in fallas))
    # aviso: cuenta + oferta + portfolio; una linea por campana "antes - despues"; linea en blanco entre campanas
    from telegram import enviar
    bloques = []
    for x in hechas:
        port = cuentas.get(x["cuenta"], {}).get("portfolio", "")
        tipo = "puja" if x["campo"] == "bid_amount" else "presupuesto"
        bloques.append(f"{x['cuenta']} · {x['oferta']} · {port}\n{x['nombre'][:70]}: {tipo} {usd(x['antes'])} - {usd(x['nuevo'])}")
    texto = "BOT DE ESCALA\n\n" + "\n\n".join(bloques) if bloques else "BOT DE ESCALA"
    if fallas:
        texto += f"\n\nNo salieron {len(fallas)} (quedan en surf-acciones.log)."
    if avisos:
        texto += "\n\n" + "\n".join(avisos[:4])
    enviar(texto, silencioso=True)
    log(f"hechas {len(hechas)}, fallas {len(fallas)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
