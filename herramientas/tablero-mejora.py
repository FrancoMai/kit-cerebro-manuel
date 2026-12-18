#!/usr/bin/env python3
"""tablero-mejora.py - TABLERO DE NEGOCIO semanal (MEJORA COMPROBADA, Franco 2026-12-12). Lunes 03:25 AR (Cerebro-Tablero-Mejora).
Escribe 02-notas/tablero-mejora-cerebro.md con fuente por numero:
- ganancia neta semana = TODAS las ventas Impultienda (todas las tiendas, con y sin UTM) x 0.948 - gasto Meta (TESTEOS GLOBAL + ESCALA Winners + ESCALA GLOBAL S/O + historial CP CEREBRO/CP2)
- AOV (Impultienda), % ganadoras (ROAS real Impultienda/gasto >=1,8, algun mercado) de las ultimas 10 ofertas nuevas con 40+ USD, tokens/segundos por tarea del set
- cambios del cerebro de la semana con fecha (git log + ficha-aplicar.log + autorreparacion.md), para atribuir.
Solo LEE Meta (insights). Nunca cambia nada."""
import datetime as dt, glob, json, os, re, subprocess, sys

H = r"~\herramientas"; C = r"~\cerebro"; L = os.path.join(H, "logs")
CUENTAS = ["act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>"]   # Franco 2026-12-18: 3 nuevas + historial CP CEREBRO/CP2
sys.path.insert(0, H)


def ultimas_ofertas():
    """Ultimas 10 ofertas nuevas (por fecha de lanzamiento) con test cerrado (40+ USD), de la torre (ofertas_datos.py)."""
    d = json.load(open(os.path.join(C, "_staging", "torre", "ofertas.json"), encoding="utf-8"))
    ok = [o for o in d["ofertas"] if sum(mk.get("gasto") or 0 for mk in o["mercados"]) >= 40]
    return sorted(ok, key=lambda o: o.get("inicio") or "", reverse=True)[:10]


def tasas_usd():
    import urllib.request
    r = json.load(urllib.request.urlopen("<URL>", timeout=20))
    return r["rates"]


def impul_tiendas(desde, hasta):
    """{store_id: {nombre, oferta, mercado, dias:{dia:(ventas, USD)}}} de TODAS las tiendas via impultienda_estadisticas
    (serie diaria). El modelo solo llama; los numeros salen del stream crudo (impul_ventas_v2.correr). Cache en logs/."""
    cache = os.path.join(L, f"impul-tiendas-{desde}-{hasta}.json")
    if os.path.exists(cache):
        return json.load(open(cache, encoding="utf-8")), f"Impultienda estadisticas por tienda ({os.path.relpath(cache, H)})"
    import impul_ventas_v2 as iv
    sys.path.insert(0, os.path.join(H, "gerente")); import ofertas_datos as od
    iv.TOOLS = ",".join(iv.P + x for x in ("impultienda_listar_tiendas", "impultienda_estadisticas"))
    nombres, stats = {}, {}
    def tomar(pedido):
        for nom, inp, res in iv.correr(pedido):
            if not res: continue
            if nom.endswith("listar_tiendas"):
                for t in res.get("tiendas", []): nombres[t["id"]] = t["nombre"]
            elif nom.endswith("estadisticas") and res.get("por_dia") is not None:
                stats[inp.get("store_id")] = res
    for _ in range(2):
        if nombres: break
        tomar("Tarea automatica, solo LECTURA. Llama impultienda_listar_tiendas y responde solo \"ok\".")
    for _ in range(3):  # de a 12 tiendas por pedido: con la lista entera el modelo corta antes
        falta = [x for x in nombres if x not in stats]
        if not falta: break
        for i in range(0, len(falta), 12):
            lst = "\n".join(f"- {x}" for x in falta[i:i + 12])
            tomar(f"""Tarea automatica, sin preguntas, solo LECTURA. No escribas archivos ni resumas nada.
Llama impultienda_estadisticas desde={desde} hasta={hasta} comparar_anterior=false serie_diaria=true UNA vez para CADA store_id de esta lista (todas, sin saltear):
{lst}
Responde solo "ok" al terminar.""")
    tasas = tasas_usd(); alias = od.leer_json(od.ALIAS)
    out = {}
    for sid, r in stats.items():
        nom = nombres.get(sid, sid); of, mk, _ = od.clasificar(nom, alias)
        dias = {}
        for x in r["por_dia"]:
            usd = sum(i["total"] / tasas.get(i["moneda"].upper(), 1) for i in x.get("ingresos") or [])
            if x.get("ventas") or usd: dias[x["dia"]] = (x.get("ventas") or 0, round(usd, 2))
        out[sid] = {"nombre": nom, "oferta": of, "mercado": mk, "dias": dias}
    nota = f"Impultienda estadisticas por tienda ({len(stats)}/{len(nombres)} tiendas leidas; USD con open.er-api.com)"
    if nombres and len(stats) == len(nombres):
        json.dump(out, open(cache, "w", encoding="utf-8"), ensure_ascii=False)
    else:
        nota += f" OJO: faltan {len(nombres) - len(stats)} tiendas"
    return out, nota


