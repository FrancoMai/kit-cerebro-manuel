# Propuesta aprendiz 2026-12-04: subir desde cero = creativo por API, verificar DESPUES de publicar

Accion: ADD leccion + UPDATE moldes (meta-armador linea 28 y 99, meta-vigia linea 40, memoria feedback-mejoras-ia-receta-ui-y-tienda). Recurrencia: 3ra+ vez de "mejoras IA que Meta prende sola" (INDEX linea 136, CLAUDE.md "Multianunciante... PROHIBIDOS", memoria 2026-12-04) -> checklist dentro de meta-armador/meta-vigia, no agente nuevo.

## Senal de deteccion
Migrar anuncios a otra cuenta, o crear anuncio con ads_create_ad + object_story_spec inline (MCP); spec leido trae standard_enhancements, website_destination_optimization o falta website_media_spec.

## Causa raiz
Se dio por bueno el payload ENVIADO; Meta reescribe el creativo al publicar (MCP inline) y la API no devuelve website_media_spec, asi que solo el estado post-publicacion (borrador MCP / UI) dice la verdad.

## Leccion propuesta (04-lecciones/2026-12-04-meta-subir-desde-cero-creativo-api-y-verificar-tras-publicar.md)
---
type: leccion
created: 2026-12-04
tags: [meta-ads]
status: propuesta
moc: pendiente
source: "Franco, sesion 2026-12-04"
---
# Subir desde cero con creativo por API y verificar despues de publicar
## Punto clave
Anuncio que nunca gasto NO se migra con object_story_id: se sube desde cero (el post no trae prueba social y arrastra mejoras IA y tienda vieja). El creativo se hace SOLO por blindaje_meta.py, nunca inline por MCP: al publicar, Meta tira enhance_cta, suma standard_enhancements OPT_IN (y despues no deja prender enhance_cta: error 3858504), agrega website_destination_optimization y no guarda website_media_spec.
## Accion
1. Nunca gasto = desde cero; con gasto/prueba social = post ID.
2. Creativo = blindaje_meta.py + receta-creativo-limpio.json; prohibido object_story_spec inline en ads_create_ad.
3. Verificar DESPUES de publicar con el truco del borrador MCP (y descartarlo); nunca solo el payload.
4. website_media_spec ("Lo mas destacado del sitio web") no se da por apagado sin verlo en la UI (Claude in Chrome, conteo/lectura, regla seguridad Meta).
Ejemplo: CP CEREBRO 2, 2026-12-04.

## Linea de INDEX
- [meta-ads] Anuncio sin gasto = desde cero; creativo solo blindaje_meta.py; verificar tras publicar (borrador MCP + UI) [[2026-12-04-meta-subir-desde-cero-creativo-api-y-verificar-tras-publicar]]

## Linea de checklist (reglas-de-franco-para-agentes, meta-armador/meta-vigia)
- 2026-12-04 meta-armador/vigia: sin gasto = desde cero con blindaje_meta.py; verificar tras publicar, nunca el payload [[2026-12-04-meta-subir-desde-cero-creativo-api-y-verificar-tras-publicar]]

## Moldes a cambiar
(armado con `propagar-regla.py buscar object_story_id` y `buscar website_media_spec`)
1. .claude/agents/meta-armador.md linea 28 (MIGRAR ENTRE CUENTAS). Texto nuevo:
   "- MIGRAR ENTRE CUENTAS (Franco 2026-12-03/04): anuncio CON gasto = misma publicacion (effective_object_story_id) y TODOS los campos (dsa, regulacion, tracking_specs, spend_cap) con migrar-cp2.py. Anuncio que NUNCA gasto = desde cero con creativo de blindaje_meta.py (el post no trae prueba social y arrastra mejoras IA y tienda vieja)."
2. .claude/agents/meta-armador.md linea 99 (MULTIANUNCIANTE Y MEJORAS IA): agregar al final:
   " Creativo SOLO por blindaje_meta.py; prohibido object_story_spec inline en ads_create_ad del MCP (al publicar Meta saca enhance_cta, mete standard_enhancements OPT_IN -> error 3858504 al corregir, y website_destination_optimization OPT_IN). Verificar DESPUES de publicar con borrador MCP; website_media_spec solo cuenta apagado visto en la UI."
3. .claude/agents/meta-vigia.md linea 40: mismo agregado que 2, mas: "Si ves standard_enhancements o destination_spec.website.optimization OPT_IN: rehacer el creativo con blindaje_meta.py (regla 65), no editar."
4. memory/feedback-mejoras-ia-receta-ui-y-tienda.md linea 18: cambiar "Se apaga mandando creative_sourcing_spec con website_media_spec ... (blindaje lo hace)" por "Meta NO guarda website_media_spec aunque se mande (medido 2026-12-04: ni en creativos MCP ni API, las otras sub-specs si quedan OPT_OUT); se verifica SOLO en la UI."
5. .claude/skills/lanzar-oferta/SKILL.md linea 258 (object_story_id inline): revisar que diga creativo por blindaje_meta.py, no object_story_spec MCP.
Patron viejo para `propagar-regla.py viejo`: "Se apaga mandando creative_sourcing_spec con website_media_spec"
Cierre: `propagar-regla.py cerrar "anuncio sin gasto desde cero, creativo por blindaje_meta, verificar tras publicar"`.
