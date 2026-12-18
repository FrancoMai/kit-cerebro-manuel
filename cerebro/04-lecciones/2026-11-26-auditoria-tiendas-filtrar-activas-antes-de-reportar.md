---
type: leccion
created: 2026-11-26
tags: [productos-digitales]
status: activa
moc: "[[moc-productos-digitales]]"
---
# Auditoria de tiendas: primero las que venden, despues el resto

## Punto clave
Una auditoria de tiendas o productos empieza filtrando por tiendas con ventas recientes o campana activa. Lo inactivo va aparte como "sin urgencia". Un hallazgo en una tienda que ya no vende no es urgente.

## Que paso
Se marcaron 40 productos "sin archivo" de 5 tiendas que ya no vendian; Franco aclaro que no importaban. Tambien se tomaron como error titulos repetidos con distinto precio en post-compra, que eran versiones A/B intencionales. Se reporto 'Drive solo tiene I y II' (correcto para el principal) sin revisar si los upsells y bonos tenian su propio contenido; 'falta' se dijo desde el listado, sin abrir el producto.

## Accion
1. Antes de listar hallazgos: impultienda_campanas_utm o luca_bot para saber que tiendas venden o tienen campana activa. Solo esas son urgentes; las inactivas van en un bloque aparte.
2. Antes de reportar "duplicados" en post-compra: impultienda_ver_postcompra. Si dice "version B del test A/B", es intencional.
3. PDF no verificable por conector (estado_generacion solo da tiene_entregable): decirlo en una linea.
4. Veredicto en bloques principal / bumps / upsells / bonos: cada uno se compara con SU promesa, nunca con el principal; un upsell con el contenido del principal es hallazgo.
5. 'Falta' solo tras abrir el artefacto del producto (tiene_entregable, Drive); si no se puede verificar, decirlo. Explicar la causa real en palabras simples antes de pedir decision.
