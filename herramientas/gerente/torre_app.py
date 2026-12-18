import json
"""torre_app.py - datos de LA TORRE como una sola app (Franco 2026-12-14). Solo lectura de archivos locales, sin IA, sin llamar a Meta.
Fuentes (cada numero dice de donde sale):
  - VENTAS por tienda = Impultienda (logs/impul-vida-tiendas.json + logs/ventas-tienda-historico.json), la verdad.
  - GASTO por campana = Meta, toda la vida, 3 cuentas (logs/meta-vida-campanas.json, foto que guarda replica_auto.py).
  - Campana <-> tienda por subdominio de la URL del anuncio (misma logica que replica_auto.analizar, reutilizada tal cual).
  - Paises: logs/mercados-tabla.json (Meta insights por pais de TODAS nuestras campanas: gasto, ventas, ROAS, CPM).
Ganadora (CLAUDE.md, Franco 2026-12-14): un mercado con 8+ ventas Impultienda y ROAS real >= 1,8.
Colores por pais: verde ROAS >= 1,8 · amarillo 1,06-1,8 · rojo < 1,06 o sin ventas."""
import os, sys, re, json, time
HERR = r"~\herramientas"
LOGS = os.path.join(HERR, "logs")
TORRE = r"~\cerebro\_staging\torre"
STG = r"~\cerebro\_staging"
sys.path.insert(0, HERR)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FAMILIAS = [(r"s/o|sabidur|saggezza|sagesse|wijsheid|skryt|wisdom", "Sabiduria Oculta"),
            (r"fegato|higado|watroby|leber|foie", "Higado Sano"), (r"bibli[ae] eti", "Biblia Etiope de 88 libros"),
            (r"platouri|tablas|bocados|aperitiv|sarbatori", "Tablas y Bocados para las Fiestas"),
            (r"suflet|alma gemela", "Alma Gemela"), (r"pesebre|betlem|ieslea", "Pesebre de Navidad a Crochet")]
VERDE, AMARILLO = 1.8, 1.06
_cache = {}


def _j(f, d=None):
    try:
        return json.load(open(f, encoding="utf-8"))
    except Exception:
        return d


def color(roas, ventas):
    if not ventas or roas is None:
        return "rojo"
    return "verde" if roas >= VERDE else "amarillo" if roas >= AMARILLO else "rojo"


CODS = "ro it jp pl gr pt br ua kr hu cz sk hr il fr es de mx ar us uk gb in ph tw se dk nl bg rs fi no lt lv ee si at ch be".split()


def _limpia(k):
    """'tarot ro 2026-11-27' -> ('tarot', 'RO'); 'jp 2026-12-09' -> ('jp', 'JP')."""
    k = re.sub(r"\s*\d{4}-\d{2}-\d{2}.*$", "", k or "").strip()
    pais = None
    while True:
        m = re.match(r"^(.*?)\s+([a-z]{2})$", k)
        if m and m.group(2) in CODS and m.group(1):
            pais = pais or m.group(2).upper().replace("UK", "GB"); k = m.group(1).strip(); continue
        break
    m = re.match(r"^([a-z]{2})\s+(.+)$", k)
    if m and m.group(1) in CODS:
        pais = pais or m.group(1).upper(); k = m.group(2)
    return k, pais


def _familia(k):
    k = _limpia(k)[0]
    for rx, nom in FAMILIAS:
        if re.search(rx, k):
            return nom
    return k[:1].upper() + k[1:] if k else k


