# Propuesta aprendiz 2026-12-03: no repetir pendientes de Franco ya hechos o descartados

Accion: ADD (grep "pendiente", "ya descart", "ya hecho" en INDEX: sin match del tema). Recurrencia: 1ra vez.

Senal: al cerrar una tarea vas a listar "pendientes de Franco" (cambiar clave, activar algo, pedir un motivo).
Causa raiz: se listaron pasos genericos de manual sin verificar el estado real ni las decisiones ya tomadas por Franco.

## Leccion propuesta (04-lecciones/2026-12-03-pendientes-de-franco-verificar-antes-de-listar.md)
---
type: leccion
created: 2026-12-03
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Pendientes de Franco: verificar antes de listarlos
## Punto clave
Antes de listar un paso como pendiente de Franco, verificar si ya esta hecho (artefacto, panel, diario, lecciones con CERRADO) o si Franco ya lo decidio/descarto. Lo hecho o descartado no se vuelve a pedir.
## Caso (ejemplo)
Cierre de un trabajo de seguridad de Meta: se le pidio cambiar la contrasena (Franco ya habia decidido no hacerlo), activar 2FA (ya activa) y pedir el motivo de una baja (ya cerrado).
## Accion
1. Por cada pendiente: grep del tema en el panel, diario del dia y leccion del caso (CERRADO / decision de Franco). 2. Si esta hecho o descartado: no se lista. 3. Si no se puede verificar: se dice "no se si ya esta" en vez de pedirlo.

## Linea de INDEX (area cerebro-ia)
- [cerebro-ia] Vas a listar pendientes de Franco -> verifica antes si ya estan hechos o descartados por el. [[2026-12-03-pendientes-de-franco-verificar-antes-de-listar]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-03 | todos | Antes de listar un pendiente de Franco, verifica que no este hecho ni descartado. [[2026-12-03-pendientes-de-franco-verificar-antes-de-listar]]

## Moldes a cambiar
`propagar-regla.py buscar "pendientes de Franco"` -> 1 molde:
- ~\cerebro\CLAUDE.md linea 260, regla 33 (d3). Texto nuevo a sumar al final de (d3): "Antes de listarle un pendiente a Franco, verificar que no este hecho ni ya descartado por el (panel, diario, lecciones con CERRADO); no se repite un pedido que el ya resolvio o decidio."
Patron viejo: no hay (regla nueva). Tras aplicar: `propagar-regla.py cerrar "pendientes de Franco verificados antes de listar"`.
