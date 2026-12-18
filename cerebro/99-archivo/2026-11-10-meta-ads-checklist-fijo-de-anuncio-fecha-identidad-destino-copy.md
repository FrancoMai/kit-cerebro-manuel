---
type: leccion
created: 2026-11-10
tags: [meta-ads]
status: activa
moc: "[[moc-meta-ads]]"
source: "Franco, sesion 2026-11-10 (correccion al borrador Nuggetsy PL)"
aliases: ["Checklist fijo de cada anuncio de Meta"]
---

> Reemplazada por [[payload-dorado-anuncio-meta]] (nota unica) y [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva) el 2026-11-18. Contenido absorbido.


# Checklist fijo de cada anuncio de Meta (todas las ofertas)

## Punto clave
El borrador Nuggetsy PL salio sin fecha, sin copys, sin destino ni CTA. Franco lo corrigio y dejo
estas reglas PERMANENTES para TODOS los anuncios de TODAS las ofertas. Verificar cada una leyendo el borrador antes de decir "listo".

## Que paso
Se armo 1 campana + 1 conjunto + 5 anuncios con video, pero sin start_time, sin copy por video,
sin destino sitio web, sin CTA, sin titulo de oferta ni descripciones.

## Causa raiz
Afirmar de memoria "el conector no puede" sin probarlo. Franco lo desmintio el 2026-11-10: las mejoras de IA SI se cambian por el conector.

## Regla (checklist) - corregida 2026-11-10
0. Regla de oro: NUNCA decir "no se puede" por el conector sin probarlo (ads_update_entity y leer el borrador con ads_get_ad_entities object_state=draft).
1. Inicio: 00:00 (hora de Argentina) del DIA SIGUIENTE a hoy (hoy.py). Campana y conjunto.
2. Identidad: pagina de Facebook Good Living Today, usada tambien en Instagram ("Usar pagina de Facebook"). Ubicacion Instagram SIEMPRE prendida: nunca publisher_platforms ni *_positions; sin cuenta IG aparte ni instagram_user_id. Jamas preguntar a Franco por IG. Franco 2026-11-17: "no usamos una cuenta de Instagram, usamos la pagina de Facebook para mostrarnos en Instagram".
3. Destino: sitio web con la landing de ESA oferta (link_urls.website_url) + UTM de la regla 20. "Destinos personalizados" (Tienda) TODO apagado siempre.
4. Texto principal LARGO, hablandole LITERAL al avatar ideal de la investigacion (voz-cliente/avatar): varios dolores, deseos, beneficios, promesa clara; storytelling solo si es 100% congruente con el avatar; que sienta que es para el. Un angulo/nivel distinto por anuncio. Idioma del mercado.
5. Titulo = la oferta, en el idioma del mercado (ej. PL: "-75% OFF TYLKO DZIS").
6. Descripcion: UNA (Franco, 2026-11-10, reemplaza las 3), en video_data.link_description: "5/5 - Polecany produkt". asset_feed_spec es dinamico y no sirve en Ventas.
7. CTA siempre "Ver detalles" (SEE_DETAILS).
8. IA de Meta: SOLO enhance_cta y inline_comment, YA EN EL BORRADOR antes de publicar (PRIORIDAD, Franco 2026-11-10); si falta en uno publicado, reenviar creativo + activar.
8b. PRIORIDAD: certificar el borrador al 100% (checklist completo, eco del creativo con las 2 mejoras, active_errors vacio) ANTES de tocar publicar. Corregir despues de publicar es el error.
9. Tras publicar: releer borrador (vacio) y estado vivo (ACTIVE, no rechazado). Las mejoras no se leen en vivo: solo el eco del update; decirlo. Si Meta rechaza: avisar a Franco, diagnosticar, corregir, republicar, verificar vivo. URLs del archivo del payload, nunca retipeadas.

## Por el conector (VERIFICADO 2026-11-10, ads_update_entity + lectura del borrador: 5 anuncios, active_errors vacio)
- Creative inline: object_story_spec {page_id} + asset_feed_spec {ad_formats [SINGLE_VIDEO], videos, bodies, titles, link_urls, call_to_action_types [SEE_DETAILS]} + url_tags + contextual_multi_ads OPT_OUT + tracking_specs del pixel. start_time acepta "AAAA-MM-DDT00:00:00-03:00".
- Destinos personalizados apagados: creative.destination_spec = {"native_commerce_experience":{"shop":{"action_metadata":{"type":"DEFAULT"},"enroll_status":"OPT_OUT"}},"destination_type":"WEBSITE_AND_SHOP_OPT_OUT"} ("WEBSITE" solo es invalido).
- Mejoras de IA: creative.degrees_of_freedom_spec.creative_features_spec con enhance_cta OPT_IN, inline_comment OPT_IN y OPT_OUT en standard_enhancements, image_brightness_and_contrast, text_optimizations, add_text_overlay, image_touchups, video_auto_crop. advantage_plus_creative_defaults:"OFF" es ruta equivocada (rechazado).
- Instagram = pagina: probado 2026-11-10: object_story_spec.instagram_user_id=<id de pagina> rechazado ("not an Instagram account ID that Ads MCP tools accept"); instagram_actor_id rechazado antes; ads_get_ig_accounts de la cuenta francia devuelve 3 IG, ninguna ligada a la pagina. Sin via por conector: no es bloqueo ni paso manual; se usa el default (pagina de FB) y Instagram sigue prendido en ubicaciones.

## Regla general (Franco, 2026-11-10)
Si el conector no tiene via para algo menor, NO se le pasa un paso manual a Franco ni se deja pendiente: se sigue con el default o se rodea, y se anota como dato. Franco no hace pasos manuales (regla 48). Se lanza la campana igual.
