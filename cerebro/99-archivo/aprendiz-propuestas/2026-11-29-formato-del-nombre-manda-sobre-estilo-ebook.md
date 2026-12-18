# Propuesta aprendiz 2026-11-29: el formato que nombra la oferta manda sobre el estilo del ebook

Accion: ADD (grep "comic|historieta|formato.*nombre" en INDEX, CLAUDE.md, ebook-constructor, ebook-auditor = 0 matches). Recurrencia: 1ra vez.

Senal de deteccion: el nombre o la promesa nombra un formato (comic, coloreo, recetario, agenda) y el ebook sale como infografia realista.
Causa raiz: ebook-constructor y ebook-apimart aplican el estilo por defecto (infografia realista) sin leer el formato que promete el nombre.

## Leccion propuesta: 04-lecciones/2026-11-29-formato-del-nombre-manda-sobre-estilo-ebook.md
---
type: leccion
created: 2026-11-29
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-29"
---
# El formato que nombra la oferta manda sobre el estilo del ebook
## Punto clave
Si el nombre o la promesa nombra un formato, el libro principal ES ese formato real, copiado de la referencia del competidor. Eso manda sobre "infografia realista".
Caso: un libro "en comic" salio como infografia ilustrada y no parecia comic.
## Accion
- Antes de generar, leer nombre/promesa y anotar en estado.md: FORMATO=<x o ninguno>.
- Comic = vinetas con borde, globos de dialogo y cajas de narracion, texto puesto encima de la imagen, mismos personajes en todo el libro. Coloreo = lineas sin color. Recetario = receta por pagina.
- ebook-auditor: FORMATO nombrado y no visible en 5+ paginas = CORREGIR.
- Titulo en otro idioma: a Franco darle siempre la traduccion literal al lado (el traductor del navegador puede confundir).

## Linea de INDEX (productos-digitales)
- Nombre de oferta nombra un formato (comic, coloreo, recetario) -> el libro principal copia ese formato real; manda sobre infografia realista -> [[2026-11-29-formato-del-nombre-manda-sobre-estilo-ebook]]

## Linea de checklist (ebook-constructor, ebook-auditor)
2026-11-29 ebook-constructor/ebook-auditor: si el nombre nombra un formato (comic, coloreo, recetario), libro en ese formato real; manda sobre infografia. [[2026-11-29-formato-del-nombre-manda-sobre-estilo-ebook]]

## Parches (no aplicados)
- ebook-constructor, antes de generar paginas: "Paso: leer nombre/promesa; si nombra formato, el estilo = ese formato real de la referencia del competidor (manda sobre regla de estilo competencia)."
- ebook-auditor, chequeos: "FORMATO del nombre visible en 5+ paginas (comic: vinetas, globos, cajas de narracion, personajes consistentes); si no, CORREGIR."
- skill ebook-apimart, prompt de estilo: anteponer el formato del nombre al estilo por defecto.
- CLAUDE.md, Vigentes ESTILO COMPETENCIA: agregar "(salvo que el nombre nombre un formato: manda ese)".

Nota aparte (NOOP como regla): "Biblia in Benzi Desenate" es rumano correcto; no es error.

## Anexo 2026-11-29: libro rehecho = rehacer todo lo que lo muestra (ADD)
- Senal: se rehace el libro principal de una oferta ya lanzada.
- Causa raiz: el rehacer se trato como tarea del ebook, no de todas las piezas que muestran sus paginas.
- Leccion: en el MISMO pedido se rehacen videos (solo cambian las paginas del libro), anuncios en Meta (regla 65: borrar los viejos) y carrusel/beneficios de la landing, sin esperar a que Franco lo pida. Caso: libro rehecho y anuncios con paginas viejas.
- Checklist (2026-11-29, ebook-constructor/creador-creativos/landing-constructor): Al rehacer el libro principal de una oferta lanzada, rehace en el mismo pedido videos, anuncios Meta (regla 65) y carrusel de la landing con las paginas nuevas.
