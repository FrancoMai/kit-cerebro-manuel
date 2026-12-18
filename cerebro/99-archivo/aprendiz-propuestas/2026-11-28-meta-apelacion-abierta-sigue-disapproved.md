# Propuesta aprendiz: apelacion abierta en Meta sigue DISAPPROVED

Accion: ADD (leccion + linea INDEX) + UPDATE (meta-vigia, paso DISAPPROVED). Recurrencia: 1ra vez.

Senal: anuncio apelado; vigia/script lee effective_status=DISAPPROVED y concluye "rechazado de nuevo".
Causa raiz: se uso effective_status como proxy del estado de la apelacion, y Meta no lo cambia mientras la revision humana esta abierta.

## Leccion propuesta: 04-lecciones/2026-11-28-meta-apelacion-abierta-sigue-disapproved.md
---
type: leccion
created: 2026-11-28
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Apelacion abierta en Meta: el anuncio sigue diciendo DISAPPROVED

## Punto clave
Con la apelacion abierta, effective_status sigue en DISAPPROVED; no es un nuevo rechazo. El estado real y el motivo
solo se leen en el editor standalone de Ads Manager: "El <fecha> solicitaste una revision de tu anuncio" = pendiente.
ads_get_errors y Graph (ad_review_feedback) no traen el motivo.

Accion: todo vigia de apelacion decide asi: pendiente = texto "solicitaste una revision" en el editor; aprobado =
effective_status ACTIVE/en entrega; rechazado = editor sin ese texto y con rechazo nuevo posterior a la fecha de la
solicitud. Probar el marcador contra el anuncio real antes de dejar la tarea programada.
Caso: anuncio apelado 2026-11-28, el primer marcador ("En revision") dio falso RECHAZADO.

## Linea INDEX (area meta-ads)
- Apelacion abierta y el anuncio sigue DISAPPROVED -> no es rechazo; leer "solicitaste una revision" en el editor standalone [[2026-11-28-meta-apelacion-abierta-sigue-disapproved]]

## Linea checklist (meta-vigia)
- 2026-11-28 meta-vigia: con apelacion abierta no decidas por effective_status; lee el editor standalone ("solicitaste una revision" = pendiente) [[2026-11-28-meta-apelacion-abierta-sigue-disapproved]]

## Parche exacto
Agente .claude/agents/meta-vigia.md, paso DISAPPROVED (linea 20), al final agregar:
" Si ya pediste revision, DISAPPROVED sigue igual mientras esta abierta: estado y motivo se leen en el editor standalone ('solicitaste una revision' = pendiente); ads_get_errors y Graph no traen el motivo."
