"""Vigia de TODOS los anuncios rechazados (Franco, 2026-12-05). Tarea Cerebro-Vigia-Rechazos, cada 15 min (Franco 2026-12-10).
Cuentas (Franco 2026-12-18): TESTEOS GLOBAL, ESCALA Winners y ESCALA GLOBAL S/O (CP CEREBRO y CP2 deshabilitadas). Solo lee Meta por API oficial; lo que cambia lo hace un trabajador (lanzar-trabajador.ps1).
Campanas de menos de 6 h NO se tocan (Franco 2026-12-10; antes 72 h): las cuida el meta-vigia de su lanzamiento (Franco 2026-12-05).
Por cada anuncio DISAPPROVED:
  - nunca apelado            -> trabajador APELA por Claude in Chrome (Inicio de ayuda > Solicitar revision), solo 09-21 AR.
  - apelado y Meta lo volvio a rechazar (updated_time posterior a la apelacion + 2 h)
                             -> trabajador REHACE el video tapando el nombre del autor abajo (ocr-difuminar-video.py),
                                anuncio nuevo en el mismo conjunto; el rechazado pasa a DELETED SOLO cuando el reemplazo ya esta creado
                                (Franco 2026-12-11: nunca dejar la campana con menos anuncios). 1 sola apelacion por anuncio.
  - apelado, sin respuesta   -> espera.
Aprobado tras apelar -> Telegram. Registro: cerebro/_staging/vigia-rechazos/registro.json
"""
import json, os, subprocess, sys, urllib.request, urllib.parse, datetime as dt
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import meta_ads, telegram

CUENTAS = {"<ID>": "TESTEOS GLOBAL", "<ID>": "ESCALA Winners", "<ID>": "ESCALA GLOBAL S/O"}   # Franco 2026-12-18
BASE = r"~\cerebro\_staging\vigia-rechazos"
REG = os.path.join(BASE, "registro.json")
AR = dt.timezone(dt.timedelta(hours=-3))
# Apelaciones ya hechas antes de crear este vigia
SEMILLA = {
    "<ID>": "2026-12-04T08:00:00-03:00",  # ads 1 Estonia
    "<ID>": "2026-12-04T08:00:00-03:00",  # ads 5 Estonia
    "<ID>": "2026-12-05T17:43:00-03:00",  # PS - ads 1 RO
    "<ID>": "2026-12-05T17:43:00-03:00",  # POV2 ads 3 grecia
}


def graph(ruta, **p):
    p["access_token"] = meta_ads._token()
    return json.load(urllib.request.urlopen(f"https://graph.facebook.com/v23.0/{ruta}?{urllib.parse.urlencode(p)}", timeout=60))


def cargar():
    if os.path.exists(REG):
        return json.load(open(REG, encoding="utf-8"))
    return {a: {"apelado": t, "fase": "apelado"} for a, t in SEMILLA.items()}


