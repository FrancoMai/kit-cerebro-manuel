---
type: leccion
created: 2026-11-12
tags: [ofertas, cerebro-ia]
status: activa
moc: moc-productos-digitales
validada: 2026-11-12
---
# Landing: se edita el HTML de Impultienda (~7 KB), nunca el archivo local renderizado (54 KB)

## Punto clave
- El HTML editable real de una landing en Impultienda es chico (`impultienda_leer_html`, ~7 KB). El `landing.html` local de 54 KB es la pagina RENDERIZADA con scripts de plataforma.
- Tres constructores cayeron por "Autocompact thrashing" al cargar el renderizado; se reporto como "problema de contexto" en vez de partir la tarea.
- Correcto: `leer_html` (chico) + `guardar_html` con `reemplazos`, o un HTML propio chico (8-10 KB) publicado con `guardar_html` (vista previa, luego `confirmar` con token).
- Un prompt de orquestador no agrega bloques a la estructura fija (regla 56); "arreglada" solo tras re-auditar PASA y mirar el movil (390 px) completo.

## Senal
Vas a abrir o editar un landing.html local grande, o un constructor cae por contexto.
