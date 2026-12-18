# Propuesta aprendiz 2026-11-18: mejoras IA y borradores en agentes Meta

Accion: UPDATE de agentes (la leccion 2026-11-18-lanzar-anuncios-ultima-ronda, el INDEX y payload-dorado ya estan corregidos: NOOP ahi).
Senal: anuncio publicado sin enhance_cta/inline_comment, o borradores que quedan en el editor tras rehacer.
Causa raiz: meta-armador punto 8 sigue mandando creative_features_spec inline (Meta lo ignora) y ningun agente lee las mejoras ni cuenta borradores despues de publicar.
Recurrencia: 2da falla de mejoras IA (2026-11-10 y 2026-11-18). No es 3 strikes; con este parche queda checklist en el agente.

## Parche 1: .claude/agents/meta-armador.md, linea 53
- Reemplazar "8) IA de Meta: solo enhance_cta + inline_comment OPT_IN y el resto OPT_OUT, via creative.degrees_of_freedom_spec.creative_features_spec (el conector SI lo permite; verificado)." por:
  "8) IA de Meta: creative_features_spec inline lo IGNORA Meta. Tras crear el anuncio: ads_update_entity entity_type=ad con solo {\"advantage_plus_creative_defaults\":\"OFF\",\"advantage_plus_creative_features\":[\"enhance_cta\",\"inline_comment\"]}, despues ads_activate_entity; verificar con ads_get_creatives fields advantage_plus_creative_enhancements (las 2 en OPT_IN)."
- Reemplazar "Las 2 mejoras de IA NO se leen en vivo por el conector (solo el eco del borrador): decirlo, y pedir mirar \"Mejoras esenciales\" en Administrador." por:
  "Las 2 mejoras SI se leen con ads_get_creatives (advantage_plus_creative_enhancements); sin ellas no esta terminado. Borradores sobrantes: discard_draft_changes=true + confirmation_token (NUNCA status DELETED + activar sobre borradores nunca publicados: error 1487839). Cierre: 0 borradores pendientes."

## Parche 2: .claude/agents/meta-auditor.md, item 0a (agregar al final)
"Ademas, por anuncio: ads_get_creatives fields advantage_plus_creative_enhancements debe mostrar enhance_cta e inline_comment en OPT_IN (falta = BLOQUEAR), y la campana debe quedar con 0 borradores pendientes (sobra = CORREGIR via discard_draft_changes)."

## Linea de checklist (<=220)
2026-11-18 | meta-armador, meta-auditor | Activa enhance_cta+inline_comment con ads_update_entity del anuncio (no inline), verificalo en ads_get_creatives y descarta borradores con discard_draft_changes. [[2026-11-18-lanzar-anuncios-ultima-ronda]]
