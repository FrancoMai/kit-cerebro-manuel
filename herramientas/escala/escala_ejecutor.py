#!/usr/bin/env python3
"""escala_ejecutor.py — arma las campanas de escala que encola radar_escala.py (CBO de volumen y BIDCAP/COSTCAP
en la CP que falta), con los ganadores de la oferta, y las deja ACTIVAS para las 00:00 del dia siguiente.

POR QUE EXISTE
  Dueno 02/11: "...identificar con un bot nuevo todos los dias que ofertas tienen potencial de escala y enviarle al
  bot de escala que haga las campanas correspondientes". Delegacion explicita: crear campanas de escala de una
  oferta-mercado que YA vende (no ofertas ni mercados nuevos, regla 10) en cualquier CP con lugar (regla 41, 16/11).

QUE HACE (cron del VPS 20:10 ART, despues del radar de las 19:40)
  Toma de logs/escala/cola.json los pendientes (maximo 4 por vuelta, un `claude -p` por campana; regla 35) y para
  cada uno un agente con las herramientas de Meta:
   1. copia del conjunto ACTIVO de la campana fuente: segmentacion (paises), pixel + PURCHASE, optimizacion;
   2. confirma que la CP destino ve el pixel y la pagina del post ganador (si no: frena y dice el paso al dueno);
   3. crea la campana (OUTCOME_SALES, CBO) en borrador, le saca el catalogo si Meta se lo mete (regla 17), arma
      los conjuntos (CBO: 1 conjunto A+ con todos los ganadores; PUJA: 2 conjuntos de 1 anuncio por ganador,
      hasta 3 ganadores) que arrancan a las 00:00 de manana, y los anuncios SUBIDOS DE CERO desde el archivo original (regla 93, sin post id),
      la cuenta de Instagram, los UTM de Impultienda (regla 20) y el pixel;
   4. publica y verifica por artefacto: campana ACTIVE, promoted_object sin catalogo, cada anuncio con
      effective_instagram_media_id (regla 18) y url_tags.
  Despues el script (no la IA): marca el item, suma el reparto de la CP en profit-mapa.json para que el profit
  vea las ventas, deja la linea en surf-acciones.log y bots-contexto.md, y avisa por Telegram.

USO
  python3 escala_ejecutor.py              hasta 4 pendientes
  python3 escala_ejecutor.py --id E-...   solo ese
  python3 escala_ejecutor.py --seco       muestra que armaria, sin tocar Meta
"""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import reporte_meta  # noqa: E402
import escala_lector  # noqa: E402
from radar_escala import cargar, guardar, COLA, cumple_condiciones  # noqa: E402
CFG_ESCALA = os.path.join(AQUI, "escala-config.json")

ART = timezone(timedelta(hours=-3))
MODELO = "claude-opus-5-5"
MAPA = os.path.join(AQUI, "profit-mapa.json")
SURF = os.path.join(AQUI, "logs", "surf-acciones.log")
CONTEXTO = os.path.join(AQUI, "bots-contexto.md")
REGISTRO = os.path.join(AQUI, "logs", "escala", "registro-pruebas-pendiente.jsonl")
LOG = os.path.join(AQUI, "logs", "escala.log")
POR_VUELTA = 4
UTM = ("utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}"
       "&utm_content={{ad.name}}&utm_id={{ad.id}}")

