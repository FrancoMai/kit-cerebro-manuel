ACCION: ADD leccion + UPDATE INDEX linea 87 (la de payload-dorado). Recurrencia: mejoras IA y "leer lo publicado" ya estaban en la linea 87 y se saltearon = 2do strike de la misma causa (paso de memoria, no de codigo). 3er strike -> que chequeo-lanzamiento.py lo verifique.

SENAL: armar/publicar anuncios con "lanza X" despues de rehacer videos (hay varias rondas meta/ids-rN.json) o rehacer anuncios en una campana.

CAUSA RAIZ: el armador arma de memoria (archivo viejo, payload parcial, sin listado final) en vez de un cierre por artefacto que compare ultima ronda, payload dorado y borradores de la cuenta.

--- LECCION: 04-lecciones/2026-11-18-lanzar-anuncios-ultima-ronda-payload-completo-y-cero-borradores.md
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

--- INDEX UPDATE linea 87, agregar al final:
 Videos: video_id del meta/ids-rN.json mas alto; borrar lo reemplazado sin preguntar (DELETED en vivo = borrador -> ads_activate_entity); cerrar con borradores de la cuenta = 0. [[2026-11-18-lanzar-anuncios-ultima-ronda-payload-completo-y-cero-borradores]]

--- CHECKLIST (meta-armador / lanzar-oferta), 2026-11-18:
Tomá el video_id del ids-rN.json mas alto; publicá el payload dorado entero y leelo; borrá lo reemplazado sin preguntar (DELETED vivo -> ads_activate_entity) y cerrá con 0 borradores. [[2026-11-18-lanzar-anuncios-ultima-ronda-payload-completo-y-cero-borradores]]

--- PARCHE (proponer, no aplicado):
meta-armador, seccion de cierre/verificacion: agregar los pasos 1-4 de Accion. chequeo-lanzamiento.py: agregar chequeo "video_id de anuncios == ultimo ids-rN.json" y "borradores draft en cuenta == 0".
