# Propuesta aprendiz: limpieza de disco (packs intocables) y "oferta activa" = solo CP CEREBRO / CP CEREBRO 2

Accion: ADD (leccion + 2 lineas de checklist). Recurrencia: 1ra vez de cada causa (relacionada con [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]]: mismo tema "que esta activo", fuente distinta).

## Senal de deteccion
Vas a limpiar disco, archivar _staging o cruzar "que ofertas estan activas" para decidir que se toca.

## Causa raiz
El agente de cruce tomo HOT.md (estado narrado, con ofertas de la cuenta francia caida el 01/12) como fuente de "activo" en vez de leer las cuentas Meta vivas, y trato carpetas de herramientas de _staging como restos de oferta.

## Leccion propuesta (04-lecciones/2026-12-05-limpieza-disco-packs-intocables-y-activo-solo-cp-cerebro.md)
---
type: leccion
created: 2026-12-05
tags: [cerebro-ia, meta-ads]
status: propuesta
moc: pendiente
source: "Franco, sesion 2026-12-05 (limpieza de disco)"
---
# Limpieza de disco: packs intocables y activo = solo CP CEREBRO

## Punto clave
Activo = tiene campana en CP CEREBRO o CP CEREBRO 2, leido en vivo por Graph API. HOT.md, diario y notas NO prueban que algo este activo. Los packs de herramientas de _staging (edicion de video, jurado, muestras) nunca son candidatos a borrar ni archivar.

## Accion
1. Antes de listar candidatos a limpieza, leer campanas de CP CEREBRO y CP CEREBRO 2 (Graph API, META_TOKEN); lo que no este ahi = inactivo.
2. Excluir de la lista toda carpeta de _staging que sea pack o herramienta reutilizable (no oferta-*): ej. pack-edicion-enzo, paquete-fran-extraido, jurado, ebook-muestra.
3. Si hay duda si una carpeta es herramienta, no se lista.

Caso: 2026-12-05 el cruce dio como activas ofertas de la cuenta francia (caida 01/12) porque leyo HOT.md, y listo packs de video para borrar.

## Linea de INDEX
- [cerebro-ia] Limpiar disco o ver que esta activo -> activo = solo CP CEREBRO/2 por API, nunca HOT.md; packs de _staging no se tocan [[2026-12-05-limpieza-disco-packs-intocables-y-activo-solo-cp-cerebro]]

## Lineas de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-05 · limpieza/cruce · Oferta activa = solo campanas vivas en CP CEREBRO y CP CEREBRO 2 por API; HOT.md no cuenta. [[2026-12-05-limpieza-disco-packs-intocables-y-activo-solo-cp-cerebro]]
- 2026-12-05 · limpieza · Nunca propongas borrar packs de herramientas de _staging (video, jurado, muestras). [[2026-12-05-limpieza-disco-packs-intocables-y-activo-solo-cp-cerebro]]

## Moldes a cambiar
`propagar-regla.py buscar "ofertas activas"`: 3 matches (landing-auditor l.32, meta-vigia l.36, regla-estilo-competencia l.16); ninguno define fuente de "activo" ni contradice: NOOP en ellos.
`propagar-regla.py buscar "limpieza disco"`: 0 moldes. No hay agente/skill de limpieza; el cruce lo hizo un general-purpose. Parches:
1. HOT.md, linea 3 (encabezado "## Ahora"), agregar al final: " NO usar este archivo para decidir que esta activo: activo = solo CP CEREBRO / CP CEREBRO 2 por API (Franco 2026-12-05)."
2. _plantillas/jardin.md (reporte de _staging quieta 30 dias): agregar linea "Packs de herramientas de _staging (pack-edicion-*, paquete-*, jurado, ebook-muestra) nunca se reportan para archivar (Franco 2026-12-05)."
3. MEMORY.md, seccion "Como trabajar con Franco > Orden y entregas": un enlace a la leccion.
Patron viejo para `propagar-regla.py viejo`: no existe.
