# Propuesta aprendiz 2026-11-15: pixel sin eventos no frena el lanzamiento + start_time

Accion: ADD (leccion nueva) + UPDATE checklist. Recurrencia: 3er strike de "cerrar el lanzamiento esperando" (ver 2026-11-15-lanzar-oferta-cierre-sin-lanzar.md y memoria nunca-dejar-lanzamiento-esperando) -> checklist dentro de skill lanzar-oferta, no agente nuevo.
Senal: ads_get_dataset_stats vacio en pixel nuevo, o permiso denegado, y el orquestador cierra "esperando"; o error 1487057 al editar start_time.
Causa raiz: se trato una demora de Meta como bloqueo, verificando CAPI por un proxy lento (stats) en vez del dato directo (server_last_fired_time).

## Leccion: 04-lecciones/2026-11-15-pixel-sin-eventos-no-frena-lanzamiento.md
---
type: leccion
created: 2026-11-15
tags: [meta-ads, productos-digitales]
status: activa
moc: moc-meta-ads
source: "Franco, sesion 2026-11-15"
---
# Pixel sin eventos en stats no frena el lanzamiento

## Punto clave
Un pixel nuevo tarda en mostrar eventos en ads_get_dataset_stats. CAPI se confirma al instante con ads_get_dataset_details (server_last_fired_time). Demora o permiso denegado = esperar unos minutos y reintentar por otra via, nunca cerrar el turno a medias.

## Accion
1. Verificar CAPI con ads_get_dataset_details: server_last_fired_time reciente = OK, seguir.
2. Si falta: esperar ~10 min, reintentar; si un permiso se niega, rodear (Chrome de trabajo, otra herramienta).
3. start_time de un conjunto ya arrancado no se edita (error 1487057): fijar la fecha correcta al crear o programar a nivel campana.
Ejemplo: lanzamiento IT 2026-11-15.

## Linea INDEX (area meta-ads)
- pixel nuevo sin eventos en stats / permiso denegado al lanzar -> confirmar CAPI con server_last_fired_time de ads_get_dataset_details y seguir; nunca cerrar esperando; start_time se fija al crear (1487057) [[2026-11-15-pixel-sin-eventos-no-frena-lanzamiento]]

## Linea checklist (2026-11-15, lanzar-oferta / meta-armador)
CAPI: confirmar con server_last_fired_time (ads_get_dataset_details), no con stats; demora o permiso = esperar y reintentar, nunca cerrar a medias; start_time correcto al crear el conjunto. [[2026-11-15-pixel-sin-eventos-no-frena-lanzamiento]]

## Parche
Skill lanzar-oferta, paso de verificacion token CAPI (regla 23): reemplazar "ads_get_dataset_stats SERVER_ONLY" por "ads_get_dataset_details -> server_last_fired_time (stats solo complementa)". Agente meta-armador, seccion programacion: "start_time se fija al crear; ya arrancado no se edita (1487057)".
