---
type: nota
created: 2026-11-07
tags: [productos-digitales]
source: "Estructura de tiempos del manual de tercero [[atencion-cliente-manual-referencia]]. Los descuentos NO se tomaron: son precio (regla 10)."
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Carritos abandonados: secuencia"]
---

# Carritos abandonados: secuencia de mails

## Punto clave
Tres mails tras un carrito sin compra, cortados por cualquier compra. La estructura de tiempos esta lista; los descuentos y la API de Brevo no.

## Estructura
- Carrito creado -> esperar 1 h sin compra -> **mail 1**.
- 23 h despues -> **mail 2**.
- 48 h despues -> **mail 3**.
- Cada compra (`order_completed`) corta la secuencia.
- Una sola plantilla que elige idioma por tienda.

## Descuentos (decididos por Claude, orden de Franco 2026-11-07)
- Mail 1: sin descuento. Mail 2: 10 %. Mail 3: 15 % (tope).
- Motivo: el manual usa 15/20/25 %; con el factor neto de la regla 29 (~0,90) un 25 % no deja margen.
- Medicion: % de carritos recuperados por mail y por descuento. Revision a los 40 carritos o a 30 dias.
- Fuente: yo, sesion 2026-11-07 (regla 11).
- API key de Brevo: no se carga en ningun archivo (regla 6).
- Dominio remitente autenticado (DKIM/DMARC): hace falta el DNS de Franco.
- Plan gratis de Brevo: 300 mails por dia.
