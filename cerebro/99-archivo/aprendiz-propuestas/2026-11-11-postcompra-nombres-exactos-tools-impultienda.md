# Propuesta (aprendiz, 2026-11-11): nombres exactos de tools de postcompra

Punto (1) banner de espera, downsell sin juego, contador 15:00 y scroll verificados en HTML guardado, {timer} descartado: YA cubierto por 04-lecciones/2026-11-11-postcompra-downsell-sin-juego-banner-espera-y-contador-verificado. NOOP.

Punto (2), NUEVO. Linea de checklist propuesta (postcompra-constructor):
- Tools de Impultienda con nombres EXACTOS: guardar_html_postcompra(store_id, oferta_id, html, confirmar, token) y alternar_html_postcompra(store_id, oferta_id, activo, confirmar, token). Usar tienda_id o activar falla. Ante duda, leer el schema de la tool antes de llamar; no adivinar parametros.

APRENDIZAJE: los parametros de un conector se copian del schema, nunca de memoria ni por analogia con otra tool.
