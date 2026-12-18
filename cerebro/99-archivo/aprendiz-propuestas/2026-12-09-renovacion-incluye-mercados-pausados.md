# Propuesta: la renovacion incluye mercados pausados o apagados con 15+ ventas

Accion: ADD leccion + UPDATE CLAUDE.md linea 34 (la nota y renovacion-diaria.ps1 ya corregidos). Recurrencia: 1ra vez (familia "filtrar por estado ACTIVO en vez de por historial").

## Senal de deteccion
Al elegir mercados para renovar, crear o replicar campanas, el filtro usa "campana activa hoy" o effective_status=ACTIVE.

## Causa raiz
El orquestador tomo "campana activa" como el criterio de entrada, cuando la regla mide el historial (ventas desde el lanzamiento), sin importar el estado actual.

## Leccion (04-lecciones/2026-12-09-renovacion-mira-historial-no-estado-activo.md)
---
type: leccion
created: 2026-12-09
tags: [meta-ads]
status: propuesta
moc: pendiente
source: "Franco, correccion 2026-12-08"
---
# La renovacion mira el historial, no si la campana esta activa
## Punto clave
Un mercado con 15+ ventas desde el lanzamiento se renueva SIEMPRE, aunque su campana este pausada o apagada por el bot. Se buscan las 3 cuentas (francia, CP CEREBRO, CP CEREBRO 2).
## Caso
2026-12-08: el pedido al trabajador filtro "sin campana activa = no se suma" y dejo afuera Taiwan-HK, Dinamarca, Idioma Espanol/Frances/Rumano y Rumania, todos con muchas ventas.
## Accion
Al armar la lista de mercados: listar TODAS las campanas de la oferta en las 3 cuentas (cualquier estado), contar ventas Impultienda desde el lanzamiento y aplicar la regla. Nunca filtrar por effective_status.

## Linea de INDEX
- [meta-ads] Lista de mercados a renovar filtrada por "activa" -> 15+ ventas historicas entra aunque este pausada/apagada; 3 cuentas. [[2026-12-09-renovacion-mira-historial-no-estado-activo]]

## Linea de checklist (<=220)
- 2026-12-09 | orquestador/renovacion | Elegi mercados a renovar por ventas desde el lanzamiento en las 3 cuentas, nunca por campana activa hoy. [[2026-12-09-renovacion-mira-historial-no-estado-activo]]

## Moldes a cambiar (propagar-regla.py buscar renovacion)
- CLAUDE.md:34 -> reemplazar "Mercado con 6+ dias y ROAS real" por "Mercado con 6+ dias (activo, pausado o apagado por el bot) y ROAS real" y "(o 15+ ventas)" por "(o 15+ ventas: entra siempre)".
- 02-notas/regla-renovacion-creativos-ofertas-escaladas.md:19 -> ya dice "activo, pausado o apagado"; OK.
- herramientas/renovacion-diaria.ps1:14 -> ya dice "ACTIVOS Y PAUSADOS... 15+ ventas = entra siempre"; OK.
- .claude/agents/meta-armador.md:112 y creador-creativos.md:227 -> solo hablan de no repetir anuncios; no contradicen, sin cambio.
- Patron viejo para `propagar-regla.py viejo`: "sin campana S/O activa"
