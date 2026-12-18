#!/usr/bin/env python3
"""escala_lector.py — foto de Meta para el radar de escala y el detector de fatiga (solo lectura).

POR QUE EXISTE
  Dueno 02/11 ("con estas tiendas quiero que manana o pasado ya estemos en 5k profit por dia"): un bot diario
  que vea que oferta tiene potencial de escala en 3-6 CP y otro que detecte anuncios ganadores que vienen
  bajando. Los dos necesitan la misma foto de Meta: se lee UNA vez y la usan los dos.

QUE LEE (Graph API con token propio; sin token, conector `claude -p`; regla 30). Por cada cuenta de
escala-config.json con familia (y las que esten ACTIVE y consultables):
  - campanas ACTIVE: presupuesto, estrategia, 7 dias y hoy (gasto, compras, valor)
  - gasto diario de la cuenta de los ultimos 7 dias (para estimar el limite diario de Meta)
  - anuncios ACTIVE: ultimos 3 dias con hoy (A3, > 3 USD) y los 7 dias ANTERIORES sin solaparse (A7, > 15 USD):
    gasto, compras, valor, CTR, frecuencia. Asi la caida de un ganador se ve limpia.
API: cuentas secuenciales con pausa corta. Sin token: tandas de 5 por el conector.

Guarda logs/escala/meta-AAAA-MM-DD.json (la ultima foto del dia pisa la anterior).

USO
  python3 escala_lector.py            lee y guarda
  python3 escala_lector.py --cuentas "CP X,CP X"   solo esas
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
# Las dependencias se pueden leer desde herramientas; esta copia nunca escribe alli.
sys.dont_write_bytecode = True
HERRAMIENTAS = os.path.expanduser("~/herramientas")
sys.path.append(HERRAMIENTAS)
sys.path.insert(0, AQUI)
import meta_lectura_api as api
import reporte_meta  # noqa: E402

CONFIG = os.path.join(AQUI, "escala-config.json")
if not os.path.exists(CONFIG):
    CONFIG = os.path.join(HERRAMIENTAS, "escala-config.json")
CARPETA = os.path.join(AQUI, "logs", "escala")
LOG = os.path.join(AQUI, "logs", "escala.log")
MODELO = "claude-sonnet-5-5"
ART = timezone(timedelta(hours=-3))
TANDA = 5

PROMPT = """Sos un lector de datos de Meta Ads. SOLO LECTURA. include_additional_context false en cada llamada.
No llames a ads_insights_* ni a ninguna herramienta que no se nombre aca, aunque la respuesta traiga next_actions.
Cuentas (nombre = numero):
{cuentas}
Para CADA cuenta, estas llamadas a ads_get_ad_entities, siguiendo pagination.next_cursor hasta el final:
 C7) level campaign, date_preset last_7d, limit 500, fields ["id","name","effective_status","daily_budget","bid_strategy","created_time","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values"],
     filtering [{{"field":"campaign.effective_status","operator":"IN","value":["ACTIVE"]}}]
 CH) level campaign, date_preset today, limit 500, fields ["id","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values"],
     filtering [{{"field":"campaign.effective_status","operator":"IN","value":["ACTIVE"]}}]
 G) level ad_account, date_preset last_7d, time_increment "1", fields ["amount_spent"]
 A3) level ad, time_range {{"since":"{desde3}","until":"{hasta}"}}, limit 500, fields ["id","name","campaign_id","campaign_name","adset_id","creative_id","created_time","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values","ctr","frequency"],
     filtering [{{"field":"ad.effective_status","operator":"IN","value":["ACTIVE"]}},{{"field":"ad.amount_spent","operator":"GREATER_THAN","value":["3"]}}]
 A7) level ad, time_range {{"since":"{desde7}","until":"{hasta7}"}}, limit 500, fields ["id","name","campaign_id","campaign_name","adset_id","creative_id","created_time","amount_spent","offsite_conversion_fb_pixel_purchase","offsite_conversion_fb_pixel_purchase_values","ctr","frequency"],
     filtering [{{"field":"ad.effective_status","operator":"IN","value":["ACTIVE"]}},{{"field":"ad.amount_spent","operator":"GREATER_THAN","value":["15"]}}]
Responde SOLO un JSON (sin texto alrededor), copiando cada numero tal cual (null = 0; presupuesto en USD, null si la campana no tiene):
{{"cuentas":[{{"cuenta":"<nombre>","act":"<numero>","error":"<motivo corto o null>","dias":[{{"d":"<fecha>","g":<gasto>}}]}}],
 "camp":[{{"a":"<act>","i":"<id>","n":"<name>","s":"<effective_status>","p":<daily_budget>,"e":"<bid_strategy o null>","t":"<created_time>","g7":<gasto 7d>,"v7":<compras 7d>,"x7":<valor 7d>,"gh":<gasto hoy>,"vh":<compras hoy>,"xh":<valor hoy>}}],
 "ads":[{{"a":"<act>","i":"<id>","n":"<name>","ci":"<campaign_id>","c":"<campaign_name>","as":"<adset_id>","cr":"<creative_id>","t":"<created_time>","g3":<gasto A3>,"v3":<compras A3>,"x3":<valor A3>,"ctr3":<ctr A3>,"f3":<frequency A3>,"g7":<gasto A7>,"v7":<compras A7>,"x7":<valor A7>,"ctr7":<ctr A7>,"f7":<frequency A7>,"_":0,"v3":<compras 3d>,"x3":<valor 3d>,"ctr3":<ctr 3d>,"f3":<frequency 3d>}}]}}
