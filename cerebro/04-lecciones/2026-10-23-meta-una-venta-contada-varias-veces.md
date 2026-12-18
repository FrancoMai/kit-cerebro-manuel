---
type: leccion
created: 2026-10-23
tags: [meta-ads, cerebro-ia]
source: "Franco, sesion 2026-10-23"
status: activa
recurrencias: 1
validada: 2026-10-23
moc: moc-cerebro-ia
---

# Una misma venta aparecia 3 veces en Meta (5 ventas en Meta, 4 en Shopify)

## Punto clave
Regla 30 de CLAUDE.md: un pixel por tienda, atribucion 7d_click, conjuntos viejos con otro pixel se reemplazan por clones (creative_id), y conciliacion diaria con Shopify por UTM; manda Shopify.


## Qué pasó
En TESTEOS FRANCIA, Meta mostraba 5 compras y Shopify 4. Tres campanas marcaban la MISMA compra de
22.36 USD: una en el pixel SO FRANCE (7d_click) y dos en Pixel Franco (1d_view_7d_click_1d_ev). El
total de la cuenta sumaba las tres. Ademas Pixel Franco mezclaba las dos tiendas (187 = 115 + 72).

## Por qué pasó
Conjuntos de la misma tienda corriendo con DOS pixeles y TRES ventanas de atribucion, con anuncios
repetidos en varios conjuntos: Meta acredita la venta a cada conjunto que el cliente toco.

## Cómo evitar
Regla 30 de CLAUDE.md: un pixel por tienda, atribucion 7d_click, conjuntos viejos con otro pixel se
reemplazan por clones (creative_id), y conciliacion diaria con Shopify por UTM; manda Shopify.

## Señal de detección
Meta marca mas ventas que Shopify, o dos campanas muestran el mismo valor de compra exacto → buscá
pixeles y ventanas distintos en la misma tienda antes de decidir cortes o escalar.

## Ventas sin UTM (agregado 2026-10-25, criterio de Claude hasta que Franco lo cambie)
Una venta de Shopify sin UTM (ej. pago por PayPal, pedido #614843 de 54,96 EUR) puede llegar a Meta solo como evento de servidor y quedar sin campana. Los manuales (Biblia, surfeo) no dicen que hacer: solo "se decide con lo cobrado por UTM". Procedimiento: no suma a ninguna campana ni para escalar ni para cortar; se anota aparte en el diario como "sin atribuir"; si pasa de ~20% de los pedidos del dia, revisar PayPal y que Trackify/CAPI guarden fbc y UTM en el carrito.