PROMPT = """Sos el armador del BOT DE ESCALA del dueno (productos digitales; Meta Ads por el conector). Armas UNA campana
de escala de una oferta que ya vende, copiando lo que ya funciona. Hoy es {hoy} (Buenos Aires).
include_additional_context false en las lecturas. Nunca toques campanas, conjuntos ni anuncios que no crees vos,
salvo LEER la campana fuente y sus anuncios.

PEDIDO
- Oferta: {oferta} (mercado {mercado}, marca "{marca}"). Familia {familia}.
- Cuenta DESTINO: {cuenta} = {act}
- Tipo: {tipo}. Formato de puja: {formato}. Presupuesto diario CBO: {presupuesto} USD. Presupuesto puja: {presupuesto_puja} USD. Puja: {puja} USD.
- Modo: {modo}
- Campana FUENTE (de donde copias segmentacion y pixel): cuenta {f_act}, campana {f_camp} "{f_nombre}".
- Ganadores (anuncio de origen: cuenta | ad_id | nombre | compras):
{ganadores}

PASOS
1. ads_get_ad_entities (ad_account_id={f_act}, level adset, filtering [{{"field":"campaign.id","operator":"EQUAL","value":["{f_camp}"]}}],
   fields ["id","name","effective_status","targeting","promoted_object","optimization_goal","billing_event","attribution_spec","destination_type"]).
   Usa el primer conjunto ACTIVE (o el de mas gasto). Guarda: paises de targeting.geo_locations, age_min, targeting_automation, pixel_id
   y custom_event_type de promoted_object, optimization_goal (debe ser OFFSITE_CONVERSIONS con PURCHASE).
2. ads_get_datasets (ad_account_id={act}): el pixel_id tiene que estar. Si NO esta: no crees nada y responde
   {{"resultado":"frenado","motivo":"la CP {cuenta} no ve el pixel <id>: compartirlo desde el portfolio del pixel"}}.
3. Para cada ganador: ads_get_ad_entities (ad_account_id=<su cuenta>, level ad, object_ids [<ad_id>], fields ["id","name","creative_id"]),
   despues ads_get_creatives de ese creative_id: necesitas effective_object_story_id (pageID_postID), instagram_user_id (si lo
   tiene), effective_instagram_media_id y el link. ads_get_ad_account_pages (ad_account_id={act}) es solo orientativo: esa lista tarda en actualizarse cuando la pagina se comparte
   por socio (03/11). Si la pagina del post no figura, IGUAL intenta crear el anuncio con el post; solo si Meta lo rechaza por
   permisos de pagina, ese ganador se saltea (anota el error textual).
   Dos ganadores con el MISMO post cuentan como uno. Ganador sin post o de una pagina que la CP destino no ve: se saltea
   (anotalo).{pagina_alt} Instagram: si el creativo de origen tiene instagram_user_id, se copia; si no lo tiene pero su anuncio sale en
   Instagram (effective_instagram_media_id, "Usar pagina de Facebook"), se crea igual sin instagram_user_id y se verifica en
   el paso 8. Si no queda ningun ganador: frenado.
3b. ANTI-DUPLICADO (03/11: dos vueltas armaron la misma escala 2 veces en CP X y competian entre si): ads_get_ad_entities
   (ad_account_id={act}, level campaign, fields ["id","name","effective_status"]): si ya hay una campana ACTIVE o en revision cuyo nombre
   tenga "| {mercado} |" y "escala" y sea del MISMO tipo que la que vas a crear (CBO VOL con CBO VOL; BIDCAP con BIDCAP;
   COSTCAP con COSTCAP: una COSTCAP al lado de una BIDCAP del mismo mercado SI se crea), NO crees otra: responde {{"resultado":"frenado","motivo":"ya existe <id> <nombre> en la CP"}}.
4. ads_create_campaign (ad_account_id={act}, objective OUTCOME_SALES, buying_type AUCTION, special_ad_categories "[]",
   campaign_name "{nombre_camp}", campaign_daily_budget = presupuesto x 100,
   campaign_bid_strategy {estrategia}). {existente}Lee su promoted_object (ads_get_ad_entities level campaign, object_state draft si hace falta):
   si trae product_catalog_id, ads_update_entity fields {{"promoted_object":null}} y verifica que salio (regla 17). Si NO sale en
   UN intento y la cuenta crea sin borrador (la respuesta dice non_draft_create o la campana ya nace publicada en PAUSA), SEGUI:
   en esas cuentas el catalogo publicado no se puede sacar y las campanas con anuncios de post venden igual (leccion
   2026-10-12-meta-borrador-se-convierte-en-catalogo, matiz 02/11 CP X). Anotalo en "catalogo" y no gastes mas escrituras en eso.
5. Conjuntos con ads_create_ad_set (billing_event IMPRESSIONS, optimization_goal OFFSITE_CONVERSIONS,
   promoted_object {{"pixel_id":"<pixel>","custom_event_type":"PURCHASE"}}, targeting = {{"geo_locations":{{"countries":[<paises de la fuente>]}},"age_min":<el de la fuente>}}
   SIN targeting_automation (Advantage+ queda prendido), ubicaciones Advantage+ (no mandes publisher_platforms), start_time "{arranque}"):
   {conjuntos}
6. Anuncios con ads_create_ad, uno por conjunto segun el punto 5, nombre = lo que esta ANTES del primer " | " en el nombre del
   ganador + " | escala {cp} | {sufijo}" (ej. "el-3110-hu-03-bundna-hander | escala {cp} | {sufijo}"),
   REGLA 93 (dueno 19/11): SIN POST ID. Nunca object_story_id. El anuncio se sube DE CERO: del creativo de origen
   (ads_get_creatives fields ["object_story_spec","asset_feed_spec","video_id","image_url","thumbnail_url","body","title","link_url","call_to_action_type"])
   saca el video (ads_get_ad_videos de ese video_id -> source) o la imagen (image_url), subilo a la CP destino con
   ads_creative_upload_media (upload_source URL; video: espera status ready con ads_get_ad_videos) y arma
   creative = {{"object_story_spec":{{"page_id":"<pagina sana del origen>","instagram_user_id":"<IG del origen>","video_data"|"link_data":{{mismo texto, titulo, link y call_to_action del origen; video con image_url de thumbnail}}}},"url_tags":"{utm}"}}.
   Si no se puede bajar el archivo: ese ganador se saltea y se anota (nunca caer al post).
   tracking_specs [{{"action.type":["offsite_conversion"],"fb_pixel":["<pixel>"]}}].
   Si el creative con url_tags es rechazado, reintenta UNA vez sin url_tags y anotalo (lo edita el dueno en el Administrador).
7. Revisa active_errors de todo lo creado. Si no hay errores bloqueantes: ads_activate_entity (ad_account_id={act}, entity_type "campaign",
   entity_id=<campana>, object_ids [<campana>], publish_as_active true).
8. Verifica por artefacto (nada se da por hecho por la respuesta de la escritura):
   - ads_get_ad_entities level campaign object_ids [<campana>] fields ["id","name","effective_status","daily_budget","bid_strategy","promoted_object"]
   - level adset (filtering campaign.id) fields ["id","name","effective_status","start_time","bid_amount"]
   - level ad (filtering campaign.id) fields ["id","name","effective_status","creative_id"] y ads_get_creatives de cada creative_id:
     effective_instagram_media_id presente. Los url_tags el conector no los devuelve: "utm" = "enviado" si salieron en el creativo
     sin rechazo, "sin utm" si hubo que reintentar sin ellos.
   - En cuentas que publican sin borrador, activar la campana no activa conjuntos ni anuncios: activa vos SOLO los que creaste.
REGLAS: nada de antes y despues (regla 31). {reglas_creativo} No uses catalogo. No toques presupuestos de otras campanas.
Responde SOLO un JSON:
{{"resultado":"ok"|"frenado"|"error","motivo":"<si no es ok>","campana":"<id>","nombre":"<nombre>","estado":"<effective_status leido>",
 "catalogo":"<sin catalogo | lo que quedo>","conjuntos":[{{"id":"<id>","nombre":"<n>","puja":<usd o null>,"arranque":"<start_time>"}}],
 "anuncios":[{{"id":"<id>","nombre":"<n>","ig":"<effective_instagram_media_id o null>","utm":"enviado"|"sin utm"}}],
 "salteados":["<ganador>: <motivo>"],"pixel":"<id>","paises":["XX"]}}"""


