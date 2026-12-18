# Propuesta aprendiz 2026-11-28 - Meta guardo solo 1 de las 2 mejoras IA

Accion: UPDATE de [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]] + linea INDEX 117. No leccion nueva.
Recurrencia: 3ra vez (2026-11-20 vacio, 2026-11-25 vacio, 2026-11-28 parcial). 3 strikes = checklist dentro del agente meta-armador (parche abajo), no agente nuevo.

Senal: ads_get_creatives del creativo PUBLICADO muestra en advantage_plus_creative_enhancements solo enhance_cta (falta inline_comment OPT_IN); meta-auditor BLOQUEAR.
Causa raiz: el armador dio por bueno el pedido/eco de las 2 mejoras sin leer el creativo publicado campo por campo; Meta puede guardar solo una.

## Texto a AGREGAR en "Que hacer" de la leccion
- Tras crear o clonar, leer cada creativo PUBLICADO (ads_get_creatives, campo advantage_plus_creative_enhancements) y exigir enhance_cta Y inline_comment en OPT_IN. Una sola = falla igual que vacio.
- Al crear inline (ads_create_ad): degrees_of_freedom_spec.creative_features_spec {enhance_cta:{enroll_status:OPT_IN}, inline_comment:{enroll_status:OPT_IN}} DESDE la creacion.
- Si falta una: NO editar (ads_update_entity rechaza advantage_plus_creative_features en anuncios con dynamic creative/placement customization). Recrear el anuncio con las 2, releer el creativo nuevo, borrar anuncio viejo y creativo huerfano (regla 65). Recien ahi meta-auditor.
- Caso (ejemplo): clon S/O Serbia, 4 creativos con solo enhance_cta.

## Linea INDEX (UPDATE de la 117, agregar al final)
... Leer las 2 en el creativo publicado: si falta una (no solo vacio), recrear antes del auditor.

## Linea checklist (<=220 car., sin oferta)
- 2026-11-28 meta-armador: leer enhancements del creativo PUBLICADO; sin enhance_cta e inline_comment OPT_IN, recrear antes de auditar. [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]]

## Parche exacto (agente meta-armador.md, seccion autochequeo, linea 14)
Agregar al final: "Exigir LAS 2 en OPT_IN por creativo publicado; si Meta guardo solo una (o ninguna), recrear el anuncio con las 2, releer el creativo nuevo y borrar el viejo antes de meta-auditor."
