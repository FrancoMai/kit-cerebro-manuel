# Propuesta aprendiz 2026-11-25 - mejoras IA vacias en anuncio publicado

Accion: UPDATE de [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]] (mismo tema, nueva recurrencia). No lección nueva.

Senal: ads_get_creatives devuelve advantage_plus_creative_enhancements vacio en un anuncio ya publicado; meta-auditor CORREGIR en compuerta 0a.
Causa raiz: armador y orquestador trataron "vacio" como limite del conector ("no insistir") en vez de falla a corregir; las mejoras no se pusieron en el borrador antes de activar.
Recurrencia: 2da vez (2026-11-20 y 2026-11-25), no 3ra: aun sin strike 3, pero va parche al agente.

## Texto a AGREGAR al final de "Que hacer" de la leccion (<=1.500 car.)
- Leer advantage_plus_creative_enhancements vacio = ponerlas, NUNCA aceptarlo ni "no insistir". Hacerlo ANTES de activar, en el borrador (no cuesta revision extra).
- Si ya esta publicado: por cada anuncio ads_update_entity(entity_type=ad, fields={"advantage_plus_creative_features":["enhance_cta","inline_comment"]}) (queda en borrador) y luego ads_activate_entity(entity_id=ad, object_ids=[ad]) sin publish_as_active. Genera creativo nuevo que vuelve a revision.
- Cierre: ads_get_creatives de los creativos NUEVOS (ambas OPT_IN), ads_creative_delete de los viejos huerfanos y ads_get_creative_ads vacio en ellos (regla 65).
- Caso (ejemplo): clon DK, 3 anuncios publicados con las mejoras vacias.

## Linea INDEX (UPDATE de la linea 107, agregar al final)
... Si leen vacio las 2 mejoras: ponerlas en el borrador antes de activar; nunca "aceptable".

## Linea checklist (<=220 car., sin oferta)
- 2026-11-25 meta-armador: Mejoras IA vacias = ponerlas (enhance_cta+inline_comment) en el borrador ANTES de activar; nunca aceptar. [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]]

## Parche de agente
- meta-armador.md, linea 14 (AUTOCHEQUEO) : agregar al final "Si advantage_plus_creative_enhancements viene vacio: ads_update_entity advantage_plus_creative_features=[enhance_cta,inline_comment] por anuncio y re-activar; prohibido darlo por aceptable ('no insistir')."
- meta-auditor.md, item 0a: agregar "vacio = CORREGIR siempre, sin excepcion por conector."

APRENDIZAJE: advantage_plus_creative_enhancements vacio en un anuncio no es aceptable: ponerlas (enhance_cta e inline_comment) en el borrador antes de activar y verificar los creativos nuevos.
