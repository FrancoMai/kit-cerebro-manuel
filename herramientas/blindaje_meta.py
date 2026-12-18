"""blindaje_meta.py - lo engancha meta_ads._pedir (via reponer-blindaje.py). NO viene del kit: el kit no lo pisa.
Regla de Franco 2026-12-02: ningun creativo sale con multianunciante, Secuencia, Lo mas destacado del sitio
ni mejora IA fuera de inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), 2026-12-05)."""
import json


MEJORAS_PERMITIDAS = ("inline_comment", "enhance_cta")  # Franco 2026-12-10 (app publica, medido): via DE CERO (object_story_spec), nunca object_story_id; receta inline_comment + enhance_cta OPT_IN, resto OPT_OUT; standard_enhancements la prende Meta sola = TOLERADA
_APAGADO = {
    "contextual_multi_ads": {"enroll_status": "OPT_OUT"},
    # Franco 2026-12-04: website_media_spec = "Lo mas destacado del sitio web" (la API no lo devuelve al leer; solo se ve en borrador/UI)
    # Franco 2026-12-04 (MEDIDO contra un anuncio apagado a mano): website_media_spec ("Lo mas destacado del sitio web")
    # solo se guarda si va con action_metadata MANUAL, igual que lo graba el Administrador. Sin eso Meta lo descarta.
    "creative_sourcing_spec": {k: ({"scope": "HAS_DATA", "enroll_status": "OPT_OUT", "action_metadata": {"type": "MANUAL"}} if k == "website_media_spec" else {"enroll_status": "OPT_OUT"}) for k in (
        "destination_screenshot_spec", "website_media_spec", "website_summary_spec", "dynamic_site_links_spec",
        "featured_offering_spec", "app_info_spec", "brand")},
    # Franco 2026-12-04: "Optimizar destino del sitio web" = destination_spec.website.optimization; Meta lo prende solo.
    # Medido: la API lo acepta en OPT_OUT y lo guarda (creativo <ID>).
    # Franco 2026-12-02 (medido en la UI) y 2026-12-04 (regresion: se habia sacado): Secuencia = esto. OJO (captura de Franco 2026-12-04): NO apaga 'Lo mas destacado del sitio web'; eso es website_media_spec y la app no puede (error #3) = PENDIENTE UI.
    "format_transformation_spec": [{"data_source": ["none"], "format": "carousel"}, {"data_source": ["none"], "format": "sa_collection"}, {"data_source": ["none"], "format": "video_slideshow"}],
    "destination_spec": {"destination_type": "WEBSITE_AND_SHOP_OPT_OUT", "website": {"optimization": {"status": "OPT_OUT", "type": "website_destination_optimization"}}},  # Franco 2026-12-04: WEBSITE_AND_SHOP_OPT_OUT = metodo de noviembre (payload-dorado) que dejaba Lo mas destacado apagado
}
import os as _os
_RECETA = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "receta-creativo-limpio.json")))["creative_features_spec"]


class MejoraProhibida(Exception):
    pass


def _blindar_creativo(cuerpo):
    """Regla de Franco (2026-12-02, error repetido): todo creativo nuevo sale SIN multianunciante, Secuencia,
    Lo mas destacado del sitio ni ninguna mejora IA fuera de inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero)).
    Pone solo lo que falte y FRENA si alguien pide prender algo prohibido. No se saltea: es el unico camino HTTP."""
    c = dict(cuerpo or {})
    def _js(v):
        if isinstance(v, str):
            try:
                return json.loads(v)
            except ValueError:
                return v
        return v
    for k, v in _APAGADO.items():
        actual = _js(c.get(k))
        if actual in (None, "", {}, []):
            c[k] = v
        elif json.dumps(actual, sort_keys=True) != json.dumps(v, sort_keys=True):
            raise MejoraProhibida(f"{k}={actual}: prohibido (regla de Franco 2026-12-02); debe ser {v}")
    afs = _js(c.get("asset_feed_spec")) or {}
    if isinstance(afs, dict) and afs.get("onsite_destinations"):
        raise MejoraProhibida("asset_feed_spec.onsite_destinations (Tienda / Lo mas destacado / Coleccion): prohibido (Franco 2026-12-04)")
    if c.get("object_story_id") and not afs:
        c["asset_feed_spec"] = {"onsite_destinations": []}  # explicito: si falta, Meta mete la Tienda sola (2026-12-04)
    dof = _js(c.get("degrees_of_freedom_spec")) or {}
    cf = dict((dof.get("creative_features_spec") or {}))
    for k, v in cf.items():
        st = v.get("enroll_status") if isinstance(v, dict) else v
        if k not in MEJORAS_PERMITIDAS and st == "OPT_IN":
            raise MejoraProhibida(f"degrees_of_freedom_spec.{k}=OPT_IN: prohibido (solo {MEJORAS_PERMITIDAS})")
    for k, v in _RECETA.items():
        cf.setdefault(k, v)
    for k in list(cf):
        if k not in MEJORAS_PERMITIDAS and (cf[k].get("enroll_status") if isinstance(cf[k], dict) else cf[k]) == "OPT_IN":
            cf[k] = {"enroll_status": "OPT_OUT"}
    for k in MEJORAS_PERMITIDAS:
        cf[k] = {"enroll_status": "OPT_IN"}
    dof["creative_features_spec"] = cf
    c["degrees_of_freedom_spec"] = dof
    return {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in c.items()}


def blindar_pedido(metodo, ruta, cuerpo):
    if metodo.upper() == "POST" and str(ruta).rstrip("/").endswith("/adcreatives"):
        return _blindar_creativo(cuerpo)
    if metodo.upper() == "POST" and cuerpo and "creative" in cuerpo:
        cr = cuerpo["creative"]
        cr = json.loads(cr) if isinstance(cr, str) else dict(cr or {})
        if "creative_id" not in cr:
            cuerpo = dict(cuerpo)
            cuerpo["creative"] = json.dumps({k: (json.loads(v) if isinstance(v, str) and v[:1] in "[{" else v)
                                             for k, v in _blindar_creativo(cr).items()})
    return cuerpo
