"""Activa Japon La Mente Estoica (CP CEREBRO) el 2026-12-10 00:00 AR.
--simular: solo lee y lista. Sin flag: ACTIVE campana, conjunto y 3 anuncios, relee y loguea.
Token: META_TOKEN del entorno (nunca se imprime)."""
import os, sys, json, time, datetime, urllib.request, urllib.parse

V = "v26.0"
CUENTA = "act_<CUENTA_META>"
PIXEL = "<ID>"
CAMP = "<ID>"
ADSET = "<ID>"
ADS = ["<ID>", "<ID>", "<ID>"]
LOG = r"~\herramientas\logs\activar-mente-estoica-1012.log"
SIM = "--simular" in sys.argv
TOK = os.environ.get("META_TOKEN", "")
lineas = []


def log(s):
    s = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {'[SIM] ' if SIM else ''}{s}"
    print(s); lineas.append(s)


def g(path, params=None, post=False):
    p = dict(params or {}); p["access_token"] = TOK
    url = f"https://graph.facebook.com/{V}/{path}"
    data = urllib.parse.urlencode(p).encode()
    req = urllib.request.Request(url, data=data) if post else urllib.request.Request(url + "?" + data.decode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            return {"error": json.loads(e.read()).get("error", {})}
        except Exception:
            return {"error": {"message": str(e)}}


def main():
    if not TOK:
        log("ERROR: falta META_TOKEN"); return 2
    ok = True
    # 1. cuenta
    for oid in [CAMP, ADSET] + ADS:
        r = g(oid, {"fields": "account_id,status,effective_status,name"})
        acc = "act_" + str(r.get("account_id", ""))
        log(f"{oid} cuenta={acc} status={r.get('status')} eff={r.get('effective_status')} {r.get('error','')}")
        if acc != CUENTA:
            log(f"BLOQUEO: {oid} no es de {CUENTA}"); ok = False
    if not ok:
        log("NO SE ACTIVA (cuenta no coincide)"); return 3
    # 2. CAPI: eventos de servidor del pixel ultimas 24-72 h
    r = g(f"{PIXEL}/stats", {"aggregation": "event_source", "start_time": int(time.time()) - 3 * 86400})
    srv = 0
    if "error" in r:
        log(f"CAPI NO VERIFICABLE por API ({r['error'].get('message','')[:120]}); se activa igual")
    else:
        for b in r.get("data", []):
            for d in b.get("data", []):
                if str(d.get("value", "")).upper() == "SERVER":
                    srv += int(d.get("count", 0))
        log(f"CAPI pixel {PIXEL}: eventos SERVER ultimos 3 dias = {srv}" + ("" if srv else " (0: sin trafico aun o CAPI sin eventos; se activa igual)"))
    # 3. activar
    orden = [CAMP, ADSET] + ADS
    for oid in orden:
        if SIM:
            log(f"HARIA: POST {oid} status=ACTIVE")
        else:
            r = g(oid, {"status": "ACTIVE"}, post=True)
            log(f"POST {oid} ACTIVE -> {r}")
    if not SIM:
        time.sleep(5)
        for oid in orden:
            r = g(oid, {"fields": "status,effective_status"})
            log(f"RELEIDO {oid} status={r.get('status')} eff={r.get('effective_status')}")
    return 0


if __name__ == "__main__":
    rc = main()
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    sys.exit(rc)
