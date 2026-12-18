# Propuesta aprendiz: bono de landing con foto generica en vez de portada-libro

Accion: UPDATE (no ADD). Ya existen: "1 por bono" (checklist 2026-11-09, INDEX linea 36), "Bonos con portada de libro real" (checklist-landing-terminado punto 8), "bonos apilados en movil (imagen ~85%)" (checklist 2026-11-19). Falta: que el auditor verifique QUE imagen es (no solo que haya una) y su tamano.

Senal: landing con seccion de bonos cuyas imagenes son fotos (taza, oficina, cuaderno) o miniaturas chicas.
Causa raiz: el landing-auditor cuenta `img` por bono pero no abre la imagen; contar no prueba que sea una tapa de libro (regla 9: proxy en vez de artefacto).

## Leccion propuesta (04-lecciones/2026-11-19-bonos-landing-foto-generica-en-vez-de-portada.md)
---
type: leccion
created: 2026-11-19
tags: [ofertas, productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Bono de landing con foto generica en vez de portada de libro
## Punto clave
Cada bono de la landing se muestra con SU portada-libro (mockup APIMart, regla 55), grande (~60-85% del ancho en 390px). Una foto suelta o una miniatura chica = CORREGIR. El auditor abre la miniatura de cada imagen de bono; contar `img` no alcanza.
Accion: constructor usa la URL de la portada del producto bono en Impultienda; auditor corre miniatura.py sobre cada imagen de bono y la compara con la portada del producto.
Ejemplo: landing IT 2026-11-19, bonos con taza de te, oficina y diario, chicos; el auditor aprobo.

## Linea de INDEX (anexar a la entrada de landing, linea 36)
‖ [Estas por aprobar la seccion de bonos] abri la miniatura de cada imagen de bono: tapa de libro del producto, ~60-85% ancho movil; foto generica o chica = CORREGIR. [[2026-11-19-bonos-landing-foto-generica-en-vez-de-portada]]

## Linea de checklist (UPDATE de la linea 2026-11-19 landing-constructor/landing-auditor, agregar al final)
2026-11-19 | landing-constructor, landing-auditor | Imagen de cada bono = portada-libro del producto (APIMart), ~60-85% ancho movil; el auditor abre su miniatura: foto generica o chica = CORREGIR. [[2026-11-19-bonos-landing-foto-generica-en-vez-de-portada]]

## Parche
- landing-auditor, seccion de chequeos de bonos: agregar "abrir miniatura de cada imagen de bono y confirmar que es la portada-libro del producto bono y ocupa >=60% del ancho a 390px; si no, CORREGIR".
- landing-constructor, bloque 8 Bonos: "src = portada del producto bono en Impultienda; nunca foto ilustrativa".

Recurrencia: 2da vez en imagenes de bonos (2026-11-09 faltaban, hoy incorrectas). Sin 3 strikes aun.
