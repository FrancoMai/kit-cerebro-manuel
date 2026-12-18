---
type: nota
created: 2026-10-24
tags: [meta-ads]
source: "medido por Claude el 2026-10-24: ads_get_ad_entities con desglose por hora, ultimos 28 dias, cuentas TESTEOS FRANCIA (hora Buenos Aires) y 2 ESCALA GLOBAL"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Mejores horarios de venta Francia y Global"]
---

# Mejores horarios de venta: Francia y Global

## Punto clave
Shopify manda (regla 30). Horas de venta por tienda, ultimos 30 dias (26/9 a 26/10/2026), medidas en Shopify (Sidekick, tabla por hora del dia): Francia (Entreprendre avec sagesse, EUR, hora de Paris): pico 02-07, 09-10 y 14-15 h. Argentina (Emprende Argentina, ARS, hora de Buenos Aires): pico 08-12 y 21 h. Global (Emprende Global, USD, hora de Argentina, confirmado por Franco 2026-10-26): pico 10-14 h. Los datos de Meta de abajo (15-17 h ART para Francia) NO coinciden con Shopify: se deja como referencia, manda Shopify.

## Shopify por hora (26/9 a 26/10/2026)
- Francia (Entreprendre avec sagesse, 264 pedidos, EUR 6.488): pedidos por hora de Paris: 04 h 21 · 06 h 17 · 09 h 15 · 14 h 15 · 15 h 15 · 05 h 15 · 02 h 14 · 03 h 14 · 07 h 13 · 10 h 13 · 13 h 12 · 16 h 12 (valle: 01 h 5, 12 h 4, 20 h 2, 22 h 3, 23 h 4). Zona horaria de la tienda: asumida Paris (no confirmada).
- Argentina (Emprende Argentina, 49 pedidos, ARS 1,05 M en el periodo): 08 h 7 · 11 h 6 · 12 h 5 · 09 h 4 · 06 h 3 · 10 h 3 · 21 h 3 (valle: 13-20 h y 00-05 h).
- Global (Emprende Global, 106 pedidos en 23 horas, USD): 14 h 12 · 12 h 10 · 10 h 10 · 11 h 9 · 13 h 6 · 15 h 6 (valle: 19-07 h). Hora de Argentina (confirmado por Franco). La cuenta de Meta "2 ESCALA GLOBAL" esta en America/Los_Angeles: el bot toma la hora de Argentina para esa cuenta (campo zona del mercado en escala-plan.json).
- Como se midio: Claude en Chrome de trabajo, pestana de Informes > Sidekick ("Hora del dia", pedidos y ventas totales). El conector de Shopify estaba desconectado.

## Detalle (Meta, referencia, NO manda)
- Francia, ROAS por hora ART (gasto -> ventas, 28 d): 00 h 2,65 (67 USD) · 03 h 1,27 · 04 h 1,54 (16 compras, la hora con mas volumen) · 06 h 1,72 · 08-10 h 1,5-1,6 · 15 h 2,38 · 16 h 2,19 · 19 h 1,74 · 21 h 1,89 · 23 h 1,83.
- Francia peores: 11 h 0,61 · 13 h 0,52 · 18 h 0,64 · 20 h 0,21 · 02 h 1,03 · 07 h 1,10.
- Global: 6 compras en 28 d en 2 ESCALA GLOBAL (06, 09, 11, 15, 16 h ART): muestra chica, no decide. Re-medir con 20+ compras.
- Como se programa: Meta no deja franjas horarias con presupuesto diario (exige presupuesto total + fecha de fin). Hoy se usa start_time al lanzar una campana nueva en 15:00 o 04:00 ART. Para franjas todos los dias: rehacer la campana con presupuesto total y day-parting, una vez que tenga 3 dias de datos.
- Criterio del dueno (2026-10-24): lanzar y programar en los horarios de mas volumen de compra.