def ofertas_ventas():
    """Ventas totales por oferta sumando TODAS sus tiendas/paises (Impultienda) + gasto Meta + ROAS real. Cache 5 min."""
    c = _cache.get("ov")
    if c and time.time() - c[0] < 300:
        return c[1]
    import replica_auto as ra
    camps = {k: dict(v, subs=set(v.get("subs", [])), activa=v.get("activa", False)) for k, v in (_j(ra.CACHE, {}) or {}).items()}
    h = _j(ra.HIST, {"dias": {}, "tiendas": {}})
    viejo = ra.es_so
    ra.es_so = lambda n: False            # la torre muestra TODAS las ofertas (replica_auto excluye S/O solo para replicar)
    try:
        lista = ra.analizar(h, camps)
    finally:
        ra.es_so = viejo
    of = {}
    for o in lista:
        nom = _familia(o["oferta"])
        d = of.setdefault(nom, {"oferta": nom, "ventas": 0, "ingresos": 0.0, "gasto": 0.0, "activas": 0, "por_pais": {}, "tiendas": [], "claves": []})
        d["claves"].append(o["oferta"])
        d["ventas"] += o["ventas"]; d["ingresos"] += o["ingresos"]; d["gasto"] += o["gasto"]; d["activas"] += o["activas"]
        for sd, t in o["tiendas"].items():
            p = t.get("pais") or ra.pais_y_oferta(t.get("nombre") or "")[0] or _limpia(ra.plano(t.get("nombre") or ""))[1] or _limpia(o["oferta"])[1] or "?"
            x = d["por_pais"].setdefault(p, {"pais": p, "ventas": 0, "ingresos": 0.0, "gasto": 0.0, "tiendas": []})
            x["ventas"] += t["ventas"]; x["ingresos"] += t["ingresos"]; x["gasto"] += t["gasto"]; x["tiendas"].append(t.get("nombre") or sd)
            d["tiendas"].append(dict(t, subdominio=sd))
    # gasto Meta por pais = TODAS las campanas de la oferta en ese pais (el pais puede ir al final del nombre: "Sabiduria Oculta Ucrania 01/12/26")
    nombres = sorted(ra.PAISES, key=len, reverse=True)
    sub_pais = {}
    for d in of.values():
        for t in d["tiendas"]:
            sub_pais[t["subdominio"]] = t.get("pais") or ra.pais_y_oferta(t.get("nombre") or "")[0] or _limpia(ra.plano(t.get("nombre") or ""))[1]
    for o in lista:   # las campanas que replica_auto.analizar ya asigno a la oferta (por URL del anuncio o por nombre)
        nom = _familia(o["oferta"])
        for cc in o["campanas"]:
            c = camps.get(cc["id"], {})
            pl = ra.plano(cc["nombre"])
            p = ra.pais_y_oferta(cc["nombre"])[0] or _limpia(pl)[1]
            if not p:
                p = next((ra.PAISES[n] for n in nombres if f" {n} " in f" {pl} "), None)
            if not p:
                p = next((sub_pais.get(sb) for sb in c.get("subs", []) if sub_pais.get(sb)), None)
            p = p or "?"
            cc["_pais"] = p
            x = of[nom]["por_pais"].setdefault(p, {"pais": p, "ventas": 0, "ingresos": 0.0, "gasto": 0.0, "tiendas": []})
            x["gasto_campanas"] = x.get("gasto_campanas", 0.0) + cc["gasto"]
    res = []
    for d in of.values():
        for x in d["por_pais"].values():
            x["gasto"] = round(x["gasto_campanas"] if x.get("gasto_campanas") else x["gasto"], 2)
            x["ingresos"] = round(x["ingresos"], 2)
            x["roas"] = round(x["ingresos"] / x["gasto"], 2) if x["gasto"] else None
            x["ganadora"] = x["ventas"] >= 8 and (x["roas"] or 0) >= VERDE
            x["color"] = color(x["roas"], x["ventas"])
            x.pop("gasto_campanas", None)
        d["ingresos"] = round(d["ingresos"], 2); d["gasto"] = round(d["gasto"], 2)
        d["roas"] = round(d["ingresos"] / d["gasto"], 2) if d["gasto"] else None
        d["ganancia"] = round(d["ingresos"] * 0.948 - d["gasto"], 2)
        d["ganadora"] = any(x["ganadora"] for x in d["por_pais"].values())
        d["paises"] = sorted(d.pop("por_pais").values(), key=lambda x: (-x["ventas"], -x["gasto"]))
        d["color"] = color(d["roas"], d["ventas"])
        if d["ventas"] or d["gasto"] >= 1:
            res.append(d)
    res.sort(key=lambda d: (not d["ganadora"], -d["ventas"], -d["gasto"]))
    # mapa para los filtros de tiempo: tienda (id Impultienda) y campana (id Meta) -> (oferta, pais)
    sub2sid = {}
    for sid, t in h.get("tiendas", {}).items():
        for k in ("subdominio", "dominio_propio"):
            if t.get(k): sub2sid[t[k].lower().replace("www.", "")] = sid
    m_t, m_c = {}, {}
    for d in res:
        for t in d["tiendas"]:
            sid = sub2sid.get((t.get("subdominio") or "").lower())
            if sid:
                m_t[sid] = (d["oferta"], sub_pais.get(t["subdominio"]) or "?", t.get("nombre"))
    for o in lista:
        nom = _familia(o["oferta"])
        for cc in o["campanas"]:
            m_c[cc["id"]] = (nom, cc.get("_pais") or "?")
    _cache["mapa"] = (m_t, m_c)
    vida = _j(ra.VIDA, {}) or {}
    out = {"generado": time.strftime("%Y-%m-%d %H:%M"), "ofertas": res,
           "fuentes": {"ventas": f"Impultienda: total por tienda desde {vida.get('desde', '?')} (impul-vida-tiendas.json, {vida.get('generado', '?')}) + noches siguientes (ventas-tienda-historico.json)",
                       "gasto": "Meta API, toda la vida, TESTEOS GLOBAL + ESCALA Winners + ESCALA GLOBAL S/O + historial CP CEREBRO/CP CEREBRO 2/francia (meta-vida-campanas.json, foto de replica_auto.py)",
                       "cruce": "tienda <-> campana por subdominio de la URL del anuncio (replica_auto.analizar)",
                       "ingresos": "solo los cobrados en USD (las tiendas en ARS no suman al ROAS)",
                       "ganadora": "un mercado con 8+ ventas Impultienda y ROAS real >= 1,8 (CLAUDE.md)"},
           "foto_meta": time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(ra.CACHE))) if os.path.exists(ra.CACHE) else None}
    _cache["ov"] = (time.time(), out)
    return out


