# Propuesta aprendiz 2026-12-09: cierre de campana lee issues_info de cada anuncio
Accion: UPDATE de [[2026-12-01-meta-revisar-issues-info-y-paises-regulados]] (ya pide issues_info al crear; no lo hace condicion de cierre ni nombra 3843057). Recurrencia: 2da vez de "dar por lista leyendo un proxy" en Meta (antes: payload/eco en vez de vivo, 2026-11-18); no 3 strikes.

## Senal de deteccion
Anuncio con effective_status WITH_ISSUES / issues_info no vacio (ej. HARD_ERROR 3843057) en campana ACTIVE que el armador y el auditor dieron por lista.

## Causa raiz
El control de cierre verificaba estado de CAMPANA y payload vivo (mejoras IA), nunca effective_status + issues_info de CADA anuncio, asi que el error 3843057 paso como "listo".

## Causa exacta del 3843057 (de VEREDICTO-FINAL.md y estado.md)
Meta: "app eliminada o en sandbox" ligada al creativo. Arreglo que funciono: rehacer el anuncio con post de pagina NO publicado (object_story_id) y DELETED del roto. Afecto Idioma Espanol (5/5), India (4/5), Ucrania (1).

## Leccion (UPDATE, agregar al final de la leccion existente)
### Cierre por anuncio (2026-12-09)
Campana lista = TODOS sus anuncios con effective_status ACTIVE/IN_PROCESS e issues_info vacio. HARD_ERROR 3843057 ("app eliminada o en sandbox") = rehacer ese anuncio con post de pagina no publicado y DELETED el roto (si la campana queda sin anuncios sanos, en el momento; si no, regla 65 a las 00:00). El auditor que no lo leyo no puede APROBAR. Caso: renovacion de 24 campanas, 10 anuncios con 3843057 aprobados igual.

## Linea de INDEX (UPDATE de la linea 16)
- Conjunto o anuncio con issues_info / 3858817 / 3843057 -> leerlo en CADA anuncio antes de dar lista la campana; 3843057 = rehacer con post de pagina [[2026-12-01-meta-revisar-issues-info-y-paises-regulados]]

## Linea de checklist (<=220)
2026-12-09 meta-armador/meta-auditor: antes de dar lista una campana, leer effective_status e issues_info de CADA anuncio; con error o rechazo = no lista [[2026-12-01-meta-revisar-issues-info-y-paises-regulados]]

## Moldes a cambiar (propagar-regla.py buscar issues_info)
- .claude/agents/meta-auditor.md:99 -> YA DICE la regla (CIERRE 2026-12-09). NOOP.
- .claude/agents/meta-armador.md:71, frase "POST-PUBLICACION (Franco, 2026-11-10): tras ads_activate_entity, releer borrador (vacio, sin publish_error) y estado vivo (ACTIVE, no DISAPPROVED/WITH_ISSUES; IN_PROCESS = en revision, releer luego)." -> agregar despues: "Leer issues_info de CADA anuncio (debe dar vacio); HARD_ERROR 3843057 (app eliminada/sandbox) = rehacerlo con post de pagina no publicado y DELETED el roto; sin esto no pasas a meta-auditor (2026-12-09)."
- .claude/agents/meta-vigia.md:26 -> agregar a la linea: "Tambien issues_info no vacio con estado ACTIVE (ej. 3843057 = rehacer con post de pagina no publicado)."
- memory/feedback-paises-regulados-art-of-god-lo-hace-claude.md:9 -> sin cambio (tema identidad regulada).
- Patron viejo para `propagar-regla.py viejo`: ninguno (no hay texto que contradiga; falta la regla).

## Punto clave
Ver leccion arriba (auditor-aprendizajes PASA 2026-12-10).
