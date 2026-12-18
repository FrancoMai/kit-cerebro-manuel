---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-13), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 3
validada: 2026-10-12
moc: moc-meta-ads
---

> Reemplazada por [[payload-dorado-anuncio-meta]] (nota unica) y [[2026-11-17-meta-anuncios-simples-nunca-flexibles]] (leccion viva) el 2026-11-18. Contenido absorbido.


# Anuncios inmutables: tener todo antes de crearlos

## Qué pasó
Una VENECIA de una oferta se rehizo tres veces (pagina, link, texto). Los anuncios reemplazados
quedaron trabados en el borrador: DELETED por el conector no los saca de la lista y Lautaro no
los podia eliminar. Un anuncio bueno se perdio en el medio.

## Por qué pasó
Se armaron anuncios con datos provisorios. El creativo no se edita despues de creado, y el
conector no puede descartar objetos del borrador.

## Dato verificado
Los anuncios marcados DELETED en el borrador no se crearon al publicar (2026-10-12): estorban a
la vista pero no corren.

## Cómo evitar
Antes de crear anuncios, tener en una sola pregunta: presupuesto, pagina, pixel, link definitivo
(dominio propio) y texto/titular. Si algo cambia igual, recomendar "Descartar borrador" y rearmar
limpio en vez de apilar reemplazos. Al terminar, contar los anuncios del borrador.

Recurrencia 2: el pixel estaba en el portfolio pero NO conectado a la cuenta; Meta lo acepto en
el conjunto y Lautaro lo vio como faltante. Chequear con ads_get_datasets(ad_account_id) que el
pixel se vea desde la CUENTA; si no, que Lautaro lo conecte (Configuracion del negocio ->
Conjuntos de datos -> Cuentas publicitarias conectadas; el conector no puede). Cargarlo en el
conjunto y en el seguimiento de cada anuncio.

Recurrencia 3 (2026-10-13): dos campanas salieron con la pagina de la marca en ingles en vez de
la del idioma de la oferta. ads_get_ad_account_pages solo muestra las paginas ya usadas por la
cuenta; correr ads_get_user_pages y elegir la que coincide con la oferta en ese idioma (en la
oferta, la marca local que pasa Lautaro). Si ninguna coincide, preguntar.

Compuerta (2026-10-13, por recurrencia 3): ~/herramientas/hook-armado-meta.py frena altas con
pagina que no es la de la oferta, sin pixel en conjunto o anuncio, con catalogo, destino fuera de
/products/, objetivo o evento distinto, o costo por resultado. Lo que el hook NO ve: que el pixel
este conectado a la cuenta y el presupuesto. Funciona solo si el usuario lo registro.

## Señal de detección
Estás por crear anuncios en Meta → detente si falta presupuesto, página, pixel, link definitivo o
texto, si el pixel no se ve desde la cuenta, o si la página no es la de la oferta en ese idioma.
