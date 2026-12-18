# Propuesta aprendiz 2026-11-28 - borrador Meta se publica solo y pierde inline_comment

Accion: UPDATE (no ADD). Corrige la propuesta hermana 2026-11-28-mejoras-ia-solo-una-guardada-recrear.md: su arreglo (ads_update_entity) FALLA; el que funciona es ads_create_creative. UPDATE de [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]] + INDEX 117 + meta-armador linea 64 punto 8.
Recurrencia: 3ra vez de mejoras IA incompletas (11-20, 11-25, 11-28) = checklist en meta-armador, no agente nuevo.

Senal: tras armar inline en borrador, los IDs cambian (campana nueva publicada antes de activar), enhancements solo enhance_cta, anuncio duplicado en borrador; ads_update_entity da "dynamic creative or placement asset customization".
Causa raiz: el armador confio en el borrador inline y no releyo lo PUBLICADO (IDs, enhancements, conteo) antes de activar.

## Que hacer (agregar a la leccion)
- Tras crear inline: releer IDs vigentes de campana/conjunto/anuncios (pueden cambiar al publicarse solos) y contar anuncios en borrador = ficha; sobrante = discard_draft_changes.
- Falta inline_comment: NO ads_update_entity (no editable). ads_create_creative con advantage_plus_creative_features ["enhance_cta","inline_comment"], verificar ads_get_creatives advantage_plus_creative_enhancements, anuncio nuevo con creative_id, viejo DELETED, creativo huerfano borrado.
- Conjunto ya iniciado: start_time no se cambia (error 1487057); no reintentar, anotar dato.
- Entregable de clon: probar con impultienda_cargar_entregable modo link + HTTP 200 del link, nunca compra de prueba.
- Caso (ejemplo): clon en Serbia.

## Parche meta-armador, linea 64, punto 8
Reemplazar "ads_update_entity entity_type=ad con SOLO {...} y ads_activate_entity" por: "si falta una mejora: ads_create_creative con advantage_plus_creative_features [enhance_cta, inline_comment] + anuncio nuevo con creative_id + viejo DELETED (ads_update_entity da error de dynamic creative)".

## Linea INDEX (UPDATE 117, agregar)
... Si falta una mejora: ads_create_creative explicito (ads_update_entity falla); releer IDs y contar borradores antes de activar.

## Linea checklist (186 car.)
- 2026-11-28 meta-armador: antes de activar relee IDs, enhancements y conteo de lo publicado; mejora IA faltante = ads_create_creative nuevo, nunca ads_update_entity. [[2026-11-20-meta-anuncio-directo-usa-payload-dorado-y-mejoras-ia]]
