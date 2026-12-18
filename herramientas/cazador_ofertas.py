# -*- coding: utf-8 -*-
"""CAZADOR DIARIO DE OFERTAS (Franco 2026-12-14). Parte SIN IA del cazador.

Subcomandos:
  aprender            -> calcula acierto real de todo lo lanzado (torre_app.ofertas_ventas, igual que la torre) y reescribe
                         02-notas/aprendizaje-cazador-ofertas.md. Lo corre la tarea antes del trabajador.
  fusionar <cand.json> -> mete las ideas nuevas del trabajador en _staging/torre/ideas.json (conserva estados),
                         ajusta puntaje con el acierto, descarta duplicados (banco + lanzadas) y agrega filas
                         al banco de ideas (regla BANCO DE IDEAS: nunca se borra).
  estado              -> resumen corto.

Ganadora (Franco 2026-12-14, manda) = un MERCADO con 8+ ventas Impultienda y ROAS real >= 1,8.
Fuente de ventas/ROAS: gerente/torre_app.ofertas_ventas (mismo agrupado que la torre).
Solo lee Meta/Impultienda indirectamente (archivos ya generados). Nunca lanza ni gasta.
"""
import json, os, re, sys, unicodedata, datetime, subprocess

CER = r"~\cerebro"
TORRE = os.path.join(CER, "_staging", "torre")
IDEAS = os.path.join(TORRE, "ideas.json")
CONF = os.path.join(TORRE, "cazador-config.json")
OFERTAS = os.path.join(TORRE, "ofertas.json")
BANCO = os.path.join(CER, "02-notas", "banco-de-ideas-de-ofertas.md")
NOTA = os.path.join(CER, "02-notas", "aprendizaje-cazador-ofertas.md")
ACIERTO = os.path.join(TORRE, "cazador-acierto.json")
GANA_VENTAS, GANA_ROAS = 8, 1.8
ESTADOS_FIJOS = {"elegida", "en_cola", "lanzada", "descartada"}

PAIS = {"rumania": "RO", "grecia": "GR", "ucrania": "UA", "japon": "JP", "brasil": "BR", "portugal": "PT", "chequia": "CZ",
        "hungria": "HU", "croacia": "HR", "eslovaquia": "SK", "corea del sur": "KR", "italia": "IT", "polonia": "PL",
        "israel": "IL", "francia": "FR", "suecia": "SE", "espana": "ES", "alemania": "DE", "bulgaria": "BG",
        "serbia": "RS", "india": "IN", "filipinas": "PH", "estados unidos": "US", "mexico": "MX", "turquia": "TR",
        "eslovenia": "SI", "paises bajos": "NL", "finlandia": "FI", "dinamarca": "DK", "noruega": "NO", "taiwan": "TW"}


def hoy():
    return datetime.datetime.now().strftime("%Y-%m-%d")


def sa(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s or "")) if unicodedata.category(c) != "Mn").lower()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", sa(s)).strip("-")[:60]


STOP = set("de la el los las y en para con sin tu tus su del a o un una por que como al mas es mi".split())


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", sa(s)) if len(w) > 2 and w not in STOP}


def parecido(a, b):
    ta, tb = toks(a), toks(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / min(len(ta), len(tb))


def leer(f, d):
    try:
        return json.load(open(f, encoding="utf-8"))
    except Exception:
        return d


def escribir(f, data):
    tmp = f + ".tmp"
    json.dump(data, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, f)


# ---------------- banco ----------------
def banco_filas():
    filas = []
    for ln in open(BANCO, encoding="utf-8").read().splitlines():
        if not re.match(r"^\| \d+ \|", ln):
            continue
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) < 12:
            continue
        filas.append({"n": int(c[0]), "idea": c[1], "nicho": c[2], "estado": c[3], "puntaje": c[4],
                      "mercados": c[8], "origen": c[9], "fecha": c[10], "fuente": c[11]})
    return filas


