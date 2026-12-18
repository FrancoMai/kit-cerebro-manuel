---
type: leccion
created: 2026-11-24
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-24"
---

# Tras lanzar, un agente vigila la aprobacion cada 15 minutos hasta que quede perfecto

## Punto clave
Nunca se le pide a Franco "esperar a ver si aprueban los ads". Terminado un lanzamiento (o clon), un agente revisa la campana a los 15 min y repite cada 15 min hasta que todos los anuncios figuren activos o programados. Si Meta rechaza alguno, se analiza el motivo y se resuelve solo.

## Procedimiento
1. Ultimo paso de 'lanza X', 'clona X' y 'modela X' (Franco: NO es una tarea por hora): el orquestador lanza el agente `meta-vigia` (.claude/agents/meta-vigia.md) en segundo plano, con id de campana, N de anuncios y copy origen; el vigia espera 15 min con sleep en background.
2. Cada vuelta: leer en vivo los anuncios (ads_get_ad_entities level=ad, effective_status). IN_PROCESS / PENDING_REVIEW = volver a mirar en 15 min.
3. ACTIVE o SCHEDULED en todos = terminado; registrar en diario y HOT.
4. DISAPPROVED / WITH_ISSUES: leer el motivo (ads_get_errors, ads_get_creatives), corregir la causa (texto, imagen, landing, politica), rehacer el anuncio y borrar el rechazado (regla 65), y volver al paso 2.
5. Repetir hasta confirmar todo aprobado; sin tope de vueltas (regla "nunca bloqueado"). Si Meta pide revision humana, pedirla y seguir vigilando.
6. Con la campana programada a futuro (ej. 00:00 Paris) se vigila igual; el estado valido es SCHEDULED/ACTIVE, no IN_PROCESS.

## Senal
Acabas de publicar anuncios o de clonar: queda pendiente el vigia de 15 min; no cierres diciendo "falta que aprueben".
Relacionada: [[2026-11-24-meta-campana-no-esta-lanzada-hasta-ver-anuncios-vivos]].

## Actualizacion 2026-11-28 (clon AR)
El worker `claude -p` NO lanza meta-vigia (muere con el worker y Franco no se entera): escribe LISTO-ANUNCIOS en estado.md y el chat principal lanza el vigia y espera ADS-<PAIS> con until grep para avisarle.
