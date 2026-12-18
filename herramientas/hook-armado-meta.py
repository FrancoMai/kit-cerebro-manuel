#!/usr/bin/env python3
"""hook-armado-meta.py — PreToolUse sobre las altas del conector Meta Ads.

POR QUE EXISTE
  La leccion "tener todo antes de crear anuncios" llego a recurrencia 3 en dos
  dias (2026-10-12/13): campana sin presupuesto ni pixel, pixel no conectado a la
  cuenta, y la VENECIA DE salio con la pagina de otra oferta. A esa altura leer la
  leccion no alcanza: este hook mira cada alta y frena lo que rompe los criterios
  fijos del dueno (nota 02-notas/reglas-armado-campanas-meta.md).

QUE BLOQUEA
  ads_create_campaign  catalogo en la campana; puja distinta de volumen mas alto.
  ads_create_ad_set    objetivo distinto de maximizar conversiones; evento distinto
                       de Compras o sin pixel; catalogo; monto de puja o tope.
  ads_create_creative  imagen por image_url (o picture): queda con picture+image_hash y
                       cada anuncio falla con 1443051. Va image_hash. Recurrencia 3
                       (2026-10-12/14/15). Excepcion: "import" en el nombre (creativo
                       descartable para meter la imagen y leer su hash) o REGLA-OK.
                       Corre ANTES de la excepcion de descorche: ahi tambien rompe.
  ads_create_ad        catalogo/carrusel dinamico; destino que no sea /products/;
                       pagina de Facebook que no es la de la oferta segun
                       paginas-por-dominio.json; sin pixel en el seguimiento.
                       Sin los UTM de Impultienda en url_tags (o con creative_id,
                       que no los puede traer): corre ANTES de la excepcion de
                       descorche, va en todo anuncio (dueno, 2026-10-18).

  EXCEPCIONES
  · Campanas de TRAFICO = descorche de cuenta (criterio del dueno, 2026-10-12): pasan
    si el objetivo es OUTCOME_TRAFFIC o si el nombre lleva "descorche". Claude nombra
    sus conjuntos y anuncios de descorche con esa palabra.
  · Cualquier otra excepcion pedida por el dueno: "REGLA-OK" en el nombre.
"""
import json
import os
import re
import sys

for _f in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

MAPA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "paginas-por-dominio.json")
PREFIJO = "mcp__claude_ai_Meta_ADS_MCP__"


def deniega(motivos):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "ARMADO META FRENADO (reglas fijas del dueno):\n- "
        + "\n- ".join(motivos)
        + "\nSi el dueno pidio la excepcion EN ESTE TURNO, agrega REGLA-OK al nombre."}}))
    sys.exit(0)


def como_dict(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str) and v.strip():
        try:
            r = json.loads(v)
            return r if isinstance(r, dict) else {}
        except ValueError:
            return {}
    return {}


def revisa_campana(a):
    m = []
    po = como_dict(a.get("promoted_object"))
    if "product_catalog_id" in po:
        m.append("la campana trae catalogo (product_catalog_id)")
    bs = a.get("campaign_bid_strategy")
    if bs and bs != "LOWEST_COST_WITHOUT_CAP":
        m.append(f"puja {bs}: tiene que ser volumen mas alto (sin costo por resultado)")
    return m


def revisa_conjunto(a):
    m = []
    if a.get("optimization_goal") != "OFFSITE_CONVERSIONS":
        m.append(f"objetivo {a.get('optimization_goal')}: tiene que ser maximizar conversiones (OFFSITE_CONVERSIONS)")
    po = como_dict(a.get("promoted_object"))
    if po.get("custom_event_type") != "PURCHASE":
        m.append("el evento de conversion tiene que ser Compras (PURCHASE)")
    if not po.get("pixel_id"):
        m.append("falta el pixel en el conjunto (chequea antes que la CUENTA lo vea: ads_get_datasets)")
    if "product_set_id" in po:
        m.append("el conjunto trae catalogo (product_set_id)")
    if a.get("bid_amount") or a.get("bid_constraints"):
        m.append("monto de puja o tope cargado: nada de costo por resultado")
    bs = a.get("bid_strategy")
    if bs and bs != "LOWEST_COST_WITHOUT_CAP":
        m.append(f"puja {bs}: tiene que ser volumen mas alto")
    return m


