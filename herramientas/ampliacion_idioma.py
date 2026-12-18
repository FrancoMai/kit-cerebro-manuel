"""ampliacion_idioma.py — AMPLIACION DE IDIOMA (Franco, 2026-11-27; CAMBIADA 2026-12-10).

Franco 2026-12-10: una oferta ganadora se escala PRIMERO a paises concretos (mercados). La campana
"Idioma <X>" solo se arma cuando la oferta ya corre en el original + ~15-20 mercados nuevos (referencia, piso 15 en MIN_MERCADOS),
con los idiomas que mejor funcionan. Antes de eso, detectar() no devuelve nada.

Una campana de UN pais que lleva 3 dias cerrados con ROAS real (Impultienda) >= 2 y 10+ ventas (Franco 2026-12-14)
dispara una campana nueva "Idioma <X> <oferta>": misma tienda, mismo pixel, mismos anuncios,
15 USD/dia, programada para el dia siguiente, segmentada SOLO por el idioma de la oferta en los
paises con mas gente que usa el celular en ese idioma (inmigrantes reales), SIN el pais original.
Una sola ampliacion por oferta e idioma.

Este archivo solo DETECTA y deja la orden en logs/ampliacion-idioma-pendiente.json.
Lo llama luca_bot.py al final de cada corrida (Luca le avisa al ejecutor). La ejecuta la tarea
Cerebro-Ampliacion-Idioma (01:45 AR, ampliacion-idioma.ps1 -> agente claude -p).

Uso suelto:   py -3 ampliacion_idioma.py detectar        (escribe el pendiente)
              py -3 ampliacion_idioma.py alcance <locale,...> <PAIS PAIS ...>   (mide publico por pais)
              py -3 ampliacion_idioma.py hecha <clave> <campana_id>             (marca hecha)
"""
import datetime as dt, json, os, sys, urllib.parse
from zoneinfo import ZoneInfo

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import importlib.util
_s = importlib.util.spec_from_file_location("meta_ads", os.path.join(H, "meta_ads.py"))
m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)

import cuentas_meta as cm
# Franco 2026-12-18: CP CEREBRO y CP CEREBRO 2 deshabilitadas. CREAR "Idioma <X>" en ESCALA Winners (S/O: ESCALA GLOBAL S/O);
# LEER las 3 nuevas (activas) + historial de las viejas por nombre (solo lectura, nunca se escriben).
CUENTA = cm.WINNERS
CUENTAS = list(cm.NUEVAS)
AR = ZoneInfo("America/Argentina/Buenos_Aires")
LOGS = os.path.join(H, "logs")
PEND = os.path.join(LOGS, "ampliacion-idioma-pendiente.json")
HECHAS = os.path.join(H, "ampliacion-idioma-hechas.json")
PAISES = os.path.join(H, "ampliacion-idioma-paises.json")   # cache: idioma -> paises medidos (una vez)
MIN_ROAS, MIN_VENTAS, DIAS = 2.0, 10, 3   # Franco 2026-12-14: 3+ dias cerrados, ROAS >= 2 y 10+ ventas
MIN_MERCADOS = 16   # Franco 2026-12-10: primero mercados, despues idioma; referencia 15-20 paises nuevos (piso 15)


def mercados_de_oferta(nombre):
    """Paises concretos (10+ USD) donde corre o corrio la oferta, de logs/mercados-tabla.json."""
    try:
        import mercados_tabla as mt
        T = _j(os.path.join(LOGS, "mercados-tabla.json"), {})
        return {p for p, v in T.get("ofertas", {}).get(mt.familia(nombre), {}).items() if v["gasto"] >= T.get("usado_min", 10)}
    except Exception:
        return None   # sin dato = no se amplia (fail-safe)

# pais de la campana -> codigo de idioma de Meta (adlocale, verificado en vivo 2026-11-27 para 11/30/31/32/39)
IDIOMA_PAIS = {"JP": (11, "Japones"), "HU": (30, "Hungaro"), "GR": (39, "Griego"), "RO": (32, "Rumano"),
               "PT": (31, "Portugues"), "CZ": (2, "Checo"), "PL": (None, "Polaco"), "TR": (None, "Turco"),
               "DE": (None, "Aleman"), "IT": (None, "Italiano"), "FR": (9, "Frances"), "NL": (None, "Neerlandes"),
               "SE": (None, "Sueco"), "NO": (None, "Noruego"), "DK": (None, "Danes"), "FI": (None, "Finlandes"),
               "TW": (None, "Chino tradicional"), "HK": (None, "Chino tradicional"), "IN": (None, "Ingles"),
               "PH": (None, "Ingles"), "ES": (None, "Espanol"), "IL": (None, "Hebreo")}


def _j(p, d):
    try:
        with open(p, encoding="utf-8") as f: return json.load(f)
    except Exception: return d


def _g(path, q=None):
    return m._pedir("GET", path, q or {})


def clave_oferta(nombre):
    n = nombre.upper()
    if "S/O" in n or "SABIDUR" in n: return "sabiduria-oculta"
    return "".join(ch for ch in nombre.lower() if ch.isalnum() or ch == " ").split(" - ")[0].strip()[:40]


