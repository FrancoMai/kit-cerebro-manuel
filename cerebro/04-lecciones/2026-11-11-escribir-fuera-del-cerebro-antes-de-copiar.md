---
type: leccion
created: 2026-11-11
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-11
moc: "moc-cerebro-ia"
---

# Escribir fuera del cerebro: parar y avisar antes de copiar

## Punto clave
- Antes de crear o copiar un archivo, mirá que la ruta empiece con `~\cerebro`. Si no empieza así, no escribas: avisá y pedí confirmación. - Si una skill manda escribir fuera del cerebro (por ejemplo `~/fuentes`), eso no alcanza como permiso: va como advertencia junto al entregable. - Las copias que ya quedaron fuera se reportan, no se mueven ni se borran sin orden de Franco.


## Qué pasó
Para arreglar la carpeta de voz de cliente de investigar-mercado, copié dos corpus desde `_staging` del cerebro a `~\fuentes\voz-cliente\`. Lo hice porque la skill indica esa ruta, sin revisar la regla 36 de CLAUDE.md (todo se guarda en el cerebro, ninguna otra carpeta sin pedido explícito). El aprendiz lo marcó después como conflicto.

## Por qué pasó
La skill define una ruta fuera del cerebro y la seguí como si fuera un procedimiento aprobado. No chequeé la ruta contra la regla 36 antes de escribir.

## Cómo evitar
- Antes de crear o copiar un archivo, mirá que la ruta empiece con `~\cerebro`. Si no empieza así, no escribas: avisá y pedí confirmación.
- Si una skill manda escribir fuera del cerebro (por ejemplo `~/fuentes`), eso no alcanza como permiso: va como advertencia junto al entregable.
- Las copias que ya quedaron fuera se reportan, no se mueven ni se borran sin orden de Franco.

## Señal de detección
Estás por escribir o copiar algo en una ruta que no empieza con `~\cerebro` (por ejemplo `~/fuentes`, `~/herramientas`, o la carpeta madre) → detente: revisá la regla 36, avisale a Franco en una línea y esperá su confirmación antes de escribir.