def _pendientes_de(nombre):
    """Mercados encolados/en armado para la oferta (replica-encolados.json + carpetas de la cola)."""
    enc = _j(os.path.join(LOGS, "replica-encolados.json"), {}) or {}
    pend = set()
    for k, v in enc.items():
        if _familia(k) == nombre or k == nombre.lower():
            pend |= set(v)
    return sorted(pend)


def paises(nombre):
    """Paises donde corre la oferta (con color) + paises NUEVOS recomendados de mejor a peor + pendientes."""
    ov = ofertas_ventas()
    o = next((x for x in ov["ofertas"] if x["oferta"] == nombre), None)
    if not o:
        return {"error": "oferta no encontrada"}
    T = _j(os.path.join(LOGS, "mercados-tabla.json"), {}) or {}
    corre = [x for x in o["paises"] if x["pais"] != "?"]
    usados = {x["pais"] for x in corre}
    pend = [p for p in _pendientes_de(nombre) if p not in usados]
    import replica_auto as ra
    tabla = [dict(x, ganancia=round(x["ingresos"] * 0.948 - x["gasto"], 2)) for x in T.get("mercados", [])
             if x["pais"] not in usados and x["pais"] not in pend and len(x["pais"]) == 2]
    # MISMO orden que replica_auto.mercados_para (regla vigente): 1) historial 20+ ventas y ROAS >= 1,1 por ganancia;
    # 2) resto con gasto >= min por ganancia; 3) sin datos suficientes: CPM mas bajo primero.
    hist = sorted([x for x in tabla if x["ventas"] >= ra.MIN_VENTAS_MERCADO and x["roas"] >= 1.1], key=lambda x: -x["ganancia"])
    resto = sorted([x for x in tabla if x not in hist and x["gasto"] >= T.get("min_gasto", 30)], key=lambda x: -x["ganancia"])
    poco = sorted([x for x in tabla if x not in hist and x not in resto], key=lambda x: (x.get("cpm") or 999))
    nuevos = []
    for grupo, lista in (("historial", hist), ("probado", resto), ("cpm", poco)):
        for x in lista:
            nuevos.append({"pais": x["pais"], "grupo": grupo, "ventas": x["ventas"], "gasto": round(x["gasto"], 2), "roas": x["roas"],
                           "cpm": x.get("cpm"), "ganancia": x["ganancia"], "color": color(x["roas"], x["ventas"])})
    return {"oferta": nombre, "ganadora": o["ganadora"], "corre": corre, "pendientes": pend, "nuevos": nuevos,
            "fuente": f"mercados-tabla.json (Meta insights por pais de todas nuestras campanas, hasta {T.get('hasta', '?')}); orden = regla de replica_auto.py"}


