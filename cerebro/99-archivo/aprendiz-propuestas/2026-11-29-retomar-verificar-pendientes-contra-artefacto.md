# Propuesta aprendiz: retomar = verificar cada pendiente contra el artefacto

Accion: UPDATE (INDEX linea 123 ya cubre "tras compactar leer estado.md"; se suma verificar pendientes del prompt de retoma). Leccion: ADD.

## Senal de deteccion
Un prompt de retoma o de trabajador trae pendientes (re-render, auditar, reemplazar videos en Meta) y estado.md o los artefactos dicen que ya se hicieron.

## Causa raiz
El prompt de retoma se escribe antes de que terminen los pasos y no se refresca; el trabajador lo toma como verdad en vez del artefacto.

## Leccion propuesta (04-lecciones/2026-11-29-retomar-verificar-pendientes-contra-artefacto.md)
---
type: leccion
created: 2026-11-29
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
---
# Al retomar, cada pendiente se verifica contra el artefacto antes de rehacerlo

## Punto clave
El prompt de retoma puede estar viejo. Antes de rehacer un pendiente, mirar el artefacto: fecha del archivo (mp4 posterior al ebook), created_time y duracion del video en Meta, veredictos en estado.md. Si ya esta hecho, se marca hecho y se sigue con lo que de verdad falta.

## Accion
Por cada pendiente del prompt: 1 chequeo de artefacto (ls -l, ads_get_ad_entities, grep estado.md). Hecho = no rehacer. Falta = hacer. Bloqueo de permiso real (ej. token CAPI que el control de permisos niega a Claude) = paso exacto al dueno en 1 linea, sin frenar lo demas.
Caso: oferta modelada; 3 pendientes del prompt ya estaban hechos; el unico bloqueo real era el token CAPI.

## Linea de INDEX (UPDATE de la linea 123, se agrega al final)
; pendientes de un prompt de retoma: verificar cada uno contra el artefacto (fecha mp4, created_time en Meta, veredicto en estado.md) antes de rehacer [[2026-11-29-retomar-verificar-pendientes-contra-artefacto]]

## Linea de checklist (reglas-de-franco-para-agentes, Checklist aprendido)
2026-11-29 | lanzar-oferta, modelar-oferta | Al retomar, chequea cada pendiente contra su artefacto antes de rehacerlo [[2026-11-29-retomar-verificar-pendientes-contra-artefacto]]

## Parche de skill
modelar-oferta SKILL.md, punto (3) del CANDADO DE OFERTA, al final de "Tras compactar o retomar: `verificar` antes de escribir": agregar "; despues, cada pendiente del prompt se chequea contra su artefacto (fecha de archivo, created_time en Meta, estado.md) y lo hecho no se rehace."
lanzar-oferta SKILL.md: misma frase en la seccion de retomar/estado.md.

## Recurrencia
1ra vez de esta causa (prompt viejo). Relacionada con linea 123 y 153 (retomar tras compactar), no 3 strikes.
