---
type: leccion
created: 2026-11-08
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "correccion de Franco, 2026-11-08, funnel post-compra S/O ITALIA"
---

# Impultienda: post-compra en tienda de otro idioma, revisar todos los widgets y ramas

## Punto clave
Un funnel post-compra copiado de Shopify a una tienda italiana quedo con textos en espanol, ramas vacias, una oferta duplicada y descuentos "Sin descuento". El conector solo ve titulo/precio: lo demas hay que revisarlo en el panel.

## Causa raiz
Se dio por bueno el armado con ver_postcompra (solo titulo/precio) sin revisar los widgets de cada oferta en el panel (regla 9: proxy en vez de artefacto).

## Senal de deteccion
Vas a crear o importar un funnel post-compra (agregar_oferta_postcompra, copia de Shopify) en una tienda cuyo idioma no es espanol.

## Accion
1. Tras crear/importar, abrir en el panel CADA oferta y revisar TODOS los widgets: Texto, Timer, Botones, Badge, Descuento. Traducir lo que quede por defecto ("¡ESPERA! TU PEDIDO NO ESTA COMPLETO", "Oferta Reservada Solo Por", "Pagar ahora", "No, gracias").
2. Descuento: en ofertas nuevas del panel elegir "Precio de tienda"; si no, compara contra el precio original (45 en vez de 7,99). Verificar el precio en la vista previa.
3. Completar SIEMPRE las ramas aceptado/rechazado con "Conectar a una existente"; nunca conectar hacia atras (ciclos). Lo ultimo del funnel queda como final.
4. Selectores del panel: nunca getByText corto con .last(); crea ofertas duplicadas. Ubicar por texto completo/indice y contar ofertas antes y despues.
5. Textos fijos (Pedido #, Ya pagaste tu pedido, Subtotal, Ahorras 17%) salen en espanol en la vista previa del panel; el panel dice traducirlos, NO verificado en pagina real de comprador: comprobarlo en un checkout real con IP del pais.

Relacionada: [[2026-11-08-impultienda-panel-postcompra-datos-viejos-confirm-item-id]]
