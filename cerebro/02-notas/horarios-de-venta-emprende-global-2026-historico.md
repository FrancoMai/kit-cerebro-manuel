---
type: nota
created: 2026-10-25
tags: [meta-ads, finanzas]
source: "medido por Claude el 2026-10-25: ShopifyQL en Emprende | Global (planner-global), pedidos 2026-01-01 a 2026-10-25, por hora del dia y dia de la semana"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Horarios de venta Emprende Global historico"]
---

# Horarios de venta de Emprende | Global (historico 2026)

## Punto clave
En 2026 la tienda hizo ~5.400 pedidos; enero fue ~3.000 (el mes de 67k USD). Se vende de 9 a 15 h (hora de la tienda, direccion en Miami: zona probable US Este, NO confirmada) y hay un segundo pico de 0 a 1 h. Lo peor: 19 a 23 h y 2 a 7 h. Ultimos 30 dias: 110 pedidos, -45% contra los 30 anteriores.

## Detalle
- Pedidos por hora, todo 2026 (hora de la tienda): 0 h 252 · 1 h 234 · 2-7 h 150-180 · 8 h 225 · 9 h 293 · 10 h 380 · 11 h 456 · 12 h 455 · 13 h 388 · 14 h 386 · 15 h 260 · 16-17 h 232-248 · 18 h 196 · 19-21 h 145-170 · 22-23 h 185.
- Enero solo: mismo molde (12 h 245 pedidos, 11 h 228, 14 h 212, 10 h 190; minimo 7 h con 52).
- Dia de la semana en enero: jueves 457, miercoles 456, sabado 441, viernes 390, domingo 375, martes 351, lunes 336 (parejo; sin dia malo).
- Esto es cuando COMPRAN, no el ROAS por hora: el gasto por hora de enero no esta cruzado. Para ROAS por franja falta el desglose horario de Meta de esas cuentas.
- Metodo reutilizable: en Shopify admin, la URL de cualquier informe acepta `?ql=<ShopifyQL>` (ej. `FROM sales SHOW orders, total_sales GROUP BY hour_of_day SINCE 2026-01-01 UNTIL 2026-10-25`). Se lee con el Chrome de trabajo (puerto 9333) cuando el conector de Shopify esta caido.

## Aplicacion
Se usa para las ventanas de puja de las campanas en espanol (G4/G5): 15-20 UTC (10-15 h si la tienda es US Este). Pendiente: confirmar la zona horaria de la tienda y repetir el analisis con 20+ compras recientes. Complementa [[mejores-horarios-de-venta-francia-y-global]].