def banco_agregar(nuevas):
    """nuevas: lista de ideas (esquema ideas.json). Inserta filas antes de '## Como se mantiene'. Nunca borra."""
    if not nuevas:
        return 0
    txt = open(BANCO, encoding="utf-8").read()
    n = max([f["n"] for f in banco_filas()] or [0])
    lineas = []
    for i in nuevas:
        n += 1
        ob = i["oferta_base"]
        sem = "VERDE" if i["puntaje"] >= 70 else ("AMARILLO" if i["puntaje"] >= 45 else "ROJO")
        dato = (f"{ob.get('anuncios_activos') or '?'} anuncios activos, {ob.get('dias_activo') or '?'} dias "
                f"({ob.get('competidor') or 'propio'}; Biblioteca de Anuncios, cazador {hoy()}); "
                f"{len(i['variantes'])} variantes en ideas.json id {i['id']}")
        txtf = lambda s: str(s or "").replace("|", "/").replace("\n", " ")
        lineas.append(f"| {n} | {txtf(ob.get('nombre'))} | {txtf(i.get('nicho'))} | sugerida | {i['puntaje']} | {sem} | "
                      f"{txtf(dato)} | pendiente | {', '.join(i.get('mercados_sugeridos') or [])} | "
                      f"Claude (cazador, origen {i['origen']}) | {hoy()} | {txtf(ob.get('fuente'))} |")
        i["banco_n"] = n
    marca = "\n## Como se mantiene"
    if marca in txt:
        a, b = txt.split(marca, 1)
        txt = a.rstrip("\n") + "\n" + "\n".join(lineas) + "\n" + marca + b
    else:
        txt = txt.rstrip("\n") + "\n" + "\n".join(lineas) + "\n"
    open(BANCO, "w", encoding="utf-8").write(txt)
    return len(lineas)


# ---------------- aprendizaje ----------------
def origen_de(nombre, banco):
    """nosotros = variante/clon de oferta propia; otros = modelada de competidor (hay modelo.md); mias = idea de Franco."""
    sl = slug(nombre)
    st = os.path.join(CER, "_staging")
    try:
        for d in os.listdir(st):
            if d.startswith("oferta-") and any(w in d for w in sl.split("-") if len(w) > 4):
                if os.path.exists(os.path.join(st, d, "modelo.md")):
                    return "otros"
    except Exception:
        pass
    mejor = max(banco, key=lambda f: parecido(nombre, f["idea"]), default=None)
    if mejor and parecido(nombre, mejor["idea"]) >= 0.5:
        o = sa(mejor["origen"])
        if "franco" in o:
            return "mias"
        if "otros" in o or "model" in o:
            return "otros"
        return "nosotros"
    return "nosotros"


def nicho_de(nombre, banco):
    mejor = max(banco, key=lambda f: parecido(nombre, f["idea"]), default=None)
    if mejor and parecido(nombre, mejor["idea"]) >= 0.5:
        return mejor["nicho"] or "sin dato"
    return "sin dato"


def aprender():
    banco = banco_filas()
    ideas = leer(IDEAS, {})
    ang_de = {}  # angulo por nombre de oferta lanzada, si una idea de ideas.json quedo 'lanzada'
    for i in ideas.get("ideas", []):
        for v in i.get("variantes", []):
            if v.get("lanzada_como"):
                ang_de[sa(v["lanzada_como"])] = v.get("angulo") or "sin dato"
    tab = {k: {} for k in ("por_origen", "por_nicho", "por_mercado", "por_categoria", "por_angulo")}
    detalle = []

    def sumar(eje, clave, gano, senal):
        t = tab[eje].setdefault(clave or "sin dato", {"lanzadas": 0, "ganadoras": 0, "con_senal": 0})
        t["lanzadas"] += 1
        t["ganadoras"] += int(gano)
        t["con_senal"] += int(senal)

    # Agrupado oferta<->tienda IGUAL que la torre (gerente/torre_app.ofertas_ventas: replica_auto.analizar,
    # tienda<->campana por subdominio del anuncio). Franco 2026-12-14: los numeros tienen que coincidir con la torre.
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "gerente"))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import torre_app
    tv = torre_app.ofertas_ventas()
    of = {"generado": tv.get("generado"), "ofertas": tv["ofertas"]}
    for o in tv["ofertas"]:
        nom = o.get("oferta", "?")
        origen = origen_de(nom, banco)
        nicho = nicho_de(nom, banco)
        cat = nicho.split("/")[0].strip() if nicho != "sin dato" else "sin dato"
        ang = ang_de.get(sa(nom), "sin dato")
        gano_of = bool(o.get("ganadora"))
        senal_of = False
        for m in o.get("paises", []):
            v, r = m.get("ventas") or 0, m.get("roas") or 0
            g = bool(m.get("ganadora"))
            s_ = (not g) and v >= 1 and 1.12 <= r
            senal_of |= s_
            sumar("por_mercado", m.get("pais"), g, s_)
        senal_of = senal_of and not gano_of
        for eje, k in (("por_origen", origen), ("por_nicho", nicho), ("por_categoria", cat), ("por_angulo", ang)):
            sumar(eje, k, gano_of, senal_of)
        detalle.append({"nombre": nom, "origen": origen, "nicho": nicho, "ganadora": gano_of, "senal": senal_of,
                        "ventas": o.get("ventas"), "roas": o.get("roas"),
                        "mercados": [(m.get("pais"), m.get("ventas"), m.get("roas")) for m in o.get("paises", []) if m.get("ventas")]})
    for o in ("nosotros", "otros", "mias"):
        tab["por_origen"].setdefault(o, {"lanzadas": 0, "ganadoras": 0, "con_senal": 0})
    res = {"generado": datetime.datetime.now().isoformat(timespec="seconds"),
           "fuente": f"torre_app.ofertas_ventas (generado {of.get('generado')}): ventas Impultienda por tienda / gasto Meta de sus campanas, mismo agrupado que la torre",
           "regla": "ganadora = mercado con 8+ ventas Impultienda y ROAS real >= 1,8 (Franco 2026-12-14)",
           **tab, "detalle": detalle}
    escribir(ACIERTO, res)
    escribir_nota(res)
    return res


