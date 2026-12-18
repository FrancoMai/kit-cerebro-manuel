# Propuesta aprendiz 2026-12-08: nombre de campana de RENOVACIONES

Accion: UPDATE (regla NOMBRE DE CAMPANA ya existe; sumar el caso renovacion). Recurrencia: 1ra vez.
Senal: campana de renovacion de anuncios armada con el nombre "<Pais> <Oferta> - dd/mm/aa", sin marca RENOVACIONES.
Causa raiz: la regla de nombre (2026-12-05) listaba lanza/modela/clona/replica/idioma/BIDCAP y no el tipo renovacion, asi que meta-armador aplico el formato generico.

## Leccion propuesta (04-lecciones/2026-12-08-campana-renovaciones-lleva-renovaciones-en-el-nombre.md)
---
type: leccion
created: 2026-12-08
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-08"
---
# Campana de renovaciones lleva RENOVACIONES en el nombre
## Punto clave
Toda campana que renueva anuncios de una oferta ya activa se nombra "<Pais> <Oferta en espanol> - RENOVACIONES - dd/mm/aa" (fecha de inicio). Ej.: "Japon S/O - RENOVACIONES - 09/12/26". El resto (conjunto, anuncios, tienda) no cambia.
Accion: antes de crear, clasificar el tipo de campana; si es renovacion, usar este formato; tipo no listado en la regla = preguntarse el nombre, no aplicar el generico.

## Linea de INDEX
- Campana de renovacion de anuncios -> nombre "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa" [[2026-12-08-campana-renovaciones-lleva-renovaciones-en-el-nombre]]

## Linea de checklist (meta-armador)
- 2026-12-08 meta-armador: campana de renovacion = nombre "<Pais> <Oferta> - RENOVACIONES - dd/mm/aa"; verificar el nombre leido de la API. [[2026-12-08-campana-renovaciones-lleva-renovaciones-en-el-nombre]]

## Moldes a cambiar (propagar-regla.py buscar RENOVACIONES / "nombre de campana")
- CLAUDE.md:32 NOMBRE DE CAMPANA: ya actualizado por el orquestador. OK.
- .claude/agents/meta-armador.md:86: ya actualizado. OK.
- 02-notas/reglas-armado-campanas-meta.md:13: ya actualizado. OK.
- 02-notas/regla-renovacion-creativos-ofertas-escaladas.md:22 (procedimiento de renovacion): AGREGAR al final de la seccion "Que anuncios": "Nombre de campana: '<Pais> <Oferta en espanol> - RENOVACIONES - dd/mm/aa' (Franco 2026-12-08)."
- CLAUDE.md:33 RENOVACION EN OFERTA ESCALADA: sumar "nombre con - RENOVACIONES -" si cabe en el tope.
Patron viejo para `viejo`: ninguno (la regla 05/12 sigue vigente para los demas tipos).
Cierre: `propagar-regla.py cerrar "campana de renovaciones = <Pais> <Oferta> - RENOVACIONES - dd/mm/aa"`.
