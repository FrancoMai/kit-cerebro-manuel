---
type: nota
created: 2026-12-15
tags: [cerebro-ia]
status: activa
moc: pendiente
---
# Detalle de la ficha anuncios-meta: aprendizajes movidos por tope 8 KB

## Punto clave
Aprendizajes automaticos mas viejos de [[ficha-regla-anuncios-meta]], movidos (no borrados) por el tope de 8 KB. Siguen vigentes salvo que la ficha diga otra cosa.

## Lineas
- 2026-12-12 Vigia/apelaciones: antes de apelar un rechazo, releer effective_status por Graph API y sacar del pedido los DELETED/ARCHIVED; la web (Claude in Chrome, regla SEGURIDAD META) solo para los que siguen rechazados. [[2026-12-11-vigia-no-apelar-anuncios-deleted]]
- 2026-12-13 Anuncios nunca se crean ni rehacen entre 00:00 y 00:30 AR (Graph code 17 por saturacion): programar 00:35; tras code 17 o timeout en un create, esperar enfriamiento, listar por nombre y crear solo lo faltante. [[2026-12-13-rehacer-vigia-no-00-a-0030]]
- 2026-12-14 Antes de reportar una oferta+pais de un plan (relanzar, renovar, escalar) como pendiente o faltante, listar por API en las 3 cuentas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O; Franco 2026-12-18) (y el historial de CP CEREBRO/CP2) si la campana ya existe. [[2026-12-11-cruzar-plan-contra-lanzado-antes-de-marcar-faltante]]
- 2026-12-15 meta-vigia y vigia-rechazos: marcar un anuncio como apelado SOLO tras ver 'En revision' en Meta; interstitial o timeout de Chrome = bloqueo (no cuenta como la unica apelacion): cerrar pestana y reintentar la proxima vuelta de 15 min. [[2026-12-10-meta-apelacion-trabada-no-cuenta-como-apelada]]
