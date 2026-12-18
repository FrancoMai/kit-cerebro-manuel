---
type: leccion
created: 2026-11-27
tags: [meta-ads]
status: activa
moc: moc-meta-ads
validada: 2026-11-27
---
# El pixel se verifica por evento, no por URL

## Punto clave
ads_get_dataset_stats con aggregation=url devolvio vacio en dos pixeles que SI recibian eventos (66 PageView + 7 InitiateCheckout). Casi se le dijo a Franco que el pixel no funcionaba. Verificar siempre con aggregation=event (y event_source SERVER_ONLY para CAPI); vacio por url no prueba nada.

## Que paso
Quiz RO (Tipul / Test anxios), CPC alto el primer dia. Se consulto el pixel por url: stats []. Por event: eventos llegando bien.

## Regla
Antes de decir "el pixel no recibe eventos": aggregation=event. Si da 0 ahi, recien es falla real.
