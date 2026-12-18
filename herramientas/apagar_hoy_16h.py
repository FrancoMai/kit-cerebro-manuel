#!/usr/bin/env python3
"""Corrida UNICA 2026-11-24 16:00 AR (orden de Franco): apaga las 4 campanas sin ventas si el gasto TOTAL
(incluye hoy) llego a 38 USD. Si Meta ya cuenta una compra, no apaga (se avisa). Usa meta_ads._pedir."""
import json, os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m
UMBRAL = 38.0
CLAVES = ["cortisolo 28", "fegato uomini", "bambini da 4 a 8", "figlio da 2 a 4"]
VIVO = "--vivo" in sys.argv
m.SIMULACRO[0] = not VIVO
m._tomar_cerrojo()
act = m._cuenta("act_<CUENTA_META>")
camps = m._pedir("GET", f"{act}/campaigns", {"fields": "name,effective_status", "limit": 200,
                 "effective_status": json.dumps(["ACTIVE"])}).get("data", [])
out = [f"# Apagado 16h {dt.datetime.now():%Y-%m-%d %H:%M} {'VIVO' if VIVO else 'SIMULACRO'}"]
for c in camps:
    if not any(k in c["name"].lower() for k in CLAVES):
        continue
    ins = m._pedir("GET", f"{c['id']}/insights", {"fields": "spend,actions", "date_preset": "maximum"}).get("data", [])
    gasto = float(ins[0]["spend"]) if ins else 0.0
    compras = sum(float(a["value"]) for a in (ins[0].get("actions", []) if ins else [])
                  if a["action_type"] in ("omni_purchase", "purchase"))
    if compras > 0:
        r = f"NO apago: Meta ya cuenta {compras:.0f} compra(s), {gasto:.2f} USD"
    elif gasto >= UMBRAL:
        m._pedir("POST", c["id"], cuerpo={"status": "PAUSED"})
        eff = m._pedir("GET", c["id"], {"fields": "effective_status"}).get("effective_status") if VIVO else "(simulacro)"
        r = f"APAGADA con {gasto:.2f} USD, 0 ventas (releido: {eff})"
    else:
        r = f"sigue: {gasto:.2f} USD (<{UMBRAL:.0f}), 0 ventas"
    out.append(f"- {c['name'][:50]}: {r}")
    print(out[-1])
p = os.path.join(m.LOGS, "apagar-hoy-16h.md")
open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
