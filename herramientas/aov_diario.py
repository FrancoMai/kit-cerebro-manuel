"""AOV diario por tienda activa + hitos (Franco, 2026-11-24: "un robot que todos los dias mida y suba el AOV
y me traiga resultados por hitos: pasamos de 30 a 70 USD").

Lo llama upsells-ab-diario.ps1 (tarea Cerebro-Upsells-AB, 03:00 AR) ANTES del robot que mejora.
1) `claude -p` con herramientas SOLO DE LECTURA (Meta francia + Impultienda estadisticas) deja logs/aov-medicion.json.
2) Este script guarda historial (logs/aov-historial.json), escribe _staging/aov-diario/<hoy>.md, agrega el
   resumen a logs/bot-luca-ultimo.md (lo lee Claude al abrir) y a _staging/resumen-diario/<hoy>.md (lo usa el
   reporte de Telegram de las 06:00). Si el AOV global 7d cruza un hito o sube 10%+ vs hace 7 dias: linea HITO.
AOV = (ingresos principal + bumps + post-compra) / ventas. Uso: py -3 aov_diario.py [--sin-medir]
"""
import argparse, datetime as dt, json, os, shutil, subprocess, sys
from zoneinfo import ZoneInfo

H = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(H, "logs")
MED = os.path.join(LOGS, "aov-medicion.json")
HIST = os.path.join(LOGS, "aov-historial.json")
CEREBRO = r"~\cerebro"
HITOS = [40, 50, 60, 70, 80, 90, 100, 120, 150]
EXCLUIR = ("chleby", "nuggets")  # Franco: no tocar Chleby ni Nuggetsy
TOOLS = ",".join(["mcp__claude_ai_Facebook_Ads__ads_get_ad_entities",
                  "mcp__claude_ai_Impultienda__impultienda_listar_tiendas",
                  "mcp__claude_ai_Impultienda__impultienda_estadisticas", "Write"])


def medir(ayer):
    tmp = MED + ".tmp"
    if os.path.exists(tmp):
        os.remove(tmp)
    d7 = ayer - dt.timedelta(days=6)
    pedido = f"""Tarea automatica, sin preguntas, SOLO LECTURA.
1) ads_get_ad_entities cuentas act_<CUENTA_META> (TESTEOS GLOBAL), act_<CUENTA_META> (ESCALA Winners) y act_<CUENTA_META> (ESCALA GLOBAL S/O) (Franco 2026-12-18; CP CEREBRO y CP2 deshabilitadas, su historial por nombre), nivel campana,
   solo effective_status ACTIVE: nombres, start_time y url destino. Campana con start_time posterior a {ayer} (todavia no
   arranco) se OMITE: no va a tiendas ni a "fallas".
2) impultienda_listar_tiendas. Une cada campana activa con su tienda (por dominio/subdominio de la url o por nombre).
   Ignora tiendas cuyo nombre tenga Chleby o Nuggets.
   Si la url no se puede leer: campana "Idioma <X> <Oferta>" o "... RENOVACIONES ..." usa LA MISMA tienda que la campana
   original de esa oferta (regla de ampliacion: misma tienda); unila por el nombre de la oferta, nunca la dejes "sin medir".
3) Para cada tienda unida: impultienda_estadisticas comparar_anterior=false dos veces: desde=hasta={ayer} (dia) y
   desde={d7} hasta={ayer} (7d).
4) Escribi con Write {tmp} con JSON valido y nada mas:
 {{"fecha":"{ayer}","tiendas":[{{"tienda":"nombre","store_id":"uuid","campana":"nombre","moneda":"EUR",
   "usd_por_unidad":1.08,"precio_principal":19.90,
   "dia":{{"ventas":n,"post_compra":n,"ingresos":x,"con_bump":n}},
   "d7":{{"ventas":n,"post_compra":n,"ingresos":x,"con_bump":n}}}}],"fallas":[]}}
 ingresos = total en la moneda de la tienda (incluye bumps y post-compra). con_bump = order_bump.con_bump.
 precio_principal = precio actual del producto principal (moneda tienda; sale de top_productos ingresos/unidades si hace falta).
 usd_por_unidad = cotizacion aproximada actual de esa moneda a USD (1 si es USD). Si una tienda falla, reintenta
 una vez y si no, su nombre en "fallas". No hagas nada mas."""
    exe = shutil.which("claude") or os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")
    # 2026-12-04: si la PC despierta tarde los conectores MCP aun no estan; reintenta hasta 3 veces (150 s entre intentos)
    import time
    for intento in range(3):
        # 2026-12-15 reparador: un timeout ya no rompe la tarea; cuenta como intento fallido
        try:
            r = subprocess.run([exe, "-p", pedido, "--model", "claude-haiku-5-5", "--allowedTools", TOOLS, "--permission-mode", "default"],
                               cwd=CEREBRO, capture_output=True, text=True, encoding="utf-8", timeout=1800)
        except subprocess.TimeoutExpired:
            r = subprocess.CompletedProcess([], 124, "", "timeout 1800 s")
        if os.path.exists(tmp):
            break
        if intento < 2:
            time.sleep(150)
    try:
        with open(tmp, encoding="utf-8") as fh:
            datos = json.load(fh)
        assert isinstance(datos.get("tiendas"), list)
    except Exception as e:
        print(f"MEDICION AOV FALLO: {e}; rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}")
        sys.exit(1)
    os.replace(tmp, MED)
    return datos


