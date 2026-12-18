# Propuesta aprendiz: editar anuncio publicado = avisar a Franco antes
Senal: tarea que cambia creativo/destino/optimizacion de anuncios YA publicados (script masivo o ads_update_entity sobre ACTIVE).
Causa raiz: los agentes Meta traen la receta "Corregir lo publicado = creativo nuevo ... de a uno" sin compuerta de aviso, y la doc de cambio importante (reinicia aprendizaje) no esta en el procedimiento.
Leccion: YA ESCRITA por el orquestador (04-lecciones/2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados.md). NOOP en leccion e INDEX.
Accion: UPDATE de agentes (no ADD).

## Parche exacto
1. meta-armador.md linea 92, meta-auditor.md linea 88, meta-vigia.md linea 34: reemplazar la frase
"Corregir lo publicado = creativo nuevo con object_story_id = ... sin standard_enhancements (Meta ya no lo acepta)."
por:
"Lo publicado NO se edita: cambiar creativo = cambio importante (reinicia aprendizaje, vuelve a revision; facebook.com/business/help/<ID>). Antes, avisar a Franco cuantos anuncios/campanas y esperar su si. Con su si: creativo nuevo con object_story_id = effective_object_story_id + mismos url_tags + format_transformation_spec, de a uno. [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]]"
2. meta-auditor.md compuerta 0a: agregar "Anuncio de campana NUEVA sin format_transformation_spec (carousel, sa_collection, video_slideshow en none) o sin contextual_multi_ads OPT_OUT = BLOQUEAR antes de activar."
3. meta-vigia.md: agregar "Rechazo en anuncio con gasto/ventas: no reenviar encima; avisar a Franco y rehacer nuevo (regla 65)."
4. Skill meta-ads: no existe en .claude/skills (NOOP).

## Linea de checklist (<=220)
2026-12-02 | meta-armador, meta-auditor, meta-vigia | Antes de editar creativo de anuncio publicado, avisar a Franco cuantos y esperar su si. [[2026-12-02-meta-avisar-antes-de-editar-anuncios-publicados]]

Recurrencia: multianunciante/IA de Meta prendida = 3ra vez ("error repetido") -> checklist dentro de los agentes Meta, no agente nuevo.
