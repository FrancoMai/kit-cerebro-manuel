---
type: leccion
created: 2026-11-24
tags: [productos-digitales, cerebro-ia]
status: activo
moc: moc-productos-digitales
---
# Verificar inyeccion de un tag: HTML real, sin cache
## Punto clave
Tras configurar un script (analitica, pixel) la primera lectura suele ser cache vieja. Un negativo sin cache-bust no prueba nada.
## Accion
1. Pedir la pagina con parametro unico (?nc=<timestamp>) y curl al HTML crudo; buscar el id/dominio del script (grep).
2. Negativo solo vale si el HTML crudo fresco no lo trae, en landing y checkout por separado.
3. Positivo: anotar url, parametro y la linea encontrada en la evidencia.
4. Recien con negativo fresco reconfigurar; no reintentar lo mismo (regla 54).
Caso: Clarity parecio no inyectado en una landing por cache.