def exportar_ranking():
    """Escribe logs/paises-ranking.json {oferta: [paises nuevos en orden]} para replica_auto y otros (solo datos; no cambia ninguna regla)."""
    ov = ofertas_ventas()
    out = {"generado": time.strftime("%Y-%m-%d %H:%M"), "regla": "orden de replica_auto.mercados_para + CPM bajo al final", "ofertas": {}}
    for o in ov["ofertas"]:
        if o["ganadora"] or o["ventas"] >= 3:
            p = paises(o["oferta"])
            out["ofertas"][o["oferta"]] = [x["pais"] for x in p.get("nuevos", [])]
    f = os.path.join(LOGS, "paises-ranking.json")
    with open(f + ".tmp", "w", encoding="utf-8") as h:
        json.dump(out, h, ensure_ascii=False, indent=1)
    os.replace(f + ".tmp", f)
    return out


def ideas():
    for n in ("ideas.json", "ideas.ejemplo.json"):
        d = _j(os.path.join(TORRE, n))
        if d:
            d["_archivo"] = n
            return d
    return {"ideas": [], "acierto": {}, "_archivo": None}


def idea_estado(idea_id, estado):
    f = os.path.join(TORRE, "ideas.json")
    if not os.path.exists(f):
        f = os.path.join(TORRE, "ideas.ejemplo.json")
    d = _j(f)
    if not d:
        return False
    for i in d.get("ideas", []):
        if i.get("id") == idea_id:
            i["estado"] = estado
            with open(f + ".tmp", "w", encoding="utf-8") as h:
                json.dump(d, h, ensure_ascii=False, indent=1)
            os.replace(f + ".tmp", f)
            return i
    return False


if __name__ == "__main__":
    o = ofertas_ventas()
    for x in o["ofertas"][:15]:
        print(x["oferta"], x["ventas"], x["gasto"], x["roas"], x["ganadora"], [(p["pais"], p["ventas"]) for p in x["paises"]][:6])
    if "--ranking" in sys.argv:
        r = exportar_ranking(); print({k: len(v) for k, v in r["ofertas"].items()})