def tasa(t):
    # suavizado bayesiano: (ganadoras + 0.5*senal + 1) / (lanzadas + 4)
    return (t["ganadoras"] + 0.5 * t.get("con_senal", 0) + 1) / (t["lanzadas"] + 4)


def escribir_nota(res):
    def tabla(eje, top=15):
        filas = sorted(res[eje].items(), key=lambda kv: (-tasa(kv[1]), -kv[1]["lanzadas"]))[:top]
        out = ["| Clave | Lanzadas | Ganadoras | Con senal | Tasa suavizada |", "|---|---|---|---|---|"]
        for k, t in filas:
            out.append(f"| {k} | {t['lanzadas']} | {t['ganadoras']} | {t['con_senal']} | {tasa(t):.2f} |")
        return "\n".join(out)
    ganadoras = [d["nombre"] for d in res["detalle"] if d["ganadora"]]
    senal = [d["nombre"] for d in res["detalle"] if d["senal"]]
    tot = len(res["detalle"])
    txt = f"""---
type: nota
created: 2026-12-14
tags: [ofertas, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-12-14 (Franco: cazador diario de ofertas). Numeros: herramientas/cazador_ofertas.py aprender sobre gerente/torre_app.ofertas_ventas (mismo agrupado que la torre)"
aliases: ["Aprendizaje del cazador de ofertas"]
---

# Aprendizaje del cazador de ofertas

## Punto clave
El cazador (tarea Cerebro-Cazador-Ofertas, 01:20 AR) lee esta nota cada dia antes de buscar ideas y usa estas tasas para puntuar.
Ganadora = un mercado con 8+ ventas Impultienda y ROAS real >=1,8 (Franco 2026-12-14). Tasa suavizada = (ganadoras + 0,5 x con senal + 1) / (lanzadas + 4).
Esta seccion de numeros se reescribe sola cada noche; las reglas aprendidas de abajo se agregan, no se borran.

## Numeros al {res['generado'][:16]} (fuente: {res['fuente']})
Ofertas lanzadas medidas: {tot}. Ganadoras: {len(ganadoras)} ({', '.join(ganadoras) or 'ninguna'}). Con senal (ventas y ROAS 1,12-1,8 en un mercado): {len(senal)} ({', '.join(senal) or 'ninguna'}).

### Por origen (nosotros = variante de oferta propia, otros = modelada de competidor, mias = idea de Franco)
{tabla('por_origen')}

### Por nicho
{tabla('por_nicho')}

### Por categoria
{tabla('por_categoria')}

### Por mercado (cada mercado lanzado cuenta aparte)
{tabla('por_mercado', 25)}

### Por angulo
{tabla('por_angulo')}

Limites: el origen y el nicho de lo ya lanzado salen por parecido de nombre con el banco de ideas y por la existencia de modelo.md en _staging (heuristica); "sin dato" = no se pudo emparejar. El angulo solo se conoce para ideas del cazador que se lanzaron (campo lanzada_como).

## Como usa esto el puntaje
puntaje = probabilidad de GANADORA en % (modelo calibrado prob_ganadora, ver Reglas aprendidas 2026-12-14). Solo VERDE y AMARILLO van a la torre; ROJO queda oculto (ocultas_rojo en ideas.json).

## Reglas aprendidas (se agregan, nunca se borran)
- 2026-12-14: arranque. Pocas ganadoras con la definicion nueva: el ajuste por acierto pesa poco hasta tener 20+ lanzadas por eje.
"""
    if os.path.exists(NOTA):
        viejo = open(NOTA, encoding="utf-8").read()
        if "## Reglas aprendidas" in viejo:
            txt = txt.split("## Reglas aprendidas")[0] + "## Reglas aprendidas" + viejo.split("## Reglas aprendidas", 1)[1]
    open(NOTA, "w", encoding="utf-8").write(txt)


