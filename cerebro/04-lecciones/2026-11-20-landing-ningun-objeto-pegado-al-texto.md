---
type: leccion
created: 2026-11-20
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-20"
validada: 2026-11-20
---
# Ningun objeto decorativo pegado al texto ni cortado

## Punto clave
Ningun logo, luna, icono o adorno puede tocar un texto, taparlo ni quedar debajo de el. Tiene que verse entero, sin cortes. Va en una esquina libre y el bloque le reserva espacio con padding.

## Que paso
En la landing del bebe IT, la luna del hero quedaba debajo de una palabra del titulo y la del contador se veia cortada. Franco: "no podes volver a cometer este error".

## Como se evita
- El adorno se ubica en una esquina con posicion fija en px (calc(100% - Npx)), nunca en %.
- El bloque reserva padding para el adorno (padding-top en el hero, padding-right en el contador).
- El radio del adorno es menor que la caja que lo contiene, asi se ve entero.
- Antes del auditor se mira una miniatura de celular a 360 px.
- landing-auditor da CORREGIR si un adorno toca el texto o esta cortado.
