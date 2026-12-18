---
type: nota
created: 2026-11-25
tags: [productos-digitales, ofertas]
status: activo
moc: "[[moc-ofertas]]"
source: "yo, sesion 2026-11-25 (orden de Franco); datos medidos en Impultienda S/O Italia 27/10-25/11"
---

# Aprendizajes de los upsells mas comprados de Sabiduria Oculta (D52)

## Punto clave
Franco (2026-11-25): toda oferta nueva sale con 5 bumps pre-compra + 4 upsells + 4 downsells, y se disenan copiando lo que S/O ya demostro que se compra. Reemplaza "3 bumps" (regla 58 vieja) y "5 post-compra" (D43). Clones no cambian (regla 70).

## Lo medido en S/O Italia (27 ventas, 30 dias; muestra chica, leer como tendencia)
- Bumps: 7 de 27 compras (25,9%) tomaron al menos uno. Mas comprados: **continuacion del libro** (Libro 3 e 4 en 2x1, 7 u.), **guia de un dolor emocional puntual** (culpa/falta, 3 u.), **tracker + diario** (2 u.).
- Post-compra: 119 vistas, 4 compras (3,4%), 42,96 USD. UpSell 1 7,7%; los downsell 2 y 4 (9,99 y 12,99) vendieron 1 cada uno; UpSell 2, DownSell 1 y 3 en 0.
- Ticket promedio real 27,28 USD sobre front ~20: ~1,4x, debajo del piso 1,5x.

## Patron para crear los de ofertas nuevas
1. Bump/upsell 1 = **la continuacion natural del principal** (el "siguiente libro" del mismo metodo, formato 2x1 o 3x1). Es lo que mas se compra.
2. Un bump = **guia corta para el dolor emocional puntual** del avatar (el que aparece en sus propias palabras).
3. Un bump = **herramienta de practica** (tracker, diario, plan de dias) que ayuda a aplicar el principal.
4. Los demas: deseo adyacente del avatar, siempre una necesidad que ya tiene (ticket minimo 1,5x).
5. El primer upsell va en el puesto de mayor conversion (el 1); el resto del escalon baja de precio; primer downsell -50%.
6. Lo que no vendio (upsell 2, downsells 1 y 3): evitar repetir la misma oferta rebajada; variar producto o formato.

## Pendiente
Con mas volumen (30+ vistas por oferta) releer metricas_postcompra y afinar este patron. El robot Cerebro-Upsells-AB anota los A/B en [[registro-ab-postcompra]].

Relacionadas: [[decisiones-aov-franco-2026-11-23]], [[feedback-ticket-minimo-1-5x-valor-real]].

## Auditoria profunda 2026-12-05 (34 tiendas S/O, informes en _staging/auditoria-upsells-2026-12-05)
- Los 5 bumps cuestan igual en todas (11,9/10,9/9,9/8,9/7,9 USD): el precio de bump NO explica el AOV; lo explican la tasa de bump (JP 68%, UA 9%) y la post-compra por comprador (JP 18 USD, HU 1,7, GR 0,9).
- El bump que vende en todas es el 2x1 de los tomos III y IV (continuacion del libro). Italia subio de 22 a 31 USD solo por el bump.
- Post-compra cara (U1 2x1 a 47-67) se cobra y rinde en JP, KR, PT, IL, RO; en HU, RS, GR no vende a ningun precio arriba de ~15 USD.
- Cobro: Stripe 51/51 aceptadas cobradas; Impul Pay 26/34, los faltantes son rechazos del banco del comprador, no falla de plataforma. Medir A/B solo con PAGADAS. Repetir comparacion 2026-12-19.
- Regla practica: con <10 vistas por version no se decide; una B igual a otro escalon o >1,5x su A no mide nada y se corrige aunque el robot la haya puesto hace <48 h.