# ---------------- 14/12 tarde: correcciones de Franco ----------------
def mes():
    """Ganancia del mes = ventas reales Impultienda x 0,948 - gasto Meta (TESTEOS GLOBAL + ESCALA Winners + ESCALA GLOBAL S/O + historial CP CEREBRO/CP2, Franco 2026-12-18).
    Ventas por dia: total de TODAS las tiendas (ventas-tienda-historico.json, desde que existe); dias anteriores: ventas atadas a campana
    (ofertas.json, Impultienda por UTM) marcadas como 'parcial'. Gasto por dia: Meta insights (ofertas.json negocio.serie). Hoy no cuenta."""
    import collections, datetime as dt
    of = _j(os.path.join(TORRE, "ofertas.json"), {}) or {}
    serie = (of.get("negocio") or {}).get("serie") or []
    h = _j(os.path.join(LOGS, "ventas-tienda-historico.json"), {"dias": {}}) or {"dias": {}}
    tot = collections.defaultdict(lambda: [0, 0.0])
    for sid, ds in h.get("dias", {}).items():
        for d, x in ds.items():
            tot[d][0] += x[0]; tot[d][1] += x[1]
    hoy = dt.date.today().isoformat(); m = hoy[:7]
    dias, g, i, v, parcial, sin_meta = [], 0.0, 0.0, 0, [], []
    for x in serie:
        d = x["dia"]
        if d[:7] != m or d >= hoy:
            continue
        if d in tot:
            vv, ii, f = tot[d][0], tot[d][1], "tiendas"
        else:
            vv, ii, f = x["ventas"], x["ingresos"], "campanas"; parcial.append(d)
        if x["gasto"] < 1:
            sin_meta.append(d)
        g += x["gasto"]; i += ii; v += vv
        dias.append({"dia": d, "gasto": round(x["gasto"], 2), "ingresos": round(ii, 2), "ventas": vv, "ganancia": round(ii * 0.948 - x["gasto"], 2), "ventas_de": f})
    gan = round(i * 0.948 - g, 2)
    return {"mes": m, "dias": dias, "gasto": round(g, 2), "ingresos": round(i, 2), "ventas": v, "ganancia": gan,
            "roas": round(i / g, 2) if g else None, "calculo": f"{round(i, 2)} USD x 0,948 - {round(g, 2)} USD = {gan} USD",
            "dias_parciales": parcial, "dias_sin_gasto_meta": sin_meta,
            "fuente": "Ventas: Impultienda, total de todas las tiendas por dia (ventas-tienda-historico.json, lo suma replica_auto cada noche). "
                      "Gasto: Meta API por dia, 3 cuentas nuevas + historial CP CEREBRO/CP2 (ofertas.json, " + str(of.get("generado")) + "). Comision 5,2% (x 0,948). Hoy no cuenta (dia abierto).",
            "aviso_viejo": "El numero que mostraba antes la torre (tablero.py) usaba solo las ventas atadas a una campana por UTM: dejaba afuera ventas reales y daba negativo."}


URG = re.compile(r"urgente|plata|pagar|pag[oa]|comprar|tokens|almacenamiento|cobro pendiente|declaracion de derechos|login|contrasen|iniciar sesion|marca|irreversible|compartir el pixel|business manager|autoriz", re.I)


def _clave(texto, donde=""):
    t = ra_plano(texto + " " + donde)
    if re.search(r"tokens|almacenamiento|cobro pendiente|declaracion de derechos", t) and "impultienda" in t:
        try:
            pl = json.load(open(os.path.join(os.path.expanduser("~/cerebro/_staging/torre"), "impultienda-plan.json"), encoding="utf-8"))
        except Exception:
            pl = {}
        if pl.get("pago"):  # TORRE SIEMPRE AL DIA (14/12): plan ya pago, solo puede faltar saldo de tokens
            return "impultienda-clon", f"Impultienda: el boton de clonado cobra tokens (~1.750 por pais); orden Franco 14/12: clon MANUAL con clon-tienda", "Nada para Franco: no comprar tokens; el clon se retoma en manual (clon-tienda)"
        return "impultienda-clon", "Impultienda: clon por boton bloqueado (tokens/espacio); orden Franco 14/12: clon MANUAL con clon-tienda", "Nada para Franco: no comprar tokens; el clon se retoma en manual (clon-tienda)"
    mp = re.search(r"pixel (\d{8,})", t)
    if mp:
        return "pixel-" + mp.group(1), f"Meta: hay que compartir el pixel {mp.group(1)} con la cuenta nueva (TESTEOS GLOBAL / ESCALA Winners / ESCALA GLOBAL S/O)", "En Business Manager (MindSet Primero): Origenes de datos > Pixeles > " + mp.group(1) + " > Asignar cuentas publicitarias > la cuenta de la campana"
    if "prueba-grupo" in t:
        return "prueba-grupo", "PRUEBA de la torre (simulada, no hace nada real)", "Nada: es una prueba. Toca 'Ya lo solucione' para ver que se retoman solos."
    return None, None, None


