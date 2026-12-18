---
type: leccion
created: 2026-11-21
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
---
# Landing: toda imagen de bloque con margin auto

## Punto clave
En Impultienda las img son display:block; text-align:center no las centra. Toda img de bloque con width<100%
lleva display:block;margin-left:auto;margin-right:auto. Ejemplo: portada del bloque .offer corrida a la izquierda (2026-11-21).

## Accion
- Constructor: escribir la regla en cada img de hero, oferta/presentacion y bonos.
- Auditor: grep del CSS; img con width<100% sin margin auto = CORREGIR; mirar centrado en celular y PC.
- Arreglo en vivo: guardar_html con reemplazos y verificar con curl.
