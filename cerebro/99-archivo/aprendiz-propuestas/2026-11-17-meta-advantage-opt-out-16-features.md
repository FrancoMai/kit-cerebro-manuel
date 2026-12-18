# Propuesta aprendiz 2026-11-17: mejoras IA de Advantage+ apagadas explicitas (16) en todo anuncio

Accion: UPDATE de la linea 77 de 04-lecciones/INDEX.md (leccion 2026-11-10-meta-ads-checklist-fijo...) + leccion nueva enlazada + 2 lineas de checklist (meta-armador, meta-auditor).
Recurrencia: 2da vez de "borrador de Meta con mejoras IA/configuracion que el auditor no vio" (1ra: 2026-11-10). No es 3 strikes aun.

Senal: borrador de anuncio con formato flexible, "revelar detalles con el paso del tiempo" u otra mejora Advantage+ activa, o sin URL del sitio visible en el Administrador.
Causa raiz: Meta deja a su criterio toda feature Advantage+ no declarada OPT_OUT, y armador y auditor solo miraban las que conocian por la API.

## Leccion propuesta: 04-lecciones/2026-11-17-meta-advantage-plus-opt-out-explicito-16-features.md
---
type: leccion
created: 2026-11-17
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-17"
---
# Meta: apagar las 16 mejoras Advantage+ de forma explicita
## Punto clave
Feature no declarada = Meta la prende a su criterio. Se apagan las 16 explicitas, en una llamada sola por anuncio, y se verifica en el borrador.
## Accion
Despues de crear cada anuncio: ads_update_entity SOLO con {"advantage_plus_creative_defaults":"OFF","advantage_plus_creative_opt_out_features":[enhance_cta, inline_comment, image_brightness_and_contrast, text_optimizations, description_automation, video_auto_crop, image_touchups, add_text_overlay, image_animation, video_filtering, adapt_to_placement, standard_enhancements_catalog, reveal_details_over_time, creative_stickers, text_translation, translate_voiceover]}. Verificar con ads_get_ad_entities object_state=draft: las 16 en OPT_OUT, contextual_multi_ads OPT_OUT, active_errors vacio, call_to_action.value.link = URL de la landing. Ejemplo: oferta de articulaciones IT, 3 borradores con mejoras prendidas vistos por Franco.

## Linea INDEX (reemplaza el tramo "2 mejoras IA YA en el borrador" de la linea 77)
... + Advantage+: las 16 features OPT_OUT explicitas en una llamada sola por anuncio, verificadas en el borrador, y call_to_action.value.link = landing [[2026-11-17-meta-advantage-plus-opt-out-explicito-16-features]] ...

## Checklist
- 2026-11-17 | meta-armador | Tras crear cada anuncio, enviar solo advantage_plus_creative_defaults OFF + las 16 opt_out features y verificar en el borrador [[2026-11-17-meta-advantage-plus-opt-out-explicito-16-features]]
- 2026-11-17 | meta-auditor | BLOQUEAR si en el borrador falta OPT_OUT explicito de alguna de las 16 features o call_to_action.value.link no es la landing [[2026-11-17-meta-advantage-plus-opt-out-explicito-16-features]]

## Parche (no aplicado)
- meta-armador, seccion de creacion de anuncios: agregar el paso de la llamada de arriba despues de ads_create_ad.
- meta-auditor, checklist de borrador: agregar las 2 verificaciones (16 OPT_OUT + link) como BLOQUEAR; prohibido aprobar solo por API sin leer object_state=draft.

## CORRECCION 2026-11-17 (orquestador, tras auditor-aprendizajes = PREGUNTAR)
Manda la regla de Franco 2026-11-10: quedan PRENDIDAS solo enhance_cta e inline_comment; las otras 14 en OPT_OUT.
Llamada: advantage_plus_creative_defaults=OFF y despues advantage_plus_creative_features=["enhance_cta","inline_comment"]; verificar que el borrador diga 2 encendidas y other_enabled vacio.
Aplicado en los 3 anuncios de Articolazioni IT (respuesta: 2 enabled, other_enabled []).
