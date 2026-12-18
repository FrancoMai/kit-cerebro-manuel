---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24"
---
# Bumps y upsells: precios distintos, de mayor a menor, en moneda local

## Punto clave
Todo bump pre-compra y todo upsell post-compra lleva un precio DISTINTO y escalonado de mayor a menor en el orden en que se muestra. Un factor por porcentaje no alcanza: con 4-5 items el redondeo repite precios.

Caso: al bajar bumps al 45-55% del principal con escalones 0,45/0,50/0,55, las tiendas con 5 bumps quedaron con 3 bumps iguales a 10,90 y no se reviso la escalera post-compra.

## Accion
1. Antes de fijar: listar todos los items en orden de muestra y asignar un precio por item, estrictamente decreciente.
2. Despues de fijar: leer los precios reales de la tienda, contar repetidos (debe dar 0) y verificar orden decreciente, en bumps y en post-compra.
3. Verificar como visitante del pais (firecrawl location) que vea el precio en su moneda local.
4. Todo prompt que delegue cambios de precio en lote incluye esta exigencia.
