"""TOPE 10 CAMPANAS NUEVAS POR DIA EN TESTEOS GLOBAL (Franco 2026-12-18; reemplaza el TOPE 10 CP CEREBRO / CP2 del 2026-12-12).
CP CEREBRO y CP CEREBRO 2 quedaron deshabilitadas por Meta: ya no hay cuenta de desborde.
  - oferta nueva / modelada / clon en testeo -> TESTEOS GLOBAL act_<CUENTA_META>, max 10 por dia de inicio.
    La 11 NO va a otra cuenta: imprime "LLENO ..." (exit 3) y la oferta espera al dia siguiente.
  - Sabiduria Oculta (carpeta o nombre con s-o / sabiduria-oculta) -> ESCALA GLOBAL S/O act_<CUENTA_META> (sin tope).
  - escala / replica / idioma / renovacion / bidcap (carpeta oferta-replica-*, *-idioma-*, *renovacion*, *bidcap*)
    -> ESCALA Winners act_<CUENTA_META> (no cuentan para el tope).
Uso: py -3 cuenta-del-dia.py YYYY-MM-DD [--reservar <carpeta>]
  Cuenta campanas de TESTEOS GLOBAL con start_time ese dia (Graph API, token de meta_ads._token())
  + reservas de la cola para ese dia. Imprime la cuenta que toca (act_...).
  --reservar anota la carpeta para que dos lanzamientos simultaneos no tomen el mismo lugar.
Fuente: ~/cerebro/02-notas/ficha-regla-anuncios-meta.md; cuentas en cuentas_meta.py."""
import os, sys, json, urllib.request, urllib.parse
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import cuentas_meta as cm
TEST, WIN, SO = cm.TESTEOS[4:], cm.WINNERS[4:], cm.ESCALA_SO[4:]
TOPE = cm.TOPE_TESTEOS_DIA
RES = os.path.join(AQUI, "cola-reservas.json")

def _tok():
    tok = os.environ.get("META_TOKEN", "")
    if tok:
        return tok
    try:
        import meta_ads as m
        return m._token()
    except BaseException:
        return ""

def campanas_test(fecha):
    tok = _tok()
    if not tok:
        return None
    n, url = 0, f"https://graph.facebook.com/v21.0/act_{TEST}/campaigns?" + urllib.parse.urlencode(
        {"fields": "start_time,name", "limit": 200, "access_token": tok,
         "filtering": json.dumps([{"field": "effective_status", "operator": "IN",
                                   "value": ["ACTIVE", "PAUSED", "IN_PROCESS", "WITH_ISSUES"]}])})
    while url:
        d = json.load(urllib.request.urlopen(url, timeout=60))
        n += sum(1 for c in d.get("data", []) if str(c.get("start_time", "")).startswith(fecha)
                 and not cm.es_so(c.get("name")))
        url = d.get("paging", {}).get("next")
    return n

def clave(car):
    """Clave normalizada: lo que va despues de _staging/ (o el basename), barras /."""
    c = car.replace("\\", "/").rstrip("/")
    if "_staging/" in c:
        return c.split("_staging/", 1)[1]
    return c.rsplit("/", 1)[-1] if ":" in c or c.startswith("/") else c

def normalizar(res):
    for f, dia in res.items():
        nuevo = {}
        for k, v in dia.items():
            nuevo.setdefault(clave(k), v)
        res[f] = nuevo
    return res

def tipo_de(car):
    c = car.lower()
    if "s-o" in c.split("/")[-1].split("-oferta")[0] or "sabiduria-oculta" in c or c.endswith("-so") or "-so-" in c:
        return "so"
    if c.startswith("oferta-replica-") or "idioma" in c or "renovacion" in c or "bidcap" in c or "escala" in c:
        return "escala"
    # CLON = escala (Franco 2026-12-18): una oferta que ya corre en otro mercado y se clona/replica/escala
    # va a ESCALA Winners con el mismo pixel; TESTEOS GLOBAL = solo el testeo inicial (1, max 2 paises).
    base = os.path.join(os.path.expanduser("~/cerebro/_staging"), car)
    ped = os.path.join(base, "pedido-trabajador.md")
    ped_clon = os.path.exists(ped) and any(w in open(ped, encoding="utf-8", errors="ignore").read(4000).lower() for w in ("clonar-oferta", "clona ", "replica"))
    if "clon" in c or ped_clon or any(os.path.exists(os.path.join(base, f)) for f in ("manifiesto-origen.md", "veredicto-clon.md")):
        return "escala"
    return "testeo"

def main():
    fecha = sys.argv[1]
    car = clave(sys.argv[sys.argv.index("--reservar") + 1]) if "--reservar" in sys.argv else ""
    res = normalizar(json.load(open(RES, encoding="utf-8")) if os.path.exists(RES) else {})
    dia = res.setdefault(fecha, {})
    t = tipo_de(car) if car else "testeo"
    if t != "testeo":   # S/O y escalas no cuentan para el tope de 10
        cuenta = SO if t == "so" else WIN
        if car:
            dia[car] = ("so:" if t == "so" else "replica:") + cuenta
            json.dump(res, open(RES, "w", encoding="utf-8"), indent=1)
        print("act_" + cuenta); return
    if car and car in dia and dia[car] == TEST:
        cuenta = TEST
    else:
        en_meta = campanas_test(fecha)
        if en_meta is None:
            print("ERROR: falta token de Meta"); sys.exit(2)
        ocupadas = max(en_meta, sum(1 for v in dia.values() if v == TEST))
        if ocupadas >= TOPE:
            print(f"LLENO: TESTEOS GLOBAL ya tiene {ocupadas} campanas nuevas con inicio {fecha} (tope {TOPE}, Franco 2026-12-18). "
                  f"Va al dia siguiente; nunca a otra cuenta.")
            sys.exit(3)
        cuenta = TEST
        if car:
            dia[car] = cuenta
            json.dump(res, open(RES, "w", encoding="utf-8"), indent=1)
    print("act_" + cuenta)

if __name__ == "__main__":
    main()
