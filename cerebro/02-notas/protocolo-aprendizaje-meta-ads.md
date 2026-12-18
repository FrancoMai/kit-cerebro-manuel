---
type: nota
created: 2026-10-21
tags: [meta-ads, cerebro-ia]
source: "Lautaro, cerebro propio (pedido suyo del 2026-10-15 de un protocolo automatico para aprender por que funciona o no cada anuncio; protocolo armado por Claude; propuestas de relevo de la auditoria de gestion del 2026-10-21), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Protocolo de aprendizaje de Meta Ads"]
---

# Protocolo de aprendizaje de Meta Ads

## Punto clave
Regla dura 19 de CLAUDE.md. Toda campana o tanda nueva entra al [[registro-pruebas-meta-ads]] con su madre, su hipotesis
y su fecha de revision. El aviso de inicio de sesion (recordatorios.py) canta las revisiones
vencidas; Claude las corre sin que se las pidan, dice donde se cayo el embudo y por que, y lo
convierte en regla para la proxima tanda.

## Detalle
### 1. Al lanzar (dentro del mismo pedido de /meta-ads o /creativos)
Una linea en el registro con el formato que figura ahi (revisar + fecha | cuenta | campana o
tanda | madre | hipotesis).
- Madre = el anuncio con ventas del que deriva la pieza. Si no tiene madre, decirlo: es apuesta.
- Hipotesis = que se prueba y por que deberia vender (angulo, escena, consigna, formato).
- Revision: a los 3 dias de gasto; segunda a los 7 si sigue viva.

### 2. Revision (cuando el aviso la marca vencida)
Leer por anuncio (Meta, desde el inicio): gasto, CTR, clics, visitas, carritos, pagos
iniciados, compras, CPA, ROAS. Ubicar el eslabon que se cae, contra la media de la oferta:

| Se cae en | Senal | Causa probable | Palanca |
|---|---|---|---|
| Gancho | CTR bajo | la imagen o la consigna no frena | creativo |
| Clic -> visita | visitas/clics < 70 % | pagina lenta o pesada | landing tecnica |
| Visita -> carrito | carritos/visitas bajo | promesa del anuncio != landing, precio, confianza | landing/oferta |
| Carrito -> compra | compras/carritos bajo | checkout, medios de pago, precio que cambia | cobro |
| Compra -> ROAS | ROAS < 1,5 con ventas | ticket bajo, sin upsells | economia/AOV |

Con menos de 1 CPA de gasto el veredicto es "sin datos", no "perdio".

### 3. Por que funciono o no (obligatorio, con evidencia)
- Comparar con la madre: que cambio (escena, consigna, persona, texto, formato) y que paso.
- Abrir la imagen o el video de cada anuncio que se juzga: la descripcion de una nota no
  reemplaza la pieza.
- Una causa por linea, con el numero que la prueba. Si no hay numero, es hipotesis.

### 4. Convertirlo en mejora
- Patron que vendio 2+ veces -> a la formula de la oferta (su seccion
  "Criterio del dueno").
- Error que se repite 2 veces -> /aprende (leccion con senal).
- Proxima tanda: sale de lo que vendio; lo no probado va a la ABO de testeo, una sola CBO por
  mercado.
- Cerrar la linea del registro: pasarla a revisada con resultado + causa + regla.

### 5. Franja horaria (pendiente de datos)
Meta no entrega compras por hora (verificado en vivo 2026-10-15: el desglose horario trae
compras vacias). La franja se mide con la hora de los pedidos de la tienda. La escala por
franja se activa con 7+ dias y 30+ ventas por mercado; antes, solo escala por dia
([[protocolo-testeo-meta-ads]], [[bot-escala-de-madrugada-por-franja-horaria]]).

### 6. Relevo de creativos (propuesta de Claude 2026-10-21, pendiente de Franco)
Salio de auditar la gestion de varias cuentas: se tocaban pujas y presupuestos cada hora
mientras lo que frenaba era el creativo (1-2 anuncios cargaban casi todo el gasto y su CTR
venia cayendo semana a semana). Lo que se propuso:
- Relevo el mismo dia que un anuncio pasa el 80 % del gasto de su campana en 3 dias, o su CTR
  cae 25 % contra su primera semana: 2 variantes del ganador (mismo concepto, cambia la
  primera imagen o el gancho), testeadas primero en la ABO.
- Tandas semanales por mercado sobre el ganador ("70/30": la mayor parte variantes del que
  vende, el resto conceptos nuevos; la proporcion exacta la confirma Lautaro).
- Testeo con matematica: con 4-5 USD por conjunto y un CPA de varias veces eso, un anuncio
  tarda dias en juntar 1 CPA y la revision de los 3 dias da "sin datos". Opciones: menos
  anuncios por tanda con presupuesto que llegue a 1 CPA en 2 dias, o veredicto temprano por
  costo por carrito. El presupuesto de testeo lo decide Franco (el dueno).
- Cuota fija de piezas por mercado y por semana en el SOP de Nahue ([[equipo-y-roles]]).

## Aplicacion
Lo usan /meta-ads, /creativos, la skill de imagenes ganadoras de la oferta y el bot de escala.
Escala y corte: [[protocolo-testeo-meta-ads]]. Lecciones: 04-lecciones/INDEX.md (meta-ads).
