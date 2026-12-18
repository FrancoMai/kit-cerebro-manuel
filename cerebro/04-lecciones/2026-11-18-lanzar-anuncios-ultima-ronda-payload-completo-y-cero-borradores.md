---
type: leccion
created: 2026-11-18
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Anuncios: ultima ronda de videos, payload completo y cero borradores sobrantes

## Punto clave
Al armar anuncios, el video_id sale SIEMPRE del meta/ids-rN.json de N mas alto, nunca de cr-*-v2.json ni de rondas viejas. El creativo lleva el payload dorado entero (incluye reveal_details_over_time OPT_OUT y destination_spec completo) y se lee lo publicado contra la lista de [[payload-dorado-anuncio-meta]]. Antes de cerrar: ads_get_ad_entities object_state=draft sin object_ids = 0 borradores sobrantes.

## Accion
1. video_id: ls meta/ids-r*.json, tomar el ultimo; verificar que los 3 ganchos sean distintos.
2. Publicado vs payload dorado: mejoras IA 2/2, si falta -> reenviar creativo completo.
3. Borrar lo reemplazado SIN preguntar (regla 65 + "lanza X" ya autorizan). DELETED sobre anuncio vivo queda en borrador: publicarlo con ads_activate_entity (object_ids).
4. Listar borradores de la cuenta y borrar los propios sobrantes; contar 1-1-3.
Ejemplo: articolazioni IT 2026-11-18 (videos r2 iguales, mejoras IA 0/3, 4 borradores, permiso pedido de mas).


## Correccion 2026-11-18 20:30 (Franco vio mejoras faltantes y borradores)
- Causa 1: degrees_of_freedom_spec en el creativo es IGNORADO por Meta. Las 2 mejoras se prenden en el ANUNCIO: ads_update_entity con solo advantage_plus_creative_defaults OFF + advantage_plus_creative_features [enhance_cta, inline_comment], y ads_activate_entity. Se verifica con ads_get_creatives (advantage_plus_creative_enhancements), nunca con el eco.
- Causa 2: borrador nunca publicado no se borra con DELETED + activate (error 1487839). Se usa discard_draft_changes=true + confirmation_token. Cierre: object_state=draft vacio.
