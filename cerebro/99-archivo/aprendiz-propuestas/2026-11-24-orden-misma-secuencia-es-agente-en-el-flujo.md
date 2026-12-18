ACCION: ADD (grep vigia / misma secuencia en INDEX: sin match). Recurrencia: 1ra vez.

SENAL: Franco pide "que pase en la misma secuencia / despues de lanzar" y el orquestador lo deja como regla en texto o como tarea programada por hora.

CAUSA RAIZ: se leyo "cada 15 min / despues de lanzar" como un horario (regla 72) y no como un paso del flujo de la orden.

--- LECCION: 04-lecciones/2026-11-24-pedido-de-misma-secuencia-es-agente-en-el-flujo.md ---
---
type: leccion
created: 2026-11-24
tags: [cerebro-ia, meta-ads]
status: activa
moc: moc-cerebro-ia
---
# Un pedido "en la misma secuencia" es un paso del flujo, no una tarea programada

## Punto clave
Si Franco pide que algo ocurra despues de una orden ("lanza X", "clona X", "modela X"), se agrega como paso final de la skill y como agente que el orquestador lanza al terminar. No es una tarea por hora ni una regla suelta en texto.

## Que paso
Se dejo la vigilancia de aprobacion de anuncios como regla de texto y se propuso una tarea en la franja 01-04. Franco corrigio: debia dispararse sola 15 min despues de dejar todo lanzado. Se creo el agente meta-vigia y el paso final en las skills de lanzar, clonar y modelar.

## Accion
1. Ante "despues de X" o "en la misma secuencia": agente en el flujo + paso final en cada skill afectada.
2. La regla 72 (madrugada) es para lo que corre solo sin una orden previa, no para lo que cuelga de una orden.
3. Una regla escrita sin paso ejecutable no cuenta como hecha.

--- INDEX ---
- Franco pide algo "despues de lanzar / en la misma secuencia" -> agente + paso final en la skill, no tarea programada ni regla suelta [[2026-11-24-pedido-de-misma-secuencia-es-agente-en-el-flujo]]

--- CHECKLIST (len<=220) ---
- 2026-11-24 orquestador: pedido "despues de X/misma secuencia" = agente y paso final en la skill, no tarea programada ni texto suelto [[2026-11-24-pedido-de-misma-secuencia-es-agente-en-el-flujo]]

PARCHE: ninguno (meta-vigia y pasos finales ya hechos por el orquestador).
