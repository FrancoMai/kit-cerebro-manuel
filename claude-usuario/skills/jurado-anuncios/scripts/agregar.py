#!/usr/bin/env python3
"""Agrega los votos del jurado. Uso: agregar.py votos.json carpeta_salida
Los pesos salen del bloque json de ~/cerebro/02-notas/jurado-clientes-ideales-argentina-2026-11-04.md"""
import sys, os, re, json, collections

votos = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
nota = open(os.path.expanduser("~/cerebro/02-notas/jurado-clientes-ideales-argentina-2026-11-04.md"), encoding="utf-8").read()
perfiles = json.loads(re.search(r"```json\s*(\[.*?\])\s*```", nota, re.S).group(1))
peso = {p["id"]: p["peso"] for p in perfiles}
# Oferta/mercado propio: si hay perfiles.json (con "peso") junto a votos.json, mandan esos pesos, no los argentinos.
_pp = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "perfiles.json")
if os.path.exists(_pp):
    _pf = json.load(open(_pp, encoding="utf-8"))
    if all("peso" in x for x in _pf):
        peso = {x["id"]: x["peso"] for x in _pf}
PAR = ["gancho", "locucion", "voz", "ritmo", "impacto", "creatividad", "producto", "confianza", "mercado"]
piezas = sorted({v["pieza"] for v in votos})
L = ["# Informe del jurado", "",
     "Consejero: decide el dueno. Perfiles hipoteticos; jueces = modelo (sesgo a aprobar). Medidas del gancho y de la voz: estimadas.", ""]
res = {}
for p in piezas:
    vs = [v for v in votos if v["pieza"] == p]
    W = sum(peso.get(v["perfil"], 0.4) for v in vs)
    prom = {a: sum(peso.get(v["perfil"], 0.4) * float(v["params"].get(a, 0)) for v in vs) / W for a in PAR}
    total = sum(prom.values()) / len(PAR)
    nofrena = sum(1 for v in vs if str(v.get("frena", "")).lower().startswith("no"))
    clic = sum(peso.get(v["perfil"], 0.4) for v in vs if str(v.get("clic", "")).lower().startswith("si")) / W
    compra = sum(peso.get(v["perfil"], 0.4) for v in vs if str(v.get("compra", "")).lower().startswith("si")) / W
    ver = "ENTRA" if total >= 3.6 and nofrena <= 4 else "NO ENTRA" if total < 3.0 or nofrena >= 7 else "AJUSTAR"
    frenos = collections.Counter(v.get("freno", "").strip().lower() for v in vs if v.get("freno")).most_common(3)
    rech = collections.Counter(v.get("motivo_rechazo", "").strip().lower() for v in vs if v.get("motivo_rechazo")).most_common(3)
    res[p] = (total, ver)
    L += [f"## Pieza {p}: {ver} (puntaje ponderado {total:.2f} de 5)", "",
          "| " + " | ".join(PAR) + " |", "|" + "---|" * len(PAR),
          "| " + " | ".join(f"{prom[a]:.1f}" for a in PAR) + " |", "",
          f"- No frena el scroll: {nofrena} de {len(vs)} perfiles. Haria clic (ponderado): {clic:.0%}. Compraria (ponderado): {compra:.0%}.",
          "- Lo que mas lo frena: " + "; ".join(f"{t} (x{n})" for t, n in frenos),
          "- Motivos de rechazo mas repetidos: " + "; ".join(f"{t} (x{n})" for t, n in rech), ""]
L += ["## Ranking", ""] + [f"{i + 1}. Pieza {p}: {res[p][0]:.2f} ({res[p][1]})" for i, p in enumerate(sorted(res, key=lambda x: -res[x][0]))]
open(os.path.join(out, "INFORME.md"), "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
