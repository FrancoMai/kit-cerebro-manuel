# Propuesta aprendiz 2026-11-28: AOV, bumps y post-compra medidos por ingreso

## Senal de deteccion
Vas a analizar, comparar o testear bumps/upsells/downsells (robot A/B, chat AOV, "X gana en post-compra").

## Causa raiz (una frase)
Se optimizo y comparo con un proxy (tasa de aceptacion, "no tocar bumps para aislar") en vez del dato que Impultienda ya separa: ingreso por comprador de bump y de post-compra por separado.

## Leccion propuesta (ADD) 04-lecciones/2026-11-28-aov-bumps-y-postcompra-se-miden-por-ingreso-por-comprador.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28"
---
# AOV: bumps y post-compra a la vez, medidos por ingreso por comprador
## Punto clave
Impultienda separa venta de bump y de post-compra: se optimizan los dos a la vez, nunca se congela uno "para aislar".
Se compara por ingreso por comprador (facturado/compradores), no por % de aceptacion.
Nunca precio estatico: siempre hay una B que busca subir el AOV.
## Caso (ejemplo)
"India gana en post-compra" por 31% de aceptacion, pero facturo 21 USD/30d vs Japon 158 USD. U1 a 47 perdio en un mercado: se probo un intermedio (27), no se volvio al barato.
## Accion
1. Antes de afirmar que un mercado o una version gana: facturado/compradores de ese tramo (bump o post-compra), mismo periodo.
2. B que gana en una tienda = B en las demas de la misma oferta.
3. B que pierde = otra palanca o precio intermedio, nunca retroceder al precio viejo.
4. Lote de HTML post-compra a muchas tiendas = 3+ agentes desde el inicio (cada subida manda la pagina 2 veces).

## Linea de INDEX
- [productos-digitales] Testeas bumps/post-compra -> ingreso por comprador, no % aceptacion; ambos a la vez; siempre una B; lote HTML 3+ agentes. [[2026-11-28-aov-bumps-y-postcompra-se-miden-por-ingreso-por-comprador]]

## Linea de checklist (agente afectado: orquestador lanzar-oferta/AOV y robot Cerebro-Upsells-AB)
- 2026-11-28 | upsells-ab / orquestador | Compara bumps y post-compra por ingreso por comprador, optimiza ambos a la vez, nunca precio sin B. [[2026-11-28-aov-bumps-y-postcompra-se-miden-por-ingreso-por-comprador]]

## Parche
- upsells-ab-diario.ps1 y 02-notas/registro-ab-postcompra.md: YA aplicados (lineas 230 y 247 de la nota). NOOP ahi.
- postcompra-constructor, seccion de lotes: agregar "Lote a mas de ~5 tiendas: repartir en 3+ agentes desde el inicio."

## Accion: ADD (leccion + INDEX + checklist). Recurrencia: no (1ra vez).