def revisa_regional(a):
    """SG/TW en geo = categoria regional + identidades beneficiario y pagador (leccion 2026-12-14)."""
    t = como_dict(a.get("targeting"))
    reg = set((como_dict(t.get("geo_locations")).get("countries") or [])) & {"SG", "TW"}
    if not reg:
        return []
    cats = a.get("regional_regulated_categories") or []
    if isinstance(cats, str):
        try: cats = json.loads(cats)
        except ValueError: cats = [cats]
    idn = como_dict(a.get("regional_regulation_identities"))
    m = []
    for p in sorted(reg):
        cat = "SINGAPORE_UNIVERSAL" if p == "SG" else "TAIWAN_UNIVERSAL"
        if cat not in cats:
            m.append(f"{p} en el targeting sin regional_regulated_categories [{cat}]")
        for rol in ("beneficiary", "payer"):
            if not idn.get(f"{cat.lower()}_{rol}"):
                m.append(f"{p}: falta regional_regulation_identities.{cat.lower()}_{rol} (ids en herramientas/identidades-regionales.json; sin id verificado, saca {p} del targeting)")
    return m


def revisa_anuncio(a):
    m = []
    cr = como_dict(a.get("creative"))
    oss = cr.get("object_story_spec") or {}
    if "product_set_id" in cr or "template_data" in oss:
        m.append("el anuncio es de catalogo / carrusel dinamico")
    ld = oss.get("link_data") or {}
    link = ld.get("link") or ""
    if not link and isinstance(oss.get("video_data"), dict):
        cta = (oss["video_data"].get("call_to_action") or {}).get("value") or {}
        link = cta.get("link") or ""
    if link and "/products/" not in link:
        m.append(f"destino {link}: tiene que ser la pagina de PRODUCTO (/products/...)")
    page = str(oss.get("page_id") or "")
    if link and page:
        dominio = re.sub(r"^https?://(www\.)?", "", link).split("/")[0].lower()
        try:
            mapa = json.load(open(MAPA, encoding="utf-8"))
        except (OSError, ValueError):
            mapa = {}
        esperada = mapa.get(dominio)
        if esperada is None:
            m.append(f"el dominio {dominio} no esta en paginas-por-dominio.json: busca con "
                     "ads_get_user_pages la pagina de esta oferta, confirmala y agregala al mapa")
        elif str(esperada.get("page_id")) != page:
            m.append(f"pagina {page}: para {dominio} va '{esperada.get('nombre')}' ({esperada.get('page_id')})")
    # Franco 2026-12-02: multianunciante PROHIBIDO siempre (ausente = Meta lo prende solo)
    if oss or cr.get("object_story_id"):
        if (como_dict(cr.get("contextual_multi_ads")).get("enroll_status")) != "OPT_OUT":
            m.append('falta "contextual_multi_ads":{"enroll_status":"OPT_OUT"} en el creativo (multianunciante prohibido)')
        if como_dict(como_dict(cr.get("creative_sourcing_spec")).get("destination_screenshot_spec")).get("enroll_status") != "OPT_OUT":
            m.append('falta "creative_sourcing_spec":{"destination_screenshot_spec":{"enroll_status":"OPT_OUT"}} (lo mas destacado del sitio + secuencia prohibidos)')
        fts = cr.get("format_transformation_spec")
        if isinstance(fts, str):
            try: fts = json.loads(fts)
            except ValueError: fts = []
        fm = {x.get("format"): x.get("data_source") for x in (fts or []) if isinstance(x, dict)}
        if any(fm.get(k) != ["none"] for k in ("carousel", "sa_collection", "video_slideshow")):
            m.append('falta "format_transformation_spec" con data_source ["none"] en carousel, sa_collection y video_slideshow (secuencia/lo mas destacado prohibidos)')
        dof = como_dict(cr.get("degrees_of_freedom_spec"))
        cfs = como_dict(dof.get("creative_features_spec") or dof.get("creative_features"))
        for k, v in cfs.items():
            if k not in ("inline_comment", "enhance_cta") and como_dict(v).get("enroll_status") == "OPT_IN":
                m.append(f"mejora IA {k} prendida: solo inline_comment + enhance_cta; resto OPT_OUT (Franco 2026-12-10)")
    ts = a.get("tracking_specs")
    if not ts or "fb_pixel" not in (ts if isinstance(ts, str) else json.dumps(ts)):
        m.append("falta el pixel en el seguimiento del anuncio (tracking_specs con fb_pixel)")
    return m


UTM_IMPULTIENDA = ("utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}"
                   "&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}")


def revisa_utm(a):
    """Regla 20 de CLAUDE.md: url_tags del creativo = la cadena de Impultienda, tal cual."""
    cr = como_dict(a.get("creative"))
    if "creative_id" in cr:
        return ("anuncio con creative_id: el creativo no puede traer los UTM de Impultienda "
                "(ads_create_creative no tiene url_tags). Arma el creativo INLINE en "
                "ads_create_ad con \"url_tags\". Si ese creativo ya los trae, REGLA-OK.")
    if str(cr.get("url_tags") or "").strip() != UTM_IMPULTIENDA:
        return ("faltan los UTM de Impultienda: el creativo lleva \"url_tags\": \""
                + UTM_IMPULTIENDA + "\" (regla 20 de CLAUDE.md)")
    return None


