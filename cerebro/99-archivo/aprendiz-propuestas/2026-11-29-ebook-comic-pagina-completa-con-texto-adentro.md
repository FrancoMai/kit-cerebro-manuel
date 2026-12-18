# Propuesta aprendiz 2026-11-29: ebook de comic = pagina de comic completa con texto adentro
Accion: ADD (grep "comic" en INDEX, ebook-constructor y ebook-auditor-previo: 0 matches). Recurrencia: 1ra vez.

## Senal de deteccion
El producto ES un comic/historieta (nombre, promesa o competencia en formato vinetas) y el ebook sale con molde de libro ilustrado (marco, imagen sin texto + cajas HTML).

## Causa raiz
El constructor aplica un unico molde de ebook ilustrado a todo nicho sin chequear si el formato del producto (comic) exige otro molde de pagina.

## Leccion propuesta (04-lecciones/2026-11-29-ebook-comic-pagina-completa-con-texto-adentro.md)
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

## Linea de INDEX (area productos-digitales)
- Producto es comic y el ebook sale con imagen muda + texto HTML -> pagina de comic completa con globos y texto adentro + OCR 100% [[2026-11-29-ebook-comic-pagina-completa-con-texto-adentro]]

## Linea de checklist (ebook-constructor y ebook-auditor-previo)
- 2026-11-29 ebook-constructor/auditor-previo: producto comic = cada pagina = comic completo con globos y texto adentro + OCR 100%; nunca imagen muda + HTML. [[2026-11-29-ebook-comic-pagina-completa-con-texto-adentro]]

## Parche exacto
- ebook-constructor, seccion de checklist aprendido: agregar la linea de arriba. ebook-auditor-previo: BLOQUEAR si producto comic y paginas sin globos/texto en imagen o sin OCR.
- skill ebook-apimart: rama "formato comic" antes de aplicar el molde ilustrado.