def log(texto):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} ejecutor {texto}\n")


def json_objeto(texto):
    return reporte_meta.json_robusto(texto, False)


def armar_prompt(it, hoy):
    d = datetime.strptime(hoy, "%Y-%m-%d") + timedelta(days=1)
    # 04/11: las escalas de mercados europeos arrancan 05:00 ART (09:00 CET), no 00:00: el dia 1 quemaban la
    # madrugada europea sin ventas (ROAS 0,74 las CBO de escala). EN e IN siguen a las 00:00.
    hora = "00" if str(it.get("mercado", "")).split("+")[0] in ("EN", "IN") else "05"
    arranque = d.strftime(f"%Y-%m-%dT{hora}:00:00-0300")
    if it.get("arranque_hoy"):  # 09/11: armada de madrugada para el dia que empieza (misma hora 05/00 de hoy)
        h = datetime.strptime(f"{hoy} {hora}", "%Y-%m-%d %H").replace(tzinfo=ART)
        if datetime.now(ART) < h - timedelta(minutes=20):  # si ya paso, queda para manana como siempre
            d, arranque = h, h.strftime("%Y-%m-%dT%H:00:00-0300")
    if it.get("arranque_ahora"):  # dueno pidio que salga en el momento: arranca a los 15 min
        ya = datetime.now(ART) + timedelta(minutes=15)
        d, arranque = ya, ya.strftime("%Y-%m-%dT%H:%M:00-0300")
    sufijo = datetime.strptime(hoy, "%Y-%m-%d").strftime("%d-%m")
    cp = it["cuenta"].replace(" ", "")
    es_puja = it["tipo"] == "PUJA"
    nombre = (f"{it.get('formato', 'BIDCAP')} | {it['mercado']} | {it['marca']} | escala {cp} | {d:%d-%m}" if es_puja
              else f"CBO VOL | {it['mercado']} | {it['marca']} | escala {cp} | {d:%d-%m}")
    estrategia = ("LOWEST_COST_WITH_BID_CAP" if it.get("formato", "BIDCAP") == "BIDCAP" else "COST_CAP") if es_puja else "LOWEST_COST_WITHOUT_CAP"
    if es_puja:
        # 03/11 (dueno: "error garrafal, no puede volver a pasar"): en COST CAP la puja es el CPA promedio objetivo.
        # Nunca arriba de T/1,8 (si no, el ROAS no puede llegar a 1,8). T = ticket del pedido o de la tabla de los bots.
        # 04/11 (dueno: "bidcaps con cpa en 59... encontra el error"): las BIDCAP de escala nacian con la puja copiada de
        # la fuente (20,19 / 18,85 / 20,03 con T 23 -> arriba del techo 0,8 T). Ahora BIDCAP tambien tiene techo 0,8 T.
        try:
            import auditor_testeos
            T = float(auditor_testeos.T.get(it["mercado"].split("+")[0]) or it.get("ticket") or 0) if it["oferta"].startswith("MiOferta") else float(it.get("ticket") or 0)
        except Exception:
            T = float(it.get("ticket") or 0)
        cc = it.get("formato") == "COSTCAP"
        techo = (round(T / 1.8, 2) if cc else round(0.8 * T, 2)) if T else None
        if techo is None:
            raise SystemExit(f"{it['id']}: {'COSTCAP' if cc else 'BIDCAP'} sin ticket para calcular el techo: no se arma")
        if float(it.get("puja") or 0) > techo:
            it["puja"] = techo
    # 12/11 (dueno, reel de Juampi "el que vende se gradua" + "una por mercado en cada cuenta de escala"): la CBO con tope
    # de costo lleva los ganadores JUNTOS en un conjunto (hasta 10), no 2 conjuntos de 1 anuncio por ganador (regla del
    # 28/10, que queda para BIDCAP). Despues se la ALIMENTA con conjuntos nuevos (relevos, traducidos) sin tocar lo que
    # ya corre adentro. item["estructura"] = "reel"; item["alimentar"] = {"campana": id, "nombre": n, "conjunto": "RELEVOS"}.
    reel = es_puja and it.get("formato") == "COSTCAP" and it.get("estructura") == "reel"
    alim = it.get("alimentar") if reel else None
    modo = "CAMPANA NUEVA (pasos 1 a 8 completos)."
    if alim:
        modo = (f"ALIMENTAR UNA CAMPANA QUE YA VENDE. NO crees campana y NO corras el anti-duplicado 3b: la campana es {alim['campana']} "
                f"\"{alim.get('nombre', '')}\" en {it['act']}, esta ACTIVE. Salta el paso 4 entero y no la edites (ni nombre, ni presupuesto, "
                f"ni catalogo, ni los conjuntos o anuncios que ya tiene). Crea SOLO el conjunto nuevo del punto 5 dentro de esa campana "
                f"(campaign_id {alim['campana']}) y sus anuncios. En el paso 7 publica o activa SOLO el conjunto y los anuncios nuevos; no "
                f"llames ads_activate_entity sobre la campana. En el paso 8 confirma ademas que la campana sigue ACTIVE con el mismo "
                f"daily_budget; si una escritura la dejo en PAUSED, reactivala y decilo en 'motivo'. En el JSON, 'campana' = {alim['campana']}.")
    if reel:
        conj_nombre = (alim or {}).get("conjunto") or "GANADORES"
        p0 = float(it.get("puja") or 0)
        conjuntos = (f"COSTCAP ESCALERA (dueno 18/11): el grupo de ganadores va en CUATRO conjuntos iguales, mismos anuncios: "
                     f"'{it['mercado']} | {conj_nombre} | P1 | {d:%d-%m}' bid_amount {round(p0*100)}, 'P2' {round((p0+1)*100)}, 'P3' {round((p0+2)*100)}, "
                     f"'P4' {round((p0+3)*100)} (centavos). En cada conjunto TODOS los ganadores validos (hasta 10), un anuncio por ganador.")
    elif es_puja:
        p0 = float(it.get("puja") or 0)
        conjuntos = (f"BIDCAP ESCALERA (dueno 18/11): los ganadores validos JUNTOS (hasta 6, un anuncio por ganador) en CUATRO conjuntos iguales: "
                     f"'{it['mercado']} | GANADORES | P1' bid_amount {round(p0*100)}, 'P2' {round((p0+1)*100)}, 'P3' {round((p0+2)*100)}, 'P4' {round((p0+3)*100)} "
                     f"(centavos). Mismos anuncios en los cuatro.")
    else:
        conjuntos = (f"CBO: UN conjunto '{it['mercado']} | A+ | escala' (sin bid_amount) con TODOS los ganadores validos "
                     f"(hasta 6), un anuncio por ganador.")
    gan = "\n".join(f"   {g['act']} | {g['ad']} | {g.get('nombre', '')[:60]} | {g.get('compras')}" for g in it.get("ganadores", [])) or "   (ninguno)"
    pres = it.get("presupuesto_puja") if es_puja and it.get("presupuesto_puja") else it.get("presupuesto")
    return PROMPT.format(hoy=hoy, oferta=it["oferta"], mercado=it["mercado"], marca=it["marca"], familia=it["familia"],
                         cuenta=it["cuenta"], act=it["act"], tipo="PUJA" if es_puja else "CBO", modo=modo,
                         # 09/11: en la mitad CBO de un CBO+PUJA el encabezado mostraba la puja y el agente frenaba por
                         # "pedido contradictorio" (E-2026-11-06-02, E-2026-11-08-03): la CBO no lleva puja.
                         formato=it.get("formato", "-") if es_puja else "-", presupuesto=pres,
                         presupuesto_puja=it.get("presupuesto_puja", "-") if es_puja else "-",
                         puja=it.get("puja", "-") if es_puja else "-", f_act=it["fuente"]["act"], f_camp=it["fuente"]["campana"],
                         f_nombre=it["fuente"].get("nombre", ""), ganadores=gan, nombre_camp=nombre, estrategia=estrategia,
                         arranque=arranque, conjuntos=conjuntos, sufijo=sufijo, utm=UTM, cp=cp,
                         pagina_alt=(f"""
   PAGINA ALTERNATIVA (dueno 03/11 'probalo'; 04/11 'no crees anuncios con post, hacelos nuevos'): {'SIEMPRE, para TODOS los ganadores (no uses el post)' if it.get('anuncios_nuevos') else 'si la CP destino no ve la pagina del ganador, NO lo saltees'}: usa la pagina
   {it['pagina_alternativa']['nombre']} ({it['pagina_alternativa']['page_id']}), que la CP si ve, con un creativo INLINE
   hecho con el material del ganador: de ads_get_creatives saca message, titulo, link y la imagen (image_url) o el video.{(chr(10)+'   LINK DE DESTINO (05/11: el conector a veces no devuelve el link del creativo): si no viene, usa ' + it['link'] + ' (landing del mercado, verificada 200).') if it.get('link') else ''}{(chr(10)+'   PAGINA: antes de la alternativa, proba una pagina que la CP vea (ads_get_ad_account_pages) cuyo nombre sea la marca del mercado ("' + it['marca'] + '") o Secret Nights; si no hay, la alternativa.') if it.get('link') else ''}
   Imagen: object_story_spec con page_id {it['pagina_alternativa']['page_id']} y link_data (link, message, name, call_to_action
   SHOP_NOW), con image_url a nivel creativo o subida con ads_creative_upload_media (image_hash). Video: subilo a la CP destino
   con ads_creative_upload_media desde la URL del video de origen y usa video_data con miniatura. Instagram: ads_get_ig_accounts
   de la CP destino; si hay una cuenta de IG de esa pagina, instagram_user_id; si no, sin instagram_user_id ('Usar pagina de
   Facebook') y verificas effective_instagram_media_id en el paso 8. El texto queda IGUAL al del ganador (idioma del mercado).
   """ if it.get("pagina_alternativa") else ""),
                         reglas_creativo=("Anuncios NUEVOS (creativo inline con la pagina alternativa y el material del ganador), no posts."
                                          if it.get("anuncios_nuevos") else "Ni creativos nuevos: solo posts que ya corren."),
                         existente=(f"OJO: esta campana YA EXISTE de una vuelta anterior: {it['campana_existente']} en {it['act']}. NO crees otra: "
                                    f"lee esa (que no tenga conjuntos ni anuncios de otra vuelta) y segui desde ahi. ") if it.get("campana_existente") else "")


