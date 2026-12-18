#!/usr/bin/env python3
"""radar_escala.py — que oferta tiene potencial de escala y en que CP falta, todos los dias.

POR QUE EXISTE
  Dueno 02/11: "quiero que el dia de manana o pasado ya estemos en 5k profit por dia ... analizes que tiendas
  tienen aun potencial de escalado, lo ideal es que una oferta tenga cbo o cbos de escala en 3 cuentas
  publicitarias y en las 3 cuentas estrategias de puja manual como costcap o bidcap (la que mas funcione segun
  la cp) ... identificar con un bot nuevo todos los dias que ofertas tienen potencial de escala y enviarle al
  bot de escala que haga las campanas". Despues: "las cps de escalado pueden ser de 3-6 cps ... segun el
  potencial". "Si una oferta no tiene buen roas (1,3-1,5) igual la podemos escalar horizontal para ver si en
  otra cp funciona mejor con anuncios nuevos variantes de winners". "Tener en cuenta el limite de gastos de las
  cps para que no se corte en el dia". "Una cp puede tener cualquier campana siempre que sea de una sola oferta".

QUE HACE (cron del VPS 19:40 ART, despues del cierre de Europa; lee la foto de escala_lector.py)
  1. ROAS de TIENDA por oferta-mercado: 5 dias cerrados (logs/profit/historico.csv) + hoy parcial
     (logs/profit/parcial-hoy.json). Ticket = ventas / pedidos reales de esos dias.
  2. Clasifica: ESCALA (>= 1,8) · HORIZONTAL (1,3-1,8: otra CP con variantes de winners) · SOSTENER (1-1,3) ·
     REVISAR (< 1 con 3+ dias: se le propone al dueno; los testeos no se tocan sin su OK).
  3. Cobertura: en que CP corre CBO de volumen y puja manual de cada oferta. Objetivo ESCALA 3 CP (+1 con 300,
     600 y 1.000 USD/dia de ventas, +1 con ROAS >= 2,5; tope 6), cada una con CBO + BIDCAP/COSTCAP (el formato que
     mas rinde en esa CP; si no hay historia, BIDCAP).
  4. CP nueva = cualquier cuenta con lugar en su limite (regla 41, 16/11: sin filtro de familia)
     diario de Meta. Limite conocido (Facturacion) o estimado con el gasto maximo de 7 dias (marcado "estimado").
  5. Alertas: CP cuyos presupuestos activos pasan el limite (se corta en el dia), CP topada hoy, CP con dos
     familias (mezcla heredada).
  6. Encola en logs/escala/cola.json lo que hay que crear (lo arma escala_ejecutor.py) y lo horizontal como
     pedido de variantes (logs/creativos/cola.json, lo produce variantes_ejecutor.py) y avisa por Telegram.

No toca Meta. No decide precios, ofertas ni mercados nuevos (regla 10): solo escala lo que ya vende.

USO
  python3 radar_escala.py            plan de hoy + cola + Telegram
  python3 radar_escala.py --seco     imprime el plan, no encola ni avisa
  python3 radar_escala.py --leer     antes corre escala_lector.py (foto nueva de Meta)
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import escala_lector  # noqa: E402
from freno_cbo import oferta_de  # noqa: E402

ART = timezone(timedelta(hours=-3))
MAPA = os.path.join(AQUI, "profit-mapa.json")
HIST = os.path.join(AQUI, "logs", "profit", "historico.csv")
PARCIAL = os.path.join(AQUI, "logs", "profit", "parcial-hoy.json")
CARPETA = os.path.join(AQUI, "logs", "escala")
COLA = os.path.join(CARPETA, "cola.json")
COLA_CREATIVOS = os.path.join(AQUI, "logs", "creativos", "cola.json")
LOG = os.path.join(AQUI, "logs", "escala.log")

TEST = re.compile(r"\b(TEST|TESTEO|TESTEOS|ABO|DESCORCHE|TRAFICO)\b", re.I)
VENECIA = re.compile(r"VENECIA", re.I)
PUJA_NOMBRE = re.compile(r"BIDCAP|BID CAP|COSTCAP|COST CAP|ESCALERA", re.I)
MERCADO = re.compile(r"\|\s*([A-Z]{2}(?:\+[A-Z]{2})?)\s*\|")


def log(texto):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} radar {texto}\n")


def num(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


def cargar(ruta, defecto):
    if not os.path.exists(ruta):
        return defecto
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def guardar(ruta, datos):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    tmp = ruta + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ruta)


def familia(oferta, cfg):
    for pref, fam in cfg["familia_de_oferta"].items():
        if (oferta or "").startswith(pref + " "):
            return fam
    return None


def tipo_campana(c):
    nombre, estr = c.get("n") or "", (c.get("e") or "").lower()
    if TEST.search(nombre):
        return "test"
    if VENECIA.search(nombre):
        return "venecia"
    if "cap" in estr or "goal" in estr or "bid" in estr or PUJA_NOMBRE.search(nombre):
        return "costcap" if ("goal" in estr or "cost" in estr or "COSTCAP" in nombre.upper()) else "bidcap"
    return "cbo" if num(c.get("p")) > 0 else "otra"


def ventas_tienda(dia):
    """{oferta: {dias: [(dia, ventas, pedidos, gasto)], hoy: (...)}} de 5 dias cerrados + parcial de hoy."""
    d0 = datetime.strptime(dia, "%Y-%m-%d")
    dias = {(d0 - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(1, 6)}
    res = defaultdict(lambda: {"dias": [], "hoy": None})
    if os.path.exists(HIST):
        with open(HIST, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["dia"] in dias and not r["oferta"].startswith(("Ventas sin", "Gasto sin")):
                    res[r["oferta"]]["dias"].append((r["dia"], num(r["ventas"]), int(num(r["pedidos"])), num(r["gasto"])))
    p = cargar(PARCIAL, {})
    if p.get("dia") == dia:
        for r in p.get("filas", []):
            if not r["oferta"].startswith(("Ventas sin", "Gasto sin")):
                res[r["oferta"]]["hoy"] = (dia, num(r["ventas"]), int(num(r["pedidos"])), num(r["gasto"]))
    return res



def cumple_condiciones(z, ticket, dia, e):
    """4 CONDICIONES PARA ESCALAR UN ANUNCIO (dueno 19/11: "que no se pueda escalar un anuncio que no cumpla"):
    1) CPA <= 60 % del CPA break-even (break-even = ticket de tienda; 20 -> CPA max 12) y >= piso configurable;
    2) ROAS >= 1,8; 3) 5+ dias corriendo (created_time); 4) mas de 4 ventas (5+). Devuelve (ok, motivo)."""
    v, g = num(z.get("compras")), num(z.get("gasto"))
    t = num(ticket) or 0
    if v < e.get("ganador_ventas_min", 5):
        return False, f"{v:.0f} ventas (< {e.get('ganador_ventas_min', 5)})"
    if num(z.get("roas_meta")) < e.get("ganador_roas_min", 1.8):
        return False, f"ROAS {num(z.get('roas_meta')):.2f} (< {e.get('ganador_roas_min', 1.8)})"
    cpa = g / v
    if t <= 0 or cpa > t * e.get("ganador_cpa_max_t", 0.65) or cpa < t * e.get("ganador_cpa_min_t", 0.0):
        return False, f"CPA {cpa:.2f} fuera de {e.get('ganador_cpa_min_t', 0.0):.0%}-{e.get('ganador_cpa_max_t', 0.60):.0%} de break-even {t:.2f}"
    try:
        creado = datetime.strptime(str(z.get("creado"))[:10], "%Y-%m-%d").date()
        dias = (datetime.strptime(str(dia)[:10], "%Y-%m-%d").date() - creado).days
    except ValueError:
        return False, "sin fecha de creacion: no se puede contar los dias"
    if dias < e.get("ganador_dias_min", 4):
        return False, f"{dias} dias corriendo (< {e.get('ganador_dias_min', 5)})"
    return True, "ok"

def analizar(dia, cfg, mapa, foto):
    e = cfg["escala"]
    tienda = ventas_tienda(dia)
    cuentas_cfg = cfg["cuentas"]
    por_act = {c["act"]: n for n, c in cuentas_cfg.items()}
    errores = {c["cuenta"] for c in foto["cuentas"] if c.get("error")}

    # --- campanas por oferta y por cuenta
    cob = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))  # oferta -> cuenta -> tipo -> [camp]
    mezcla = defaultdict(set)
    gasto_hoy, plan_cuenta = defaultdict(float), defaultdict(float)
    formato_cuenta = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))  # cuenta -> tipo -> [gasto, valor]
    for c in foto["camp"]:
        cuenta = por_act.get(str(c["a"]), c.get("cuenta"))
        if cuentas_cfg.get(cuenta, {}).get("deshabilitada"):
            continue  # 09/11: CP X DISABLED seguia contando como cobertura (HU "5/5") y el radar no rearmaba lo perdido
        of = oferta_de(cuenta, c.get("n"), mapa)
        t = tipo_campana(c)
        c["tipo"], c["oferta"], c["cuenta"] = t, of, cuenta
        gasto_hoy[cuenta] += num(c.get("gh"))
        plan_cuenta[cuenta] += num(c.get("p")) if t in ("cbo", "test", "venecia", "otra") else max(num(c.get("g7")) / 7, num(c.get("gh")))
        if of:
            cob[of][cuenta][t].append(c)
            fam_c, fam_o = cuentas_cfg.get(cuenta, {}).get("familia"), familia(of, cfg)
            if fam_c and fam_o and fam_c != fam_o:
                mezcla[cuenta].add(of)
        if t in ("bidcap", "costcap", "cbo"):
            formato_cuenta[cuenta][t][0] += num(c.get("g7"))
            formato_cuenta[cuenta][t][1] += num(c.get("x7"))

    # --- limites
    limites = {}
    for c in foto["cuentas"]:
        n = c["cuenta"]
        conocido = cuentas_cfg.get(n, {}).get("limite")
        maximo = max([num(d.get("g")) for d in c.get("dias") or []] + [0])
        dias_c = sorted(c.get("dias") or [], key=lambda d: str(d.get("d")))
        limites[n] = {"limite": conocido or (round(maximo) if maximo else None), "estimado": not conocido,
                      "gasto_hoy": round(gasto_hoy[n], 2), "plan": round(plan_cuenta[n], 2), "max7": round(maximo, 2),
                      "ult": round(num(dias_c[-1].get("g")), 2) if dias_c else 0}

    def lugar(n):
        L = limites.get(n, {})
        if not L.get("limite") or L.get("estimado"):
            return None  # limite estimado = piso (lo que ya gasto), no techo: no frena, se avisa
        return L["limite"] * e["margen_limite"] - L["plan"]

    alertas = []
    for n, L in limites.items():
        if not L.get("limite") or n not in cuentas_cfg:
            continue
        marca = " (estimado con el gasto maximo de 7 dias)" if L["estimado"] else ""
        if not L["estimado"] and L["plan"] > L["limite"]:
            alertas.append(f"{n}: presupuestos activos {L['plan']:.0f} > limite {L['limite']:.0f}: se corta en el dia; subir en otra CP")
        if not L["estimado"] and L["gasto_hoy"] >= 0.9 * L["limite"]:
            alertas.append(f"{n}: hoy gasto {L['gasto_hoy']:.0f} de {L['limite']:.0f}: topada")
        # 12/11: el mapa de limites que dio soporte el 11/11 quedo en una nota y los bots siguieron con los viejos: New Cp 17
        # gastaba 1.140 por dia con 947 cargado y salia "topada" (el real: 6.565). Un dia cerrado que gasta mas que el limite
        # cargado prueba que ese limite esta viejo.
        if not L["estimado"] and max(L.get("ult", 0), L["gasto_hoy"]) > 1.1 * L["limite"]:
            alertas.append(f"{n}: gasto {max(L.get('ult', 0), L['gasto_hoy']):.0f} en un dia con limite cargado {L['limite']:.0f}: el limite cargado esta VIEJO "
                           f"(el real es mayor); correr medir_limites.py \"{n}\" y cargarlo en escala-config.json")
        if L["estimado"] and L["plan"] > 1.5 * L["max7"] > 100:
            alertas.append(f"{n}: presupuestos {L['plan']:.0f} contra un maximo gastado de {L['max7']:.0f}{marca}: mirar el limite en Facturacion")
    for n, ofs in sorted({} .items()):  # regla 41 (16/11): mezclar familias ya no es alerta
        alertas.append(f"{n} ({cuentas_cfg[n]['familia']}) tiene campanas de otra familia: {', '.join(sorted(ofs))} (mezcla heredada: no se renueva ahi)")

    # --- ganadores por oferta (para copiar en la CP nueva)
    ganadores = defaultdict(list)
    for a in foto["ads"]:
        cuenta = por_act.get(str(a["a"]), a.get("cuenta"))
        of = oferta_de(cuenta, a.get("c"), mapa)
        if not of:
            continue
        g, v, x = num(a.get("g3")) + num(a.get("g7")), num(a.get("v3")) + num(a.get("v7")), num(a.get("x3")) + num(a.get("x7"))
        if v > 0 and g > 0:  # candidato; las 4 condiciones del dueno (19/11) se aplican abajo con el ticket de la oferta
            ganadores[of].append({"cuenta": cuenta, "act": str(a["a"]), "ad": a["i"], "nombre": a.get("n"),
                                  "creativo": a.get("cr"), "campana": a.get("c"), "compras": v,
                                  "roas_meta": round(x / g, 2), "gasto": round(g, 2), "creado": a.get("t")})
    for of in ganadores:
        ganadores[of].sort(key=lambda z: (-z["compras"], -z["roas_meta"]))

    # --- clasificacion por oferta
    filas, acciones = [], []
    asignadas = defaultdict(int)  # CP elegidas en esta vuelta: se reparte, no se carga todo en la mejor
    validas = {o["oferta"] for o in mapa["ofertas"]}
    for of, dat in tienda.items():
        if of not in validas:
            continue
        fam = familia(of, cfg)
        cerrados = [x for x in dat["dias"] if x[3] > 0 or x[1] > 0]
        v5, p5, g5 = sum(x[1] for x in cerrados), sum(x[2] for x in cerrados), sum(x[3] for x in cerrados)
        hoy_ = dat["hoy"] or (dia, 0, 0, 0)
        vt, pt, gt = v5 + hoy_[1], p5 + hoy_[2], g5 + hoy_[3]
        if gt <= 0:
            continue
        ndias = len(cerrados) + (1 if hoy_[3] > 0 else 0)
        roas_ref = (v5 / g5) if len(cerrados) >= 3 and g5 > 0 else vt / gt
        roas_hoy = hoy_[1] / hoy_[3] if hoy_[3] else None
        ticket = vt / pt if pt else 23
        ventas_dia = vt / max(ndias, 1)
        cps = cob.get(of, {})
        escala_cps = {n for n, ts in cps.items() if ts.get("cbo") or ts.get("bidcap") or ts.get("costcap")}
        todas_cps = set(cps)
        if pt < e["pedidos_min_5d"]:
            clase = "ESPERAR"
        elif roas_ref >= e["roas_escala"]:
            clase = "ESCALA"
        elif roas_ref >= e["roas_horizontal"]:
            clase = "HORIZONTAL"
        elif roas_ref >= e["roas_corte"]:
            clase = "SOSTENER"
        else:
            clase = "REVISAR" if ndias >= 3 else "ESPERAR"
        objetivo = len(escala_cps)
        if clase == "ESCALA":
            objetivo = e["cps_min"]
            for umbral in ("ventas_dia_para_4", "ventas_dia_para_5", "ventas_dia_para_6"):
                if ventas_dia >= e[umbral]:
                    objetivo += 1
            if roas_ref >= 2.5:
                objetivo += 1
            if ndias < 3:
                objetivo = min(objetivo, e["cps_min"])  # nada nuevo se escala el dia 1 (dueno 31/10): 3 CP hasta tener 3 dias
            objetivo = max(min(objetivo, e["cps_max"]), len(escala_cps))
        elif clase == "HORIZONTAL":
            objetivo = max(len(escala_cps), min(len(escala_cps) + 1, 3), 2)
        fila = {"oferta": of, "familia": fam, "clase": clase, "roas_5d": round(roas_ref, 2),
                "roas_hoy": round(roas_hoy, 2) if roas_hoy is not None else None, "ventas_dia": round(ventas_dia),
                "pedidos": pt, "ticket": round(ticket, 2), "dias": ndias, "cps_escala": sorted(escala_cps),
                "cps_todas": sorted(todas_cps), "objetivo_cps": objetivo,
                "puja_en": sorted(n for n, ts in cps.items() if ts.get("bidcap") or ts.get("costcap")),
                "cbo_en": sorted(n for n, ts in cps.items() if ts.get("cbo"))}
        filas.append(fila)
        if clase not in ("ESCALA", "HORIZONTAL"):
            continue
        fuente = None
        for n in cps:
            for t in ("cbo", "bidcap", "costcap", "venecia", "test"):
                for c in cps[n].get(t, []):
                    if not fuente or num(c.get("x7")) + num(c.get("xh")) > num(fuente.get("x7")) + num(fuente.get("xh")):
                        fuente = c
        if not fuente:
            continue
        m = MERCADO.search(fuente.get("n") or "")
        partes = [x.strip() for x in (fuente.get("n") or "").split("|")]
        mercado = m.group(1) if m else of.split()[-1]
        marca = partes[2] if len(partes) > 2 else of
        base = {"oferta": of, "familia": fam, "mercado": mercado, "marca": marca, "ticket": round(ticket, 2),
                "roas_5d": round(roas_ref, 2), "fuente": {"cuenta": fuente["cuenta"], "act": str(fuente["a"]),
                                                          "campana": fuente["i"], "nombre": fuente.get("n")},
                "ganadores": [z for z in ganadores.get(of, []) if cumple_condiciones(z, ticket, dia, e)[0]][: e["ganadores_por_campana"]]}
        puja = round(min(ticket * e["puja_inicial_t"], ticket * e["puja_techo_t"]), 2)

        def fuente_en(n):
            """Si la oferta ya corre en la CP destino, se copia de ahi: esa campana ya usa un pixel que la CP ve
            (02/11: GR en CP X corre con el pixel PL; copiar de CP X traia el pixel HU que CP X no ve)."""
            mejor = None
            for t in ("cbo", "bidcap", "costcap", "venecia", "test"):
                for c in cps.get(n, {}).get(t, []):
                    if not mejor or num(c.get("x7")) + num(c.get("xh")) > num(mejor.get("x7")) + num(mejor.get("xh")):
                        mejor = c
            if not mejor:
                return base["fuente"]
            return {"cuenta": mejor["cuenta"], "act": str(mejor["a"]), "campana": mejor["i"], "nombre": mejor.get("n")}

        def formato(n):
            f = formato_cuenta.get(n, {})
            b, cc = f.get("bidcap", [0, 0]), f.get("costcap", [0, 0])
            rb = b[1] / b[0] if b[0] > 30 else None
            rc = cc[1] / cc[0] if cc[0] > 30 else None
            return "COSTCAP" if (rc and (not rb or rc > rb)) else "BIDCAP"

        if not cerrados:
            continue  # todavia sin un dia cerrado (lanzada hoy): se espera al cierre antes de abrir nada
        if clase == "ESCALA":
            for n in sorted(escala_cps):
                if n in errores or n not in cuentas_cfg or cuentas_cfg[n].get("no_publica") or n in cfg["fuera"] or cuentas_cfg[n].get("fuera"):
                    continue
                if fam == "MiOferta" and n in cfg.get("sin_mioferta_nuevo", []):
                    continue  # 20/11 reglas 87/92: nada NUEVO de MiOferta en CP X / CP Y
                hueco = lugar(n)
                if hueco is not None and hueco < 100:
                    alertas.append(f"{of}: {n} sin lugar en su limite ({limites[n]['limite']:.0f}) para sumarle CBO/puja: va a otra CP")
                    continue
                ts = cps[n]
                if not (ts.get("bidcap") or ts.get("costcap")):
                    acciones.append(dict(base, fuente=fuente_en(n), tipo="PUJA", cuenta=n, act=cuentas_cfg[n]["act"], formato=formato(n),
                                         presupuesto=e["bidcap_nueva"], puja=puja,
                                         porque=f"{n} tiene CBO de {of} sin puja manual"))
                if not ts.get("cbo"):
                    acciones.append(dict(base, fuente=fuente_en(n), tipo="CBO", cuenta=n, act=cuentas_cfg[n]["act"],
                                         presupuesto=e["cbo_nueva_escala"], porque=f"{n} tiene puja de {of} sin CBO de volumen"))
        faltan = objetivo - len(escala_cps)
        if faltan > 0:
            candidatas = []
            for n, c in cuentas_cfg.items():
                if n in todas_cps or n in errores or n in cfg["fuera"] or c.get("no_publica") or c.get("fuera"):
                    continue
                if fam == "MiOferta" and n in cfg.get("sin_mioferta_nuevo", []):
                    continue  # 20/11 reglas 87/92
                if mezcla.get(n):
                    pass  # tiene restos de otra familia: vale, la familia de la CP manda
                hueco = lugar(n)
                necesita = e["cbo_nueva_escala"] + 100 if clase == "ESCALA" else e["cbo_nueva_horizontal"]
                if hueco is not None and hueco < necesita:
                    continue
                f = formato_cuenta.get(n, {})
                g = sum(v[0] for v in f.values())
                r = sum(v[1] for v in f.values()) / g if g else 0
                candidatas.append((hueco if hueco is not None else -1, r, n))
            candidatas.sort(key=lambda z: (asignadas[z[2]], z[0] < 0, -z[1], -z[0]))
            for _, _, n in candidatas[:faltan]:
                asignadas[n] += 1
                if clase == "ESCALA":
                    acciones.append(dict(base, tipo="CBO+PUJA", cuenta=n, act=cuentas_cfg[n]["act"], formato=formato(n),
                                         presupuesto=e["cbo_nueva_escala"], presupuesto_puja=e["bidcap_nueva"], puja=puja,
                                         limite_estimado=limites.get(n, {}).get("estimado", True),
                                         porque=f"{of} ROAS {roas_ref:.2f} en {len(escala_cps)} CP; objetivo {objetivo}"))
                else:
                    acciones.append(dict(base, tipo="VARIANTES", cuenta=n, act=cuentas_cfg[n]["act"],
                                         presupuesto=e["cbo_nueva_horizontal"],
                                         limite_estimado=limites.get(n, {}).get("estimado", True),
                                         porque=f"{of} ROAS {roas_ref:.2f}: horizontal en otra CP con variantes de winners"))
            if len(candidatas) < faltan:
                alertas.append(f"{of}: faltan {faltan - len(candidatas)} CP con lugar para llegar a {objetivo}: pedir CP nueva (pixel, pagina y dominio del portfolio)")
    # prioridad: lo que mas plata mueve primero
    peso = {f["oferta"]: f["ventas_dia"] * f["roas_5d"] for f in filas}
    acciones.sort(key=lambda a: (a["tipo"] == "VARIANTES", -peso.get(a["oferta"], 0)))
    filas.sort(key=lambda f: -f["ventas_dia"])
    return {"dia": dia, "hora": datetime.now(ART).strftime("%H:%M"), "foto_hora": foto.get("hora"), "ofertas": filas,
            "acciones": [x for x in acciones if x.get("ganadores")], "alertas": alertas, "limites": limites,
            "cuentas_sin_leer": sorted(errores)}


def encolar(plan, cfg):
    cola = cargar(COLA, [])
    creat = cargar(COLA_CREATIVOS, [])
    tope = cfg["escala"]["max_campanas_nuevas_por_dia"]
    hoy_ = plan["dia"]
    hace3 = (datetime.strptime(hoy_, "%Y-%m-%d") - timedelta(days=3)).strftime("%Y-%m-%d")
    ya = {(x["oferta"], x["cuenta"], x["tipo"]) for x in cola + creat
          if x.get("estado") in ("pendiente", "en curso", "hecho") and x.get("creado", "")[:10] >= hace3}
    nuevas_hoy = sum(1 for x in cola if x.get("creado", "")[:10] == hoy_)
    sumadas = []
    for i, a in enumerate(plan["acciones"]):
        clave = (a["oferta"], a["cuenta"], a["tipo"])
        if clave in ya:
            continue
        if not a.get("ganadores"):  # 4 condiciones (19/11): sin un anuncio que las cumpla no se escala nada
            continue
        item = dict(a, id=f"E-{hoy_}-{i + 1:02d}", creado=f"{hoy_} {plan['hora']}", estado="pendiente")
        if a["tipo"] == "VARIANTES":
            item.update(id=f"V-{hoy_}-{i + 1:02d}", motivo="horizontal", madres=a["ganadores"][:3])
            creat.append(item)
        else:
            if nuevas_hoy >= tope:
                continue
            cola.append(item)
            nuevas_hoy += 1
        sumadas.append(item)
        ya.add(clave)
    guardar(COLA, cola)
    guardar(COLA_CREATIVOS, creat)
    return sumadas


def mensaje(plan, sumadas):
    L = [f"RADAR DE ESCALA {plan['dia'][8:10]}/{plan['dia'][5:7]} ({plan['hora']})", ""]
    for clase in ("ESCALA", "HORIZONTAL", "SOSTENER", "REVISAR"):
        fs = [f for f in plan["ofertas"] if f["clase"] == clase]
        if not fs:
            continue
        L.append(clase + ":")
        for f in fs[:12]:
            L.append(f"- {f['oferta']}: ROAS {f['roas_5d']:.2f} (hoy {f['roas_hoy'] if f['roas_hoy'] is not None else '-'}), "
                     f"{f['ventas_dia']} USD/dia, {len(f['cps_escala'])}/{f['objetivo_cps']} CP")
        L.append("")
    if sumadas:
        L.append("A CREAR (bot de escala, arrancan 00:00):")
        for a in sumadas:
            L.append(f"- {a['oferta']} en {a['cuenta']}: {a['tipo']}" + (f" {a.get('formato')}" if 'PUJA' in a['tipo'] else ""))
        L.append("")
    if plan["alertas"]:
        L.append("OJO:")
        L += [f"- {x}" for x in plan["alertas"][:10]]
    if plan["cuentas_sin_leer"]:
        L.append("Sin leer: " + ", ".join(plan["cuentas_sin_leer"]))
    return "\n".join(L).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--leer", action="store_true")
    a = ap.parse_args()
    cfg = escala_lector.config()
    with open(MAPA, encoding="utf-8") as f:
        mapa = json.load(f)
    dia = escala_lector.hoy()
    foto = escala_lector.leer() if a.leer else escala_lector.ultima_foto(dia)
    if not foto:
        print("sin foto de Meta de hoy: correr con --leer")
        return 1
    plan = analizar(dia, cfg, mapa, foto)
    guardar(os.path.join(CARPETA, f"plan-{dia}.json"), plan)
    sumadas = [] if a.seco else encolar(plan, cfg)
    texto = mensaje(plan, sumadas if not a.seco else [dict(x, tipo=x["tipo"]) for x in plan["acciones"]])
    print(texto)
    log(f"{dia}: {len(plan['ofertas'])} ofertas, {len(plan['acciones'])} acciones, {len(sumadas)} encoladas, {len(plan['alertas'])} alertas")
    if not a.seco:
        from telegram import enviar
        enviar(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
