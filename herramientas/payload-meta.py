"""payload-meta.py - genera los JSON EXACTOS para armar una campana en Meta (1-1-N).

Uso:
  py -3 payload-meta.py --oferta oferta-pressione-alta-it --tz-offset +0100 [--pixel N] [--url URL]
        [--pais IT] [--presupuesto 15] [--nombre "..."] [--anuncios 3] [--fecha AAAA-MM-DD]
  py -3 payload-meta.py verificar <creativos.json>
        (salida de ads_get_creatives fields=["advantage_plus_creative_enhancements"] guardada a archivo)
        ROJO (exit 1) si inline_comment != OPT_IN (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05; standard_enhancements tolerada) o si CUALQUIER otra mejora != OPT_OUT
        (Franco 2026-11-30: mejora IA extra prendida = error repetido).

Lee _staging/<oferta>/ficha-maestra.md y estado.md (nombre, url landing, pixel, pais, presupuesto);
lo que falte va por argumento. El armador COPIA estos JSON literal: prohibido escribir el payload a mano.
Reglas fijas: start_time = manana T00:00:00<offset> (el numero 00:00 siempre); mejoras IA en el AD
(advantage_plus_creative_defaults OFF + features inline_comment); SIN degrees_of_freedom_spec,
SIN asset_feed_spec. Fuente de los demas campos: 02-notas/payload-dorado-anuncio-meta.md.
"""
import argparse, datetime, json, re, sys
from pathlib import Path
from zoneinfo import ZoneInfo

CEREBRO = Path(r"~\cerebro")
CUENTA = "act_<CUENTA_META>"  # Franco 2026-12-18: TESTEOS GLOBAL (escalas: ESCALA Winners act_<CUENTA_META>; S/O: ESCALA GLOBAL S/O act_<CUENTA_META>)
CUENTAS_NUEVAS = ["act_<CUENTA_META>", "act_<CUENTA_META>", "act_<CUENTA_META>"]
UTM = ("utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}"
       "&utm_content={{ad.name}}&utm_id={{ad.id}}")
PAISES = {"italia": "IT", "polonia": "PL", "portugal": "PT", "francia": "FR", "espana": "ES", "alemania": "DE",
          "rumania": "RO", "grecia": "GR", "hungria": "HU", "chequia": "CZ", "eslovaquia": "SK", "bulgaria": "BG",
          "croacia": "HR", "brasil": "BR", "mexico": "MX", "argentina": "AR", "estados unidos": "US"}


def leer(p):
    return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""


def detectar(carpeta):
    txt = leer(carpeta / "ficha-maestra.md") + "\n" + leer(carpeta / "estado.md") + "\n" + leer(carpeta / "meta-progreso.md")
    d = {}
    m = re.search(r"^nombre:\s*(.+)$", txt, re.M)
    if m: d["nombre"] = m.group(1).strip()
    m = re.search(r"pixel[^0-9\n]{0,15}(\d{12,17})", txt, re.I)
    if m: d["pixel"] = m.group(1)
    m = re.search(r"<URL>]+\.impultienda\.ar[^\s;,)|]*", txt, re.I)
    if m: d["url"] = m.group(0).rstrip("/.")
    m = re.search(r"^# FICHA MAESTRA.*?—\s*([A-Za-z ]+)/", txt, re.M)
    if m and m.group(1).strip().lower() in PAISES: d["pais"] = PAISES[m.group(1).strip().lower()]
    m = re.search(r"presupuesto[^0-9\n]{0,20}(\d+(?:[.,]\d+)?)\s*USD", txt, re.I)
    if m: d["presupuesto"] = float(m.group(1).replace(",", "."))
    return d


PERMITIDAS = ("inline_comment", "enhance_cta")  # Franco 2026-12-10 (app publica, medido): via DE CERO (object_story_spec), nunca object_story_id; receta inline_comment + enhance_cta OPT_IN, resto OPT_OUT; standard_enhancements la prende Meta sola = TOLERADA
TOLERADAS = ("standard_enhancements",)


