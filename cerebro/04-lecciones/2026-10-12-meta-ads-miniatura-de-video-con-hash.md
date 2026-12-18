---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-20), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 4
validada: 2026-10-15
moc: moc-meta-ads
---

# Creativos por el conector: image_hash, nunca image_url (video e imagen)

## Punto clave
En ads_create_creative la imagen (de un anuncio de imagen o la miniatura de un video) va con
image_hash. Con image_url el creativo se crea, pero cada anuncio que lo usa queda con error de
publicacion 1443051.

## Qué pasó
Armando una campana de trafico de descorche, los 3 creativos de video se crearon pasando como
miniatura la URL de la imagen del video (campo picture de ads_get_ad_videos). Los creativos
salieron bien, pero al crear los anuncios cada uno devolvio active_errors
ObjectStorySpecRedundant (1443051). Hubo que rehacer los 3 creativos y marcar como DELETED 3
anuncios del borrador, que igual siguen apareciendo ahi con el error.

Recurrencia 2026-10-14 (otro descorche, anuncios de IMAGEN): ads_creative_upload_media todavia
no estaba habilitada en esa cuenta ("gradually being rolled out"), asi que el creativo se armo
con image_url de Pexels. Mismo error 1443051 en el anuncio de prueba. Se resolvio: creativos
"import-..." con image_url solo para meter la imagen en la cuenta, leer su image_hash con
ads_get_creatives, y crear los creativos definitivos con image_hash. 15 anuncios sin errores.

Recurrencia 2026-10-15 (descorche, imagenes): los 5 creativos se armaron otra vez con image_url
y los 5 anuncios del primer conjunto quedaron con 1443051. Se recrearon con image_hash y los 5
rotos se marcaron DELETED antes de publicar (si no, ensucian el borrador).
Compuerta (recurrencia 3): hook-armado-meta.py deniega ads_create_creative con image_url/picture
(salvo "import" en el nombre o REGLA-OK), tambien en descorche. Hasta que el usuario lo registre
en ~/.claude/settings.json, esta leccion sigue activa.

## Por qué pasó
El conector baja la image_url, la convierte en hash y guarda los dos campos en video_data. Meta
acepta uno solo. El error no salta al crear el creativo, recien al crear el anuncio.

## Cómo evitar
Pasar solo image_hash. Si no hay hash, subir antes la imagen con ads_creative_upload_media
(IMAGE) y usar el hash que devuelve. Si esa herramienta no esta habilitada en la cuenta: un
creativo descartable con image_url importa la imagen; leer su image_hash (ads_get_creatives
fields image_hash) y crear el creativo real con ese hash. Antes de cargar la tanda, crear UN
anuncio y confirmar que active_errors venga vacio.

Agregado 2026-10-20 (19 miniaturas): si la imagen esta solo en la Mac (primer cuadro sacado con
ffmpeg) y no hay URL publica, anda la subida local sin app: (1) ads_creative_upload_local_image
con nombre, mime, tamano y sha256 -> devuelve upload_url y upload_authorization; (2) curl POST al
upload_url con los encabezados Authorization: OAuth <token>, offset: 0, file_size,
X-Entity-Name, X-Entity-Length, X-Entity-Type y Content-Type application/octet-stream (sin
X-Entity-Name da 400) -> devuelve completion_token; (3) ads_finalize_local_ad_image_upload ->
image_hash. Los tokens vencen en ~30 min: preparar, subir y cerrar por tandas. 19 de 19 sin error.

## Señal de detección
Estás por crear cualquier creativo (imagen o video) con image_url → detente y usá image_hash;
imagen solo local: subida local con upload_url + finalize; probá un anuncio antes de la tanda.

Recurrencia 2026-10-24 (mudanza de tienda, anuncios de VIDEO de una pagina): un anuncio con object_story_id reutiliza el post y su link: NO se puede cambiar el destino. Para apuntar a otra tienda hay que crear el anuncio con object_story_spec.video_data (video_id + link nuevo). Meta pide miniatura: falta image_hash -> error 1443226 ("needs a video thumbnail"); la miniatura del creativo viejo es de 64 px. Solucion que anduvo: ads_creative_upload_media (upload_source URL, IMAGE, URL publica de una imagen del producto) -> hash -> video_data.image_hash; 4 de 4 sin error. Un borrador roto, aunque se marque DELETED, bloquea ads_activate_entity de toda la campana: se rehizo la campana entera (no usar ignore_validation_errors sin que Franco vea el error). Probar UN anuncio antes de la tanda.

Recurrencia 2026-10-24 (reuso por creative_id): 3 videos nuevos de ES reusados por creative_id fallaron al publicar con ObjectStorySpecRedundant (el creativo trae image_url e image_hash). Solucion que anduvo 8 de 8: creative inline {"object_story_id":"<pagina>_<post>","url_tags":"<UTM>"} (post sacado de effective_object_story_id).
