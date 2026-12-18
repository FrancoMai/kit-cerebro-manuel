---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 4
validada: 2026-11-05
moc: moc-productos-digitales
source: "yo, sesion 2026-10-31 (Franco rechazo el ebook por vacio y simple; y luego las imagenes y el libro por mala calidad, sin entender la composicion de la referencia)"
---

# Ebook de oferta: páginas vacías y simples, lejos del libro de referencia

## Punto clave
- Antes de diseñar o generar cualquier página de ebook, abrir el libro de referencia (Downloads/LIBRAZO DE EJEMPLO.pdf; renders en `_staging/libro-referencia-ebook/`) y describir en una línea qué se entendió.


## Qué pasó
Armé un ebook de 4 páginas con fondo crema, texto suelto y ilustraciones chicas en un rincón. Franco lo rechazó: "son muy vacías y simples". Tuve que rehacerlo dos veces. Después generé imágenes de nuggets y páginas del libro sin entender la composición de la referencia; Franco las rechazó como "horribles" y pidió no generar más hasta entender.

## Por qué pasó
No abrí el libro de referencia antes de diseñar ni lo analicé de verdad. Pensé en cumplir la promesa, no en la composición, la densidad y la ilustración que Franco quiere para vender. Además lo interpreté mal: traté la ilustración como imagen suelta a página completa, cuando el libro la pone dentro de una composición armada.

## Cómo evitar
- Antes de diseñar o generar cualquier página de ebook, abrir el libro de referencia (Downloads/LIBRAZO DE EJEMPLO.pdf; renders en `_staging/libro-referencia-ebook/`) y describir en una línea qué se entendió.
- Copiar TODO el sistema de composición del libro: estructura de página, rótulos con línea guía, pasos numerados en círculos, cajas de dato y consejo, tarjetas en fila, pie de página, ilustración dentro de la composición.
- Excepción: paleta, portada y fondo oscuro varían por oferta. Se busca congruencia de colores, tipografías y todo con la oferta, no los colores del libro.
- Si algo del libro no se entiende, preguntar o sugerir a Franco antes de generar. No hacer por hacer.
- Mostrar una página de muestra y esperar su aprobación antes de armar todas.
- AUDITAR LOS PROMPTS ANTES DE GENERAR (2026-11-03): revisar texto en el idioma del mercado, frases naturales, cifras y tiempos que coincidan con los datos reales, y ninguna frase ambigua. Generar primero y corregir después gasta créditos y tokens.
- Un libro o página ya aprobados por Franco NO se regeneran. Los cambios van a las próximas ofertas.
- Corregir una página puntual: `--solo` con un solo slug (0,015 USD, pocos tokens). Antes de lanzar un lote, verificar la carpeta de salida: en 2026-11-03 un lote en segundo plano sobrescribió 11 páginas aprobadas y hubo que restaurarlas desde el PDF.

## Señal de detección
- **Estás por diseñar, regenerar o generar imágenes de páginas de un ebook → detente: abrí el libro de referencia, copiá su composición (no su paleta) y decí en una línea qué entendiste; auditá los prompts (idioma, frases, cifras) antes de correr APIMart; si el libro ya fue aprobado, no lo regeneres.**

Ver [[referencia-estilo-ebook-libro-ejemplo]].

Recurrencia 2 (2026-10-31): mismo dolor dos veces. Recurrencia 3 (2026-11-03): el mismo dolor de generar sin auditar y de regenerar lo aprobado. Por la compuerta de techo (recurrencia 3+), la solución es un hook que frene la generación de APIMart hasta que los prompts estén auditados: propuesta para Franco, no implementada todavía. Promover a regla dura de CLAUDE.md: pendiente confirmación de Franco.

## Recurrencia 2026-11-05 (mismo origen: texto en otro idioma sin auditar)
En los guiones de los anuncios en polaco escribi "startą marchewka" (concordancia incorrecta; el libro dice "Marchewka, starta") y "Wiele kuchni szuka dalej" (antinatural). Nadie lo vio hasta cotejar cada frase contra el libro real de 69 paginas. Regla: todo texto en idioma ajeno que escribo se coteja frase por frase contra la fuente del producto y se pasa por lectura de la fuente antes de generar voz o video; no se confia en mi polaco.

