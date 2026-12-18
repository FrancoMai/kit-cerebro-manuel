---
type: leccion
created: 2026-11-08
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "sesion 2026-11-08, copia de upsells S/O ITALIA a Impultienda"
---

# Impultienda: postcompra con datos viejos, confirm y item_id

## Punto clave
Cinco trampas tecnicas al armar upsells/downsells en Impultienda. La peor: editar_producto con un id equivocado edita el PRODUCTO PRINCIPAL en silencio (se piso su descripcion y hubo que restaurarla).

## Causa raiz
Se confio en herramientas de lectura cacheadas y en parametros mal nombrados, sin verificar el artefacto real (regla 9).

## Senal de deteccion
Vas a verificar post-compra/plan, borrar una oferta post-compra, fijar descuento, o llamar editar_producto.

## Accion
1. `impultienda_ver_postcompra` e `impultienda_ver_plan` devuelven datos viejos tras cambios hechos en el panel: la verdad es lo que se ve en el panel (leer con Chrome de trabajo).
2. El selector Producto de cada oferta post-compra SI persiste con Guardar (PATCH post_purchase_offers): permite downsell con otro producto.
3. Eliminar oferta usa window.confirm: con playwright sobre CDP sobreescribir `window.confirm=()=>true`; `dialog.accept` falla.
4. El descuento de la oferta es el 3er input number del widget Descuento.
5. `editar_producto` usa `item_id`, NO `producto_id`. Antes de editar: listar productos y confirmar el id del item; despues de editar, releer el principal para comprobar que no cambio.