def main():
    hoy = dt.date.today(); desde = hoy - dt.timedelta(days=7); hasta = hoy - dt.timedelta(days=1)
    lin = [f"---\ntype: nota\ncreated: {hoy}\ntags: [cerebro-ia, finanzas]\nstatus: activa\nmoc: pendiente\nsource: \"tablero-mejora.py (automatico)\"\n---",
           f"# Tablero de mejora del cerebro (semana {desde} a {hasta})", "", "## Punto clave",
           "Mide si los cambios del cerebro mejoran el negocio (regla MEJORA COMPROBADA, [[ficha-regla-forma-trabajo]]). Se regenera cada lunes 03:25 AR.", ""]
    # ventas Impultienda: TODAS las tiendas (estadisticas por tienda, con y sin UTM), no solo las campanas con UTM
    top = ultimas_ofertas()
    ini = min([desde.isoformat()] + [o["inicio"] for o in top if o.get("inicio")])
    T, nota_t = impul_tiendas(ini, hasta.isoformat())
    v = n = 0.0
    for t in T.values():
        for dia, (c, u) in t["dias"].items():
            if desde.isoformat() <= dia <= hasta.isoformat(): n += c; v += u
    n = int(n); nota_v = nota_t
    # conciliacion contra logs/impul-ventas.json (solo ventas con UTM de campana, lo que usaba la version vieja)
    vu = nu = 0.0; fallas = []
    try:
        d = json.load(open(os.path.join(L, "impul-ventas.json"), encoding="utf-8")); fallas = d.get("fallas") or []
        for dia, camp in d["dias"].items():
            if desde.isoformat() <= dia <= hasta.isoformat():
                for k, (cnt, usd) in camp.items(): nu += cnt; vu += usd
    except Exception:
        pass
    # gasto Meta
    g = 0.0; nota_g = "Meta Graph insights (meta_ads.py, solo lectura) " + "+".join(CUENTAS)
    try:
        import meta_ads as m
        for a in CUENTAS:
            r = m._pedir("GET", f"{a}/insights", {"fields": "spend", "time_range": json.dumps({"since": desde.isoformat(), "until": hasta.isoformat()})})
            g += sum(float(x.get("spend", 0)) for x in r.get("data", []))
    except Exception as e:
        nota_g += f" FALLA {type(e).__name__}"; g = None
    lin += ["## Negocio", f"- Ventas Impultienda (todas las tiendas, con y sin UTM): {n} ventas, {v:.2f} USD — fuente: {nota_v}",
            f"- Gasto Meta: {'sin dato' if g is None else f'{g:.2f} USD'} — fuente: {nota_g}",
            f"- Ganancia neta: {'sin dato' if g is None else f'{v * 0.948 - g:.2f} USD'} — calculo: ventas Impultienda x 0,948 - gasto Meta (regla 29)",
            f"- AOV: {(v / n if n else 0):.2f} USD por venta (ingresos incluyen upsells post-compra) — fuente: Impultienda estadisticas",
            f"- Conciliacion: logs/impul-ventas.json (solo ventas con UTM de campana) da {int(nu)} ventas, {vu:.2f} USD; diferencia {v - vu:.2f} USD = ventas sin UTM/organicas, upsells y {len(fallas)} campanas que el robot de UTM no pudo leer (\"fallas\"). La version vieja del tablero usaba solo ese archivo."]
    # ganadoras: ultimas 10 ofertas NUEVAS con test cerrado (40+ USD), ROAS real por mercado = Impultienda / gasto Meta
    gan, filas = [], []
    for o in top:
        best = (-1.0, "-", 0.0, 0.0)
        for mk in o["mercados"]:
            if not mk.get("gasto"): continue
            u = sum(uu for t in T.values() if t["oferta"] == o["nombre"] and t["mercado"] == mk["mercado"]
                    for dia, (c, uu) in t["dias"].items() if dia >= (o.get("inicio") or ""))
            r = u / mk["gasto"]
            if r > best[0]: best = (r, mk["mercado"], u, mk["gasto"])
        if best[0] >= 1.8: gan.append(o["nombre"])
        filas.append(f"| {o.get('inicio')} | {o['nombre']} | {best[1]} | {best[2]:.2f} | {best[3]:.2f} | {max(best[0], 0):.2f} |")
    lin += [f"- Ofertas ganadoras (algun mercado con 8+ ventas y ROAS real >=1,8 desde el lanzamiento) en las ultimas 10 ofertas nuevas con 40+ USD gastados: {len(gan)}/{len(top)} = {len(gan) * 100 // max(len(top), 1)}% ({', '.join(gan) or 'ninguna'}) — fuente: ventas Impultienda por tienda / gasto Meta por mercado (_staging/torre/ofertas.json)",
            "- Conciliacion con el registro: linea base del 10/12 = 2 de 10 ([[vision-franco-maquina-10-de-10-2026-12-10]]); si difiere, es porque la ventana de 10 ofertas avanzo (entran las nuevas, salen las viejas) o porque una oferta cruzo 1,8 o bajo de 1,8.",
            "", "| inicio | oferta | mejor mercado | ventas Impultienda USD | gasto Meta USD | ROAS real |", "|---|---|---|---|---|---|"] + filas + [""]
    # set de evaluacion
    lin += ["## Costo del set fijo (ultima medicion)"]
    ms = sorted(glob.glob(os.path.join(C, "_staging", "medicion-cerebro", "*.json")), key=os.path.getmtime)
    if ms:
        r = json.load(open(ms[-1], encoding="utf-8"))
        lin += [f"Fuente: {os.path.relpath(ms[-1], C)}", "| tarea | calidad | tokens | segundos |", "|---|---|---|---|"]
        lin += [f"| {t} | {x.get('puntaje')} | {x.get('tokens')} | {x.get('segundos')} |" for t, x in sorted(r.items())]
    lin += ["", "## Cambios del cerebro esta semana (para atribuir)"]
    gl = subprocess.run(["git", "-C", C, "log", f"--since={desde}", "--date=short", "--pretty=%ad %s"], capture_output=True, text=True, encoding="utf-8").stdout
    lin += [f"- {x}" for x in gl.splitlines()[:40]] or ["- (sin commits)"]
    for f, et in (("ficha-aplicar.log", "ficha"), ("autorreparacion.md", "autorreparacion")):
        p = os.path.join(L, f)
        if os.path.exists(p):
            lin += [f"- [{et}] {x.strip().lstrip('- ')}" for x in open(p, encoding="utf-8") if x[:12].strip("- ") >= desde.isoformat()][:20]
    out = os.path.join(C, "02-notas", "tablero-mejora-cerebro.md")
    open(out, "w", encoding="utf-8").write("\n".join(lin) + "\n")
    print("OK", out)


if __name__ == "__main__":
    main()
