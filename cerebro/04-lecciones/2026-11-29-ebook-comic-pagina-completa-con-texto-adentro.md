---
type: leccion
created: 2026-11-29
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-29"
---
# Si el producto es un comic, la pagina se genera como pagina de comic completa
## Punto clave
Un comic con imagen muda + texto en HTML parece libro ilustrado y Franco lo rechaza. La pagina entera (vinetas, globos, narracion) sale de la IA con el texto adentro, y se verifica por OCR.
## Caso
Biblia en Comic RO: molde ilustrado (marco ornamentado, comic 2x2 SIN texto + leyendas HTML) -> "no se ve como un comic real, rehacelo 100% comic".
## Accion
- Pagina vertical 2:3, 2k, gpt-image-2: 4 vinetas con borde negro, globos y caja de narracion en el idioma del mercado DENTRO de la imagen, texto corto en mayusculas. Sin marco ni cajas HTML.
- Chequeo OCR (Gemini) de cada pagina contra el guion: 100% legible o se regenera.
- Costo medido 0,015 USD/pagina. Ejemplo de herramienta: v3_tools.py (gen paralelo + ocr) del staging de la oferta; destilarla a ~/herramientas si se repite.
- Referencia de competencia en archive.org: bajar paginas sueltas por /download/<item>/page/nX.jpg, no el PDF entero.
