---
type: nota
created: 2026-11-16
tags: [meta-ads, ofertas]
source: "analista-anuncios, datos de Meta de la cuenta francia (recolector 2026-11-16, ventana 30 dias, atribucion 7d_click); landing verificada por HTTP 2026-11-16"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Aprendizajes de creativos Higado graso Polonia", "Aprendizajes Kuchnia dla Watroby PL"]
---

# Aprendizajes de creativos: Higado graso Polonia

## Punto clave
- Campana 1-1-3 a 15 USD (lanzada 15/11, revision 17/11): 2 compras y ROAS 1,68 a 2026-11-16. Vende, pero el anuncio V2 pesa 92 % del gasto con 1 compra.
- Se cae en el carrito, no en el video: PS - R19-V2 tiene gancho 45 %, CTR 3,9 % y visita/clic 88 %, pero 0 carritos en 21 visitas y 3 pagos. El evento de carrito no llega a Meta (patron del brief).
- No escalar el V2 hasta verificar el evento AddToCart. Corte a 48 h si sigue sin ganancia (D33).

## Detalle
- 2026-11-16 | tendencia | PS - R19-V2-bez-cudownych-diet (47 h, 19,41 USD): 1 compra, ROAS 0,76 (ingreso 14,71). Gancho 45,4 %, CTR enlace 3,88 %, visita/clic 88 %, carrito 0 de 21 visitas, pagos 3. Eslabon que cae: carrito.
- 2026-11-16 | sin muestra | Campana <ID>: 21,15 USD, 2 compras, ROAS 1,68 (sobre el equilibrio 1,12). El V2 es el 92 % del gasto.
- 2026-11-16 | hipotesis | Causa del carrito: el disparo de AddToCart (celular o boton). La landing responde 200 en 1,3 s y tiene el pixel con evento de carrito en el codigo; no hay senal de landing caida.
- 2026-11-16 | tendencia | Pieza V5 (archivo por nombre, no confirmado como el anuncio exacto): portada del libro visible en 0,5 s y 3 s (cumple D31). Gancho "Stluszczenie watroby" con la portada al costado; 3 s "Dieta do konca zycia?".
- Regla 29 / D33: el V2 llega a 48 h sin ganancia (ingreso 14,71 < gasto 19,41): candidato a apagar el anuncio (no la campana). Decide Claude o Franco.
- 2026-11-17 | tendencia | PS - R19-V2 (PAUSED, 71 h, 38,66 USD, 93 % de la campana): 1 compra, ROAS 0,38, 0 carritos y 5 pagos, gancho 41,7 %, CTR enlace 4,73 %, visita/clic 79 %. Sigue cayendo en el carrito, no en el video. Pasa el corte de regla 29 (gasto > ingreso 14,71 x 0,9); ya esta pausado.
- 2026-11-17 | ruido | PS - R19-V1: 3,06 USD, 1 compra, ROAS 6,80. Una venta con gasto chico no es senal x2. V3: 0,05 USD, sin muestra. Con V2 pausado, mirar si V1 y V3 reciben gasto.
- 2026-11-17 | tendencia | Campana: 41,77 USD, 2 compras Meta, ROAS 0,85 (< 1,12). V2 se llevo el 93 % del gasto: V1 y V3 no se probaron.

## Aplicacion
Lo leen creador-creativos, oferta-investigador, meta-armador y las skills creativos, anuncios-video y lanzar-oferta antes de armar una tanda de higado graso en Polonia. Antes de juzgar un video nuevo: verificar el evento de carrito y la entrega.