def tiene_url_de_imagen(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("image_url", "picture") and isinstance(v, str) and v.strip():
                return True
            if tiene_url_de_imagen(como_dict(v) if isinstance(v, str) else v):
                return True
    elif isinstance(o, list):
        return any(tiene_url_de_imagen(x) for x in o)
    return False


def _cupo_cp2():
    # TOPE 10 POR CUENTA (Franco 2026-12-12): cuenta-del-dia.py deja cp2-cupo-<fecha>.activo cuando CP CEREBRO llego a 10.
    import glob, datetime
    hoy = datetime.date.today().isoformat()
    return any(os.path.basename(f)[9:19] >= hoy for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cp2-cupo-*.activo")))

def main():
    try:
        datos = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    herramienta = datos.get("tool_name", "")
    # CUENTAS NUEVAS (Franco 2026-12-18): CP CEREBRO y CP CEREBRO 2 deshabilitadas. Campana nueva solo en
    # ESCALA GLOBAL S/O act_<CUENTA_META> (Sabiduria Oculta), ESCALA Winners act_<CUENTA_META> (ganadoras escaladas)
    # o TESTEOS GLOBAL act_<CUENTA_META> (testeos). Portfolio MindSet Primero <ID>.
    a0 = datos.get("tool_input") or {}
    j0 = json.dumps(a0)
    if herramienta.endswith("ads_create_campaign") and ("<ID>" in j0 or "<ID>" in j0):
        deniega(["CUENTAS NUEVAS (Franco 2026-12-18): CP CEREBRO y CP CEREBRO 2 estan deshabilitadas. Crear en ESCALA GLOBAL S/O act_<CUENTA_META> (Sabiduria Oculta), "
                 "ESCALA Winners act_<CUENTA_META> (ganadoras escaladas) o TESTEOS GLOBAL act_<CUENTA_META> (testeos). [[ficha-regla-anuncios-meta]]"])
    # PAGINAS (Franco 2026-12-18): Sabiduria Oculta = <ID>; todo lo demas = Create True Life <ID>; sin instagram_user_id.
    # Good Living Today (<ID>, suspendida) y Good Life Today (<ID>) nunca mas.
    if "ads_" in herramienta and re.search(r"ads_create_(creative|ad)$|ads_update_entity$", herramienta) and any(x in j0 for x in ("<ID>", "<ID>", "<ID>")):
        deniega(["PAGINAS (Franco 2026-12-18): Sabiduria Oculta = page_id <ID> (ESCALA GLOBAL S/O); todo lo demas = Create True Life <ID>; sin instagram_user_id. Good Living Today y Good Life Today nunca mas. [[ficha-regla-anuncios-meta]]"])
    # REGULACION REGIONAL (2026-12-14): cualquier conector Meta que cree o edite un conjunto con SG/TW.
    if re.search(r"(ads_create_ad_set|ads_update_entity)$", herramienta) and "targeting" in a0:
        mr = revisa_regional(a0)
        if mr:
            deniega(mr)
    if not herramienta.startswith(PREFIJO):
        sys.exit(0)
    a = datos.get("tool_input") or {}
    if herramienta[len(PREFIJO):] == "ads_create_creative":
        nom = str(a.get("name") or a.get("creative_name") or "")
        if "REGLA-OK" not in nom and "import" not in nom.lower() and tiene_url_de_imagen(a):
            deniega(["creativo con image_url/picture: cada anuncio va a fallar con 1443051 "
                     "(ObjectStorySpecRedundant). Pasa image_hash. Sin hash: ads_creative_upload_media, "
                     "o un creativo descartable con 'import' en el nombre y lee su image_hash."])
        sys.exit(0)
    nombre = " ".join(str(a.get(k) or "") for k in ("campaign_name", "ad_set_name", "ad_name"))
    if herramienta[len(PREFIJO):] == "ads_create_ad" and "REGLA-OK" not in nombre:
        # Antes de la excepcion de descorche: el UTM va en TODO anuncio (dueno, 2026-10-18).
        m = revisa_utm(a)
        if m:
            deniega([m])
    if "REGLA-OK" in nombre or "descorche" in nombre.lower():
        sys.exit(0)
    if a.get("objective") == "OUTCOME_TRAFFIC":
        sys.exit(0)
    corto = herramienta[len(PREFIJO):]
    if corto == "ads_create_campaign":
        motivos = revisa_campana(a)
    elif corto == "ads_create_ad_set":
        motivos = revisa_conjunto(a)
    elif corto == "ads_create_ad":
        motivos = revisa_anuncio(a)
    else:
        sys.exit(0)
    if motivos:
        deniega(motivos)
    sys.exit(0)


if __name__ == "__main__":
    main()
