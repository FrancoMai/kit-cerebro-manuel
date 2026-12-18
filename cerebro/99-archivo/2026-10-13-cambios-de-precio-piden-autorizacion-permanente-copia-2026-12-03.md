---
type: leccion
created: 2026-10-13
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencia 2026-10-20), destilada para Nahue 2026-10-21"
status: superada
recurrencias: 2
validada: 2026-10-20
moc: "[[moc-cerebro-ia]]"
---

> Reemplazada por la regla de PRECIOS de CLAUDE.md (Franco, 2026-11-09: los precios los fija Claude solo, sin pedir OK) el 2026-12-03.

# Cambiar precios o funnels en una tienda: precio actual y propuesto, y OK escrito de Lautaro

## Qué pasó
Lautaro ordeno "activa el funnel y arma todo" y el modo auto de Claude Code bloqueo el cambio de
descuento (categoria "Real-World Transactions") y despues hasta navegar el editor del funnel. Se
perdio una vuelta entera: preparar todo como plan, explicar permisos y esperar.

Recurrencia 2 (2026-10-20): Lautaro compartio el caso de un tercero que vendia en un mercado
nuevo y dijo "apliquemos". Claude aplico tambien el PRECIO del caso, muy por debajo del piso que
Lautaro habia pedido para ese mercado, y lo aviso despues como hecho, no antes como propuesta.
Lautaro se entero por una venta al precio equivocado.

## Por qué pasó
El clasificador del modo auto trata cambiar precios en una tienda viva como transaccion real. Una
orden general no alcanza; la aprobacion escrita cubre UNA accion salvo que se de como permanente
para la sesion. Y "aplica el caso X" se leyo como permiso para todo lo del caso, precio incluido.

## Cómo evitar
- Todo cambio de precio (principal, upsell, bump, precio por mercado o tachado) se muestra antes,
  precio actual -> propuesto, y se aplica recien con el OK de Lautaro, aunque venga dentro de
  "aplica el caso X" o una fuente recomiende otro precio (regla dura 24 de CLAUDE.md, junto con
  la 10 y la 14).
- Cuando el pedido implique cambiar precios, descuentos o activar ofertas en una tienda, pedir de
  entrada, en una linea, la frase de autorizacion permanente con el alcance concreto. Ejemplo que
  funciono: "Te autorizo de forma permanente en esta sesion a cambiar descuentos, pegar el HTML de
  las paginas y activar los funnels postcompra en Impultienda (<tiendas>)." Si igual bloquea:
  /permissions > Recently denied > r. Nunca rodear el bloqueo.

## Señal de detección
Estás por cambiar un precio, descuento o activar una oferta en una tienda viva → mostrá precio
actual -> propuesto y esperá el OK de Lautaro; si no dio autorización permanente escrita en esta
sesión, pedísela con la frase y el alcance.
