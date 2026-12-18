"""auditoria_campanas.py - SOLO LECTURA (Franco 2026-12-13). Foto ordenada de todas las campanas de TESTEOS GLOBAL, ESCALA Winners y ESCALA GLOBAL S/O (Franco 2026-12-18; CP CEREBRO y CP2 deshabilitadas):
gastando / programadas / pausadas con problema / en cola, con alertas (duplicadas, borradores, rechazados, sin anuncios,
mas de 1 conjunto, presupuesto en conjunto, nombre fuera de formato, reservas duplicadas de la cola).
Escribe _staging/torre/campanas.json; la pagina campanas.html (torre) lo dibuja. Nunca escribe en Meta (solo GET).
    py -3 auditoria_campanas.py"""
import os, sys, json, re, time, importlib.util, datetime as dt
from collections import defaultdict
HERR = r"~\herramientas"
sys.path.insert(0, HERR)
TORRE = r"~\cerebro\_staging\torre"
STG = r"~\cerebro\_staging"
spec = importlib.util.spec_from_file_location("meta_ads", os.path.join(HERR, "meta_ads.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
CUENTAS = {"<ID>": "TESTEOS GLOBAL", "<ID>": "ESCALA Winners", "<ID>": "ESCALA GLOBAL S/O"}   # Franco 2026-12-18
AR = dt.timezone(dt.timedelta(hours=-3))


def get_all(ruta, params):
    out, p = [], dict(params)
    while True:
        r = M._pedir("GET", ruta, p)
        out += r.get("data", [])
        nxt = (r.get("paging") or {}).get("cursors", {}).get("after")
        if not (r.get("paging") or {}).get("next") or not nxt:
            return out
        p["after"] = nxt


def iso(t):
    try:
        return dt.datetime.strptime(t, "%Y-%m-%dT%H:%M:%S%z").astimezone(AR)
    except Exception:
        return None


def base(nombre):
    n = re.sub(r"\s*-\s*\d{2}/\d{2}/\d{2,4}.*$", "", nombre or "")
    n = re.sub(r"\s*-\s*copia.*$|\s*-\s*copy.*$", "", n, flags=re.I)
    n = re.sub(r"\bs/o\b", "sabiduria oculta", n.lower())
    return re.sub(r"\s+", " ", n).strip()


def main():
    ahora = dt.datetime.now(AR)
    camps = []
    for cid, cnom in CUENTAS.items():
        act = f"act_{cid}"
        cs = get_all(f"{act}/campaigns", {"fields": "id,name,status,effective_status,daily_budget,lifetime_budget,start_time,created_time,updated_time,bid_strategy",
                                          "limit": 200, "effective_status": json.dumps(["ACTIVE", "PAUSED", "IN_PROCESS", "WITH_ISSUES", "CAMPAIGN_PAUSED", "ADSET_PAUSED"])})
        ads_ = get_all(f"{act}/adsets", {"fields": "id,campaign_id,name,effective_status,daily_budget,start_time,targeting{geo_locations{countries}}", "limit": 500,
                                        "effective_status": json.dumps(["ACTIVE", "PAUSED", "CAMPAIGN_PAUSED", "IN_PROCESS", "WITH_ISSUES"])})
        ads = get_all(f"{act}/ads", {"fields": "id,campaign_id,adset_id,name,status,effective_status,creative{object_story_spec{page_id,link_data{link},video_data{call_to_action{value{link}}}}}", "limit": 100,
                                    "effective_status": json.dumps(["ACTIVE", "PAUSED", "CAMPAIGN_PAUSED", "ADSET_PAUSED", "IN_PROCESS", "WITH_ISSUES", "PENDING_REVIEW", "DISAPPROVED", "PREAPPROVED", "PENDING_BILLING_INFO"])})
        ins_h = get_all(f"{act}/insights", {"level": "campaign", "date_preset": "today", "fields": "campaign_id,spend", "limit": 500})
        ins_7 = get_all(f"{act}/insights", {"level": "campaign", "date_preset": "last_7d", "fields": "campaign_id,spend", "limit": 500})
        ins_m = get_all(f"{act}/insights", {"level": "campaign", "date_preset": "maximum", "fields": "campaign_id,spend", "limit": 500})
        g = lambda L: {x["campaign_id"]: float(x.get("spend", 0)) for x in L}
        gh, g7, gm = g(ins_h), g(ins_7), g(ins_m)
        por_c_as, por_c_ad = defaultdict(list), defaultdict(list)
        for s in ads_: por_c_as[s["campaign_id"]].append(s)
        for a in ads: por_c_ad[a["campaign_id"]].append(a)
        for c in cs:
            st = iso(c.get("start_time"))
            aset, al = por_c_as[c["id"]], por_c_ad[c["id"]]
            est = defaultdict(int)
            links = set()
            for a in al:
                est[a["effective_status"]] += 1
                if a["effective_status"] == "DISAPPROVED" and a.get("status") == "ACTIVE": est["RECHAZADO_PRENDIDO"] += 1
                oss = ((a.get("creative") or {}).get("object_story_spec") or {})
                l = (oss.get("link_data") or {}).get("link") or ((((oss.get("video_data") or {}).get("call_to_action") or {}).get("value") or {}).get("link"))
                if l: links.add(re.sub(r"^https?://([^/]+).*$", r"\1", l))
            paises = sorted({p for s_ in aset if s_["effective_status"] == "ACTIVE" for p in ((s_.get("targeting") or {}).get("geo_locations") or {}).get("countries", [])})
            paginas = sorted({((a.get("creative") or {}).get("object_story_spec") or {}).get("page_id", "") for a in al})
            firma = "|".join(sorted(re.sub(r"\s+", " ", a["name"]).strip().lower() for a in al if a["effective_status"] != "DISAPPROVED")) + "#" + ",".join(paises) + "#" + ",".join(paginas)
            camps.append({"firma": firma, "id": c["id"], "nombre": c["name"], "cuenta": cnom, "status": c["status"], "efectivo": c["effective_status"],
                          "presupuesto": round(int(c.get("daily_budget") or 0) / 100, 2), "pres_conjunto": sum(int(s.get("daily_budget") or 0) for s in aset) / 100,
                          "inicio": st.strftime("%Y-%m-%d %H:%M") if st else "", "creada": (iso(c.get("created_time")) or ahora).strftime("%Y-%m-%d"),
                          "futuro": bool(st and st > ahora), "conjuntos": len(aset), "conj_activos": sum(1 for s in aset if s["effective_status"] == "ACTIVE"),
                          "anuncios": dict(est), "n_anuncios": len(al), "dominios": sorted(links),
                          "gasto_hoy": gh.get(c["id"], 0.0), "gasto_7d": g7.get(c["id"], 0.0), "gasto_total": gm.get(c["id"], 0.0), "bid": c.get("bid_strategy", "")})
    # --- clasificar y alertas
    grupos = defaultdict(list)
    for c in camps:
        grupos[(base(c["nombre"]))].append(c)
    for c in camps:
        al, a = [], c["anuncios"]
        vivos = a.get("ACTIVE", 0) + a.get("PENDING_REVIEW", 0) + a.get("PREAPPROVED", 0) + a.get("IN_PROCESS", 0)
        if c["status"] == "ACTIVE" and c["futuro"]:
            c["grupo"] = "programada"
        elif c["status"] == "ACTIVE" and (c["gasto_hoy"] > 0 or c["gasto_7d"] > 0):
            c["grupo"] = "gastando"
        elif c["status"] == "ACTIVE":
            c["grupo"] = "activa_sin_gasto"
        else:
            c["grupo"] = "pausada"
        if c["status"] == "ACTIVE":
            if c["n_anuncios"] == 0: al.append("sin anuncios")
            elif vivos == 0 and a.get("DISAPPROVED", 0) == 0: al.append("ningun anuncio activo")
            if a.get("RECHAZADO_PRENDIDO"): al.append(f"{a['RECHAZADO_PRENDIDO']} rechazado(s) prendido(s)")
            if a.get("WITH_ISSUES"): al.append(f"{a['WITH_ISSUES']} con error")
            if c["conj_activos"] == 0 and c["conjuntos"]: al.append("conjunto apagado")
            if c["conjuntos"] > 1: al.append(f"{c['conjuntos']} conjuntos")
            if c["presupuesto"] == 0 and c["pres_conjunto"] and c["bid"] != "LOWEST_COST_WITH_BID_CAP": al.append("presupuesto en conjunto (ABO)")
            if c["grupo"] == "activa_sin_gasto" and c["inicio"] and c["inicio"] < (ahora - dt.timedelta(hours=30)).strftime("%Y-%m-%d %H:%M"): al.append("activa sin gastar 7 dias")
            if len(c["dominios"]) > 1: al.append("anuncios a " + str(len(c["dominios"])) + " tiendas distintas")
            hermanos = [x for x in camps if x["id"] != c["id"] and x["status"] == "ACTIVE" and x.get("firma") and x.get("firma") == c.get("firma") and x["bid"] == c["bid"] and set(x["dominios"]) == set(c["dominios"])]
            if hermanos: al.append("DUPLICADA (mismos anuncios y estrategia): " + ", ".join(h["nombre"][:40] for h in hermanos[:2]))
        if c["status"] != "ACTIVE" and c["n_anuncios"] == 0 and c["gasto_total"] == 0: al.append("cascara vacia (sin anuncios ni gasto)")
        if c["status"] != "ACTIVE" and c["creada"] >= (ahora - dt.timedelta(days=2)).strftime("%Y-%m-%d") and c["gasto_total"] == 0: al.append("vieja mudada de cuenta (historial)" if any(x["nombre"] == c["nombre"] and x["status"] == "ACTIVE" and x["id"] != c["id"] for x in camps) else ("se prende sola 14/12 00:00 (tarea Cerebro-Activar-Auditoria-1412)" if c["id"] in ("<ID>", "<ID>") else "creada hace poco y en pausa: no va a salir"))
        if not re.search(r"\d{2}/\d{2}/\d{2}", c["nombre"]): al.append("nombre sin fecha")
        c["alertas"] = al
    # --- cola
    cola = []
    for sub in ("pendientes", "lanzadas"):
        d = os.path.join(STG, "cola-ofertas", sub)
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            cola.append({"oferta": f[:-3], "estado": sub})
    try:
        res = json.load(open(os.path.join(HERR, "cola-reservas.json"), encoding="utf-8"))
    except Exception:
        res = {}
    reservas, dup_res = {}, []
    for dia, m in res.items():
        norm = defaultdict(list)
        for k, v in m.items():
            norm[os.path.basename(k.replace("\\", "/").rstrip("/")) if "oferta-" in k or "idioma-" in k else k].append((k, v))
        cta = lambda v: str(v).split(":")[-1]   # "replica:<id>" / "so:<id>" = escala, no cuenta para el tope de TESTEOS
        reservas[dia] = {**{nom: sum(1 for k in norm if any(cta(v) == cid for _, v in norm[k])) for cid, nom in CUENTAS.items()},
                         "tope_testeos": sum(1 for k in norm if any(v == "<ID>" for _, v in norm[k])),
                         "lugares_ocupados": dict((CUENTAS[v], sum(1 for x in m.values() if x == v)) for v in CUENTAS), "ofertas": sorted(norm)}
        for k, lst in norm.items():
            if len(lst) > 1:
                dup_res.append(f"{dia}: '{k}' reservada {len(lst)} veces ({', '.join(CUENTAS.get(v, v) for _, v in lst)})")
    tot = lambda g: [c for c in camps if c["grupo"] == g]
    salida = {"generado": ahora.strftime("%Y-%m-%d %H:%M"), "fuente": "Meta Graph API (GET) TESTEOS GLOBAL + ESCALA Winners + ESCALA GLOBAL S/O; cola-reservas.json; _staging/cola-ofertas",
              "resumen": {"gastando": len(tot("gastando")), "programadas": len(tot("programada")), "activa_sin_gasto": len(tot("activa_sin_gasto")),
                          "pausadas": len(tot("pausada")), "gasto_hoy": round(sum(c["gasto_hoy"] for c in camps), 2),
                          "presupuesto_diario_activo": round(sum(c["presupuesto"] or c["pres_conjunto"] for c in camps if c["status"] == "ACTIVE"), 2),
                          "con_alertas": sum(1 for c in camps if c["alertas"] and c["status"] == "ACTIVE")},
              "campanas": sorted(camps, key=lambda c: (c["grupo"], -c["gasto_hoy"], c["nombre"])), "cola": cola, "reservas": reservas, "reservas_duplicadas": dup_res}
    json.dump(salida, open(os.path.join(TORRE, "campanas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(salida["resumen"], ensure_ascii=False))


if __name__ == "__main__":
    main()
