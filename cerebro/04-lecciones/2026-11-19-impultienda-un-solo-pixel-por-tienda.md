---
type: leccion
created: 2026-11-19
tags: [productos-digitales, meta-ads]
status: activa
recurrencias: 1
validada: 2026-11-19
moc: moc-productos-digitales
source: "yo, sesion 2026-11-19 (Franco ordeno la regla)"
---

# Cada tienda de Impultienda lleva UN solo pixel, el de su campana, con su token CAPI

## Punto clave
- REGLA (Franco, 2026-11-19, obligatoria): por tienda, EXACTAMENTE 1 pixel + su token CAPI. Nunca 2. - Pixel nuevo o cambiado: usar pixel_id SIN agregar_pixel (reemplaza) o quitar_pixel del viejo en el mismo paso. - Misma oferta en otro mercado (ej. Sabiduria Oculta ES/IT/PT): el MISMO pixel puede estar en varias tiendas, pero cada tienda con 1 solo. Oferta distinta = pixel propio (D26).


## Que paso
Articolazioni tenia 2 pixeles en Meta/Tracking: <ID> (viejo, "Pixel Articolazioni") y <ID> (el de las campanas en Meta). Las otras 6 tiendas tenian 1. Se saco el viejo; quedo el de la campana, con token valido y cargando.

## Por que paso
Se cargo un pixel nuevo con agregar_pixel y nadie saco el anterior.

## Como evitar
- REGLA (Franco, 2026-11-19, obligatoria): por tienda, EXACTAMENTE 1 pixel + su token CAPI. Nunca 2.
- Pixel nuevo o cambiado: usar pixel_id SIN agregar_pixel (reemplaza) o quitar_pixel del viejo en el mismo paso.
- Misma oferta en otro mercado (ej. Sabiduria Oculta ES/IT/PT): el MISMO pixel puede estar en varias tiendas, pero cada tienda con 1 solo. Oferta distinta = pixel propio (D26). (Franco, 2026-11-19)
- El correcto = el promoted_object.pixel_id de la campana/conjunto en Meta (ads_get_ad_entities level adset), no el de la nota.
- Cierre: configurar_tracking sin datos en la tienda; debe listar 1 pixel "con token".
