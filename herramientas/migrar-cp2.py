#!/usr/bin/env python3
"""migrar-cp2.py — plan B de Franco (2026-12-03): si a las 03:00 hora AR menos de 3 de las
campanas duplicadas (DUP) gastaron ALGO (spend > 0, centavos cuentan), se recrean TODAS en
CP CEREBRO 2 (act_<CUENTA_META>) prendidas en el momento, sin programar, y se pausan las DUP
de CP CEREBRO. Si 3+ gastaron, no toca nada. Solo API oficial (SEGURIDAD META).

  py -3 migrar-cp2.py                 decide y ejecuta (lo corre la tarea Cerebro-Migrar-CP2 03:00)
  py -3 migrar-cp2.py --simulacro     solo dice que haria
  py -3 migrar-cp2.py --forzar        migra aunque 3+ hayan gastado (solo con orden de Franco)

Lista de campanas: migrar-cp2.json (ids DUP). Idempotente: si en CP2 ya existe la campana con el
mismo nombre, la saltea. Cada creativo pasa por blindaje_meta (sin multianunciante, etc).
"""
import os, sys, json, time, urllib.request, urllib.parse, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blindaje_meta import blindar_pedido

API = "https://graph.facebook.com/v26.0/"
T = os.environ.get("META_TOKEN")
CP1, CP2 = "act_<CUENTA_META>", "act_<CUENTA_META>"
AQUI = os.path.dirname(os.path.abspath(__file__))
LISTA = os.path.join(AQUI, "migrar-cp2.json")
LOG = os.path.join(AQUI, "logs", "migrar-cp2-ultimo.md")
SIM = "--simulacro" in sys.argv
UTM = "utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}"
lineas = []


def log(s):
    print(s, flush=True); lineas.append(s)


def req(metodo, ruta, **d):
    for _ in range(15):
        d2 = dict(d); d2["access_token"] = T
        if metodo == "GET":
            r = urllib.request.Request(API + ruta + "?" + urllib.parse.urlencode(d2))
        else:
            d2 = blindar_pedido(metodo, ruta, d2)
            r = urllib.request.Request(API + ruta, data=urllib.parse.urlencode(d2).encode())
        try:
            out = json.load(urllib.request.urlopen(r, timeout=90))
        except urllib.error.HTTPError as e:
            out = json.load(e)
        except Exception as e:
            out = {"error": {"message": str(e), "is_transient": True}}
        err = out.get("error") or {}
        if err.get("code") in (4, 17, 613, 80004) or err.get("is_transient"):
            time.sleep(60); continue
        time.sleep(2)
        return out
    return out


def J(v):
    return json.dumps(v) if isinstance(v, (dict, list)) else v


def telegram(txt):
    if SIM:
        log("(simulacro: telegram no se manda) " + txt); return
    try:
        subprocess.run([sys.executable, os.path.join(AQUI, "telegram.py"), txt], timeout=60)
    except Exception as e:
        log(f"telegram fallo: {e}")


def gasto_hoy(cid):
    d = req("GET", cid + "/insights", fields="spend", date_preset="today").get("data") or [{}]
    return float(d[0].get("spend", 0) or 0)


