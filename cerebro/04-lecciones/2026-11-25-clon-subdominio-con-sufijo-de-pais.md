---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Clon: subdominio con sufijo de pais y chequeo previo

## Punto clave
En idiomas hermanos (NO/DA/SV, ES/PT) el nombre traducido coincide y el subdominio choca con otro clon.
El subdominio de todo clon lleva sufijo de pais desde el inicio (ej. -no, -dk) y se chequea libre antes de duplicar.

Accion: antes de impultienda_duplicar_tienda, correr impultienda_listar_tiendas y confirmar que el subdominio no exista.
Ejemplo: clon a Noruega pidio "skjultvisdom", ya tomado por el clon a Dinamarca (otro chat).
