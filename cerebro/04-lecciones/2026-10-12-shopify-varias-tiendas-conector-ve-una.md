---
type: leccion
created: 2026-10-12
tags: [productos-digitales]
source: "Lautaro, cerebro propio (leccion del 2026-10-12), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 1
validada: 2026-10-12
moc: moc-productos-digitales
---

# Un login de Shopify tiene varias tiendas y el conector ve una sola

## Punto clave
Antes de analizar, get-shop-info para saber que tienda esta conectada y avisar cuales quedan afuera.


## Qué pasó
Se analizo "el Shopify" de Lautaro sin decir que era solo la tienda conectada (la de un idioma).
Las tiendas son por idioma, dentro de logins compartidos.

## Por qué pasó
Se tomo la tienda del conector como si fuera todo el negocio.

## Cómo evitar
Antes de analizar, get-shop-info para saber que tienda esta conectada y avisar cuales quedan afuera.

## Señal de detección
Estás por analizar ventas de Shopify → confirmá con get-shop-info qué tienda está conectada y
avisá cuáles no estás viendo.