def _enh(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "advantage_plus_creative_enhancements" and isinstance(v, dict):
                out.append((o.get("id") or "?", v, "enh"))
            elif k == "degrees_of_freedom_spec" and isinstance(v, dict):
                # 2026-12-02: Meta lo devuelve como creative_features_SPEC; antes solo se miraba
                # creative_features y por eso site_extensions/carousel_to_video pasaban sin ver.
                cf = v.get("creative_features_spec") or v.get("creative_features")
                if isinstance(cf, dict):
                    out.append((o.get("id") or "?", cf, "dof"))
            elif k == "contextual_multi_ads":
                out.append((o.get("id") or "?", v, "multi"))
            elif k == "format_transformation_spec":
                out.append((o.get("id") or "?", v, "fts"))
            elif k == "creative_sourcing_spec":
                out.append((o.get("id") or "?", v, "dss"))
            elif k == "asset_feed_spec":
                out.append((o.get("id") or "?", v, "afs"))
            else:
                _enh(v, out)
    elif isinstance(o, list):
        for x in o:
            _enh(x, out)


def verificar(ruta):
    """Compuerta mecanica de mejoras IA. Falla cerrado: sin datos = ROJO."""
    try:
        data = json.loads(Path(ruta).read_text(encoding="utf-8"))
    except Exception as e:
        print(f"ROJO: no se pudo leer {ruta}: {e}")
        return 1
    hall = []
    _enh(data, hall)
    if not any(t == "dof" for _, _, t in hall):
        # Meta omite el campo si no hay nada prendido ahi; igual hay que pedirlo en fields.
        print("AVISO: sin degrees_of_freedom_spec en el archivo (confirmar que se pidio en fields; ausente = nada prendido ahi)")
    if not hall:
        print("ROJO: el archivo no trae advantage_plus_creative_enhancements ni degrees_of_freedom_spec (pedir ambos campos)")
        return 1
    rojos = []
    ids_multi = {c for c, _, t in hall if t == "multi"}
    ids_dss = {c for c, _, t in hall if t == "dss"}
    ids_fts = {c for c, _, t in hall if t == "fts"}
    for cid in {c for c, _, t in hall if t not in ("multi", "dss", "fts", "afs")} - ids_dss:
        rojos.append(f"{cid}: sin creative_sourcing_spec (ausente = LO MAS DESTACADO DEL SITIO y SECUENCIA prendidos; destination_screenshot_spec OPT_OUT)")
    for cid in {c for c, _, t in hall if t not in ("multi", "dss", "fts", "afs")} - ids_multi:
        rojos.append(f"{cid}: sin contextual_multi_ads (ausente = MULTIANUNCIANTE PRENDIDO; pedir el campo y debe ser OPT_OUT)")
    for cid, enh, tipo in hall:
        if tipo == "afs":
            if (enh or {}).get("onsite_destinations"):
                rojos.append(f"{cid}: asset_feed_spec.onsite_destinations = TIENDA / LO MAS DESTACADO / COLECCION prendidos (Franco 2026-12-04, visto en la UI)")
            continue
        if tipo == "fts":
            fm = {x.get("format"): x.get("data_source") for x in (enh or [])}
            for k in ("carousel", "sa_collection", "video_slideshow"):
                if k in fm and fm.get(k) != ["none"]:
                    rojos.append(f"{cid}: format_transformation_spec {k}={fm.get(k)} (debe ['none'])")
            continue
        if tipo == "dss":
            if ((enh or {}).get("destination_screenshot_spec") or {}).get("enroll_status") != "OPT_OUT":
                rojos.append(f"{cid}: creative_sourcing_spec={enh} (destino destacado/secuencia: OPT_OUT)")
            continue
        if tipo == "multi":
            if (enh or {}).get("enroll_status") != "OPT_OUT":
                rojos.append(f"{cid}: contextual_multi_ads={enh} (PROHIBIDO multianunciante: OPT_OUT)")
            continue
        if tipo == "dof":
            for k, v in enh.items():
                st = v.get("enroll_status") if isinstance(v, dict) else v
                if k not in PERMITIDAS + TOLERADAS and st == "OPT_IN":
                    rojos.append(f"{cid}: degrees_of_freedom_spec.creative_features.{k}=OPT_IN (debe OPT_OUT)")
            continue
        for k in PERMITIDAS:
            st = (enh.get(k) or {}).get("enroll_status") if isinstance(enh.get(k), dict) else enh.get(k)
            if st != "OPT_IN":
                rojos.append(f"{cid}: {k}={st} (debe OPT_IN)")
        for k, v in enh.items():
            if k in PERMITIDAS + TOLERADAS:
                continue
            st = v.get("enroll_status") if isinstance(v, dict) else v
            if st != "OPT_OUT":
                rojos.append(f"{cid}: {k}={st} (debe OPT_OUT)")
    if rojos:
        print(f"ROJO mejoras IA ({len(rojos)}):")
        for r in rojos:
            print(" -", r)
        return 1
    print(f"VERDE mejoras IA: {len(hall)} creativos, inline_comment + enhance_cta OPT_IN (standard_enhancements tolerada), resto OPT_OUT, sin tienda y sin multianunciante")
    return 0


CAMPOS_CREATIVO = ("creative{id,name,object_story_id,degrees_of_freedom_spec,contextual_multi_ads,"
                   "creative_sourcing_spec,format_transformation_spec,asset_feed_spec}")


def vivo(args):
    """Compuerta EN VIVO (auditoria 2026-12-02): lee de Meta por Graph, sin depender de que alguien
    guarde un JSON a mano. Uso:
      payload-meta.py vivo --campana ID [ID ...]   anuncios de esas campanas
      payload-meta.py vivo --cuenta [--dias 3]       anuncios de las 3 cuentas nuevas creados en los ultimos N dias
    ROJO (exit 1) si algun anuncio trae una mejora IA fuera de inline_comment (standard_enhancements tolerada)
    (multianunciante, secuencia, lo mas destacado del sitio o cualquier mejora NUEVA que Meta invente:
    lista permitida, no lista prohibida). Sin datos = ROJO (falla cerrado)."""
    import os, tempfile, time
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import meta_ads as m
    ap = argparse.ArgumentParser(prog="payload-meta.py vivo")
    ap.add_argument("--campana", nargs="*", default=[])
    ap.add_argument("--cuenta", action="store_true")
    ap.add_argument("--dias", type=int, default=3)
    a = ap.parse_args(args)
    if not a.campana and not a.cuenta:
        print("uso: payload-meta.py vivo --campana ID [ID ...] | --cuenta [--dias N]")
        return 2
    rutas = [f"{c}/ads" for c in a.campana] or [f"{c}/ads" for c in CUENTAS_NUEVAS]
    params = {"fields": "id,name,effective_status,created_time," + CAMPOS_CREATIVO, "limit": 100}
    if a.cuenta and not a.campana:
        desde = int(time.time()) - a.dias * 86400
        params["filtering"] = json.dumps([{"field": "created_time", "operator": "GREATER_THAN", "value": desde},
                                          {"field": "effective_status", "operator": "NOT_IN",
                                           "value": ["DELETED", "ARCHIVED"]}])
    anuncios = []
    for ruta in rutas:
        p = dict(params)
        while True:
            r = m._pedir("GET", ruta, p)
            anuncios += r.get("data", [])
            nxt = ((r.get("paging") or {}).get("cursors") or {}).get("after")
            if not (r.get("paging") or {}).get("next") or not nxt:
                break
            p["after"] = nxt
    vivos = [x for x in anuncios if x.get("effective_status") not in ("DELETED", "ARCHIVED")]
    if not vivos:
        print("SIN ANUNCIOS en el alcance pedido" + (" (ROJO: se pidio una campana y no trae anuncios)" if a.campana else ""))
        return 1 if a.campana else 0
    creativos = []
    for x in vivos:
        c = dict(x.get("creative") or {})
        c["id"] = f"anuncio {x.get('id')} '{x.get('name')}' creativo {c.get('id')}"
        # Meta omite degrees_of_freedom_spec cuando no hay nada prendido: se marca vacio para que cuente como leido
        c.setdefault("degrees_of_freedom_spec", {"creative_features_spec": {}})
        creativos.append(c)
    tmp = Path(tempfile.gettempdir()) / "payload-meta-vivo.json"
    tmp.write_text(json.dumps(creativos, ensure_ascii=False), encoding="utf-8")
    print(f"Leidos en vivo: {len(vivos)} anuncios")
    return verificar(str(tmp))


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "vivo":
        sys.exit(vivo(sys.argv[2:]))
    if len(sys.argv) >= 2 and sys.argv[1] == "verificar":
        if len(sys.argv) < 3:
            sys.exit("uso: payload-meta.py verificar <creativos.json>")
        sys.exit(verificar(sys.argv[2]))
    ap = argparse.ArgumentParser()
    ap.add_argument("--oferta", required=True)
    ap.add_argument("--tz-offset", required=True, help="offset de la CUENTA, ej +0100 (leerlo con ads_get_ad_accounts)")
    ap.add_argument("--pixel"); ap.add_argument("--url"); ap.add_argument("--pais"); ap.add_argument("--nombre")
    ap.add_argument("--presupuesto", type=float, help="USD por dia (default 15)")
    ap.add_argument("--anuncios", type=int, default=3)
    ap.add_argument("--fecha", help="dia de inicio AAAA-MM-DD (default: manana, hora Buenos Aires)")
    a = ap.parse_args()

    if not re.fullmatch(r"[+-]\d{4}", a.tz_offset):
        sys.exit("ERROR: --tz-offset debe ser tipo +0100")
    carpeta = CEREBRO / "_staging" / a.oferta
    if not carpeta.exists():
        sys.exit(f"ERROR: no existe {carpeta}")
    d = detectar(carpeta)
    for k in ("pixel", "url", "pais", "nombre", "presupuesto"):
        v = getattr(a, k)
        if v is not None: d[k] = v
    d.setdefault("presupuesto", 15.0)
    faltan = [k for k in ("pixel", "url", "pais", "nombre") if not d.get(k)]
    if faltan:
        sys.exit("ERROR: faltan datos, pasalos por argumento: " + ", ".join("--" + f for f in faltan))

    dia = a.fecha or (datetime.datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).date()
                      + datetime.timedelta(days=1)).isoformat()
    start = f"{dia}T00:00:00{a.tz_offset}"
    dominio = re.sub(r"^<URL>]+).*$", r"\1", d["url"])
    nombre = d["nombre"]

    campana = {"account_id": CUENTA, "name": (nombre if d['pais'] in nombre.split() else f"{nombre} - {d['pais']}"), "objective": "OUTCOME_SALES",
               "buying_type": "AUCTION", "special_ad_categories": [], "status": "PAUSED",
               # CBO por defecto (Franco 2026-11-29): presupuesto SIEMPRE en la campana; solo BIDCAP va en el conjunto
               "daily_budget": int(round(d["presupuesto"] * 100)), "bid_strategy": "LOWEST_COST_WITHOUT_CAP"}
    conjunto = {"account_id": CUENTA, "campaign_id": "<id de la campana creada>", "name": f"{nombre} - {d['pais']} - CJ1",
                "billing_event": "IMPRESSIONS",
                "optimization_goal": "OFFSITE_CONVERSIONS",
                "promoted_object": {"pixel_id": d["pixel"], "custom_event_type": "PURCHASE"},
                "attribution_spec": [{"event_type": "CLICK_THROUGH", "window_days": 7}],
                "targeting": {"geo_locations": {"countries": [d["pais"]]}, "age_min": 18},
                "start_time": start, "status": "PAUSED"}
    anuncios = []
    for n in range(1, a.anuncios + 1):
        anuncios.append({
            "account_id": CUENTA, "adset_id": "<id del conjunto creado>",
            "name": f"PS - {nombre} - V{n}   (PC - si es prospeccion)",
            "status": "PAUSED",
            "tracking_specs": [{"action.type": ["offsite_conversion"], "fb_pixel": [d["pixel"]]}],
            "conversion_domain": dominio,
            "advantage_plus_creative_defaults": "OFF",
            "advantage_plus_creative_features": ["inline_comment"],
            "creative": {
                "object_story_spec": {"page_id": "<ID> (Create True Life; S/O: <ID>)", "video_data": {
                    "video_id": f"<V{n} de creativos/anuncios-finales/VIGENTES.json>",
                    "image_url": "<miniatura del video>",
                    "message": "<texto principal LARGO (7+ lineas) de videos/copy-anuncios.md>",
                    "title": "\U0001F381 -75% OFF \u00b7 <oferta vigente de la ficha>",
                    "link_description": "\U0001F4B3 <pago unico> \u00b7 -75% <hoy> \u00b7 \u2705 <garantia 7 dias> (emoji + oferta de hoy; prohibido estrellas y 5/5)",                    "call_to_action": {"type": "SEE_DETAILS", "value": {"link": d["url"]}}}},
                "url_tags": UTM,
                "contextual_multi_ads": {"enroll_status": "OPT_OUT"},
                "creative_sourcing_spec": {"destination_screenshot_spec": {"enroll_status": "OPT_OUT"}},
                # Secuencia/Coleccion SIN "lo mas destacado del sitio web" (Franco 2026-12-02, medido en el Administrador)
                "format_transformation_spec": [{"data_source": ["none"], "format": "carousel"}, {"data_source": ["none"], "format": "sa_collection"}, {"data_source": ["none"], "format": "video_slideshow"}],
                "destination_spec": {"native_commerce_experience": {"shop": {"action_metadata": {"type": "DEFAULT"},
                                     "enroll_status": "OPT_OUT"}}, "destination_type": "WEBSITE_AND_SHOP_OPT_OUT"}}})

    def bloque(t, obj):
        print(f"\n===== {t} =====")
        print(json.dumps(obj, ensure_ascii=False, indent=2))

    print(f"# payload-meta.py | oferta={a.oferta} | pais={d['pais']} | pixel={d['pixel']} | presupuesto={d['presupuesto']} USD/dia")
    print(f"# start_time={start}  (SIEMPRE 00:00 en el numero)")
    bloque("1. ads_create_campaign (despues: leer promoted_object y si trae catalogo -> {\"promoted_object\":null}, regla 17)", campana)
    bloque("2. ads_create_ad_set", conjunto)
    for i, ad in enumerate(anuncios, 1):
        bloque(f"3.{i} ads_create_ad (reemplazar SOLO los <...>; prohibido degrees_of_freedom_spec y asset_feed_spec)", ad)
    bloque("4. SI las mejoras no quedaron (autochequeo): ads_update_entity entity_type=ad, fields SOLO esto, luego ads_activate_entity",
           {"advantage_plus_creative_defaults": "OFF", "advantage_plus_creative_features": ["inline_comment"]})
    print("\n===== 5. AUTOCHEQUEO (lo corre el armador, NO el auditor) =====")
    print('ads_get_ad_entities entity_type=adset ids=[<adset_id>] fields=["start_time"]  -> debe terminar en "T00:00:00' + a.tz_offset + '"')
    print('ads_get_creatives ids=[<creative_id de cada anuncio>] fields=["advantage_plus_creative_enhancements","degrees_of_freedom_spec","contextual_multi_ads","creative_sourcing_spec","format_transformation_spec"]  -> solo inline_comment OPT_IN; enhance_cta, standard_enhancements y TODO lo demas OPT_OUT')
    print('Despues de publicar: py -3 payload-meta.py vivo --campana <id> (lee Meta en vivo; ROJO antes de arrancar = arreglar-mejoras-ia.py --confirmar)')
    print('Cierre obligatorio: py -3 payload-meta.py vivo --campana <id> en VERDE (la frase META-VERIF ya no cuenta, 2026-12-02)')


if __name__ == "__main__":
    main()
