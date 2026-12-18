# Propuesta aprendiz: libros IA de Impultienda salen sin collage

Accion: UPDATE (regla existe en CLAUDE.md, ebook-constructor l.48 y procedimiento-producto-principal-apimart-bonos-impultienda l.23-24; falta la via y la verificacion). Recurrencia: 1ra vez de esta causa.

Senal: vas a generar un libro con Impultienda (bump, upsell, downsell, bono, clon) y el conector impultienda_generar_ebook no trae parametro de estilo.
Causa raiz: la regla "collage" se escribio como "si Impultienda pregunta", pero el conector nunca pregunta, asi que nadie eligio estilo ni lo verifico antes del lote.

## Leccion propuesta: 04-lecciones/2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero.md
---
type: leccion
created: 2026-11-26
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-26"
---
# Libros IA de Impultienda: collage por panel y verificar el primero

## Punto clave
impultienda_generar_ebook no deja elegir estilo y sale el de defecto. Todo libro IA va por el panel (turnos.py) eligiendo "Collage".
Se genera UNO, se mira en miniatura que sea collage y recien ahi el resto.

## Accion
1. Prohibido impultienda_generar_ebook mientras no tenga parametro de estilo.
2. Panel > producto > generar ebook > estilo "Collage"; generar 1.
3. Miniatura de 2-3 paginas: collage = sigue; no = corregir antes del lote.
4. Despues de generar: reponer portada (leccion 2026-11-14-generar-ebook-pisa-portada-del-producto).
Caso: 13 libros (5+4+4) de una oferta RO salieron en estilo de defecto; Franco los dejo asi.

## Linea de INDEX (productos-digitales)
- Vas a generar libro IA en Impultienda -> por panel con estilo Collage, nunca impultienda_generar_ebook; verificar el 1ro antes del lote [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

## Linea de checklist (CLAUDE.md, ESTILO DE EBOOK, UPDATE en el mismo lugar)
- 2026-11-26 | constructores y clon-tienda | Genera libros IA por el panel con Collage; verifica el 1ro antes del lote [[2026-11-26-ebook-impultienda-collage-por-panel-y-verificar-el-primero]]

## Parches (no aplicados)
- CLAUDE.md, Vigentes, linea "ESTILO DE EBOOK": agregar "El conector no tiene estilo: se genera por el panel (turnos.py) eligiendo Collage y se verifica el primero antes del resto."
- ebook-constructor.md l.48: reemplazar "si Impultienda pregunta el estilo" por "el conector no deja elegir estilo: generar por el panel eligiendo Collage; verificar el 1ro en miniatura antes del lote".
- landing-constructor, postcompra-constructor, clon-tienda: en el paso donde generan libros de bumps/upsells/downsells/bonos, la misma linea.
- skills lanzar-oferta, clonar-oferta, modelar-oferta: en el paso de libros IA, la misma linea.
- procedimiento-producto-principal-apimart-bonos-impultienda l.24: borrar "si la pregunta aparece"; dejar panel como via unica + verificar el primero.