def detectar(emp=None):
    """emp: ventas_conciliadas.Emparejador del bot (Franco 2026-12-12: Ventas = solo Impultienda (no falla); Meta = gasto
    y pista; incongruencia = reasignar con matematica a la campana correcta; nunca frenar). Sin emp se arma uno con el
    archivo de Impultienda y los nombres de las campanas (nunca nombre exacto)."""
    import ventas_conciliadas as vc
    hoy = dt.datetime.now(AR).date()
    dias = [(hoy - dt.timedelta(days=i)).isoformat() for i in range(DIAS, 0, -1)]
    impul_full = _j(os.path.join(LOGS, "impul-ventas.json"), {})
    hechas = _j(HECHAS, {})
    camps = []
    for cu in CUENTAS:
        for c_ in _g(f"{cu}/campaigns", {"fields": "id,name,start_time,effective_status",
                     "effective_status": json.dumps(["ACTIVE"]), "limit": 200}).get("data", []):
            c_["cuenta"] = cu
            camps.append(c_)
    hist = {}   # nombre normalizado -> [(id viejo, inicio)] en CP CEREBRO / CP CEREBRO 2 (campanas migradas, mismo nombre)
    for cu in cm.VIEJAS:
        try:
            for x in _g(f"{cu}/campaigns", {"fields": "id,name,start_time", "limit": 500}).get("data", []):
                hist.setdefault(cm.norm_nombre(x["name"]), []).append(x)
        except Exception:
            pass
    emp_local = vc.Emparejador({c_["id"]: c_["name"] for c_ in camps}, impul_full)
    pend = []
    for c in camps:
        if c["name"].lower().startswith("idioma"):
            continue
        gemelas = [x for x in hist.get(cm.norm_nombre(c["name"]), []) if x["id"] != c["id"]]
        ini = min(dt.datetime.fromisoformat(x["start_time"].replace("+0100", "+01:00").replace("+0000", "+00:00").replace("-0300", "-03:00")).astimezone(AR).date()
                  for x in [c] + [g_ for g_ in gemelas if g_.get("start_time")])
        if ini > hoy - dt.timedelta(days=DIAS):
            continue
        ventas = valor = 0.0
        e_ = emp if (emp is not None and c["id"] in emp.camp) else emp_local
        for d in dias:
            r_ = e_.campana_dia(c["id"], d)
            if r_:
                ventas += r_[0]; valor += r_[1]
        if ventas < MIN_VENTAS:
            continue
        ins = _g(f"{c['id']}/insights", {"fields": "spend",
                 "time_range": json.dumps({"since": dias[0], "until": dias[-1]})}).get("data", [])
        gasto = float(ins[0]["spend"]) if ins else 0.0
        for g_ in gemelas:   # Franco 2026-12-18: gasto de la gemela vieja en esos dias (solo lectura)
            try:
                iv = _g(f"{g_['id']}/insights", {"fields": "spend", "time_range": json.dumps({"since": dias[0], "until": dias[-1]})}).get("data", [])
                gasto += float(iv[0]["spend"]) if iv else 0.0
            except Exception:
                pass
        roas = valor / gasto if gasto else 0.0
        if roas < MIN_ROAS:
            continue
        usados = mercados_de_oferta(c["name"])
        if usados is None or len(usados) < MIN_MERCADOS:
            continue   # Franco 2026-12-10: primero escalar a paises concretos; idioma recien tras ~15-20 mercados nuevos
        sets = _g(f"{c['id']}/adsets", {"fields": "id,targeting", "limit": 10}).get("data", [])
        t = (sets[0].get("targeting") if sets else {}) or {}
        if t.get("locales"):
            continue   # ya va segmentada por idioma (ej. Portugal S/O): no se amplia
        paises = (t.get("geo_locations") or {}).get("countries") or []
        if not paises:
            continue
        loc, idioma = next((IDIOMA_PAIS[p] for p in paises if p in IDIOMA_PAIS), (None, "?"))
        clave = f"{clave_oferta(c['name'])}|{idioma.lower()}"
        if clave in hechas or any(clave == p["clave"] for p in pend):
            continue
        pend.append({"clave": clave, "cuenta": cm.cuenta_para("escala", c["name"]), "cuenta_origen": c["cuenta"], "campana_origen": c["id"], "nombre_origen": c["name"], "paises_origen": paises,
                     "idioma": idioma, "locale": loc, "ventas_3d": ventas, "gasto_3d": round(gasto, 2),
                     "roas_3d": round(roas, 2), "detectada": hoy.isoformat()})
    os.makedirs(LOGS, exist_ok=True)
    with open(PEND, "w", encoding="utf-8") as f:
        json.dump(pend, f, ensure_ascii=False, indent=1)
    return pend


def alcance(locales, paises):
    out = {}
    for p in paises:
        ts = json.dumps({"geo_locations": {"countries": [p]}, "locales": locales, "age_min": 18})
        try:
            d = _g(f"{CUENTA}/delivery_estimate", {"targeting_spec": ts, "optimization_goal": "OFFSITE_CONVERSIONS"})["data"][0]
            out[p] = d.get("estimate_mau_lower_bound")
        except Exception as e:
            out[p] = f"error {str(e)[:50]}"
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "detectar"
    if cmd == "detectar":
        r = detectar(); print(json.dumps(r, ensure_ascii=False, indent=1))
    elif cmd == "alcance":
        print(json.dumps(alcance([int(x) for x in sys.argv[2].split(",")], sys.argv[3:]), indent=1))
    elif cmd == "hecha":
        h = _j(HECHAS, {}); h[sys.argv[2]] = {"campana": sys.argv[3], "fecha": dt.datetime.now(AR).date().isoformat()}
        with open(HECHAS, "w", encoding="utf-8") as f: json.dump(h, f, ensure_ascii=False, indent=1)
        print("ok")
