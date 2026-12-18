# Propuesta 2026-11-26 — dos items

## Item A: ADD
Senal: Franco pide "una tarea que cada X haga Y" (automatizacion nueva).
Causa raiz: crear tarea nueva duplica horarios/prompts y choca con la franja 01-04 y el Chrome unico; casi siempre ya hay una tarea del mismo tema.

Leccion propuesta (04-lecciones/2026-11-26-automatizacion-nueva-primero-ajustar-la-tarea-existente.md):
---
type: leccion
created: 2026-11-26
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Automatizacion nueva: primero ajustar la tarea existente
## Punto clave
Antes de crear una tarea programada, listar las que ya corren (regla 72 y procedimiento-automatizaciones-madrugada) y buscar una del mismo tema. Si existe, se ajusta su prompt (ciclo, criterio, estado en _staging) en vez de sumar otra.
## Accion
1. grep del tema en la lista de tareas/horarios. 2. Match = editar prompt de la existente + anotar estado en _staging + regla en la nota de decision. 3. Sin match = crear dentro de 01:00-04:00. Ejemplo: A/B de postcompra cada 48 h se resolvio en Cerebro-Upsells-AB (commit c13cd6d), sin tarea nueva.

Linea INDEX (area cerebro-ia):
- **Franco pide una tarea/bot automatico nuevo ("cada X horas haga Y")** -> listar tareas que ya corren y ajustar el prompt de la del mismo tema antes de crear otra; sin match, crear en 01:00-04:00. [[2026-11-26-automatizacion-nueva-primero-ajustar-la-tarea-existente]]

Checklist (len<=220): 2026-11-26 | orquestador | Ante un pedido de automatizacion, contrasta con las tareas programadas vigentes y ajusta la existente del mismo tema antes de crear otra | [[2026-11-26-automatizacion-nueva-primero-ajustar-la-tarea-existente]]

## Item B: UPDATE (no leccion nueva)
Ya existe INDEX lineas 86-87 (hook garantias confunde handback con correccion). Es recurrencia nueva: el hook disparo con texto de un hook/system-reminder que menciona Stripe, no con un mensaje de Franco.
Sumar al final de la vineta de la linea 87: "Recurrencia 11-26: tambien ignorar bloques `<system-reminder>` y salidas de hooks; el detector cuenta solo mensajes role=user escritos por Franco."
Parche: hook de garantias (el que cita 2026-11-09-hook-garantias-confunde-handback...), filtro de entrada: descartar textos que empiecen con `<system-reminder` o `<agent-message` o `[Subagent hand-back]`, o no esten en un turno user real. Probar con caso real (regla INDEX 55).
Recurrencia: 2da vez de la misma causa (11-09, 11-26); a la 3ra, test automatico del hook con 3 casos falsos.

Accion: A = ADD, B = UPDATE. Sin fila para registro-pruebas (no es prueba de Meta).