def correr(prompt):
    entorno = dict(os.environ)
    entorno["PATH"] = os.pathsep.join([os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin", "/usr/local/bin",
                                       entorno.get("PATH", "/usr/bin:/bin")])
    entorno["TELEGRAM_AVISO_MINUTOS"] = "100000"
    for k in [k for k in entorno if k.startswith(("CLAUDE_CODE_", "CLAUDECODE"))]:
        del entorno[k]
    herramientas = reporte_meta.meta("ads_get_ad_entities", "ads_get_creatives", "ads_get_datasets", "ads_get_ad_account_pages",
                                     "ads_get_ig_accounts", "ads_get_field_context", "ads_create_campaign", "ads_create_ad_set",
                                     "ads_create_ad", "ads_update_entity", "ads_activate_entity", "ads_get_errors",
                                     "ads_creative_upload_media", "ads_get_ad_images", "ads_get_ad_videos", "ads_create_creative")
    comando = ["claude", "-p", prompt, "--model", MODELO, "--output-format", "json", "--permission-mode", "dontAsk",
               "--setting-sources", "local", "--max-turns", "90", "--allowedTools", *herramientas,
               "--disallowedTools", *reporte_meta.SIN_HERRAMIENTAS]
    r = subprocess.run(comando, env=entorno, capture_output=True, text=True, timeout=40 * 60,
                       stdin=subprocess.DEVNULL, cwd=os.path.join(AQUI, "logs"))
    datos = json.loads(r.stdout)
    return json_objeto(datos.get("result") or "")


