---
type: nota
created: 2026-10-11
tags: [meta-ads]
source: "Lautaro, cerebro propio (entrevista 2026-10-11 y sesiones 2026-10-15 a 2026-10-20), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Protocolo de testeo en Meta Ads"]
---

# Protocolo de testeo en Meta Ads

## Punto clave
Oferta validada: ABO, ~10 anuncios a 5 USD por conjunto. Oferta nueva: 5-7 anuncios a 5 USD.
Ritmo objetivo: 30 anuncios nuevos cada 2 dias. Una sola ABO de testeo por mercado, que no
se baja; se apaga el anuncio que no vendio con 8-10 USD de gasto. La escala se decide por
dia, leyendo campana Y anuncios. Criterio de Lautaro: aca se propone, no se aplica solo.

## Detalle
- Estructura y ritmo: entrevista de Lautaro 2026-10-11.
- Formato: en la oferta que mas vende hoy, la foto rinde mas que el video:
  dato de Lautaro, 2026-10.
- Estructura (2026-10-16): una sola ABO de testeo por mercado ("| TESTEOS"); lo nuevo entra
  como conjuntos (1 anuncio, 5 USD). A la CBO de volumen solo entran anuncios con ventas.
  [[2026-10-15-meta-ads-tandas-nuevas-iteran-sobre-el-ganador]]
- Testeos NO se bajan (2026-10-20): ni el presupuesto de la campana ni el de sus conjuntos.
  Los cortes por ROAS (bajar 30-50 %, pausar perdedoras) son solo para CBO de volumen.
- Corte de anuncios (2026-10-15): apagar los que no vendieron con mas de 8-10 USD de gasto.
- Escala (2026-10-15): se decide por DIA, no por franja horaria. Revisar cada 2 h; subir
  presupuesto si la campana viene con ROAS 1,5 o mas en el dia, bajar si empeora; objetivo:
  la mayor cantidad de ventas sin perder el ROAS.
  - Implementacion de Claude en el bot de Lautaro (no criterio suyo, ajustable): +20 % por
    paso con 2+ compras, piso = presupuesto de arranque, techo por campana; en madrugada con
    poco dato, ROAS de ayer + hoy.
- Nivel de decision (2026-10-17): el presupuesto y el ROAS se leen segun la estructura, y en
  las dos se analizan campana Y anuncios antes de decidir.
  - VENECIA (CBO 1-1-10): si la campana viene mal, NO se le sube presupuesto; se baja a nivel
    anuncio para ver si Meta le esta dando el gasto a uno que no convierte, y ese se apaga.
  - Cost cap (a veces un anuncio por conjunto; se arma solo con orden de Lautaro, regla 3 de
    [[reglas-armado-campanas-meta]]): si viene bien, se sube el presupuesto del CONJUNTO o la
    puja.
- Bid cap (2026-10-17): el que no gasta en 2 h se sube de a poco hasta el tope de puja que
  fije Lautaro para esa oferta (cerca de su CPA de equilibrio); bajar campanas con mas de
  12 USD sin ventas; subir las de CPA menor a 10 USD con 2+ compras (umbral de esa oferta:
  cada ticket tiene el suyo).
- Antes de subir una campana por sus ventas: abrir el anuncio que las hizo y leer su
  effective_status; si esta rechazado, la suba alimenta al resto.
  [[2026-10-16-meta-bloqueos-y-soporte-verificar-en-el-artefacto]]
- Decidir con lo cobrado: si la tienda vende y el pixel no, vale la tienda.
  [[2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana]]
- Analisis (2026-10-16): los anuncios con buen costo por carrito se analizan SIEMPRE para ver
  por que causan interes, incluidos los rechazados. Lo aprendido va a la nota de imagenes de
  la oferta (su seccion "Criterio del dueno").
- Sin definir todavia: ROAS de equilibrio por oferta.
- Metodos ajenos para contrastar (no son criterio de Lautaro):
  [[metodo-relanzar-idioma-y-escala-automatica]], [[manual-definitivo-productos-digitales-2026-10-20]].

## Aplicacion
Base para /creativos y /meta-ads. Las reglas de corte y escalado las decide Franco (el dueno): en el
cerebro de Nahue se proponen, no se aplican (regla dura 14), salvo orden suya.
Cada prueba se registra y se revisa con [[protocolo-aprendizaje-meta-ads]].
