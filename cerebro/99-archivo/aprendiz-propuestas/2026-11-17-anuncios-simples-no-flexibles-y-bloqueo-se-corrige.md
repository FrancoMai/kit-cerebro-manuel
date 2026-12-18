# Propuesta 2026-11-17: anuncios simples (no flexibles) + BLOQUEAR se corrige hasta APROBAR

Entrada: correccion de Franco 2026-11-17 (Fegato IT, cuenta francia). Recurrencia: 2 (la 2da parte repite la leccion 2026-11-12 lanzar-oferta-no-se-cierra-parcial); aun no es 3 strikes.

## Parte A: ADD (leccion nueva)
Senal: ads_create_ad / creativo con is_creative_flex_feature_aware=true; Ads Manager muestra "anuncios flexibles" (varios por anuncio) o videos viejos.
Causa raiz: el armador dejo el flag flexible en true por defecto y tomo videos de la biblioteca en vez del ultimo render; nadie verificaba el DRAFT leyendolo de vuelta.

Archivo: 04-lecciones/2026-11-17-meta-anuncios-simples-nunca-flexibles.md
```
---
type: leccion
created: 2026-11-17
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-11-17
---
# Anuncios simples, nunca flexibles
## Punto clave
Cada anuncio de Meta es simple y singular: 1 creativo, 1 video, is_creative_flex_feature_aware=false, y el video es el ULTIMO render, nunca uno de la biblioteca. Tras crear, se lee el anuncio y se confirma object_state=DRAFT y flag=false.
## Que paso
Fegato IT: 3 drafts (<ID>, <ID>, <ID>) salieron con flag true; Franco vio 4 variantes por anuncio y anuncios viejos. Se corrigio a false.
## Accion
1. Crear con el flag en false explicito. 2. Usar solo el mp4 del ultimo render (fecha posterior al guion final). 3. Leer de vuelta cada anuncio: flag=false, 1 video, DRAFT. 4. Nada se lanza hasta que Franco diga "lanzala".
```

## Parte B: UPDATE de INDEX linea 80 (lanza X / PARCIAL)
Agregar al final de esa linea: "Si un auditor da BLOQUEAR/CORREGIR/MEJORAR, se corrige y se vuelve a auditar hasta APROBAR; jamas se cierra reportando el bloqueo (recurrencia 2, 2026-11-17)."
Nueva linea INDEX (para Parte A): - **Estas por crear o subir un anuncio a Meta** -> flag is_creative_flex_feature_aware=false, 1 video singular del ultimo render, leer DRAFT de vuelta; sin "lanzala" no se lanza. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Checklist (<=220 car.)
- 2026-11-17 meta-armador/meta-auditor: crea cada anuncio simple (flex=false, 1 video del ultimo render) y lee el DRAFT; ante BLOQUEAR corrige hasta APROBAR. [[2026-11-17-meta-anuncios-simples-nunca-flexibles]]

## Parches exactos
- meta-armador, seccion de creacion de anuncios: agregar "is_creative_flex_feature_aware=false siempre; 1 anuncio = 1 video del ultimo render; tras ads_create_ad leer object_state=DRAFT y el flag".
- meta-auditor, checklist de borradores: agregar BLOQUEA si flex=true, si hay >1 video por anuncio o si el mp4 no es el ultimo render.
- skill meta-ads y lanzar-oferta, seccion cierre: "BLOQUEAR/CORREGIR/MEJORAR = bucle de correccion hasta APROBAR; no se cierra reportando"; no lanzar sin "lanzala" de Franco.
- Ignorar Impul Pay en este chat (lo resuelve Franco aparte): no es leccion.

Accion: ADD (Parte A) + UPDATE (INDEX linea 80, Parte B).