def migrar(cid, existentes):
    c = req("GET", cid, fields="name,objective,daily_budget,lifetime_budget,bid_strategy,special_ad_categories,special_ad_category_country,spend_cap,buying_type,status")
    nombre = c["name"].replace(" - DUP 04/12", "")
    if nombre in existentes:
        log(f"- {nombre}: ya estaba en CP2, salteo"); return existentes[nombre]
    if SIM:
        log(f"- SIMULACRO crearia {nombre}"); return None
    cuerpo = dict(name=nombre, objective=c["objective"], status="ACTIVE",
                  special_ad_categories=J(c.get("special_ad_categories") or []), buying_type=c.get("buying_type", "AUCTION"))
    for k in ("special_ad_category_country", "spend_cap"):
        if c.get(k) and c.get(k) != "0": cuerpo[k] = J(c[k])
    if c.get("daily_budget"):
        cuerpo["daily_budget"] = c["daily_budget"]
        if c.get("bid_strategy"): cuerpo["bid_strategy"] = c["bid_strategy"]
    else:
        cuerpo["is_adset_budget_sharing_enabled"] = "false"
    r = req("POST", CP2 + "/campaigns", **cuerpo)
    nc = r.get("id")
    if not nc:
        log(f"- ERROR campana {nombre}: {str(r)[:300]}"); return None
    po = req("GET", nc, fields="promoted_object").get("promoted_object")
    if po and po.get("product_catalog_id"):
        req("POST", nc, promoted_object="null")  # regla 17
    campos = "name,targeting,optimization_goal,billing_event,promoted_object,attribution_spec,bid_amount,bid_strategy,daily_budget,destination_type,dsa_beneficiary,dsa_payer,regional_regulated_categories,regional_regulation_identities,frequency_control_specs,pacing_type,is_dynamic_creative,multi_optimization_goal_weight"
    for s in req("GET", cid + "/adsets", fields=campos).get("data", []):
        sc = dict(name=s["name"].replace(" - DUP 04/12", ""), campaign_id=nc, status="ACTIVE",
                  targeting=J(s["targeting"]), optimization_goal=s["optimization_goal"], billing_event=s["billing_event"],
                  promoted_object=J(s["promoted_object"]))
        for k in ("attribution_spec", "bid_amount", "bid_strategy", "daily_budget", "destination_type", "dsa_beneficiary", "dsa_payer", "regional_regulated_categories", "regional_regulation_identities", "frequency_control_specs", "pacing_type", "is_dynamic_creative", "multi_optimization_goal_weight"):
            if s.get(k): sc[k] = J(s[k])
        r = req("POST", CP2 + "/adsets", **sc)
        ns = r.get("id")
        if not ns:
            log(f"- ERROR conjunto {nombre}: {str(r)[:300]}"); continue
        ok = 0
        ads = req("GET", s["id"] + "/ads", fields="name,tracking_specs,conversion_domain,creative{effective_object_story_id,object_story_id,url_tags,call_to_action_type}").get("data", [])
        for a in ads:
            cr = a.get("creative", {})
            story = cr.get("effective_object_story_id") or cr.get("object_story_id")
            creat = {"object_story_id": story, "url_tags": cr.get("url_tags") or UTM}
            r = req("POST", CP2 + "/ads", name=a["name"].replace(" - DUP 04/12", ""), adset_id=ns, status="ACTIVE",
                    creative=json.dumps(creat), **({"tracking_specs": J(a["tracking_specs"])} if a.get("tracking_specs") else {}))
            if r.get("id"): ok += 1
            else: log(f"  ERROR anuncio {a['name']}: {str(r)[:300]}")
        log(f"- {nombre}: campana {nc}, conjunto {ns}, anuncios {ok}/{len(ads)}")
    return nc


def main():
    if not T:
        log("Falta META_TOKEN"); return 1
    ids = json.load(open(LISTA, encoding="utf-8"))["dup"]
    hoy = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    gastos = {c: gasto_hoy(c) for c in ids}
    con = [c for c, v in gastos.items() if v > 0]
    log(f"# migrar-cp2 {hoy}\nDUP con gasto > 0: {len(con)}/{len(ids)}")
    for c, v in gastos.items(): log(f"  {c}: {v:.2f} USD")
    if len(con) >= 3 and "--forzar" not in sys.argv:
        log("3 o mas gastaron: NO se migra.")
        telegram(f"✅ Campanas duplicadas de hoy: {len(con)} de {len(ids)} ya gastaron. Quedan en CP CEREBRO, no se mueve nada.")
        return 0
    existentes = {c["name"]: c["id"] for c in req("GET", CP2 + "/campaigns", fields="name", limit=200).get("data", [])}
    hechas = []
    for c in ids:
        nc = migrar(c, existentes)
        if nc and not SIM:
            act = req("GET", nc, fields="effective_status").get("effective_status")
            if act in ("ACTIVE", "IN_PROCESS", "PENDING_REVIEW"):
                req("POST", c, status="PAUSED")  # se pausa la DUP solo si la nueva quedo viva
                hechas.append(nc)
            else:
                log(f"  {nc} quedo {act}: la DUP {c} NO se pausa")
    if not SIM:
        borr = req("GET", CP2 + "/campaigns", fields="name,effective_status", limit=200).get("data", [])
        log(f"Campanas en CP2: {len(borr)}")
        telegram(f"⚠️ Solo {len(con)} de {len(ids)} campanas gastaron en CP CEREBRO a las 03:00. "
                 f"Pase {len(hechas)} a CP CEREBRO 2, prendidas ya, y pause las de CP CEREBRO. Detalle: logs/migrar-cp2-ultimo.md")
    return 0


if __name__ == "__main__":
    rc = main()
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, "w", encoding="utf-8").write("\n".join(lineas) + "\n")
    sys.exit(rc)
