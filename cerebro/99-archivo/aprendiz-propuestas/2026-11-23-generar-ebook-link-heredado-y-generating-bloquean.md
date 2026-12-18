# Propuesta: generar_ebook bloqueado por link heredado y ebook en "generating" (ADD) + orden de portadas (UPDATE)

Senal: clonas o duplicas una tienda y vas a usar impultienda_generar_ebook; o un producto queda en "generating" y editar_producto imagen falla.
Causa raiz: se trato generar_ebook como llamada inocua; no se reviso el entregable heredado ni el estado del ebook antes de llamar.
Accion: ADD (bloqueo nuevo, no esta en INDEX) + UPDATE de [[2026-11-14-generar-ebook-pisa-portada-del-producto]] (orden de portadas).

## Leccion nueva (04-lecciones/2026-11-23-generar-ebook-bloqueado-link-y-generating.md)
---
type: leccion
created: 2026-11-23
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
validada: 2026-11-23
source: "yo, sesion 2026-11-23 (clon de tienda, caso CZ)"
---
# generar_ebook bloqueado por link heredado y ebook en generating

## Punto clave
- Antes de generar un ebook, mira el entregable: si trae un link externo heredado, sacalo en el panel. El conector no puede vaciarlo y generar_ebook se niega.
- Un ebook trabado en "generating" sin job ni entregable bloquea editar_producto imagen: no toques esa imagen; destraba el ebook en el panel antes.
- Portadas al final: genera TODOS los libros primero y sube cada portada una sola vez despues. La generacion pisa la imagen.

## Senal de deteccion
- Vas a generar un ebook en un producto con entregable link heredado, o editar la imagen de un producto con ebook en "generating".

## Caso
Tienda clonada 2026-11-23: dos ebooks 2x1 III-IV quedaron en "generating" sin job ni entregable y no dejaban editar la imagen.

## Accion
1. Listar entregables del producto; si hay link externo, sacarlo en el panel y verificar que quedo vacio.
2. Ebook en "generating" sin job: no tocar su imagen; destrabarlo en el panel (Claude, por Chrome de trabajo; si no puede, paso exacto a Franco).
3. Orden fijo: todos los generar_ebook, despues portadas una sola vez, y comparar viva vs original.

## Checklist (linea)
2026-11-23 | clon-tienda, ebook-constructor | Antes de generar_ebook: sacar link heredado en el panel; no tocar imagen de ebook "generating"; portadas al final.

## Linea INDEX (nueva)
- **Vas a generar un ebook en producto clonado o con link** → sacá el link en el panel; ebook "generating" = no tocar imagen; portadas al final. [[2026-11-23-generar-ebook-bloqueado-link-y-generating]]

## Ajuste a la leccion existente (UPDATE de 2026-11-14-generar-ebook-pisa-portada-del-producto)
Cambiar "volver a subir la portada despues de cada generar" por: "generar TODOS los libros primero; despues subir UNA vez las portadas y comparar viva vs original (miniatura.py --par)". Franco fijo este orden el 2026-11-23. La propuesta 2026-11-23-clon-portada-viva-vs-original-tras-generar-ebook pide lo contrario (re-subir despues de cada generar): el auditor debe descartarla o reescribirla con este orden.

## Parche exacto
- Skill clonar-oferta, SKILL.md, linea 91 (paso 3, ORDEN): agregar "antes de generar, sacar en el panel el entregable link heredado; ebook en 'generating' no se toca". La linea 83 ya trae el orden de portadas: no cambiar.
- Agente ebook-constructor (.claude/agents/ebook-constructor.md), linea 46: agregar la linea de checklist como paso previo a impultienda_generar_ebook.

## Recurrencia
generar_ebook pisa la portada: 3ra vez (2026-11-14, clon Grecia 2026-11-23, S/O IT y PT 2026-11-23). Son 3 strikes: causa raiz + checklist dentro de clon-tienda y ebook-constructor, no agente nuevo. Los bloqueos por link y "generating" son causa nueva (1ra vez).