def ra_plano(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def grupos(vivo=None):
    """Lo que necesita 100% a Franco (plata, marca, irreversible, login suyo), agrupado por problema: una tarjeta, todos los afectados."""
    import glob
    G = {}
    def add(k, tit, hacer, af):
        g = G.setdefault(k, {"clave": k, "titulo": tit, "hacer": hacer, "afectados": []})
        if not any(a.get("sid") == af.get("sid") and a.get("carpeta") == af.get("carpeta") and a.get("pid") == af.get("pid") for a in g["afectados"]):
            g["afectados"].append(af)
    for p in (vivo or {}).get("pendientes", []):
        txt = f"{p.get('que', '')} {p.get('franco', '')}"
        if not URG.search(txt):
            continue                       # lo resuelve Claude (autoresolutor): no va a Franco
        k, tit, hacer = _clave(txt, p.get("donde", ""))
        car = re.search(r"(oferta-[a-z0-9-]+|trabajo-[a-z0-9-]+)", p.get("donde", "") or "")
        af = {"sid": p.get("sid"), "pid": p.get("id"), "carpeta": car.group(1) if car else "", "que": p.get("que"), "creado": p.get("creado"), "verificado": p.get("verificado", ""), "fuente_cambio": p.get("fuente_cambio", "")}
        if k:
            add(k, tit, hacer, af)
        else:
            add(p["id"], p.get("que", "")[:120], p.get("franco", ""), af)
    ahora = time.time()
    for c in glob.glob(os.path.join(STG, "oferta-*")) + glob.glob(os.path.join(STG, "trabajo-*")):
        f = os.path.join(c, "estado.md")
        if not os.path.isfile(f) or ahora - os.path.getmtime(f) > 3 * 86400:
            continue
        lin = [l.strip().lstrip("#* ") for l in open(f, encoding="utf-8-sig", errors="ignore")]
        vers = [l for l in lin if re.match(r"^VEREDICTO-(FINAL|ANTERIOR)\b", l)]
        if not vers or "NO LANZ" not in vers[-1].upper():
            continue
        k, tit, hacer = _clave(vers[-1])
        if k:
            sid = ""
            try:
                sid = next((l.split("=", 1)[1].strip() for l in open(os.path.join(c, "trabajador.txt"), encoding="utf-8-sig") if l.startswith("sesion=")), "")
            except Exception:
                pass
            add(k, tit, hacer, {"sid": sid, "pid": "", "carpeta": os.path.basename(c), "que": vers[-1][:200], "creado": time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(f))), "verificado": time.strftime("%Y-%m-%d %H:%M")})
    res = sorted(G.values(), key=lambda g: -len(g["afectados"]))
    return res



# ---------------- FILTROS DE TIEMPO (Franco 2026-12-14) ----------------
def _meta_periodo(desde, hasta):
    """Gasto Meta por campana en el periodo (time_range, zona de cada cuenta). Cache 10 min (hoy: 60 s)."""
    import replica_auto as ra, datetime as dt
    k = ("meta", desde, hasta)
    vida = 60 if hasta >= dt.date.today().isoformat() else 600
    c = _cache.get(k)
    if c and time.time() - c[0] < vida:
        return c[1]
    out, err = {}, []
    for act in ra.CUENTAS:
        try:
            for f in ra._paginar(f"{act}/insights", {"level": "campaign", "fields": "campaign_id,campaign_name,spend",
                                                       "time_range": json.dumps({"since": desde, "until": hasta}), "limit": 500}):
                out[f["campaign_id"]] = {"nombre": f["campaign_name"], "gasto": float(f.get("spend") or 0), "cuenta": act}
        except Exception as e:
            err.append(f"{act}: {str(e)[:120]}")
    r = {"campanas": out, "errores": err}
    _cache[k] = (time.time(), r)
    return r


