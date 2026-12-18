---
type: leccion
created: 2026-11-14
tags: [productos-digitales]
status: activa
recurrencias: 2
moc: moc-productos-digitales
validada: 2026-11-14
---
# generar_ebook de Impultienda pisa la portada del producto

## Punto clave
impultienda_generar_ebook reemplaza la imagen del producto por una tapa hecha por IA. Despues de generar, volver a subir la portada aprobada (editar_producto: subir, PUT, confirmar) y verla en el checkout publicado.

- Senal: vas a usar generar_ebook en un producto que ya tiene portada propia.
- Caso: bump Slodkosci (higado graso PL), 2026-11-14; la tapa IA piso la aprobada y se repuso.

## Ampliacion 2026-11-20 (bebe IT)
- La IA de generar_ebook usa SOLO titulo + descripcion del producto (no acepta prompt). Antes de generar: escribir y chequear la descripcion de cada bono/upsell en el idioma del mercado, que coincida con el titulo. Encolar de a uno.
- Caso: 12 entregables con descripciones malas o vacias; hubo que regenerar 9.

## Ampliacion 2026-11-24 (clon NL, recurrencia 2)
- Orden que funciono: generar_ebook de todos (preview + confirmar de a uno) -> esperar estado_generacion `uploaded` (7 libros, ~10 min) -> recien despues subir cada portada (subir, curl PUT, confirmar). Portadas del idioma nuevo sin APIMart: copiar los edNN.py de un clon hecho y traducir sus literales con un diccionario; rutas con barras normales.
- "uploaded" = tiene entregable, pero NO dice idioma de la portada: el 2x1 III-IV heredado seguia con portada italiana. Verificar TODAS las portadas vivas (tambien las no regeneradas) con firecrawl_scrape del /checkout (location del pais, formats images) y bajar las URL del cdn.
- El checkout sirvio la imagen vieja unos minutos pese al ok de confirmar (cache): no dar por fallida la subida, re-escanear.
- Un bono/upsell "faltante" se define contra el original: S/O ITALIA no tiene productos bono (solo imagenes en la landing), asi que clones sin bonos no estan incompletos.