def sumar_reparto(it):
    """Que el profit vea las ventas de la campana nueva: reparto de la CP por mercado (y marca si la CP ya tiene ese
    mercado de otra oferta)."""
    with open(MAPA, encoding="utf-8") as f:
        mapa = json.load(f)
    clave = f"| {it['mercado']} |"
    ya = [r for r in mapa["repartos"] if r["cuenta"] == it["cuenta"] and r["campana_contiene"].lower() == clave.lower()]
    if any(r["oferta"] == it["oferta"] for r in ya):
        return False
    if ya:
        clave = f"| {it['mercado']} | {it['marca']}"
    mapa["repartos"].insert(0, {"cuenta": it["cuenta"], "oferta": it["oferta"], "campana_contiene": clave,
                                "_alta": f"escala_ejecutor {datetime.now(ART):%Y-%m-%d %H:%M}"})
    with open(MAPA + ".tmp", "w", encoding="utf-8") as f:
        json.dump(mapa, f, ensure_ascii=False, indent=2)
    os.replace(MAPA + ".tmp", MAPA)
    return True


TOPE_MERCADO_48H = 2
MERCADOS_CONGELADOS = {"FI": "2026-11-07 13:30", "SE": "2026-11-07 13:30"}  # mercado -> hasta (ART)


