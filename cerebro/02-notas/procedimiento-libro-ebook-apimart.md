---
type: nota
created: 2026-11-03
tags: [productos-digitales, ofertas, cerebro-ia]
source: "yo, sesion 2026-11-03 (libro de 69 paginas para la oferta de nuggets PL; Franco pidio auditar antes de generar y no regenerar lo aprobado)"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Procedimiento de libro ebook con APIMart"]
---

# Procedimiento de libro ebook con APIMart

## Punto clave
Un libro de oferta se arma en páginas enteras generadas por APIMart (gpt-image-2), con el texto dentro de la imagen. Antes de gastar saldo, los prompts se auditan (idioma, frases, cifras, tiempos). Un libro aprobado no se regenera: los cambios van a la próxima oferta, y una corrección puntual se hace con la opción de un solo slug del generador.

## Procedimiento
1. Relevar la oferta: promesa de la landing y de la oferta, cantidad de recetas o capítulos, secciones, idioma y mercado. Si la landing promete algo que no existe (por ejemplo "30 recetas"), crear el contenido y avisar antes de generar.
2. Armar el contenido en texto y mostrárselo a Franco si cambia la promesa.
3. Estructura de páginas: portada, índice, cómo usar el libro, divisor por sección, dos páginas por receta (ficha con ingredientes, tiempo y temperatura; pasos con 3 pasos), cierre. Sin páginas de venta: el cliente ya pagó.
4. Auditar los prompts ANTES de generar: texto en el idioma del mercado, frases naturales, cifras y tiempos que coinciden con los datos reales, ninguna frase ambigua. Revisar cada prompt por su texto, no solo el conjunto.
5. Generar en una tanda por vez. Costo: 0,015 USD por página a 2K. Antes de la tanda, decir cuántas páginas son y cuánto cuestan.
6. Verificar la carpeta de salida antes y después del lote. Un lote en segundo plano puede sobrescribir páginas aprobadas: si Franco pide frenar, frenar en ese momento.
7. Revisar el texto en el idioma del mercado página por página, en hojas de 6 páginas por imagen. Corregir solo las páginas con error, de a una.
8. Armar el PDF en orden alfabético de nombres y abrirlo para revisar. Pillow y PyMuPDF alcanzan para armarlo y para restaurar páginas desde el PDF.
9. Entrega: el PDF queda en el banco de trabajo del proyecto. Con el auditor en APROBAR, subir a Drive y cargarlo en Impultienda es AUTOMATICO, sin esperar a Franco (Franco, 2026-11-08, regla 48); solo la compra de prueba pide su OK. Impultienda: listar_tiendas, listar_productos (main), cargar_entregable con store_id e item_id. Subida sin tope de tamaño: rclone (remoto `gdrive:`, cuenta Emprende con Sabiduría). Comando: `rclone copyto <pdf> gdrive:<nombre>.pdf --drive-root-folder-id <id-carpeta>`. Verificar tamaño y MD5 contra el local. Carpeta en lector: share_file con permissionId "anyoneWithLink" y role "reader". Sin compresión ni división del PDF. Enlazar en Impultienda: impultienda_cargar_entregable, tipo "ebook", modo "link", url = https://drive.google.com/file/d/<id>/view (el archivo tiene que estar en lector antes). Ejemplo: Nuggetsy PL, 2026-11-04.

## Decisiones
- 2026-11-03: el libro de nuggets PL quedó aprobado tal cual. Los cambios de texto (por ejemplo "w połowie czasu obróć" en vez de "w połowie obróć") van a las próximas ofertas.
- Costo de referencia del libro de nuggets: 69 páginas, unos 1 USD en APIMart.

## Lecciones relacionadas
- [[2026-10-31-ebook-vacio-no-llega-a-referencia]] (recurrencia 3): auditar prompts antes de generar; un libro aprobado no se regenera.
- [[2026-10-31-generar-ebook-regenera-portada-de-bonos]]: no regenerar lo aprobado sin OK.
- [[referencia-estilo-ebook-libro-ejemplo]]: composición del libro de referencia.
- [[apimart-generacion-de-imagenes]]: procedimiento general de imágenes con APIMart.
