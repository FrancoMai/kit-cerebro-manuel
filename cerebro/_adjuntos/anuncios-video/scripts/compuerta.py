#!/usr/bin/env python3
"""Compuerta de guion: chequea lo MEDIBLE de una tanda antes de producir. No reemplaza mirar los fotogramas
ni compliance-checker. Uso: compuerta.py <tanda.json>

tanda.json:
{ "producto": "Nombre", "garantia_real": "texto o null",
  "videos": [ { "id": "ps1", "tipo": "ps"|"prosp", "mecanismo": "dolor|absolucion|curiosidad|mito|confesion",
      "tramos": [ {"id":"gancho","de":0,"a":3,"locucion":"...","texto_pantalla":"...","muestra_producto":false}, ... ] } ] }
Sale con codigo 1 si hay algun FALLA."""
import json, re, sys

PS = {"gancho": (0, 3), "agitacion": (3, 10), "solucion": (10, 25), "cta": (25, 35)}
PR = {"gancho": (0, 8), "historia": (8, 25), "falla": (25, 38), "solucion": (38, 52), "cierre": (52, 60)}
TOPE = {"ps": 40, "prosp": 60}
PROHIBIDO = [
    (r"[$€]\s?\d|\d\s?(usd|ars|pesos|dolares|dólares|euros)\b|\bprecio\b|\bgratis\b|\bdescuento\b|\boferta por\b", "precio o monto"),
    (r"testimoni|me cambi[oó] la vida|clientes? (dicen|opinan)|capturas? de pago", "testimonio"),
    (r"\b\d+\s?(d[ií]as|semanas|meses|horas)\b.*\b(resultado|bajar|ganar|facturar|curar)", "plazo de resultado"),
    (r"\b(cura|curar|sana|sanar|garantizado al 100|kilos|adelgaz|facturar|ingresos de|ganar \d)", "promesa de resultado"),
    (r"[ú]ltimas? (unidades|plazas|cupos)|quedan \d+|solo por hoy|se acaba hoy|oferta termina", "urgencia falsa"),
]
fallas, avisos = [], []

def F(v, m): fallas.append(f"[{v}] {m}")
def A(v, m): avisos.append(f"[{v}] {m}")

d = json.load(open(sys.argv[1], encoding="utf-8"))
prod = (d.get("producto") or "").strip().lower()
vids = d.get("videos", [])
ps = [v for v in vids if v["tipo"] == "ps"]; pr = [v for v in vids if v["tipo"] == "prosp"]
if len(ps) != 3: F("tanda", f"hacen falta 3 Problema-Solucion (hay {len(ps)})")
if len(pr) != 2: F("tanda", f"hacen falta 2 Prospeccion (hay {len(pr)})")
mec = [v.get("mecanismo") for v in ps]
if len(set(mec)) != len(mec): F("tanda", f"los 3 PS deben tener mecanismos de gancho distintos (hay {mec})")
if ps and {"dolor", "absolucion"} - set(mec): A("tanda", "falta dolor o absolucion entre los 3 ganchos")
gan = [next((t["locucion"].strip().lower() for t in v["tramos"] if t["id"] == "gancho"), "") for v in pr]
if len(gan) == 2 and gan[0] and gan[0] == gan[1]: F("tanda", "los 2 de prospeccion tienen el mismo gancho")

for v in vids:
    vid, est = v["id"], (PS if v["tipo"] == "ps" else PR)
    ids = [t["id"] for t in v["tramos"]]
    if ids != list(est): F(vid, f"tramos {ids} != esperados {list(est)}")
    fin = max((t["a"] for t in v["tramos"]), default=0)
    if fin > 60: F(vid, f"dura {fin}s (tope 60)")
    elif v["tipo"] == "ps" and not (30 <= fin <= TOPE["ps"] + 5): A(vid, f"PS dura {fin}s (esperado 30-40)")
    elif v["tipo"] == "prosp" and not (45 <= fin <= 60): A(vid, f"Prospeccion dura {fin}s (esperado 45-60)")
    for t in v["tramos"]:
        lo = t.get("locucion", "") or ""; tx = t.get("texto_pantalla", "") or ""
        todo = (lo + " " + tx).lower()
        for rx, nombre in PROHIBIDO:
            if re.search(rx, todo, re.I): F(vid, f"{t['id']}: {nombre} -> «{(lo or tx)[:70]}»")
        if t["id"] == "gancho":
            n = len(lo.split())
            if v["tipo"] == "ps" and n > 12: F(vid, f"gancho de {n} palabras (max 12)")
            if v["tipo"] == "ps" and t.get("muestra_producto"): F(vid, "producto en el primer cuadro")
            if v["tipo"] == "prosp" and prod and prod in todo: F(vid, "el gancho nombra el producto")
        if v["tipo"] == "prosp" and t["id"] == "historia":
            if t.get("muestra_producto") or (prod and prod in todo): F(vid, "el producto aparece en la historia")
            if re.search(r"\d{3,}|\d+\s?%", todo): F(vid, "cifras en la historia")
        if t["id"] in ("cta", "cierre"):
            if prod and prod not in todo: F(vid, f"el CTA no nombra el producto «{d.get('producto')}»")
            acciones = len(re.findall(r"\b(toc[aá]|clic|click|entr[aá]|descarg[aá]|compr[aá]|segu[ií]|coment[aá])", todo))
            if acciones == 0: A(vid, "el CTA no dice que tocar")
            if acciones > 1: A(vid, "el CTA parece tener mas de una accion")
        if t["id"] == "solucion" and not t.get("muestra_pdf_real", True): F(vid, "la solucion no muestra el PDF real")
        if len(re.split(r"[.!?]", lo)) > 6 and t["id"] not in ("historia",): A(vid, f"{t['id']}: muchas ideas ({lo[:50]}...)")
    if v["tipo"] == "prosp":
        cierre = next((t for t in v["tramos"] if t["id"] == "cierre"), None)
        if cierre and d.get("garantia_real") in (None, "") and re.search(r"garant", (cierre.get("locucion") or ""), re.I):
            F(vid, "nombra una garantia pero no hay garantia_real declarada")
        if cierre and d.get("garantia_real") and not re.search(r"garant", (cierre.get("locucion") or ""), re.I):
            A(vid, "el cierre no nombra la garantia real")

print(f"Tanda: {len(vids)} videos · {len(fallas)} FALLA · {len(avisos)} AVISO")
for x in fallas: print("FALLA ", x)
for x in avisos: print("AVISO ", x)
if not fallas: print("OK en lo medible. Falta: fotogramas, sonido en celular, compliance-checker, promesa = portada = landing.")
sys.exit(1 if fallas else 0)