def guardar_item(it):
    """07/11: otro proceso o un chat pudo tocar la cola mientras este armaba (se perdieron 5 items). Relee y cambia SOLO este item."""
    actual = cargar(COLA, [])
    for i, x in enumerate(actual):
        if x.get("id") == it.get("id"):
            actual[i] = it
            break
    else:
        actual.append(it)
    guardar(COLA, actual)


def tope_mercado_usado(cola, it):
    """Campanas de escala creadas (hecho/parcial/en curso) del mismo mercado y familia en las ultimas 48 h."""
    lim = (datetime.now(ART) - timedelta(hours=48)).strftime("%Y-%m-%d")
    n = 0
    for x in cola:
        if x is it or x.get("mercado") != it.get("mercado") or x.get("familia") != it.get("familia"):
            continue
        m = re.match(r"E-(\d{4}-\d\d-\d\d)", str(x.get("id", "")))
        if not m or m.group(1) < lim or x.get("estado") not in ("hecho", "parcial", "en curso"):
            continue
        oks = [r for r in (x.get("resultado") or []) if isinstance(r, dict) and r.get("resultado") == "ok"]
        n += len(oks) or (2 if x.get("tipo") == "CBO+PUJA" else 1)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id")
    ap.add_argument("--seco", action="store_true")
    a = ap.parse_args()
    hoy = escala_lector.hoy()
    cola = cargar(COLA, [])
    pend = [x for x in cola if x.get("estado") == "pendiente" and (not a.id or x["id"] == a.id)][:POR_VUELTA]
    if a.seco:
        for it in pend:
            print(f"--- {it['id']} {it['oferta']} -> {it['cuenta']} {it['tipo']}")
            print(armar_prompt(it, hoy)[:1800])
        return 0
    if not pend:
        # 08/11: sin esta linea la madre cantaba "arranco pero no dejo registro de trabajo" con la cola vacia
        log("sin pedidos pendientes en la cola: nada que armar")
        return 0
    hechos, frenados = [], []
    for it in pend:
        # TOPE POR MERCADO (04/11, dueno: "esto no puede volver a pasar"): el 03-04/11 se armaron 56 escalas, 6-8 por
        # mercado con los mismos ganadores en 3-5 CP; compitieron entre ellas y las CBO de escala hicieron ROAS 0,74 el
        # dia 1 (898 USD). Maximo TOPE_MERCADO_48H campanas de escala nuevas por mercado+familia en 48 h. Solo pasa
        # por encima un item con "forzar": true (orden del dueno para ESE item, escrita en el item).
        # 05/11 (dueno: "prioriza urgente el roas"): FI y SE saturados (12 y 9 campanas, ROAS 3 dias 1,25 y 1,40, el
        # 05/11 0,30 y 0,37 en tienda). Sin escalas nuevas ahi hasta la fecha: la plata va a DK, CZ, SK, NL.
        congelado = MERCADOS_CONGELADOS.get(str(it.get("mercado") or "").upper())
        if congelado and datetime.now(ART).strftime("%Y-%m-%d %H:%M") < congelado and not it.get("forzar"):
            it["estado"] = "frenado"
            it["resultado"] = [{"resultado": "frenado", "motivo": f"mercado {it.get('mercado')} congelado hasta {congelado}"}]
            guardar_item(it)
            log(f"{it['id']} frenado: mercado {it.get('mercado')} congelado hasta {congelado}")
            frenados.append((it, it["resultado"]))
            continue
        # CANDADO REGLAS 87/92 + CUENTAS FUERA (auditoria 20/11, sin "forzar"): nada NUEVO de MiOferta en las CP de
        # escala-config "sin_mioferta_nuevo" (CP X, CP Y) y nada en cuentas fuera/inhabilitadas.
        cfg_full = json.load(open(CFG_ESCALA))
        sin_pec = {str(x).strip() for x in cfg_full.get("sin_mioferta_nuevo", [])}
        cuenta_it = str(it.get("cuenta") or "").strip()
        ficha_it = (cfg_full.get("cuentas", {}) or {}).get(cuenta_it, {}) or {}
        veto = None
        if str(it.get("familia") or "").strip() == "MiOferta" and cuenta_it in sin_pec:
            veto = f"regla 87/92: nada NUEVO de MiOferta en {cuenta_it}"
        elif cuenta_it in {str(x).strip() for x in cfg_full.get("fuera", [])} or ficha_it.get("fuera"):
            veto = f"{cuenta_it} esta fuera/inhabilitada"
        if veto:
            it["estado"] = "frenado"
            it["resultado"] = [{"resultado": "frenado", "motivo": veto}]
            guardar_item(it)
            log(f"{it['id']} frenado: {veto}")
            frenados.append((it, it["resultado"]))
            continue
        # CANDADO 4 CONDICIONES (dueno 19/11, sin excepcion ni "forzar"): cada ganador se re-chequea aca; el que no
        # cumple CPA <= 60 % del break-even, ROAS >= 1,8, 5+ dias y 5+ ventas sale del pedido. Sin ganadores no se arma.
        e_cfg = json.load(open(CFG_ESCALA))["escala"]
        validos, fuera = [], []
        for g in it.get("ganadores", []):
            ok, motivo = cumple_condiciones(g, it.get("ticket"), hoy, e_cfg)
            (validos if ok else fuera).append(g if ok else f"{g.get('nombre', g.get('ad'))}: {motivo}")
        for f in fuera:
            log(f"{it['id']} ganador fuera por las 4 condiciones: {f}")
        it["ganadores"] = validos
        if not validos:
            it["estado"] = "frenado"
            it["resultado"] = [{"resultado": "frenado", "motivo": "ningun anuncio cumple las 4 condiciones de escala: " + "; ".join(fuera)[:400]}]
            guardar_item(it)
            log(f"{it['id']} frenado: ningun ganador cumple las 4 condiciones")
            frenados.append((it, it["resultado"]))
            continue
        if not it.get("forzar"):
            usadas = tope_mercado_usado(cola, it)
            nuevas = 2 if it["tipo"] == "CBO+PUJA" else 1
            if usadas + nuevas > TOPE_MERCADO_48H:
                it["estado"] = "frenado"
                it["resultado"] = [{"resultado": "frenado", "motivo": f"tope por mercado: ya hay {usadas} escalas nuevas de "
                                    f"{it.get('mercado')} ({it.get('familia')}) en 48 h (maximo {TOPE_MERCADO_48H})"}]
                guardar_item(it)
                log(f"{it['id']} frenado por tope de mercado ({usadas} en 48 h)")
                frenados.append((it, it["resultado"]))
                continue
        it["estado"] = "en curso"
        guardar_item(it)
        tipos = ["CBO", "PUJA"] if it["tipo"] == "CBO+PUJA" else [it["tipo"]]
        resultados = []
        for t in tipos:
            sub = dict(it, tipo=t)
            try:
                res = correr(armar_prompt(sub, hoy))
            except Exception as e:
                res = {"resultado": "error", "motivo": str(e)[:300]}
            res["tipo"] = t
            resultados.append(res)
            log(f"{it['id']} {t} {it['oferta']} {it['cuenta']}: {res.get('resultado')} {res.get('motivo', '')[:150]} {res.get('campana', '')}")
            if res.get("resultado") == "frenado":
                break
        it["resultado"] = resultados
        oks = [r for r in resultados if r.get("resultado") == "ok"]
        it["estado"] = "hecho" if oks and len(oks) == len(tipos) else ("frenado" if any(r.get("resultado") == "frenado" for r in resultados) else ("parcial" if oks else "error"))
        guardar_item(it)
        if oks:
            nuevo = sumar_reparto(it)
            sin_ig = sum(1 for r in oks for ad in r.get("anuncios", []) if not ad.get("ig"))
            sin_utm = sum(1 for r in oks for ad in r.get("anuncios", []) if ad.get("utm") in ("sin utm", False, None))
            linea = (f"{it['cuenta']} {it['oferta']}: " + " · ".join(f"{r.get('nombre')} {r.get('campana')} {r.get('estado')} "
                     f"({len(r.get('anuncios', []))} anuncios, arranca {((r.get('conjuntos') or [{}])[0].get('arranque') or '')[:16]})" for r in oks))
            with open(SURF, "a", encoding="utf-8") as f:
                f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} | ESCALA NUEVA (VPS, escala_ejecutor.py, radar {it['id']}) | {linea}"
                        f"{' · reparto sumado' if nuevo else ''}{f' · SIN IG {sin_ig}' if sin_ig else ''}{f' · SIN UTM {sin_utm}' if sin_utm else ''}\n")
            with open(CONTEXTO, "a", encoding="utf-8") as f:
                f.write(f"- {hoy} BOT DE ESCALA: {linea}. Entra a las subas desde su primera venta (1 T gastado).\n")
            with open(REGISTRO, "a", encoding="utf-8") as f:
                f.write(json.dumps({"dia": hoy, "item": it["id"], "oferta": it["oferta"], "cuenta": it["cuenta"],
                                    "campanas": [r.get("campana") for r in oks], "madres": [g.get("nombre") for g in it.get("ganadores", [])],
                                    "hipotesis": it.get("porque")}, ensure_ascii=False) + "\n")
            hechos.append((it, oks, sin_ig, sin_utm))
        else:
            frenados.append((it, resultados))
    if hechos or frenados:
        from telegram import enviar
        L = ["BOT DE ESCALA: campanas nuevas (Europa arranca 05:00, EN/IN 00:00)", ""]
        for it, oks, sin_ig, sin_utm in hechos:
            port = escala_lector.config()["cuentas"].get(it["cuenta"], {}).get("portfolio", "")
            L.append(f"{it['cuenta']} · {it['oferta']} · {port}")
            for r in oks:
                L.append(f"{r.get('nombre')}: {len(r.get('anuncios', []))} anuncios")
            if sin_ig or sin_utm:
                L.append(f"ACCION REQUERIDA: {sin_ig} sin Instagram / {sin_utm} sin UTM (edicion multiple -> Identidad / Seguimiento)")
            L.append("")
        for it, rs in frenados:
            L.append(f"NO SE ARMO {it['oferta']} en {it['cuenta']}: " + "; ".join((r.get("motivo") or "")[:140] for r in rs))
        enviar("\n".join(L).strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
