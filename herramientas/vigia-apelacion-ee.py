# Vigia PROPIO del lanzamiento Estonia (sigue vivo). Pasadas 72 h lo cubre vigia-rechazos.py (Franco 2026-12-05).
"""Vigia de la apelacion de los ads 1 y 5 del clon S/O Estonia (orden Franco 2026-12-04).
Cada corrida: lee el estado en Meta (API oficial). Aprobados -> Telegram y borra la tarea.
Rechazados de nuevo -> lanza el trabajador que rehace los 2 anuncios (autor tapado) y Telegram.
Sin respuesta -> se reprograma en 10 h.
"""
import json, os, subprocess, sys, urllib.request, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
import meta_ads, telegram

ADS = {"ads 1": "<ID>", "ads 5": "<ID>"}
APELACION = dt.datetime(2026, 12, 4, 11, 0, tzinfo=dt.timezone.utc)  # 08:00 AR
TAREA = "Cerebro-Apelacion-EE"
CARPETA = r"~\cerebro\_staging\oferta-sabiduria-oculta-ee"
ESTADO = os.path.join(CARPETA, "estado.md")
APROBADO = {"ACTIVE", "CAMPAIGN_PAUSED", "ADSET_PAUSED", "PAUSED", "WITH_ISSUES"}


def leer(ad):
    url = (f"https://graph.facebook.com/v21.0/{ad}?fields=effective_status,updated_time,ad_review_feedback"
           f"&access_token={meta_ads._token()}")
    return json.load(urllib.request.urlopen(url, timeout=60))


def anotar(t):
    with open(ESTADO, "a", encoding="utf-8") as f:
        f.write(f"\nVIGIA-APELACION-EE {dt.datetime.now():%Y-%m-%d %H:%M}: {t}\n")


def reprogramar():
    cuando = dt.datetime.now() + dt.timedelta(hours=10)
    subprocess.run(["schtasks", "/Create", "/F", "/TN", TAREA, "/SC", "ONCE",
                    "/SD", cuando.strftime("%d/%m/%Y"), "/ST", cuando.strftime("%H:%M"),
                    "/TR", f'"{sys.executable}" "{os.path.abspath(__file__)}"'], check=True)
    return cuando


def borrar_tarea():
    subprocess.run(["schtasks", "/Delete", "/F", "/TN", TAREA])


def main():
    res = {n: leer(a) for n, a in ADS.items()}
    est = {n: r.get("effective_status") for n, r in res.items()}
    tocado = all(dt.datetime.strptime(r["updated_time"], "%Y-%m-%dT%H:%M:%S%z") > APELACION for r in res.values())
    link = "<URL><ID>&selected_campaign_ids=<ID>"
    if all(s in APROBADO for s in est.values()):
        anotar(f"APROBADOS {est}")
        telegram.enviar(f"✅ Estonia (Sabiduria Oculta): Meta APROBO la apelacion de los anuncios 1 y 5. Quedan los 4 anuncios en marcha.\n{link}")
        borrar_tarea()
        return
    if "DISAPPROVED" in est.values() and tocado:
        anotar(f"RECHAZADOS OTRA VEZ {est} -> lanzo trabajador rehacer")
        p = subprocess.run(["powershell", "-NoProfile", "-File", r"~\herramientas\lanzar-trabajador.ps1",
                            "-Carpeta", CARPETA, "-Pedido", os.path.join(CARPETA, "pedido-rehacer-ads.md")],
                           capture_output=True, text=True)
        anotar("trabajador: " + (p.stdout or p.stderr).strip()[:300])
        telegram.enviar("❌ Estonia (Sabiduria Oculta): Meta rechazo otra vez los anuncios 1 y 5. Ya estoy rehaciendo los 2 videos (autor del libro tapado abajo) y los subo solo. Te aviso cuando Meta los apruebe o no.")
        borrar_tarea()
        return
    c = reprogramar()
    anotar(f"SIN RESPUESTA {est}; proxima {c:%d/%m %H:%M}")


if __name__ == "__main__":
    main()
