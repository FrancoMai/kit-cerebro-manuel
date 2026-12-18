---
type: leccion
created: 2026-11-11
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
validada: 2026-11-11
---
# PDF por Chrome headless: la fuente web por @import falla en silencio

## Punto clave
- Al maquetar un ebook a PDF con Chrome headless, una fuente cargada por @import o link web no baja a tiempo y el PDF sale con la fuente de respaldo (Segoe UI) sin ningun error.
- Fuente local TTF con @font-face (carpeta ebook/fonts/) y comprobar con pdffonts o similar que la fuente esta incrustada.

## Accion
Que paso: ebook Kuchnia PL salio con Segoe UI en vez de Lora; nadie lo noto hasta una auditoria. Senal: estas por generar un PDF con tipografia propia -> usa @font-face local y verifica las fuentes incrustadas antes de pedir auditor.

Ampliacion (2026-11-11): una fuente VARIABLE sale incrustada como Type3 (pierde el nombre y la seleccion de texto): usa instancias TTF estaticas por peso (fontTools instancer) con @font-face por peso. Para verificar, mide caracteres por fuente en cada span (PyMuPDF get_text dict), no la lista de fuentes del PDF.
