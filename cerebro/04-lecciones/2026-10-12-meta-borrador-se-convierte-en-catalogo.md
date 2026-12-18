---
type: leccion
created: 2026-10-12
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-19), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 5
validada: 2026-10-19
moc: moc-meta-ads
---

# Un borrador de Meta se convierte en campana de catalogo al abrirlo en el Administrador

## Punto clave
Publicar siempre por el conector: campana en PAUSED en el borrador y despues ads_activate_entity con object_ids de campana, conjunto y anuncios, publish_as_active=false. Lautaro solo prende la campana. Editar una campana YA publicada funciono bien. Al entregar, avisar que no abra el borrador en el editor.


## Qué pasó
Se armo tres veces una VENECIA limpia por el conector en una cuenta con catalogo. Cada vez que
Lautaro abrio el borrador en el editor del Administrador aparecio convertido: catalogo en la
campana, anuncios en carrusel con product.name y la misma foto, link a la pagina principal, puja
de 100 USD e inicio 'ahora'. Funciono recien con la v4, publicada por el conector.

## Por qué pasó
La cuenta tiene un catalogo y el Administrador pasa a Advantage+ los borradores de ventas no
publicados. El conector no puede descartar borradores: cada intento dejo una campana basura.

## Cómo evitar
Publicar siempre por el conector: campana en PAUSED en el borrador y despues ads_activate_entity
con object_ids de campana, conjunto y anuncios, publish_as_active=false. Lautaro solo prende la
campana. Editar una campana YA publicada funciono bien. Al entregar, avisar que no abra el
borrador en el editor.

Recurrencia 2 (2026-10-13): esta vez el catalogo lo metio el propio ads_create_campaign al crear
la campana de ventas (promoted_object con product_catalog_id), sin abrir nada en el
Administrador. Se saco con ads_update_entity fields {"promoted_object":{}} y se verifico en el
borrador (object_state=draft) que quedo vacio.

Recurrencia 3 (2026-10-13, otra cuenta, dos campanas): ads_create_campaign volvio a meter el
mismo product_catalog_id. Se saco con {"promoted_object":null} en cada una. hook-armado-meta.py
no lo ve porque lo agrega el servidor despues de crear.
Mecanica util: para pausar o borrar algo YA publicado, ads_update_entity lo deja en el borrador;
aplicarlo con ads_activate_entity (object_ids=[ese id], publish_as_active=false).

Recurrencia 4 (2026-10-19, otra cuenta): ads_create_campaign volvio a meter product_catalog_id;
se saco con {"promoted_object":null} siguiendo la regla dura 17 y se verifico. La regla sigue
haciendo falta.

## Señal de detección
Estás por entregar un borrador para que alguien lo revise o lo publique en el Administrador ->
detente: publicalo vos con la campaña en pausa. Recién creada una campaña de ventas -> leé su
promoted_object y sacale el catálogo.

Recurrencia 2026-10-24: otra vez ads_create_campaign OUTCOME_SALES trajo product_catalog_id (3 campanas en 2 cuentas, 2 de ellas en la tanda del dia); se saco con {"promoted_object":null} antes de agregar conjuntos y se verifico. Ya es regla dura 17.
