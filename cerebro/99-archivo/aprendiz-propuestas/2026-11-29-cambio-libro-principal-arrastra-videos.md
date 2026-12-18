# Propuesta aprendiz 2026-11-29: cambio de libro principal arrastra videos y anuncios

Accion: ADD (leccion) + UPDATE (linea de INDEX existente "Estas por dar por aprobado un video re-renderizado").
Senal: se rehace/reemplaza el ebook principal de una oferta y los videos o anuncios ya hechos muestran paginas del libro anterior.
Causa raiz: el cambio del libro principal se trato como tarea aislada; nadie es dueno de propagarlo a videos, anuncios y carrusel, y se dejo "a decision de Franco".
Recurrencia: 1ra vez de esta causa.

## Leccion propuesta: 04-lecciones/2026-11-29-cambiar-libro-principal-rehace-videos-y-anuncios.md
---
type: leccion
created: 2026-11-29
tags: [productos-digitales, meta-ads]
status: activa
moc: moc-productos-digitales
---
# Cambiar el libro principal rehace videos y anuncios en el mismo paso
## Punto clave
Si cambia el libro principal, todo lo que muestra sus paginas (videos, anuncios, carrusel y beneficios de la landing) se rehace en el mismo paso, sin preguntar. Al re-renderizar se reauditan planos >7 s aunque el original estuviera aprobado.
## Caso
Oferta comic RO: ebook v3 rehecho y landing actualizada, pero los 3 videos quedaron con paginas viejas "a decision de Franco". Franco lo corrigio. Re-render (solo paginas, mismo audio): video-auditor encontro una pagina de 8,8 s heredada del aprobado; se partio en 2 paginas distintas y se reemplazaron los anuncios (regla 65).
## Accion
1. Al cerrar un libro principal nuevo: listar videos, anuncios vivos, carrusel y beneficios que usan paginas y rehacerlos todos.
2. Re-render con paginas nuevas, mismo audio; video-auditor completo (regla 61: paginas 2-7 s).
3. Reemplazar anuncios en Meta y borrar los viejos (regla 65). Nunca dejarlo como pendiente de Franco (regla 67).

## Linea de INDEX (area productos-digitales)
- **[Cambiaste o rehiciste el libro principal de una oferta]** en el mismo paso rehace videos, anuncios, carrusel y beneficios con las paginas nuevas, sin preguntar. [[2026-11-29-cambiar-libro-principal-rehace-videos-y-anuncios]]

## UPDATE linea existente de INDEX (re-render), agregar al final
"; revisa de nuevo cada plano (paginas 2-7 s): lo heredado del aprobado no queda exento."

## Linea de checklist (ebook-constructor y lanzar-oferta)
2026-11-29 | ebook-constructor, orquestador | Si cambia el libro principal, rehace en el mismo paso videos, anuncios y carrusel con las paginas nuevas y reaudita planos >7 s. [[2026-11-29-cambiar-libro-principal-rehace-videos-y-anuncios]]

## Parche (no aplicado)
- agente ebook-constructor, seccion de cierre/entrega: agregar "Si reemplaza un libro principal ya usado en videos o landing: devolver al orquestador la lista de videos, anuncios y carrusel a rehacer; prohibido dejarlo a decision de Franco."
- skill lanzar-oferta, paso de cambios posteriores: "libro principal nuevo => creador-creativos re-render + video-auditor + meta-armador reemplazo (regla 65) en el mismo turno."
