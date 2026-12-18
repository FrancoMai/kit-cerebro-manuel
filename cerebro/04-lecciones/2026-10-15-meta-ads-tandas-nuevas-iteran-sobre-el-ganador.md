---
type: leccion
created: 2026-10-15
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-15, recurrencias hasta 2026-10-19), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 4
validada: 2026-10-19
moc: moc-meta-ads
---

# Las tandas nuevas iteran sobre el anuncio que vende, y se prueban en la ABO de testeo

## Punto clave
- Tanda nueva = conjuntos nuevos (1 anuncio, 5 USD) DENTRO de la ABO de testeo existente del mercado ("ABO TEST ... | TESTEOS"). Nunca otra campana, ni CBO ni ABO. - La tanda sale del anuncio CON VENTAS: variantes del mismo concepto (misma mecanica, otra escena, otra pieza), no de lo rechazado. - A la CBO solo entran anuncios con ventas. Una sola CBO por mercado y publico.


## Qué pasó
En un mercado se armo una CBO nueva con 10 rehechos de anuncios que Meta habia RECHAZADO,
paralela a la CBO que ya vendia y con el mismo publico. En dia y medio gasto varias veces el CPA
con 1 venta y le saco entrega a la que vendia (la nueva se llevo casi tres veces mas gasto ese
dia). Mientras tanto, un anuncio de la CBO vieja tenia 5 ventas con ROAS cerca de 2. Los rehechos
tenian buen CTR (hasta ~9 %) y 0 ventas.

Recurrencia 2026-10-15/16: la tanda siguiente se armo como ABO NUEVA (13 conjuntos) en vez de
sumarse a la ABO de testeo ya prendida. Lautaro lo corrigio: una sola campana de testeo por
mercado; se renombro "| TESTEOS" y se le sumaron los conjuntos (regla 17 de
[[reglas-armado-campanas-meta]]).

Recurrencia 2026-10-19 (eleccion de cuenta): Lautaro pidio subir anuncios de una oferta en
ingles "en la cuenta N", que era la cuenta del mercado frances (tipeo de otra). Se armo igual y
se anoto como "decision del dueno" que esa cuenta tuviera dos idiomas a la vez. Al verla: "esa es
de Francia".

## Por qué pasó
Un rechazado rehecho se trato como si fuera un ganador: esos conceptos nunca habian vendido, solo
nunca habian corrido. Se ejecuto la orden de rehacerlos sin objetar que (a) no habia evidencia de
venta y (b) una segunda CBO en el mismo publico compite en la subasta con la que ya vende. En la
recurrencia de la cuenta se obedecio el numero literal aunque chocaba con el mapa de ofertas por
cuenta que el agente conocia.

## Cómo evitar
- Tanda nueva = conjuntos nuevos (1 anuncio, 5 USD) DENTRO de la ABO de testeo existente del
  mercado ("ABO TEST ... | TESTEOS"). Nunca otra campana, ni CBO ni ABO.
- La tanda sale del anuncio CON VENTAS: variantes del mismo concepto (misma mecanica, otra
  escena, otra pieza), no de lo rechazado.
- A la CBO solo entran anuncios con ventas. Una sola CBO por mercado y publico.
- El CTR no predice venta: se juzga por compras y costo por compra.
- Antes de crear, cruzar la cuenta pedida con el mapa de cuentas de la oferta. Si choca, una
  linea de confirmacion ("esa cuenta es del mercado X: ¿va en la otra?"); cuesta un mensaje y
  ahorra una campana mal ubicada. Nunca justificar un choque como "decision del dueno" sin que lo
  haya dicho.
- Si Lautaro pide otra estructura, se ejecuta y la objecion va en una linea al lado (regla 12c).

## Señal de detección
Estás por armar una tanda nueva o una campaña más en un mercado → ¿cada pieza deriva de un
anuncio con ventas? ¿va como conjuntos a la ABO "| TESTEOS" y no a otra campaña? ¿la cuenta que
nombra la orden es la de esa oferta e idioma? Si choca, preguntá en una línea antes de crear.

Recurrencia 2026-10-24: Franco pidio no duplicar anuncios en las escalas. Se habian cargado los mismos posts en dos estructuras (ESCALA ABO y VENECIA) y hasta dos veces en una (Video 14 a/d) porque cada copia tiene otro creative_id. Cruzar por effective_object_story_id (pagina_post) con lo activo antes de cargar; un duplicado solo va a proposito (ej. cost cap con aprendizaje, declarado).
