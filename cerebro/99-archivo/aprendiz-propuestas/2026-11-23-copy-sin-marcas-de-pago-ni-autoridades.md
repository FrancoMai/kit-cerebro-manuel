# Propuesta aprendiz: copy sin marcas de pago ni autoridades (ADD)

Senal: Meta rechaza todos los anuncios por "usa falsamente el nombre o imagen de una figura publica o marca (practicas comerciales prohibidas)" aunque el video solo muestra el libro.
Causa raiz: el copy copiado nombraba marcas de terceros (PayPal, Apple Pay, Google Pay, Amazon Pay) y autoridades ("lo leen cientificos") y nadie lo revisa contra politicas de Meta.

## Leccion (04-lecciones/2026-11-23-meta-copy-sin-marcas-de-pago-ni-autoridades.md)
---
type: leccion
created: 2026-11-23
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Copy de anuncio sin marcas de pago ni autoridades
## Punto clave
Todo copy (nuevo o clon) no nombra marcas ajenas (PayPal, Apple Pay, Google Pay, Amazon Pay, etc.) ni autoridades (cientificos, medicos). Meta lo rechaza como uso falso de marca/figura publica.
Accion: reemplazar por frase generica ("Pago seguro y garantia de 7 dias") y en clones revisar el copy del original antes de traducir. El motivo exacto de rechazo se lee en el editor del anuncio con Chrome de turnos: ads_get_errors no lo trae.
Ejemplo: clon a Turquia, 3/3 rechazados; arreglo "Guvenli odeme ve 7 gunluk garanti", viejos borrados.

## Linea de INDEX (meta-ads)
- Rechazo "figura publica o marca" -> copy sin marcas de pago ni autoridades; motivo en editor via Chrome [[2026-11-23-meta-copy-sin-marcas-de-pago-ni-autoridades]]

## Linea de checklist
2026-11-23 | clon-traductor, meta-armador | Saca del copy marcas de pago y autoridades (cientificos, medicos); usa "pago seguro y garantia 7 dias" [[2026-11-23-meta-copy-sin-marcas-de-pago-ni-autoridades]]

## Parche
clon-traductor y meta-armador, seccion de copy: agregar la linea de checklist como chequeo previo a ads_create_ad; meta-auditor: CORREGIR si el copy nombra marca de pago o autoridad.

## ACTUALIZACION 2026-11-23 (orquestador)
El copy limpio (v2) tambien fue rechazado. Causa real: la LANDING nombraba a una figura publica (David R. Hawkins) en el bono. Meta revisa la landing. Leccion principal: ningun nombre de persona famosa en landing, bonos ni anuncios; ante rechazo "figura publica/marca", revisar primero la landing.

## ACTUALIZACION 2 2026-11-23 (correccion de Franco)
Causa raiz del orquestador: corrigio por partes (primero copy, despues landing) y re-subio en la misma campana rechazada.
Accion: ante rechazo "figura publica/marca", revisar copy Y landing (bonos incluidos) de una sola vez, limpiar todo, pausar la campana vieja y subir campana nueva de cero.
Checklist (UPDATE de la linea de arriba): 2026-11-23 | meta-armador, clonar-oferta | Rechazo figura publica/marca: limpia copy y landing juntos, pausa la campana y sube una nueva de cero [[2026-11-23-meta-copy-sin-marcas-de-pago-ni-autoridades]]
Parche: skill clonar-oferta y meta-armador, seccion rechazos de Meta: agregar ese paso; meta-auditor CORREGIR si se re-sube en campana rechazada.

## ACTUALIZACION 3 2026-11-23 (correccion de Franco: causa real a la 3ra ronda)
Rechazo figura publica/marca: PRIMERO OCR de cuadros de video, tapas e imagenes buscando nombres propios (autores, marcas), luego copy y landing.
Clon de libro real: tapa sin autor ni subtitulo del original y sin "ahora en <idioma>"; verificar OCR de todos los cuadros = 0 nombres.
