---
type: propuesta-aprendiz
created: 2026-11-23
tags: [meta-ads]
status: pendiente-auditor
moc: moc-meta-ads
---

# Propuesta: miniatura de video en anuncio = creativo inline completo

## Accion
UPDATE (no ADD). Ya existe [[2026-10-12-meta-ads-miniatura-de-video-con-hash]] (linea 18 de INDEX). Se agrega el procedimiento verificado en la vuelta 3 del clon CHEQUIA.

## Senal de deteccion
Miniatura de video de anuncio en borrador de 160 px, o creativo que no cambio tras subir una imagen nueva.

## Causa raiz
Subir la imagen (hash) no cambia el anuncio: el creativo sigue apuntando a la miniatura vieja hasta que se reemplaza el creativo completo.

## Leccion (agregar a la leccion 2026-10-12 en seccion "Que hacer")
## Punto clave
La miniatura de un video se cambia en el creativo completo, no suelta. Frame a 0,1 s, imagen nueva con hash, creativo inline entero con ads_update_entity y verificacion leyendo el borrador.

Pasos:
1. Frame exacto a 0,1 s con ffmpeg (no a 1 s).
2. Subir: ads_create_upload_url, curl, ads_finalize_local_ad_image_upload (image_hash nuevo).
3. ads_update_entity con fields.creative inline completo: object_story_spec.video_data con image_hash nuevo, mismo video_id, texto, CTA, url_tags y degrees_of_freedom_spec.
4. Verificar en el borrador: miniatura nueva y creativo cambiado. Si no cambio, no se da por hecho.

## Checklist (linea nueva para meta-armador)
2026-11-23 meta-armador: miniatura de video = frame a 0,1 s, image_hash nuevo y creativo inline completo (ads_update_entity); verificar en borrador que cambio. [[2026-10-12-meta-ads-miniatura-de-video-con-hash]]

## Parche exacto de agente
- meta-armador.md, seccion "Reglas" (linea 26): agregar al final "Miniatura de video: frame a 0,1 s, imagen nueva y creativo inline completo con ads_update_entity; subir sola no cambia el anuncio."
- meta-armador.md, linea 44 ("Miniatura de video >=160 px"): agregar "(frame a 0,1 s; ver leccion 2026-10-12)".

## Recurrencia
Primera vez con este procedimiento. No es 3 strikes: no hace falta agente nuevo.

## Global
Vale para todas las ofertas y clones. Sin nombre de oferta.
