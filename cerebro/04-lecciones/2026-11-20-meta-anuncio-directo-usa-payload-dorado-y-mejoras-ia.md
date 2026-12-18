---
type: leccion
created: 2026-11-20
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-11-20
---
# Anuncio armado a mano por el conector salio sin el molde fijo

## Punto clave
Al crear anuncios directo con ads_create_ad (sin meta-armador) salieron con copy corto, titulo sin emoji, descripcion sin estrellas y sin las 2 mejoras de IA. Franco lo vio y hubo que rehacer los 3.

## Que hacer
- Todo anuncio sale del payload dorado: titulo "🎁 -75% OFF · <nombre literal>", descripcion "⭐⭐⭐⭐⭐ 5/5 - Prodotto consigliato ✅ - +N <avatar> ...", copy LARGO al avatar (dolor, culpa, mecanismo, 3 beneficios con ✅, garantia 7 dias, CTA), CTA SEE_DETAILS, UTM regla 20.
- Mejoras de IA: ads_update_entity (con ad_account_id) {"advantage_plus_creative_defaults":"OFF","advantage_plus_creative_features":["enhance_cta","inline_comment"]}.
- Publicar: ads_activate_entity entity_type ad + object_ids (no publish_as_active sobre la campana).
- Verificar con ads_get_creatives fields title, description, body, advantage_plus_creative_enhancements ANTES de decir listo.