def _gasto(desde, hasta):
    """Gasto por campana del periodo. Dias ya cerrados: serie diaria de Meta que guarda ofertas_datos.py (ofertas.json, coincide con
    Meta insights: 13/12 local 2243,70 vs API 2243,79). Lo que falta (hoy, dias fuera de la serie): Meta API time_range en vivo."""
    import datetime as dt
    of = _j(os.path.join(TORRE, "ofertas.json"), {}) or {}
    tope = of.get("hasta") or "0000"
    dias = {}
    for o in of.get("ofertas", []):
        for c in o.get("campanas", []):
            for sd in c.get("serie", []):
                dias.setdefault(sd[0], {})[c["id"]] = (c["nombre"], sd[1])
    anio = tope[:4]
    D0, D1 = dt.date.fromisoformat(desde), dt.date.fromisoformat(hasta)
    out, faltan, err = {}, [], []
    d = D0
    while d <= D1:
        k = d.strftime("%m-%d")
        if d.isoformat() <= tope and k in dias and str(d.year) == anio:
            for cid, (nom, g) in dias[k].items():
                x = out.setdefault(cid, {"nombre": nom, "gasto": 0.0}); x["gasto"] += g
        else:
            faltan.append(d.isoformat())
        d += dt.timedelta(days=1)
    hoy_s = dt.date.today().isoformat()
    nota_hoy = None
    if hoy_s in faltan:   # 14/12: hoy sale de la fuente unica compartida (gasto_hoy.py), nunca de una llamada propia
        try:
            if r"~\herramientas" not in sys.path:
                sys.path.insert(0, r"~\herramientas")
            import gasto_hoy
            gh = gasto_hoy.foto()
            if gh["cuentas"]:
                faltan.remove(hoy_s)
                for act, c in gh["cuentas"].items():
                    for cid, x in c["campanas"].items():
                        y = out.setdefault(cid, {"nombre": x["nombre"], "gasto": 0.0}); y["gasto"] += x["gasto"]
                nota_hoy = f"gasto de hoy: Meta a las {gh['hora']}" + (" (Meta frenada, ultima cifra buena)" if gh.get("error") else "")
        except Exception as e:
            err.append(f"gasto_hoy: {str(e)[:120]}")
    if faltan:
        try:
            r = _meta_periodo(faltan[0], faltan[-1])
            err += r["errores"]
            for cid, c in r["campanas"].items():
                x = out.setdefault(cid, {"nombre": c["nombre"], "gasto": 0.0}); x["gasto"] += c["gasto"]
        except Exception as e:
            err.append(str(e)[:160])
        hoy = dt.date.today().isoformat()
        if err and faltan == [hoy]:   # Meta frenada: el gasto de hoy sale de la ultima foto de campanas (Meta, campanas.json)
            cj = _j(os.path.join(TORRE, "campanas.json"), {}) or {}
            for c in cj.get("campanas", []):
                if c.get("gasto_hoy"):
                    x = out.setdefault(c["id"], {"nombre": c["nombre"], "gasto": 0.0}); x["gasto"] = max(x["gasto"], c["gasto_hoy"])
            err, nota_hoy = [], f"gasto de hoy: ultima cifra buena de Meta ({cj.get('generado', '?')[11:16]}); Meta frenada un rato, se actualiza sola"
    return {"campanas": out, "errores": err, "en_vivo": faltan, "gasto_hoy_nota": nota_hoy}


def _globo_periodo(desde, hasta):
    """Ventas Impultienda por tienda en el periodo (tabla orders, fecha de venta en hora AR): la misma lectura del globo."""
    import urllib.request
    k = ("globo", desde, hasta)
    c = _cache.get(k)
    if c and time.time() - c[0] < 45:
        return c[1]
    d = json.load(urllib.request.urlopen(f"http://127.0.0.1:8765/api/vivo?desde={desde}&hasta={hasta}", timeout=90))
    _cache[k] = (time.time(), d)
    return d


