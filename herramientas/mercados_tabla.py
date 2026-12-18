#!/usr/bin/env python3
"""mercados_tabla.py — tabla de rendimiento por MERCADO (pais) y por oferta x mercado, cuentas nuevas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O) + historial CP CEREBRO, CP CEREBRO 2, francia.
Franco 2026-11-26: "mercados con mayor ROAS, menor costo por ads (CPC/costo por venta) y menor CPM", actualizada dia a dia.
Fuente: Meta (insights con desglose por pais del comprador, 7d_click, TODO el historial hasta ayer). Impultienda no desglosa por pais,
asi que el ROAS es el de Meta: sirve para ordenar mercados, no para apagar (eso lo hace luca_bot con Impultienda).
Salidas: logs/mercados-tabla.json (lo lee luca_bot para sugerir mercados) y 02-notas/tabla-rendimiento-por-mercado.md (se reescribe).
Corre de madrugada desde escala-vuelta.ps1 (01:00-04:00 AR, regla 72). Solo lectura de Meta. Uso: py -3 mercados_tabla.py
"""
import datetime as dt, json, os, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m

AR = ZoneInfo("America/Argentina/Buenos_Aires")
CUENTAS = ["act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>"]  # Franco 2026-12-18: 3 nuevas + historial (solo lectura) CP CEREBRO, CP CEREBRO 2, francia
NOTA = r"~\cerebro\02-notas\tabla-rendimiento-por-mercado.md"
SALIDA = os.path.join(m.LOGS, "mercados-tabla.json")
COMPRAS = ("omni_purchase", "purchase", "offsite_conversion.fb_pixel_purchase")
MIN_GASTO = 30.0       # USD minimos para entrar al ranking (menos = ruido)
DESDE = "2025-01-01"


USADO_MIN = 10.0   # USD: gasto minimo en un mercado para contarlo como "ya usado" (menos = derrame de segmentacion amplia)


def familia(nombre):
    """Oferta a la que pertenece una campana. Los nombres de campana son desparejos (S/O, 'Hungria S/O R2', 'Escala S/O'...)."""
    n = nombre.lower()
    if "s/o" in n or "sabidur" in n or "saggezza" in n:
        return "Sabiduria Oculta"
    if "fegato" in n or "wątroby" in n or "higado" in n:
        return "Higado"
    return nombre.split(" - ")[0].strip()


def val(lst, tipos):
    """Una sola clave por tipo equivalente (omni primero) para no contar doble."""
    d = {x["action_type"]: float(x.get("value", 0)) for x in (lst or [])}
    for t in tipos:
        if t in d:
            return d[t]
    return 0.0


def traer(since, until):
    pag = {"level": "campaign", "breakdowns": "country", "limit": 500,
           "fields": "campaign_name,spend,impressions,inline_link_clicks,actions,action_values",
           "action_attribution_windows": json.dumps(["7d_click"]),
           "time_range": json.dumps({"since": since, "until": until})}
    filas = []
    for cuenta in CUENTAS:
        p = dict(pag)
        while True:
            try:
                r = m._pedir("GET", f"{cuenta}/insights", p)
            except Exception as e:
                print(f"AVISO {cuenta}: {e}")
                break
            filas += r.get("data", [])
            sig = (r.get("paging") or {}).get("cursors", {}).get("after")
            if not sig or not (r.get("paging") or {}).get("next"):
                break
            p["after"] = sig
    return filas


def acumular(filas):
    por_mercado, por_oferta = {}, {}
    for f in filas:
        gasto = float(f.get("spend", 0))
        if gasto <= 0:
            continue
        pais = f.get("country", "??")
        oferta = familia(f["campaign_name"])
        fila = (gasto, float(f.get("impressions", 0)), float(f.get("inline_link_clicks", 0)),
                val(f.get("actions"), COMPRAS), val(f.get("action_values"), COMPRAS))
        for d, k in ((por_mercado, pais), (por_oferta, (oferta, pais))):
            a = d.setdefault(k, [0.0] * 5)
            for i, x in enumerate(fila):
                a[i] += x
    return por_mercado, por_oferta


def metricas(a):
    g, imp, clk, ven, v = a
    return {"gasto": round(g, 2), "ventas": int(ven), "ingresos": round(v, 2),
            "roas": round(v / g, 2) if g else 0, "cpm": round(g / imp * 1000, 2) if imp else None,
            "cpc": round(g / clk, 3) if clk else None, "costo_venta": round(g / ven, 2) if ven else None}


