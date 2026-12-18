# Propuesta aprendiz 2026-11-28: copiar postcompra entre tiendas = igualar precio final

Accion: UPDATE (INDEX linea 97, area productos-digitales; misma senal "crear/importar funnel post-compra en otra tienda"). Leccion nueva corta enlazada desde esa linea. Recurrencia: no (1ra vez).

## Senal de deteccion
Copiar ofertas post-compra a otra tienda por panel o con impultienda_modificar_oferta_postcompra; el % mostrado no da el mismo precio.

## Causa raiz
El MCP calcula el % sobre el precio TACHADO, no sobre el precio de tienda, y el boton "Crear upsell/downsell" del panel es un toggle.

## Leccion propuesta: 04-lecciones/2026-11-28-impultienda-copiar-postcompra-igualar-precio-final.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Copiar postcompra entre tiendas: igualar precio final, no el %

## Punto clave
Al copiar un funnel post-compra se iguala el PRECIO FINAL que ve el comprador y los saltos aceptado/rechazado, nunca el % mostrado: el MCP calcula el % sobre el tachado.

## Accion
1. Panel: "Crear upsell/downsell" es toggle React: UN solo element.click() (cdp-page.js por pestana); aparece "ELEGI QUE OFRECER"; click en el producto crea la oferta y abre el editor; Guardar. Doble click la cierra.
2. Usar herramientas/chrome-trabajo/cdp-page.js; playwright connectOverCDP se cuelga. innerHeight=0 = activar pestana con /json/activate/<id>.
3. impultienda_modificar_oferta_postcompra con precio_final = precio del original (el % puede quedar distinto).
4. Ver checkout como visitante: firecrawl location sola sale con IP EE.UU.; sumar ?country=XX y proxy stealth.
Caso: tienda BG 2026-11-28.

## Linea de INDEX (UPDATE: se agrega al final de la linea 97)
‖ [Copias el funnel post-compra a otra tienda] iguala precio_final y saltos, no el %; "Crear upsell" es toggle: 1 click via cdp-page.js. [[2026-11-28-impultienda-copiar-postcompra-igualar-precio-final]]

## Linea de checklist (<=220)
2026-11-28 | clon-tienda, postcompra-constructor | Al copiar postcompra entre tiendas, iguala precio_final y saltos del original, nunca el % mostrado. [[2026-11-28-impultienda-copiar-postcompra-igualar-precio-final]]

## Parche sugerido
clon-tienda, seccion postcompra: agregar el paso 3 de la Accion (precio_final). No se editan agentes desde aca.