def periodo(desde, hasta):
    """Ofertas y paises recalculados para [desde, hasta] (fechas AR, inclusive)."""
    import replica_auto as ra
    if "mapa" not in _cache:
        _cache.pop("ov", None); ofertas_ventas()
    m_t, m_c = _cache["mapa"]
    g = _globo_periodo(desde, hasta)
    me = _gasto(desde, hasta)
    of = {}
    def P(nom, p):
        o = of.setdefault(nom, {"oferta": nom, "ventas": 0, "ingresos": 0.0, "gasto": 0.0, "por_pais": {}})
        return o, o["por_pais"].setdefault(p, {"pais": p, "ventas": 0, "ingresos": 0.0, "gasto": 0.0})
    sin_oferta = {"ventas": 0, "ingresos": 0.0, "tiendas": []}
    for t in g.get("tiendas", []):
        v, i = t.get("compras", 0), t.get("facturacion", 0.0)
        if not v and not i:
            continue
        mt = m_t.get(t["id"])
        if not mt:
            nom = _familia(ra.pais_y_oferta(t.get("nombre") or "")[1] or "")
            mt = (nom, t.get("pais") or "?", t.get("nombre")) if nom else None
        if not mt:
            sin_oferta["ventas"] += v; sin_oferta["ingresos"] += i; sin_oferta["tiendas"].append(t.get("nombre")); continue
        o, x = P(mt[0], mt[1] if mt[1] != "?" else (t.get("pais") or "?"))
        o["ventas"] += v; o["ingresos"] += i; x["ventas"] += v; x["ingresos"] += i
    gasto_sin = 0.0
    for cid, c in me["campanas"].items():
        mc = m_c.get(cid)
        if not mc:
            pp, k2 = ra.pais_y_oferta(c["nombre"])
            mc = (_familia(k2), pp or "?") if k2 else None
        if not mc:
            gasto_sin += c["gasto"]; continue
        o, x = P(*mc)
        o["gasto"] += c["gasto"]; x["gasto"] += c["gasto"]
    res = []
    for d in of.values():
        for x in d["por_pais"].values():
            x["ingresos"] = round(x["ingresos"], 2); x["gasto"] = round(x["gasto"], 2)
            x["roas"] = round(x["ingresos"] / x["gasto"], 2) if x["gasto"] else None
            x["ganadora"] = x["ventas"] >= 8 and (x["roas"] or 0) >= VERDE
            x["color"] = color(x["roas"], x["ventas"])
        d["ingresos"] = round(d["ingresos"], 2); d["gasto"] = round(d["gasto"], 2)
        d["roas"] = round(d["ingresos"] / d["gasto"], 2) if d["gasto"] else None
        d["ganancia"] = round(d["ingresos"] * 0.948 - d["gasto"], 2)
        d["ganadora"] = any(x["ganadora"] for x in d["por_pais"].values())
        d["paises"] = sorted(d.pop("por_pais").values(), key=lambda x: (-x["ventas"], -x["gasto"]))
        d["color"] = color(d["roas"], d["ventas"])
        if d["ventas"] or d["gasto"] >= 1:
            res.append(d)
    res.sort(key=lambda d: (-d["ventas"], -d["gasto"]))
    tg = g.get("totales", {})
    return {"desde": desde, "hasta": hasta, "generado": time.strftime("%Y-%m-%d %H:%M:%S"), "ofertas": res,
            "totales": {"ventas": tg.get("compras"), "ingresos": tg.get("facturacion"), "gasto": round(sum(c["gasto"] for c in me["campanas"].values()), 2)},
            "sin_oferta": sin_oferta, "gasto_sin_oferta": round(gasto_sin, 2), "errores_meta": me["errores"],
            "campanas_gasto": {k: round(v["gasto"], 2) for k, v in me["campanas"].items()}, "gasto_en_vivo": me["en_vivo"], "gasto_hoy_nota": me.get("gasto_hoy_nota"),
            "fuentes": {"ventas": "Impultienda, tabla de ventas aprobadas por fecha de venta en hora AR (misma lectura del globo, en vivo)",
                        "gasto": "Meta API insights por campana con time_range del mismo periodo, TESTEOS GLOBAL + ESCALA Winners + ESCALA GLOBAL S/O + historial CP CEREBRO/CP CEREBRO 2/francia",
                        "cruce": "tienda y campana -> oferta y pais con el mismo mapa de 'Todo' (subdominio del anuncio)",
                        "ganadora": "un mercado con 8+ ventas y ROAS real >= 1,8 en el periodo elegido"}}