def main():
    hoy = dt.datetime.now(AR).date()
    ayer = (hoy - dt.timedelta(days=1)).isoformat()
    h7 = (hoy - dt.timedelta(days=7)).isoformat()
    tot_m, tot_o = acumular(traer(DESDE, ayer))
    s7_m, _ = acumular(traer(h7, ayer))
    mercados = []
    for pais, a in tot_m.items():
        x = {"pais": pais, **metricas(a), "ultimos7": metricas(s7_m[pais]) if pais in s7_m else None}
        mercados.append(x)
    ofertas = {}
    for (of, pais), a in tot_o.items():
        ofertas.setdefault(of, {})[pais] = metricas(a)
    out = {"generado": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "hasta": ayer,
           "min_gasto": MIN_GASTO, "usado_min": USADO_MIN, "mercados": mercados, "ofertas": ofertas}
    os.makedirs(m.LOGS, exist_ok=True)
    if not out.get("mercados"):   # 2026-12-14: Meta frenado = tabla vacia; nunca pisar la buena (la usa replica_auto)
        sys.exit("tabla vacia (Meta no respondio): se conserva la anterior")
    json.dump(out, open(SALIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    rank = sorted([x for x in mercados if x["gasto"] >= MIN_GASTO and x["ventas"] > 0], key=lambda x: -x["roas"])
    f = lambda x: "-" if x is None else x
    L = ["---", "type: nota", f"created: {hoy.isoformat()}", "tags: [meta-ads, finanzas]",
         'source: "Meta Insights por pais (7d_click), generado por herramientas/mercados_tabla.py; pedido de Franco 2026-11-26"',
         "status: activa", 'moc: "[[moc-meta-ads]]"', 'aliases: ["Tabla de rendimiento por mercado", "Ranking de mercados"]', "---", "",
         "# Tabla de rendimiento por mercado (se reescribe sola cada madrugada)", "",
         "## Punto clave",
         f"Ranking de paises por ROAS, con CPM, costo por clic y costo por venta, cuentas TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O + CP CEREBRO, CP CEREBRO 2 y francia, historial completo hasta {ayer}. "
         f"Solo entran mercados con {MIN_GASTO:.0f}+ USD gastados y 1+ venta. Esta nota la reescribe el robot; no editar a mano. "
         "Se usa para sugerir mercados nuevos (oferta nueva = los 5 de arriba; [[feedback-sugerir-escala-mirando-oferta-y-mercados]]).",
         "ROAS = el de Meta (Impultienda no separa por pais): sirve para ORDENAR mercados; apagar y escalar siguen con Impultienda.", "",
         "## Ranking por ROAS (historial)", "",
         "| # | Pais | Gasto USD | Ventas | ROAS | CPM | CPC | Costo/venta | ROAS 7d | CPM 7d |", "|---|---|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(rank, 1):
        s = x["ultimos7"] or {}
        L.append(f"| {i} | {x['pais']} | {x['gasto']} | {x['ventas']} | {x['roas']} | {f(x['cpm'])} | {f(x['cpc'])} | {f(x['costo_venta'])} | {f(s.get('roas'))} | {f(s.get('cpm'))} |")
    L += ["", "## CPM mas bajo (con 30+ USD gastados)", ""]
    for x in sorted([x for x in mercados if x["gasto"] >= MIN_GASTO and x["cpm"]], key=lambda x: x["cpm"])[:10]:
        L.append(f"- {x['pais']}: CPM {x['cpm']} · ROAS {x['roas']} · costo/venta {f(x['costo_venta'])}")
    L += ["", "## Donde corre o corrio cada oferta (gasto 10+ USD; no sugerir estos mercados)", ""]
    for of, d in sorted(ofertas.items()):
        L.append(f"- **{of}**: " + ", ".join(f"{p} (ROAS {v['roas']}, {v['gasto']} USD)" for p, v in sorted(d.items(), key=lambda kv: -kv[1]['gasto']) if v['gasto'] >= USADO_MIN))
    open(NOTA, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"ok: {len(mercados)} paises, {len(ofertas)} ofertas, ranking {len(rank)}; nota {NOTA}")


if __name__ == "__main__":
    main()
