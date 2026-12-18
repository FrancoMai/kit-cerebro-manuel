---
type: nota
created: 2026-11-07
tags: [ofertas, productos-digitales]
status: activa
moc: "[[moc-productos-digitales]]"
source: "artefacto publico de autor desconocido ('Reglas del cerebro v4', nov 2026), leido por resumen. Aprobado por Franco el 2026-11-07 para instalar. Sin probar en ninguna oferta propia."
aliases: ["Reglas de upsells y carritos"]
---

# Reglas de upsells y carritos (de tercero, sin probar)

## Punto clave
Tres reglas de tienda que el cerebro no tenia: upsell a 1,5x y downsell a 0,75x del precio, bumps solo cuando hay 30+ ventas, y descuentos de recuperacion de carritos de 0, 15 y 25 %. Son numeros de un tercero, no medidos por Franco: se toman como hipotesis y se miden antes de confiar.

## Reglas
- **Upsell:** precio = 1,5x el front. **Downsell:** precio = 0,75x el front.
- **Bumps: SUPERADO (regla 58, Franco 2026-11-14):** hoy 5 order bump pre-compra + 4 upsells + 4 downsells en cada oferta nueva (regla 58, D52 2026-11-25), sin importar las ventas. Lo siguiente queda solo como dato de la fuente: "agregar bumps solo con 30 o mas ventas" (pide 6 bumps en ese caso).
- **Primer OTO:** el primer upsell post-compra es el de mayor valor.
- **Carritos abandonados:** recuperacion en tres pasos, con descuento 0 %, 15 % y 25 % (herramienta: `impultienda_carritos_abandonados`).

## Contradicciones a tener en cuenta
- El metodo de Luca pone el upsell post-compra en unos 5 USD ([[metodo-mentor-luca-resumen]]): no es 1,5x del front.
- La skill de pricing arma 3 upsells en 3 dimensiones (pricing). Esta regla no reemplaza esa estructura: se usa para el precio de cada upsell.
- El reloj de 15 min en la landing SI va (ofertas nuevas, junto al -75%); lo prohibido son los datos inventados ([[landings-contadores-y-urgencia-regla-de-franco]]). Corregido 2026-11-09 (decia que el contador estaba prohibido). Un descuento de carrito no justifica una cifra falsa.

## Relacionado
- [[surfeo-por-horario-pico-manual-operativo-de-terceros]] — la unidad T (ticket cobrado con upsells) ya esta definida ahi.