def guardar(r):
    os.makedirs(BASE, exist_ok=True)
    json.dump(r, open(REG, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def lanzar(tipo, ads, ahora):
    # Franco 2026-12-11 (auditor PASA): releer estado justo antes de abrir Chrome; DELETED/ARCHIVED/error = no se apela.
    vivos = []
    for a in ads:
        try:
            if graph(a["id"], fields="effective_status").get("effective_status") in ("DISAPPROVED", "WITH_ISSUES"):
                vivos.append(a)
        except Exception:
            pass
    ads = vivos
    if not ads:
        return "sin anuncios rechazados vivos: no se lanza"
    carpeta = os.path.join(BASE, f"{tipo}-{ahora:%Y-%m-%d-%H%M}")
    os.makedirs(carpeta, exist_ok=True)
    lista = "\n".join(f"- {a['nombre']} | id {a['id']} | cuenta {a['cuenta']} ({CUENTAS[a['cuenta']]}) | campana {a['campana']} ({a['campana_id']}) | conjunto {a['conjunto_id']} | creativo {a['creativo']} | motivo: {a['motivo']}" for a in ads)
    # Franco 2026-12-12 (auditor PASA): video_id de los rechazados = PROHIBIDO reusarlos en el reemplazo.
    prohibidos = set()
    for a in ads:
        try:
            c = graph(a["creativo"], fields="video_id,object_story_spec")
            v = c.get("video_id") or ((c.get("object_story_spec") or {}).get("video_data") or {}).get("video_id")
            if v:
                prohibidos.add(str(v))
        except Exception:
            pass
    if prohibidos:
        lista += "\n\nvideo_id RECHAZADOS (PROHIBIDO usarlos en el reemplazo; antes de crear, comparar el video_id nuevo contra esta lista y frenar si coincide): " + ", ".join(sorted(prohibidos))
    comun = ("Lee CLAUDE.md (SEGURIDAD META, regla 65 y su HORA DEL CAMBIO, 20, 60) y HOT.md. Orden de Franco 2026-12-05, ya aprobada: no preguntes nada. "
             f"Carpeta FIJA: {carpeta}. Al terminar escribi 'VEREDICTO-FINAL: <resultado>' en {carpeta}\\estado.md y manda Telegram simple con "
             "`py -3 ~\\herramientas\\telegram.py \"<mensaje>\"` (que anuncios, que hiciste, link del administrador). Una linea al diario de hoy (fecha con hoy.py).\n\nAnuncios:\n" + lista + "\n\n")
    if tipo == "apelar":
        pedido = comun + ("APELAR (primera y unica apelacion): Claude in Chrome en Chrome, nunca script ni el Chrome de trabajo. "
                          "Inicio de ayuda para empresas > cuenta publicitaria > Tus anuncios rechazados > Disponibles para revision: marcar SOLO estos anuncios > Solicitar revision > Enviar. "
                          "Recargar y verificar que pasaron a 'En revision'. Pocas acciones, ritmo humano. Si alguno no aparece disponible para revision, anotarlo en estado.md (el vigia lo trata como apelado). Interstitial o timeout de Chrome NO es apelado: cerrar pestana y reintentar la proxima vuelta (ficha-detalle-anuncios-meta 2026-12-15). PASO 0: antes de abrir Chrome releer effective_status por API; DELETED/ARCHIVED = anotar 'borrado, no se apela' y no tocarlo.")
    else:
        pedido = comun + ("Meta los RECHAZO OTRA VEZ despues de apelar. REHACER cada uno tapando el NOMBRE DEL AUTOR abajo en la portada del video (y donde aparezca), igual que Hungria y Estonia: "
                          "procedimiento en 02-notas/ingenieria-inversa-rechazos-hungria-difuminar-autor-2026-11-30.md (ocr-difuminar-video.py; video sin 'source' por API = identificar el mp4 local comparando miniaturas; "
                          "subida via ADS_POST de pagina + object_story_id si meta_ads.py no alcanza). Compuerta OCR cada 0,5 s: cero nombres propios. Resto del video identico. "
                          "Anuncio nuevo en el MISMO conjunto, nombre '<nombre> v2', mismo copy con todos los emojis, titulo, CTA, link y url_tags del creativo original; sin Multianunciante/Secuencia/Lo mas destacado. "
                          "Si la campana tiene otros anuncios activos: el nuevo nace en PAUSA y el cambio (activar nuevo, DELETED el rechazado) se hace 00:00 AR (regla 65); si no, activar ya y DELETED el rechazado. "
                          "REGLA DURA (Franco 2026-12-11): un rechazado NUNCA se resuelve borrandolo; se BORRA SOLO cuando su reemplazo ya esta creado, y la campana termina con la MISMA cantidad de anuncios que tenia. Si el video no se puede rehacer: otro video aprobado del mismo angulo en ese idioma, o el de otro mercado de la misma oferta con voz/subtitulos del idioma. "
                          "El reemplazo NUNCA reusa el video/creativo rechazado (ni en otro mercado; compara video_id contra los rechazados antes de crear): cambia lo que Meta objeto o usa otro aprobado, el mismo dia. Resuelto = reemplazo aprobado en vivo; antes, en revision. "
                          "0 borradores en la cuenta. meta-auditor APROBAR y meta-vigia hasta que quede activo. Solo API oficial, nunca navegador en Facebook.")
    p = os.path.join(carpeta, "pedido.md")
    open(p, "w", encoding="utf-8").write(pedido)
    env = dict(os.environ, CEREBRO_DUENO="vigia-rechazos")  # identidad propia para el candado (Franco 2026-12-10)
    subprocess.run(["py", "-3", os.path.join(H, "candado-oferta.py"), "tomar", carpeta, "--chat", "vigia-rechazos",
                    "--link", f"vigia-rechazos {tipo}"], capture_output=True, text=True, env=env)
    r = subprocess.run(["powershell", "-NoProfile", "-File", os.path.join(H, "lanzar-trabajador.ps1"), "-Carpeta", carpeta, "-Pedido", p],
                       capture_output=True, text=True, env=env)
    return (r.stdout or r.stderr).strip()[-300:]


def main():
    ahora = dt.datetime.now(AR)
    reg = cargar()
    rechazados = {}
    for cta in CUENTAS:
        d = graph(f"act_{cta}/ads", fields="id,name,status,updated_time,adset_id,adset{status},campaign{id,name,created_time,status},creative{id},ad_review_feedback",
                  filtering=json.dumps([{"field": "effective_status", "operator": "IN", "value": ["DISAPPROVED", "WITH_ISSUES"]}]), limit=200)
        for a in d.get("data", []):
            # Franco 2026-12-14: solo se reemplaza un rechazado PRENDIDO (anuncio, conjunto y campana en ACTIVE).
            # Rechazado apagado (o en campana/conjunto apagado) no importa: no se apela ni se rehace.
            if a.get("status") != "ACTIVE" or a.get("adset", {}).get("status") != "ACTIVE" or a["campaign"].get("status") != "ACTIVE":
                continue
            # Campana de menos de 72 h = lanzamiento: la cuida su propio meta-vigia de la oferta. No se pisa.
            if ahora - dt.datetime.strptime(a["campaign"]["created_time"], "%Y-%m-%dT%H:%M:%S%z") < dt.timedelta(hours=6):  # Franco 2026-12-10: gracia 6 h al meta-vigia del chat; despues lo toma este vigia
                continue
            fb = a.get("ad_review_feedback", {}).get("global", {})
            rechazados[a["id"]] = {"id": a["id"], "nombre": a["name"], "cuenta": cta, "campana": a["campaign"]["name"],
                                   "campana_id": a["campaign"]["id"], "conjunto_id": a["adset_id"], "creativo": a["creative"]["id"],
                                   "motivo": ", ".join(fb.keys()) or "sin detalle", "upd": a["updated_time"]}
    # Aprobados tras apelar
    for aid, e in reg.items():
        if e["fase"] == "apelado" and aid not in rechazados:
            try:
                st = graph(aid, fields="name,effective_status")
            except Exception:
                st = {"effective_status": "BORRADO"}
            if st.get("effective_status") not in ("DELETED", "ARCHIVED", "BORRADO"):
                telegram.enviar(f"✅ Meta APROBO la apelacion de '{st.get('name', aid)}'. Vuelve a correr.")
            e["fase"] = "resuelto"
    apelar, rehacer = [], []
    for aid, a in rechazados.items():
        e = reg.get(aid)
        if not e:
            apelar.append(a)
        elif e["fase"] in ("resuelto", "rehecho") and dt.datetime.strptime(a["upd"], "%Y-%m-%dT%H:%M:%S%z") > dt.datetime.fromisoformat(e["apelado"]) + dt.timedelta(hours=2):
            rehacer.append(a)  # sigue rechazado y ya se uso su unica apelacion (Franco 2026-12-10)
        elif e["fase"] == "apelado":
            ap = dt.datetime.fromisoformat(e["apelado"])
            if dt.datetime.strptime(a["upd"], "%Y-%m-%dT%H:%M:%S%z") > ap + dt.timedelta(hours=2):
                rehacer.append(a)
    if apelar and 9 <= ahora.hour < 21:  # SEGURIDAD META: Claude in Chrome nunca de noche
        out = lanzar("apelar", apelar, ahora)
        for a in (apelar if not out.startswith(("NO ES", "FALTA")) else []):
            reg[a["id"]] = {"apelado": ahora.isoformat(), "fase": "apelado", "nombre": a["nombre"]}
        print("APELAR", [a["nombre"] for a in apelar], out)
    if rehacer:
        out = lanzar("rehacer", rehacer, ahora)
        for a in (rehacer if not out.startswith(("NO ES", "FALTA")) else []):
            reg[a["id"]]["fase"] = "rehaciendo"
        telegram.enviar("❌ Meta volvio a rechazar despues de apelar: " + ", ".join(a["nombre"] for a in rehacer) +
                        ". Ya los estoy rehaciendo con el nombre del autor tapado abajo. Te aviso cuando queden activos.")
        print("REHACER", [a["nombre"] for a in rehacer], out)
    guardar(reg)
    print(f"{ahora:%Y-%m-%d %H:%M} rechazados={len(rechazados)} apelar={len(apelar)} rehacer={len(rehacer)}")


if __name__ == "__main__":
    main()
