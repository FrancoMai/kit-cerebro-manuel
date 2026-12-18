# Propuesta 2026-11-12: imagen de bono/upsell/bump en la landing = portada real del producto, verificada por artefacto

Accion: ADD leccion nueva + UPDATE linea 34 del INDEX (bloque landing) + ADD linea de checklist. Recurrencia: 2da vez de "landing dada por lista sin cruzar imagen contra producto" (1ra: 2026-11-09 imagenes por bloque contadas pero no comparadas). Si ocurre una 3ra: ya hay causa raiz + checklist; no agente nuevo.

## Senal de deteccion
Vas a decir "landing lista/congruente" o vas a cambiar/regenerar una portada de bono, upsell o bump. O la landing muestra fotos de contexto en la seccion de bonos.

## Causa raiz (una frase)
Los auditores contaron y leyeron (texto, precios, img por bloque) pero nadie cruzo, imagen por imagen, la URL/hash que usa la landing contra la portada real cargada en el producto de Impultienda; y al cambiar una portada no se actualizo la landing.

## Leccion (para 04-lecciones/2026-11-12-imagen-de-bono-en-landing-es-la-portada-del-producto.md)
---
type: leccion
created: 2026-11-12
tags: [ofertas, productos-digitales]
status: activa
moc: pendiente
---
# Imagen de bono en la landing = portada del producto
## Punto clave
Toda imagen que representa un bono, upsell o bump en la landing es LA portada actual de ese producto en Impultienda (tapa de libro, regla 55), no una foto de contexto. "Congruente" se prueba por artefacto, no por lectura de texto. Caso: 3 bonos con fotos de comida en vez de sus portadas; se dio "listo" y Franco lo detecto.
## Accion
1. Antes de "lista": por cada producto bono/upsell/bump, `impultienda_ver_producto` -> URL de portada; extraer los `<img>` de su bloque en el HTML guardado; comparar URL y, si difiere, sha256 de ambos archivos. Tabla producto | URL producto | URL landing | sha | OK. Una fila distinta = BLOQUEA.
2. Siempre que se cambie o regenere una portada (con OK de Franco, intocables): re-subir en landing en el mismo paso y repetir la tabla. Orden: portada -> producto -> landing -> tabla.
3. landing-auditor y congruencia-auditor adjuntan la tabla; sin tabla = NO PASA. Fotos de contexto solo si ademas esta la portada del producto.
4. Si Franco dice que hay correcciones pendientes: listarlas todas y marcar cada una con evidencia antes de responder "listo".

## Linea de INDEX (agregar al bloque de la linea 34, al final)
‖ [Estás por decir "landing lista/congruente" o por cambiar una portada de bono, upsell o bump] cruzá imagen por imagen la URL/sha del `<img>` de cada bono/upsell/bump contra la portada del producto en Impultienda; distinta = BLOQUEA; cambiar una portada obliga a actualizar la landing. [[2026-11-12-imagen-de-bono-en-landing-es-la-portada-del-producto]]

## Linea de checklist (<=220 car.)
- 2026-11-12 | landing-auditor / congruencia-auditor / orquestador | Imagen de todo bono, upsell o bump en la landing = portada actual del producto en Impultienda (URL/sha igual, tabla adjunta); portada cambiada = landing actualizada. [[2026-11-12-imagen-de-bono-en-landing-es-la-portada-del-producto]]

## Parches exactos (los aplica el orquestador, no el aprendiz)
- landing-auditor, seccion compuertas, agregar compuerta: "Imagenes de bonos/upsells/bumps: tabla producto|URL producto|URL landing|sha; cualquier fila distinta = BLOQUEA".
- congruencia-auditor (corre via general-purpose): sumar paso "cruce de imagenes landing vs producto en Impultienda" con la misma tabla, antes de PASA.
- lanzar-oferta / orquestador, paso de cierre de landing: no decir "lista" sin la tabla; tras cualquier cambio de portada, re-correrla.
- landing-constructor: al armar el bloque de bonos usar la URL de portada leida del producto, nunca generar/elegir foto propia.

## Registro de pruebas Meta
No aplica (no es prueba de Meta).
