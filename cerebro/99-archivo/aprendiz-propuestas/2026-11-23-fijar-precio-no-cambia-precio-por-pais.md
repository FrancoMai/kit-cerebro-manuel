# Propuesta: fijar_precio no toca el precio por pais
- Senal: cambias un precio con impultienda_fijar_precio en una tienda con Markets.
- Causa raiz: el precio fijo por pais (impultienda_precio_por_pais) manda sobre el base y fijar_precio no lo cambia.
- Leccion (04-lecciones/2026-11-23-fijar-precio-no-cambia-precio-por-pais.md):
---
type: leccion
created: 2026-11-23
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-23"
---
# fijar_precio no cambia el precio fijo por pais
## Punto clave
Con Markets, el precio por pais pisa al base: fijar_precio deja el viejo en esos paises.
Accion: impultienda_ver_markets; si hay precio por pais, cambiarlo con impultienda_precio_por_pais y verificar como visitante del pais.
- INDEX: - Cambias un precio en tienda con Markets -> fijar_precio no toca precio_por_pais; cambiar ambos y verificar por pais. [[2026-11-23-fijar-precio-no-cambia-precio-por-pais]]
- Checklist: 2026-11-23 | landing-constructor, clon-tienda | Al cambiar un precio: si hay precio por pais, cambiarlo tambien con precio_por_pais y verificar. [[2026-11-23-fijar-precio-no-cambia-precio-por-pais]]
- Accion: ADD