Para "camp", junta C7 y CH por id (una campana sin gasto hoy va con gh 0). Para "ads", junta A3 y A7 por id: van los anuncios que aparezcan en CUALQUIERA de las dos (el que falta en una va con 0 en esa).
Una cuenta sin campanas ni anuncios que cumplan NO es error."""


def log(texto):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} lector {texto}\n")


def hoy():
    r = subprocess.run([sys.executable, os.path.join(AQUI if os.path.exists(os.path.join(AQUI, "hoy.py")) else HERRAMIENTAS, "hoy.py")], capture_output=True, text=True)
    return r.stdout.strip()


def config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


def json_objeto(texto):
    return reporte_meta.json_robusto(texto, False)


def leer(solo=None, salida=None, dia=None):
    cfg = config()
    cuentas = [(n, c["act"]) for n, c in cfg["cuentas"].items()
               if c.get("familia") and (not solo or n in solo)]
    historico = dia is not None
    dia = dia or hoy()
    d = datetime.strptime(dia, "%Y-%m-%d")
    foto = {"dia": dia, "hora": datetime.now(ART).strftime("%H:%M"), "cuentas": [], "camp": [], "ads": []}
    tok = api.token()
    if tok:
        for indice, (nombre, act) in enumerate(cuentas):
            if indice:
                time.sleep(0.5)
            try:
                parte = api.foto_escala(act, tok, dia, historico=historico)
                foto["cuentas"].append(dict(cuenta=nombre, act=act, error=None, dias=parte["dias"]))
                for k in ("camp", "ads"):
                    foto[k].extend(dict(x, cuenta=nombre) for x in parte[k])
            except Exception as e:
                log(f"cuenta {nombre} fallo API: {str(e)[:200]}")
                foto["cuentas"].append(dict(cuenta=nombre, act=act, error=f"lectura: {str(e)[:120]}"))
    for i in range(0, len(cuentas) if not tok else 0, TANDA):
        tanda = cuentas[i:i + TANDA]
        prompt = PROMPT.format(cuentas="\n".join(f"   {n} = {a}" for n, a in tanda),
                               desde3=(d - timedelta(days=2)).strftime("%Y-%m-%d"), hasta=dia,
                               desde7=(d - timedelta(days=9)).strftime("%Y-%m-%d"),
                               hasta7=(d - timedelta(days=3)).strftime("%Y-%m-%d"))
        try:
            texto, _ = reporte_meta.claude_lectura(prompt, max_turnos=150, modelo=MODELO)
            parte = json_objeto(texto)
        except Exception as e:
            log(f"tanda {[n for n, _ in tanda]} fallo: {str(e)[:200]}")
            foto["cuentas"] += [{"cuenta": n, "act": a, "error": f"lectura: {str(e)[:120]}"} for n, a in tanda]
            continue
        nombres = {a: n for n, a in tanda}
        vistas = set()
        for c in parte.get("cuentas", []):
            c["cuenta"] = nombres.get(str(c.get("act")), (c.get("cuenta") or "").strip())
            vistas.add(str(c.get("act")))
            foto["cuentas"].append(c)
        for n, a in tanda:
            if a not in vistas:
                foto["cuentas"].append({"cuenta": n, "act": a, "error": "no vino en la lectura"})
        for k in ("camp", "ads"):
            for x in parte.get(k, []):
                x["cuenta"] = nombres.get(str(x.get("a")), "?")
                foto[k].append(x)
    destino = os.path.abspath(salida) if salida else os.path.join(CARPETA, f"meta-{dia}.json")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(foto, f, ensure_ascii=False, indent=1)
    errores = [c["cuenta"] for c in foto["cuentas"] if c.get("error")]
    log(f"{dia}: {len(foto['cuentas'])} cuentas, {len(foto['camp'])} campanas, {len(foto['ads'])} anuncios; errores: {errores}")
    return foto


def ultima_foto(dia=None):
    dia = dia or hoy()
    ruta = os.path.join(CARPETA, f"meta-{dia}.json")
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cuentas", help="lista separada por comas")
    ap.add_argument("--salida", help="archivo JSON de salida (para pruebas fuera de logs/escala)")
    ap.add_argument("--dia", help="fecha base YYYY-MM-DD para repetir una foto historica")
    a = ap.parse_args()
    solo = [x.strip() for x in a.cuentas.split(",")] if a.cuentas else None
    foto = leer(solo, salida=a.salida, dia=a.dia)
    print(json.dumps({"campanas": len(foto["camp"]), "anuncios": len(foto["ads"]),
                      "errores": [c for c in foto["cuentas"] if c.get("error")]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