def ajuste(idea, res):
    def tz(eje, k):
        t = res.get(eje, {}).get(k)
        return tasa(t) if t else None
    todos = [tasa(t) for t in res.get("por_origen", {}).values()]
    media = sum(todos) / len(todos) if todos else 0.25
    a = 0.0
    tn = tz("por_nicho", idea.get("nicho"))
    if tn is not None:
        a += max(-10, min(10, (tn - media) * 40))
    to = tz("por_origen", idea.get("origen"))
    if to is not None:
        a += max(-5, min(5, (to - media) * 20))
    inv = {v: k for k, v in PAIS.items()}
    tm = [tz("por_mercado", inv.get(m, "").title()) for m in idea.get("mercados_sugeridos", [])]
    tm = [x for x in tm if x is not None]
    if tm:
        a += max(-5, min(5, (max(tm) - media) * 20))
    return round(a)


# ---------- probabilidad de GANADORA (calibrada 2026-12-14 con la torre: 3 ganadoras + 5 senal / 77) ----------
BASE_PROB = 0.04   # 3/77 ganadoras (torre_app 14/12, N=77 ofertas medidas: 3 ganadoras, 5 senal, 69 no)
RASGOS = [  # (regex sobre nicho/categoria/nombre, multiplicador, por que)
    (r"relig|biblia|esoter|espiritu|sabiduria|oracion", 2.5, "Sabiduria Oculta y Biblia Etiope ganadoras"),
    (r"crochet|tejid|manualidad|bordad", 2.5, "Pesebre a Crochet ganadora CZ"),
    (r"receta|cocina|tabla|dulce|fiesta", 1.8, "Tablas y Dulces sin azucar con senal"),
    (r"ilustrad|guia visual|oficio|examen|profesional", 1.8, "ECG y Apicultura ilustrada con senal (formato Fenix)"),
    (r"estoic|filosof", 1.5, "La mente estoica con senal JP"),
    (r"salud|dolor|dieta|diabet|presion|higado|rodilla", 0.4, "Higado, Rodilla, Pressione, Cortisolo: 0 ganadoras (CPM salud alto)"),
    (r"bebe|hijo|ninos", 0.5, "Bebe/lectura/habla IT: 0 ganadoras"),
]
MERC_BUENOS = {"RO": 1.5, "CZ": 1.5, "GR": 1.3, "JP": 1.4, "UA": 1.3, "IL": 1.2, "PT": 1.1}


def prob_ganadora(idea, var=None):
    txt = sa(" ".join(str(x) for x in (idea.get("nicho"), idea.get("categoria"), idea["oferta_base"].get("nombre"),
                                        (var or {}).get("nombre"), (var or {}).get("subnicho"))))
    p = BASE_PROB
    for rx, m, _ in RASGOS:
        if re.search(rx, txt):
            p *= m
    ms = [MERC_BUENOS.get(m, 1.0) for m in idea.get("mercados_sugeridos", [])]
    p *= max(ms) if ms else 1.0
    ver = (idea.get("veredicto") or "").upper()
    p *= {"VERDE": 1.6, "AMARILLO": 1.0, "ROJO": 0.3}.get(ver, 0.8)
    ob = idea["oferta_base"]
    if (ob.get("dias_activo") or 0) >= 30 or (idea.get("vendedores") or 0) >= 2:
        p *= 1.5
    if idea.get("origen") == "nosotros":
        p *= 1.3
    return min(0.9, p)


