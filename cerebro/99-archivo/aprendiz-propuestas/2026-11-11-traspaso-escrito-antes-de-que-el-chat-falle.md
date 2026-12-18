# Propuesta: traspaso escrito ANTES de que el chat falle

Accion: UPDATE (linea 47 del INDEX, que ya dice "guarda el estado y pedi chat nuevo" pero solo para el 404; se generaliza) + 1 linea de checklist. Lo nuevo no es el 404: es el MOMENTO y el CONTENIDO del traspaso.

## Senal de deteccion
Tarea con pasos pendientes y (a) un conector falla ("not connected", 404, pide login) o (b) el chat ronda ~150k tokens / se pone lento o incoherente.

## Causa raiz (1 frase)
El estado de la tarea vivia solo en el chat, y el traspaso se pidio recien cuando el chat ya estaba inutilizable.

## Recurrencia
2da vez (1ra: leccion 2026-11-11-conector-claudeai-404-server-not-found-chat-nuevo). A la 3ra: checklist dentro de lanzar-oferta y postcompra-constructor, sin agente nuevo.

## Leccion propuesta (<=1.500 caracteres)
```
---
type: leccion
created: 2026-11-11
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Traspaso escrito antes de que el chat falle

## Punto clave
Ante conector caido o chat largo con pasos pendientes, el PRIMER paso (antes de reintentar) es escribir en el vault un archivo de traspaso. Un chat bugueado no puede redactarlo bien; el prompt hay que dejarlo listo mientras el chat aun funciona.

## Accion
1. Disparadores: conector falla 1 vez sin causa clara, o el chat pasa ~120k tokens, o quedan 3+ pasos pendientes y algo se pone raro.
2. Escribir `_staging/<entregable>/PROMPT-PROXIMO-CHAT.md` con: objetivo y criterio de terminado; estado real verificado por artefacto (hecho / a medias / no empezado); ids y rutas (tienda, producto, embudo, campana, archivos); pasos pendientes en orden con el comando o tool exacto; prohibiciones y reglas que aplican (ej. no reintentar el conector igual, no tocar lo ya activo); plan B si el conector sigue caido (Chrome de trabajo, script).
3. Sin secretos ni tokens en el archivo.
4. Recien despues, UNA prueba de reconexion; si falla, avisar en una linea la ruta del prompt y cerrar. No preguntar a Franco.
5. El chat nuevo lo lee primero y verifica el estado antes de actuar.

Caso: postcompra de una oferta cortada por conector Impultienda "not connected"; el prompt se escribio tarde.
```

## Linea de INDEX (UPDATE de la linea 47)
- **Estas por reintentar un conector caido (404, "not connected", pide login) o el chat va largo con pasos pendientes** -> detente: primero escribi `_staging/<entregable>/PROMPT-PROXIMO-CHAT.md` (estado, ids, pasos, prohibiciones, plan B), despues una sola reconexion; si falla, chat nuevo. [[2026-11-11-conector-claudeai-404-server-not-found-chat-nuevo]] [[2026-11-11-traspaso-escrito-antes-de-que-el-chat-falle]]

## Linea de checklist (<=220 caracteres)
- 2026-11-11 | todo agente / orquestador | Con conector caido o chat largo y pasos pendientes, escribe el traspaso (estado, ids, pasos, prohibiciones) en _staging ANTES de reintentar. [[2026-11-11-traspaso-escrito-antes-de-que-el-chat-falle]]

## Parche a agentes/skills
Ninguno obligatorio. Sugerido (a decidir por el orquestador): skill lanzar-oferta, seccion de manejo de bloqueos, agregar una linea con la misma regla del checklist.

## Registro de pruebas Meta
No aplica (no es una prueba de Meta).
