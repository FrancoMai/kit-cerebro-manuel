---
type: leccion
created: 2026-10-24
tags: [ofertas, meta-ads, espionaje]
status: activa
recurrencias: 1
validada: 2026-10-24
moc: "[[moc-meta-ads]]"
---

# La escala de una oferta no se mide con el conector: se mide en el Chrome de trabajo

## Punto clave
1. Usá el Chrome de trabajo (puerto 9333, ya trae Minea, AdSparo y AdLibNote): pestaña nueva y cerrarla al terminar. 2. Abrí la Biblioteca con filtros (`active_status=active`, `media_type=image`, `country=XX`, `q=palabra`) y scrolleá 10-22 veces. Leé el texto de la página (`innerText`): la captura de pantalla da timeout. Cada anuncio empieza en "Identificador de la biblioteca:";


## Qué pasó
Franco pidió 10 ofertas ganadoras muy escaladas (productos digitales, Estados Unidos, Brasil y habla hispana). Hice 24 llamadas a `ads_library_search` del conector y no salió ninguna oferta con prueba de escala. Franco me corrigió: había que apalancarse en las extensiones Minea, AdSparo y AdLibNote. Con el Chrome de trabajo y esas extensiones el barrido dio 10 operadores medidos en una tarde.

## Por qué pasó
`ads_library_search` devuelve solo los anuncios más nuevos (máx. 50), sin días activos ni gasto, y las palabras clave sueltas traen ruido (suplementos, novelas). No hay forma de ordenar por escala. Además di por hecho que las extensiones pedían login y le devolví el paso a Franco en vez de probarlas.

## Cómo evitar
1. Usá el Chrome de trabajo (puerto 9333, ya trae Minea, AdSparo y AdLibNote): pestaña nueva y cerrarla al terminar.
2. Abrí la Biblioteca con filtros (`active_status=active`, `media_type=image`, `country=XX`, `q=palabra`) y scrolleá 10-22 veces. Leé el texto de la página (`innerText`): la captura de pantalla da timeout. Cada anuncio empieza en "Identificador de la biblioteca:"; de ahí salen anunciante, fecha de inicio y dominio.
3. Agrupá por anunciante; con los más repetidos buscá su DOMINIO con `country=ALL`: el total que muestra Meta son los anuncios prendidos y el más viejo da los días (es un piso).
4. Cruzá cada dominio con los países destino (PL, BR, MX, ES) para ver dónde llega y en qué idioma; buscá también las palabras en el idioma local (semáforo del mercado).
5. Separá web y WhatsApp (`api.whatsapp.com`). El gasto no existe en la Biblioteca: nunca lo estimes.

## Señal de detección
Estás por cazar ofertas escaladas con `ads_library_search` → detente: usá el Chrome de trabajo con las extensiones, medí cada dominio con país=TODOS, y no pidas login a Franco sin probar antes si la herramienta anda sin él.