# ---------------- PORTERO (Franco 2026-12-14: la profundidad no depende de obediencia) ----------------
def portero(c):
    """Devuelve (ok, veredicto_max, motivos). Rechaza ideas sin escala, landing vista, comprador con plata o fuente por variante."""
    mot = []
    ob = c.get("oferta_base") or {}
    inv = c.get("investigacion") or {}
    propia = c.get("origen") in ("nosotros", "mias")
    dias = ob.get("dias_activo") or 0
    vend = c.get("vendedores") or 0
    viejo = ob.get("fecha_mas_viejo") or inv.get("fecha_mas_viejo")
    if not propia:
        if not (dias >= 30 or vend >= 2):
            mot.append("sin escala (ni anuncio vivo 30+ dias ni 2+ vendedores)")
        if not viejo:
            mot.append("sin fecha del anuncio vivo mas viejo")
        if not str(inv.get("landing") or "").startswith("http"):
            mot.append("sin URL de landing vista")
    else:
        if not (str(ob.get("fuente") or "").strip()):
            mot.append("base propia sin fuente de ventas")
    vs = c.get("variantes") or []
    if len(vs) < 5:
        mot.append(f"{len(vs)} variantes (<5)")
    for v in vs:
        if not str(v.get("publico_con_plata") or "").strip():
            mot.append(f"variante '{v.get('nombre')}' sin comprador con plata"); break
    for v in vs:
        if not str(v.get("evidencia") or "").strip():
            mot.append(f"variante '{v.get('nombre')}' sin fuente"); break
    tope = "VERDE"
    if not propia and dias <= 3 and not viejo:
        tope = "AMARILLO"
    return (not mot), tope, mot


