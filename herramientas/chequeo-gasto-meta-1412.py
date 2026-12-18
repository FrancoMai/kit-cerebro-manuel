"""Franco 2026-12-14: 16:00 mira si Meta ya muestra el gasto real (CP CEREBRO y CP CEREBRO 2). Si SI: corre luca_bot SIN --vivo (solo dice que haria, no toca nada) y manda el reporte por Telegram. Si NO: no corre el bot y avisa."""
import os,json,urllib.request,urllib.parse,subprocess
T=os.environ.get("META_TOKEN") or subprocess.run(["powershell","-NoProfile","-c","[Environment]::GetEnvironmentVariable('META_TOKEN','User')"],capture_output=True,text=True).stdout.strip()
def g(p,**q):
    q["access_token"]=T
    return json.load(urllib.request.urlopen("https://graph.facebook.com/v21.0/"+p+"?"+urllib.parse.urlencode(q)))
L=["Chequeo gasto Meta 14/12 16:00 (fuente: API Meta, insights hoy)"]
for a,n in [("<ID>","CP CEREBRO"),("<ID>","CP CEREBRO 2")]:
    try:
        r=g("act_"+a+"/insights",date_preset="today",breakdowns="hourly_stats_aggregated_by_advertiser_time_zone",fields="spend")["data"]
        tot=sum(float(x["spend"]) for x in r); tarde=sum(float(x["spend"]) for x in r if int(x["hourly_stats_aggregated_by_advertiser_time_zone"][:2])>=2)
        L.append(f"{n}: {tot:.2f} USD hoy; desde las 02:00 {tarde:.2f} USD -> {'RECUPERADO' if tarde>5 else 'SIGUE SIN GASTAR'}")
    except Exception as e: L.append(f"{n}: error leyendo ({e})")
msg="\n".join(L); print(msg)
open(r"~\herramientas\logs\chequeo-gasto-meta-1412.log","w",encoding="utf-8").write(msg)
ok=all("RECUPERADO" in x for x in L[1:])
H=r"~\herramientas"
if ok:
    for extra,rep in [([],"bot-luca-ultimo.md"),(["--cuenta","act_<CUENTA_META>"],"bot-luca-ultimo-<ID>.md")]:
        subprocess.run(["py","-3",H+r"\luca_bot.py"]+extra,capture_output=True)
        try: msg+="\n\n--- BOT LUCA SOLO REPORTE (no toco nada) "+rep+" ---\n"+open(os.path.join(H,"logs",rep),encoding="utf-8").read()[:3500]
        except Exception as e: msg+=f"\n\nno pude leer {rep}: {e}"
else:
    msg+="\n\nMeta todavia no muestra el gasto real: NO corri el bot de Luca."
env=dict(os.environ,TELEGRAM_URGENTE="1")
subprocess.run(["py","-3",H+r"\enviar-telegram-archivo.py","--texto",msg],env=env)
