"""Activa Japon Tablas y Bocados (CP CEREBRO 2) el 2026-12-11 00:00 AR: campana ACTIVE (conjunto y anuncios ya ACTIVE), relee y loguea.
--simular: solo lee. Token: META_TOKEN del entorno (nunca se imprime)."""
import os, sys, json, datetime, urllib.request, urllib.parse
V="v26.0"; CUENTA="<ID>"; CAMP="<ID>"; ADSET="<ID>"
ADS=["<ID>","<ID>","<ID>"]
LOG=r"~\herramientas\logs\activar-tablas-jp-1112.log"; SIM="--simular" in sys.argv; TOK=os.environ.get("META_TOKEN","")
def log(s):
    s=f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {'[SIM] ' if SIM else ''}{s}"; print(s)
    open(LOG,"a",encoding="utf-8").write(s+"\n")
def g(path,params=None,post=False):
    p=dict(params or {}); p["access_token"]=TOK; d=urllib.parse.urlencode(p).encode(); u=f"https://graph.facebook.com/{V}/{path}"
    req=urllib.request.Request(u,data=d) if post else urllib.request.Request(u+"?"+d.decode())
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: return {"error":json.loads(e.read()).get("error",{})}
        except Exception: return {"error":{"message":str(e)}}
def main():
    if not TOK: log("ERROR: falta META_TOKEN"); return 2
    for oid in [CAMP,ADSET]+ADS:
        r=g(oid,{"fields":"account_id,status,effective_status"})
        log(f"{oid} cuenta={r.get('account_id')} status={r.get('status')} eff={r.get('effective_status')} {r.get('error','')}")
        if str(r.get("account_id"))!=CUENTA: log("BLOQUEO cuenta"); return 3
    if SIM: return 0
    for oid in [CAMP,ADSET]+ADS:
        r=g(oid,{"status":"ACTIVE"},post=True); log(f"ACTIVE {oid}: {r}")
    for oid in [CAMP,ADSET]+ADS:
        r=g(oid,{"fields":"status,effective_status"}); log(f"RELEIDO {oid} {r.get('status')} {r.get('effective_status')}")
    return 0
sys.exit(main())