# ---------------- fusionar ----------------
def fusionar(cand_path):
    res = leer(ACIERTO, None) or aprender()
    conf = leer(CONF, {"autoelegir": False, "autoelegir_min_lanzadas": 20, "autoelegir_tasa_min": 0.35,
                       "autoelegir_por_dia": 10})
    if not os.path.exists(CONF):
        escribir(CONF, conf)
    data = leer(IDEAS, {"ideas": []})
    previas = {i["id"]: i for i in data.get("ideas", [])}
    for oid in data.get("ocultas_rojo", []):
        previas.setdefault(oid, {"id": oid, "oculta": True, "estado": "descartada", "oferta_base": {"nombre": oid}, "puntaje": 0, "variantes": []})
    cand = leer(cand_path, {})
    cand = cand.get("ideas", cand) if isinstance(cand, dict) else cand
    banco = banco_filas()
    lanzadas = [o.get("nombre", "") for o in leer(OFERTAS, {}).get("ofertas", [])]
    nuevas, dup, rechazos = [], [], []
    busquedas = (leer(cand_path, {}) or {}).get("busquedas") if isinstance(leer(cand_path, {}), dict) else None
    for c in (cand or [])[:int(conf.get("tope_ideas_dia", 100))]:
        ob = c.get("oferta_base") or {}
        nom = ob.get("nombre") or c.get("nombre") or ""
        if not nom:
            continue
        iid = c.get("id") or slug(f"{c.get('origen','x')}-{nom}")
        ok, tope, mot = portero(c)
        if not ok:
            rechazos.append({"id": iid, "motivos": mot})
            continue
        if tope == "AMARILLO" and str(c.get("veredicto", "")).upper() == "VERDE":
            c["veredicto"] = "AMARILLO"
        if iid in previas:  # ya existe: actualizar datos, conservar estado fijo
            p = previas[iid]
            est = p.get("estado")
            p.update({k: v for k, v in c.items() if k not in ("estado", "id")})
            p["estado"] = est
            if str(p.get("veredicto", "")).upper() == "ROJO":
                p["oculta"] = True
                p["estado"] = "descartada" if est == "nueva" else est
            continue
        es_mia = c.get("origen") in ("mias", "nosotros")  # base propia/de Franco; lo nuevo son las variantes  # mias = enriquecer fila del banco que cargo Franco: no es duplicado
        choca = [f["idea"] for f in banco if not es_mia and parecido(nom, f["idea"]) >= 0.75] + \
                [l for l in lanzadas if not es_mia and parecido(nom, l) >= 0.75] + \
                [p["oferta_base"]["nombre"] for p in previas.values() if parecido(nom, p["oferta_base"]["nombre"]) >= 0.75]
        if choca:
            dup.append((nom, choca[0]))
            continue
        ob.setdefault("gasto_estimado", None)
        # GASTO de competidores: Franco 2026-12-14 lo saco; queda null siempre.
        ob["gasto_estimado"] = None
        for k in ("promesa", "competidor", "fuente"):
            ob.setdefault(k, "")
        for k in ("anuncios_activos", "dias_activo"):
            ob.setdefault(k, None)
        vs = []
        for j, v in enumerate(c.get("variantes") or []):
            v.setdefault("id", f"{iid}-v{j+1}")
            v["puntaje"] = int(max(0, min(100, v.get("puntaje") or 0)))
            vs.append(v)
        base = int(c.get("puntaje") or 0)
        idea = {"id": iid, "origen": c.get("origen") if c.get("origen") in ("nosotros", "otros", "mias") else "otros",
                "categoria": c.get("categoria") or "", "nicho": c.get("nicho") or "",
                "mercados_sugeridos": c.get("mercados_sugeridos") or [], "oferta_base": ob, "variantes": vs,
                "puntaje_datos": base, "creado": hoy(), "estado": "nueva",
                "pata": c.get("pata") or {"nosotros": "a", "mias": "mias"}.get(c.get("origen"), "b")}
        idea["veredicto"] = (c.get("veredicto") or "AMARILLO").upper()
        idea["vendedores"] = c.get("vendedores")
        idea["investigacion"] = c.get("investigacion") or {}
        idea["ajuste_acierto"] = ajuste(idea, res)
        # PUNTAJE = probabilidad de ganadora en % (Franco 14/12), calibrada con la torre; ver nota del cazador
        idea["prob_ganadora"] = round(prob_ganadora(idea), 3)
        idea["puntaje"] = int(round(idea["prob_ganadora"] * 100))
        for v in idea["variantes"]:
            v["puntaje"] = int(round(prob_ganadora(idea, v) * 100))
        idea["oculta"] = idea["veredicto"] == "ROJO"   # ROJO no se muestra en la torre
        if idea["oculta"]:
            idea["estado"] = "descartada"
        nuevas.append(idea)
        previas[iid] = idea
    n_banco = banco_agregar([i for i in nuevas if i["origen"] != "mias"])
    # autoelegir (apagado por defecto)
    tot = res.get("por_origen", {})
    lanz = sum(t["lanzadas"] for t in tot.values())
    gan = sum(t["ganadoras"] for t in tot.values())
    tasa_g = gan / lanz if lanz else 0
    elegidas = []
    if conf.get("autoelegir") and lanz >= conf.get("autoelegir_min_lanzadas", 20) and tasa_g >= conf.get("autoelegir_tasa_min", 0.35):
        for i in sorted([x for x in previas.values() if x["estado"] == "nueva"], key=lambda x: -x["puntaje"])[:conf.get("autoelegir_por_dia", 10)]:
            i["estado"] = "elegida"
            i["elegida_por"] = "autoelegir"
            elegidas.append(i["id"])
    acierto = {k: {kk: {"lanzadas": vv["lanzadas"], "ganadoras": vv["ganadoras"]} for kk, vv in res.get(k, {}).items()}
               for k in ("por_origen", "por_nicho", "por_mercado")}
    out = {"generado": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "acierto": acierto,
           "autoelegir": {"prendido": bool(conf.get("autoelegir")), "tasa_ganadoras": round(tasa_g, 3),
                          "lanzadas": lanz, "elegidas_hoy": elegidas},
           "ideas": sorted([x for x in previas.values() if not x.get("oculta")], key=lambda x: (x["estado"] != "nueva", -x["puntaje"])),
           "ocultas_rojo": [x["id"] for x in previas.values() if x.get("oculta")]}
    out["ultima_corrida"] = {"dia": hoy(), "candidatos": len(cand or []), "nuevas": len(nuevas), "rechazadas_portero": rechazos,
                             "busquedas": busquedas, "min_busquedas": conf.get("min_busquedas", 60)}
    escribir(IDEAS, out)
    print(json.dumps({"rechazadas_portero": len(rechazos), "nuevas": len(nuevas), "duplicadas": len(dup), "filas_banco": n_banco,
                      "total": len(out["ideas"]), "elegidas_auto": elegidas,
                      "dup": dup[:10]}, ensure_ascii=False))


