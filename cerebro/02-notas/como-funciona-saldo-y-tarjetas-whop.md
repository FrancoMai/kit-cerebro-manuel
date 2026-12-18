---
type: nota
created: 2026-12-03
tags: [finanzas, meta-ads]
status: vigente
moc: moc-productos-digitales
source: "IA de soporte de Whop dentro de la cuenta de Franco, leida en vivo 2026-12-02 (Chrome de trabajo, pagina Tarjetas)"
---
# Como funciona el saldo y las tarjetas de Whop (Impul Pay)

## Punto clave
Las tarjetas virtuales de Whop NO tienen saldo propio: gastan UN solo saldo de la cuenta, y solo lo ya liquidado. El "Saldo disponible" de la pagina Tarjetas incluye plata pendiente y engana. Si Meta rechaza la tarjeta con "account credit limit exceeded", el saldo real esta en negativo: cargar con "Anadir dinero" (2% si sale de pendiente, minimo 10 USD) o esperar la liquidacion.

## Detalle (medido 2026-12-02)
- Inicio "Saldo total" (821,62) = todo junto: liquidado + pendiente + reserva, en todas las monedas.
- Tarjetas "Saldo disponible" (618,13) = pendiente por liquidar (804,03) menos deficit (185,90). NO es gastable.
- "En transito" (142,02) = viene en camino, no gastable. Reserva retenida aparte (60,36).
- Saldo real gastable (API accounts_get) era -185,90: las tarjetas gastaron mas de lo liquidado.
- Rechazo de Meta: "account credit limit exceeded" = limite de la CUENTA, no de la tarjeta (1709 sin limites configurados).
- Las ventas se liquidan por fecha (ej. 728,63 el 4/12) y recien ahi tapan el deficit.
- "Anadir dinero" va al saldo de la cuenta (lo usan todas las tarjetas); adelantar pendiente cuesta 2%.
- No confirmado por Whop: como funciona exacto el traspaso automatico de ventas a la tarjeta.

## Como consultar
whop.com/dashboard/<biz>/cards/transactions/ tiene el chat "Nuevo chat de IA" a la derecha (textarea "Escribe lo que quieres que se haga..."); la IA lee cards_get y accounts_get y da el motivo exacto de cada rechazo.
