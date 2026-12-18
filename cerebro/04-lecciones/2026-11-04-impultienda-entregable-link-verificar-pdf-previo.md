---
type: leccion
created: 2026-11-04
tags: [productos-digitales, ofertas]
status: activa
recurrencias: 2
validada: 2026-11-08
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-04 (enlace de Drive como entregable del ebook Nuggetsy PL; la respuesta marco tambien_tiene_pdf true y no lo verifique antes de cargar)"
aliases: ["Impultienda: entregable link y PDF previo"]
---

# Impultienda: entregable link y PDF previo

## Punto clave
En Impultienda, `impultienda_cargar_entregable` modo "link" guarda el link de Drive pero no dice cual entrega el comprador si ya hay un PDF cargado. La respuesta trae `tambien_tiene_pdf: true`. Antes de cargar, mira que PDF hay, y despues avisa a Franco cual recibe el comprador y pedi una compra de prueba.

## Que paso
Cargue el link de Drive como entrega del ebook principal sin revisar el PDF previo. Lo consulte despues, en la respuesta de la herramienta.

## Por que paso
Tome "guardado" como "el comprador lo recibe". La herramienta solo confirma que guardo el dato.

## Como evitar
1. Antes de cargar un entregable, lista el producto y mira si ya hay PDF (`tambien_tiene_pdf`).
2. Si hay PDF y Franco quiere solo el link, decidilo con el: el PDF previo queda guardado, no se borra.
3. Despues de cargar, la verificacion es una compra de prueba (la hace Franco, o la pide con OK), no el "guardado".

## Actualizacion 2026-11-08 (Franco)
- El modo "link" gana sobre el PDF previo: Franco confirmo que el link va al ebook nuevo. Igual `tambien_tiene_pdf: true` se avisa en una linea, sin frenar.
- Terminado un ebook, la entrega es AUTOMATICA y sin Franco: rclone a Drive, verificar tamano y MD5, share_file lector (anyoneWithLink), `impultienda_listar_tiendas` -> `listar_productos` -> `cargar_entregable` (pide store_id, item_id, tipo "ebook", modo "link", url). Yo esperaba su orden porque la nota decia "solo con orden de Franco"; ya corregida (regla 48). Solo la compra de prueba pide su OK.

## Senal de deteccion
Estas por cargar un link o un PDF como entregable en Impultienda y el producto ya tiene PDF → detenete, avisalo en una linea (el link gana) y no declares "listo" hasta una compra de prueba. Ebook terminado → subir a Drive y cargarlo en Impultienda SOLO, sin esperar a Franco.