def medir(dia, carpeta=None):
    """MEJORA COMPROBADA: cantidad, % VERDE, tiempo y tokens de la corrida -> _staging/torre/cazador/metricas.jsonl"""
    d = leer(IDEAS, {"ideas": []})
    hoy_ = [i for i in d["ideas"] if i.get("creado") == dia]
    verdes = sum(1 for i in hoy_ if i.get("veredicto") == "VERDE")
    rojas = len([x for x in d.get("ocultas_rojo", [])])
    m = {"dia": dia, "medido": datetime.datetime.now().isoformat(timespec="seconds"), "ideas_nuevas": len(hoy_),
         "verde": verdes, "pct_verde": round(100 * verdes / len(hoy_), 1) if hoy_ else 0, "rojo_ocultas_total": rojas,
         "variantes": sum(len(i["variantes"]) for i in hoy_)}
    if carpeta:
        try:
            st = os.path.getctime(os.path.join(carpeta, "pedido-trabajador.md"))
            m["minutos"] = round((datetime.datetime.now().timestamp() - st) / 60, 1)
            r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "gerente", "medir-tokens.py"), carpeta],
                               capture_output=True, text=True, timeout=120)
            m["tokens"] = (r.stdout or "").strip()[-400:]
        except Exception as e:
            m["tokens_error"] = str(e)
    os.makedirs(os.path.join(TORRE, "cazador"), exist_ok=True)
    open(os.path.join(TORRE, "cazador", "metricas.jsonl"), "a", encoding="utf-8").write(json.dumps(m, ensure_ascii=False) + "\n")
    print(json.dumps(m, ensure_ascii=False))


def verificar(dia):
    """Corrida completa = candidatos del dia existen, busquedas >= minimo, 1+ idea nueva aprobada. Exit 0 ok, 2 incompleta."""
    conf = leer(CONF, {})
    d = leer(IDEAS, {})
    u = d.get("ultima_corrida") or {}
    f = os.path.join(TORRE, "cazador", f"candidatos-{dia}.json")
    mot = []
    if not os.path.exists(f):
        mot.append("no hay candidatos del dia")
    if u.get("dia") != dia:
        mot.append("fusionar no corrio hoy")
    if (u.get("busquedas") or 0) < conf.get("min_busquedas", 60):
        mot.append(f"busquedas {u.get('busquedas')} < {conf.get('min_busquedas', 60)}")
    if not u.get("nuevas"):
        mot.append("0 ideas nuevas aprobadas por el portero")
    print("VERIFICAR", dia, "OK" if not mot else "INCOMPLETA: " + "; ".join(mot))
    return 0 if not mot else 2


def recalcular():
    d = leer(IDEAS, {"ideas": []})
    for i in d["ideas"]:
        i.setdefault("veredicto", "AMARILLO")
        i["prob_ganadora"] = round(prob_ganadora(i), 3)
        i["puntaje"] = int(round(i["prob_ganadora"] * 100))
        for v in i["variantes"]:
            v["puntaje"] = int(round(prob_ganadora(i, v) * 100))
    d["ideas"].sort(key=lambda x: (x["estado"] != "nueva", -x["puntaje"]))
    escribir(IDEAS, d)
    print([(i["id"], i["puntaje"]) for i in d["ideas"][:8]])


def estado():
    d = leer(IDEAS, {"ideas": []})
    from collections import Counter
    print(d.get("generado"), len(d["ideas"]), dict(Counter(i["estado"] for i in d["ideas"])),
          dict(Counter(i["origen"] for i in d["ideas"])))


if __name__ == "__main__":
    a = sys.argv[1:] or ["estado"]
    if a[0] == "aprender":
        r = aprender()
        print(json.dumps({k: r[k] for k in ("por_origen",)}, ensure_ascii=False))
    elif a[0] == "verificar":
        sys.exit(verificar(a[1]))
    elif a[0] == "medir":
        medir(a[1], a[2] if len(a) > 2 else None)
    elif a[0] == "recalcular":
        recalcular()
    elif a[0] == "fusionar":
        fusionar(a[1])
    else:
        estado()
