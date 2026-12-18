# Propuesta aprendiz: variante B de postcompra con precio subido y 0% de descuento

Accion: UPDATE (constructor lineas 38/43/55 ya piden -75%). 3 strikes misma causa (11-22, 11-28 2x1, hoy): checklist en constructor y auditor, sin agente nuevo.

Senal de deteccion: vas a probar un precio distinto en la version B de un upsell, downsell o 2x1/3x1.
Causa raiz: para probar precio se edito el precio del PRODUCTO, no la oferta, y el descuento de la oferta quedo en 0%, que hace que el HTML esconda tachado y %.

## Leccion propuesta (04-lecciones/2026-11-28-postcompra-variante-b-precio-por-oferta-no-por-producto.md)
---
type: leccion
created: 2026-11-28
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# Variante B de postcompra: el precio se prueba en la oferta, nunca subiendo el producto
## Punto clave
Subir el precio del producto de la B dejo la oferta con 0% de descuento: el HTML oculta tachado y % y el cliente no ve el -75%.
Via medida: producto B = precio final x4 sin precio_original; precio fijo por mercado = final x4; descuento 75% en su oferta_id (2x1/3x1: x2 o x3 y su %).
## Accion
1. Antes de tocar un producto: ver_postcompra para saber si lo usa la A. Si lo usa, crear producto propio para la B.
2. cambiar_producto_oferta_postcompra cambia TODAS las ofertas de ese producto (A incluida): el cambio de la B va por el panel.
3. Producto B creado de cero no trae entregable: cargar el de la A.
4. Verificar con ver_postcompra en A y B: % != 0, tachado visible y precio final correcto. Vale para upsells, downsells y paquetes.
Ejemplo: tests A/B del 2026-11-28 (U1, U2, downsells y 3x1).

## Linea de INDEX
- **Estas por probar precio en la B de un postcompra** → producto=final x4 sin precio_original, 75% por oferta_id; ver_postcompra (% != 0). [[2026-11-28-postcompra-variante-b-precio-por-oferta-no-por-producto]]

## Checklist (parches, sin editar)
- postcompra-constructor, seccion de reglas (junto a linea 43), agregar:
  - (2026-11-28) Precio B: producto=final x4 sin precio_original, 75% por oferta_id; ver_postcompra si A usa el producto; B nuevo: entregable de A. [[2026-11-28-postcompra-variante-b-precio-por-oferta-no-por-producto]]
- postcompra-auditor, chequeo 7, agregar:
  - (2026-11-28) Toda oferta A y B (upsell, downsell, 2x1/3x1) con descuento 0% o sin tachado visible = CORREGIR; B sin entregable = CORREGIR. [[2026-11-28-postcompra-variante-b-precio-por-oferta-no-por-producto]]
- Robot Cerebro-Upsells-AB: mismo paso al armar la B (aplicar en su script/prompt).
