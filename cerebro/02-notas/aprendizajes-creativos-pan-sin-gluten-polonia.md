---
type: nota
created: 2026-11-13
tags: [meta-ads, ofertas]
source: "analista-anuncios, datos de Meta de la cuenta francia (recolector 2026-11-13, ventana 30 dias, 7d_click) y landing verificada por curl 2026-11-13; yo, sesion 2026-11-13"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Aprendizajes de creativos Pan sin gluten Polonia"]
---

# Aprendizajes de creativos: Pan sin gluten Polonia

## Punto clave
- El gancho de la pieza 04 aguanta (78 % a 3 s, CTR de enlace 7,5 %), pero con 412 impresiones y 7 USD no es veredicto.
- Lo que se cae: clic a visita (12 de 31 clics, 39 %) y 0 carritos. La landing responde bien desde aca (200 en 1,8 s, 59 zl y tachado 236 presentes): el corte esta entre el clic y la carga (celular, link o destino).
- 2026-11-16: el carrito vuelve a fallar (PAN-PL-05: 5 pagos con 1 carrito, gancho 59 %, CTR 6,9 %). El video no es la causa; arreglar el evento de carrito antes de leer el embudo.
- Antes de leer el embudo de esta oferta: revisar link y que Purchase llegue al Pixel Pan (revision 2026-11-14).

## Detalle
- 2026-11-13 | tendencia | PAN-PL-04 (pieza "Chlebem na sniadanie?", Pixel Pan, 42 h): gasto 6,98, 31 clics, 12 visitas, 0 carritos, 0 compras. Gancho 78,4 % contra 52,7 % del resto de la campana.
- 2026-11-13 | sin muestra | Campana PIXELPAN: 19,5 USD, 1 compra (anuncio 02, ROAS 12,15 con 2 USD: ruido). Cuatro anuncios ACTIVE sin gasto en 3 dias: sin dato del motivo.
- 2026-11-13 | sin muestra | Corte regla 29: CPA de equilibrio ~13,5 USD (ticket 14,99 USD x factor 0,90). Hoy van 7 USD sin compra: no hay corte. Si el anuncio llega a ~13,5 USD sin compra, es candidato.
- 2026-11-13 | hipotesis | La miniatura no muestra "sin gluten" en pantalla (solo pan de semillas y la pregunta del desayuno): probar en la siguiente tanda una miniatura con la promesa visible, solo si la landing confirma el clic.

- 2026-11-14 | tendencia | PAN-PL-04 (65,8 h): 7,95 USD, 33 clics, 12 visitas (36 % vs 61 % del resto, firme peor), 0 carritos; las visitas no subieron desde ayer (12) con 2 clics mas. Gancho 76,9 % vs 51,5 % (firme). Campana: 28,47 USD, 2 compras Meta, CPA 14,23 (equilibrio ~13,5). 4 anuncios sin gasto en 3 dias. Corte: no hasta 13,5 USD sin compra.

- 2026-11-14 23:50 | firme (eslabon clic-visita, n chico): PAN-PL-04 con 12 visitas de 34 clics (35 %) contra 58 % del resto; gancho 76,9 % (firme). 0 carritos. Hipotesis: carga en celular o redireccion. El video no es la causa.
- 2026-11-14 23:50 | dato: el ROAS de la campana bajo de 2,8 (18:55, 1 compra) a 1,61 (2 compras, 30 d). Sin cruce con Impultienda.

- 2026-11-16 | firme (eslabon carrito, 2 anuncios PL): PAN-PL-05 con 5 pagos y 1 carrito; gasto 22,89, 1 compra, ROAS 1,01. Gancho 59 %, CTR 6,9 %, visita/clic 55 %. Candidato a corte regla 29 (22,89 >= 0,9 x 23,12). Hipotesis: evento de carrito en celular o boton.
- 2026-11-16 | sin muestra | Campana PIXELPAN: 47,06 USD, 2 compras, ROAS 1,03 (14/11: 28,47 USD, ROAS 1,70). Gasto subio sin compras nuevas. Verificado hoy: landing responde 200 en 1,6 s con evento de carrito en el codigo.
- 2026-11-16 | tendencia | PAN-PL-05: en los fotogramas de 0,5 s y 3 s no se ve la portada del libro (D31 la pide desde el segundo 0). Verificar en el mp4 antes de la proxima pieza.

## Aplicacion
Lo leen creador-creativos, oferta-investigador, meta-armador y las skills creativos, anuncios-video y lanzar-oferta antes de armar una tanda de pan sin gluten en Polonia.
