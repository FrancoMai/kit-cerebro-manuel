# Propuesta aprendiz 2026-11-23: start_time de conjunto ya iniciado

Accion: ADD (leccion nueva) + linea de checklist en meta-auditor y meta-armador.
Recurrencia: primera vez con esta causa. Relacionada con la propuesta 2026-11-15-pixel-sin-eventos-no-frena-y-start-time.md (ahi el error 1487057 aparece como senal, no como causa). Sin patron de 3 strikes: no hace falta agente nuevo.
Senal: ads_update_entity sobre start_time de un conjunto ya arrancado devuelve error 1487057 "Start Time Can't Be Edited" y el borrador queda bloqueado; o un 502 de Cloudflare en ads_update_entity.
Causa raiz: se intento cambiar start_time en un conjunto ya iniciado sin leer antes su estado, y ante el error se insistio en vez de descartar el borrador y decidirlo con Franco.

## Leccion: 04-lecciones/2026-11-23-start-time-conjunto-iniciado-no-se-edita.md
---
type: leccion
created: 2026-11-23
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "auditoria meta-auditor de clon, sesion 2026-11-23"
---
# start_time de conjunto ya iniciado no se edita

## Punto clave
- Antes de editar start_time de un conjunto, leer el conjunto y su estado. Si ya arranco, Meta no deja cambiar start_time: error 1487057 "Start Time Can't Be Edited".
- Con ese error no se insiste. Se descarta el cambio pendiente con discard_draft_changes (2 pasos: vista previa y confirmation_token) y se le dice a Franco la decision en una linea: dejar la fecha como esta, o crear conjunto nuevo.
- 502 de Cloudflare en ads_update_entity: reintentar UNA vez y verificar por artefacto (ads_get_ad_entities) que el cambio quedo. Si vuelve a fallar, cambiar de via.

Accion: en meta-auditor y meta-armador, antes de cualquier start_time, leer estado del conjunto; si ya arranco, no se edita y se descarta el borrador.

## Checklist (linea para meta-auditor y meta-armador)
2026-11-23 meta-armador y meta-auditor: antes de start_time leer el estado; si ya arranco (1487057) descartar borrador y avisar a Franco. 502: reintentar una vez. [[2026-11-23-start-time-conjunto-iniciado-no-se-edita]]

## Linea de INDEX (propuesta, no escrita)
- [meta-ads] start_time de conjunto ya iniciado (1487057) -> leer estado antes; si arranco, descartar borrador y avisar a Franco; 502: reintentar una vez. [[2026-11-23-start-time-conjunto-iniciado-no-se-edita]]

## Parche de procedimiento (no aplicado)
Agente meta-auditor: seccion de chequeos de fechas, agregar al inicio: "Si el conjunto ya arranco, start_time no se toca; se reporta como decision de Franco."
Agente meta-armador: seccion de programacion del conjunto, mismo paso antes de ads_update_entity.

## Caso
Clon CZ, campana <ID>, conjunto <ID>. Se descarto el borrador con discard_draft_changes. El ID de campana se deja fuera de la leccion (regla de no nombrar la oferta).
