---
type: leccion
created: 2026-11-24
tags: [meta-ads]
recurrencias: 2
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-24 (reto por S/O Paises Bajos + Belgica)"
---

# Una campana no esta lanzada hasta ver los anuncios VIVOS en Meta

## Punto clave
S/O Paises Bajos + Belgica quedo con campana y conjunto activos pero los 4 anuncios en BORRADOR (nunca publicados; Meta dio error 3858504 por el campo viejo standard_enhancements). Se dio por lanzada sin mirar. Lanzar = anuncios publicados, no creados.

## Que paso
- Campana y conjunto salieron ACTIVE (arrancaron 24/11 12:09); los 4 anuncios quedaron staged con publish_error. Ads Manager mostraba "No hay anuncios".
- Un conjunto que ya arranco NO deja cambiar start_time (error 1487057).

## Regla
1. Cierre de todo lanzamiento: leer en vivo (ads_get_ad_entities level=ad, sin object_state=draft) y contar anuncios ACTIVE/IN_PROCESS = los de la ficha; ademas leer object_state=draft y exigir 0 borradores de esa campana. Si hay borradores o publish_error, NO se dice "listo".
2. Publicar por object_ids y releer. Un handoff PUBLISHING no prueba nada.
3. Arranque programado (ej. manana 00:00 Paris): poner start_time al CREAR el conjunto, antes de publicar. Si ya arranco: duplicar el conjunto (copia sus anuncios), start_time nuevo, publicar, borrar el viejo.
4. Error 3858504 (standard_enhancements OPT_IN, ya retirado): ads_update_entity no puede editar mejoras de ese formato; recrear cada anuncio con ads_create_ad inline (mismos video_id, image_hash, textos, url_tags) y descartar los borradores rotos.
5. CP CEREBRO (2026-12-02, Biblia Etiope RO): el conector no esta habilitado (object_state=draft da 'not enabled'), y lo creado por Graph API no deja borradores. El cierre: listar por Graph lo creado HOY en la cuenta (campaigns/adsets/ads, created_time) y exigir 1-1-N sin sobrantes. Anuncios hechos desde un post sin publicar: el post no se lee (pide pages_read_engagement). Destino y UTM se verifican en /{ad_id}/previews (abrir el iframe y buscar dominio + utm_source).

## Senal
"Campana ACTIVE" + conteo de anuncios vivos 0 o borradores pendientes. Relacionada: regla 9 (verificar por artefacto), regla 65.
