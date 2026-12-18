# Propuesta aprendiz: imagen de oferta y portadas de bonos se auditan por CONTENIDO, no por conteo
Accion: UPDATE (leccion 2026-11-19-promesa-concreta-landing-carrusel-portada-sin-fondo-celular + landing-auditor 6a + portada-auditor). Recurrencia: 3ra vez de portada de bono mal (2026-10-31 regenera portada de bonos, 2026-11-14 generar ebook pisa portada, hoy pagina interior como portada) = checklist dentro de los agentes, no agente nuevo.

## Senal de deteccion
Armas o auditas la imagen del bloque 3 (oferta), la de bonos (bloque 8) o portadas de bonos hechas desde un libro collage de Impultienda.

## Causa raiz
landing-auditor 6a solo CUENTA imagenes por seccion y portada-auditor no compara la portada del bono contra las paginas interiores, asi que una imagen que no muestra la oferta o una pagina interior pasa como portada.

## Leccion (agregar a la existente)
---
type: leccion
created: 2026-11-29
tags: [ofertas, productos-digitales]
status: activa
moc: moc-productos-digitales
---
## Punto clave
La imagen de oferta (bloque 3) y la de bonos (bloque 8) muestran la oferta REAL: libro principal + cada bono como libro con tapa, SIN fondo, composicion estetica y el descuento (-75%) visible. La portada de cada bono es una tapa de libro (regla 55), nunca una pagina interior recortada.
Accion: el constructor arma esas imagenes desde las portadas finales (no desde paginas); el auditor abre la miniatura y verifica: estan todos los libros, sin fondo, descuento legible; y que ninguna portada de bono coincida con una pagina del ebook. Contar imagenes no alcanza.
Ejemplo: landing lanzada 2026-11-29, Franco corrigio bloque 3, bloque 8 y portadas de bonos.

## Linea de INDEX (UPDATE de la linea 115, agregar al final antes del wikilink)
; imagen de oferta y de bonos = principal + bonos como libros sin fondo con -75% visible; portada de bono = tapa, nunca pagina interior.

## Linea de checklist (landing-auditor 6a y portada-auditor)
2026-11-29 landing-auditor/portada-auditor: imagen de oferta y de bonos = principal + bonos como libros, sin fondo, -75% visible; portada de bono que parece pagina interior = REHACER.

## Parches exactos
- landing-auditor, item 6a (linea 24): agregar "Ademas abrir la miniatura de bloque 3 y bloque 8: deben verse principal + bonos como libros con tapa, sin fondo, -75% visible; si no = BLOQUEAR."
- portada-auditor, linea 30: agregar "Portada de bono: comparar contra 3 paginas interiores del ebook; si se parece a una pagina (texto corrido, cajas de contenido) y no a una tapa = REHACER."
- landing-constructor, seccion imagenes de bloques 3 y 8: "Componer desde las portadas finales en PNG sin fondo + etiqueta del descuento; nunca desde paginas."
- skill lanzar-oferta, paso 'Portadas extra' (collage): "La portada del bono se genera como tapa (APIMart, regla 55), no se toma una pagina del libro collage."
