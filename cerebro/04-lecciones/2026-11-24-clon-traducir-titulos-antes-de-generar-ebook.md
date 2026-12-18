---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: validada
moc: pendiente
source: "aprendiz 2026-11-24-clon-traducir-titulos-antes-de-generar-libros-y-workers-paralelos.md"
---
# Clon: traducir nombre y descripcion antes de generar_ebook

## Senal
Clon a otro idioma; tienda recien duplicada con productos aun en el idioma de origen y vas a lanzar generar_ebook.

## Causa raiz
generar_ebook arma el libro con el nombre y la descripcion del producto tal como estan; si siguen en el idioma de origen, el libro sale en ese idioma y hay que regenerar (cola de horas y portadas pisadas).

## Regla
Orden: 1) duplicar_tienda (probar primero; crear_tienda solo si da error de espacio), 2) editar_producto con nombre y descripcion traducidos en TODOS los productos (principal, bumps, upsells, downsells), 3) recien ahi generar_ebook, 4) portadas una sola vez. Verificar por artefacto (listar_productos) que ningun nombre quede en el idioma de origen antes del paso 3.

## Punto clave
generar_ebook copia el idioma del nombre y la descripcion del producto. En un clon, traducir ambos ANTES de generar; si no, el libro sale en el idioma original. Agregar el paso a clonar-oferta (orden L106).