def met(b, k):
    v = b.get("ventas") or 0
    usd = (b.get("ingresos") or 0) * k
    return {"ventas": v, "usd": round(usd, 2), "aov": round(usd / v, 2) if v else None,
            "bump_pct": round(100 * (b.get("con_bump") or 0) / v, 1) if v else None,
            "post_pct": round(100 * (b.get("post_compra") or 0) / v, 1) if v else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-medir", action="store_true", help="usa logs/aov-medicion.json ya existente")
    a = ap.parse_args()
    hoy = dt.datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).date()
    ayer = hoy - dt.timedelta(days=1)
    datos = json.load(open(MED, encoding="utf-8")) if a.sin_medir else medir(ayer)

    filas, tv, tu, vistos = [], 0, 0.0, set()
    for t in datos["tiendas"]:
        if t.get("store_id") in vistos:
            continue
        vistos.add(t.get("store_id"))
        if any(x in (t.get("tienda", "") + t.get("campana", "")).lower() for x in EXCLUIR):
            continue
        k = float(t.get("usd_por_unidad") or 1)
        d, s = met(t.get("dia", {}), k), met(t.get("d7", {}), k)
        tv += s["ventas"]; tu += s["usd"]
        pp = (t.get("precio_principal") or 0) * k
        s["extra"] = round(s["aov"] - pp, 2) if s["aov"] and pp else None
        filas.append({"tienda": t.get("tienda"), "store_id": t.get("store_id"), "dia": d, "d7": s})
    glob = round(tu / tv, 2) if tv else None

    hist = json.load(open(HIST, encoding="utf-8")) if os.path.exists(HIST) else {"dias": {}}
    hist["dias"][str(ayer)] = {"global_aov_7d": glob, "ventas_7d": tv, "usd_7d": round(tu, 2), "tiendas": filas}
    prev = hist["dias"].get(str(ayer - dt.timedelta(days=7)), {}).get("global_aov_7d")
    ult = [v.get("global_aov_7d") for k, v in sorted(hist["dias"].items()) if k < str(ayer) and v.get("global_aov_7d")]
    antes = ult[-1] if ult else None
    hito = None
    if glob and antes:
        cruz = [h for h in HITOS if antes < h <= glob]
        if cruz:
            hito = f"HITO AOV: pasamos de {antes:.0f} a {glob:.0f} USD por cliente (cruzamos {cruz[-1]})."
    if glob and prev and glob >= prev * 1.10 and not hito:
        hito = f"HITO AOV: pasamos de {prev:.0f} a {glob:.0f} USD por cliente en una semana (+{100*(glob/prev-1):.0f}%)."
    if hito:
        hist.setdefault("hitos", []).append({"fecha": str(ayer), "texto": hito})
    json.dump(hist, open(HIST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    f = lambda x, u="": "-" if x is None else f"{x:.2f}{u}" if isinstance(x, float) else f"{x}{u}"
    lin = [f"# AOV diario {ayer} (dia cerrado) y 7 dias", "",
           f"**AOV global 7d: {f(glob,' USD')}** ({tv} ventas, {tu:.2f} USD). Semana anterior: {f(prev,' USD')}.",
           *( [f"**{hito}**"] if hito else [] ), "",
           "| Tienda | Ventas dia | AOV dia | Ventas 7d | AOV 7d | Bump 7d | Post-compra 7d | Extra/cliente 7d |",
           "|---|---|---|---|---|---|---|---|"]
    for r in sorted(filas, key=lambda r: -(r["d7"]["ventas"])):
        d, s = r["dia"], r["d7"]
        lin.append(f"| {r['tienda']} | {d['ventas']} | {f(d['aov'])} | {s['ventas']} | {f(s['aov'])} | "
                   f"{f(s['bump_pct'],'%')} | {f(s['post_pct'],'%')} | {f(s.get('extra'))} |")
    if datos.get("fallas"):
        lin.append(f"\nSin medir: {', '.join(x if isinstance(x, str) else str(x.get('campana') or x.get('tienda') or x.get('nombre') or x) for x in datos['fallas'])}")
    texto = "\n".join(lin) + "\n"
    out = os.path.join(CEREBRO, "_staging", "aov-diario", f"{hoy}.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(texto)

    corto = f"- AOV (ticket por cliente) global 7d: {f(glob,' USD')} ({tv} ventas). " + (hito or "Sin hito nuevo.") + \
            f" Detalle: _staging/aov-diario/{hoy}.md"
    for p in (os.path.join(LOGS, "bot-luca-ultimo.md"), os.path.join(CEREBRO, "_staging", "resumen-diario", f"{hoy}.md")):
        if os.path.exists(p) and "_staging/aov-diario/" + str(hoy) in open(p, encoding="utf-8").read():
            continue
        with open(p, "a", encoding="utf-8") as fh:
            fh.write(("\n## AOV\n" if p.endswith("bot-luca-ultimo.md") else "\n") + corto + "\n")
    print(texto)


if __name__ == "__main__":
    main()
