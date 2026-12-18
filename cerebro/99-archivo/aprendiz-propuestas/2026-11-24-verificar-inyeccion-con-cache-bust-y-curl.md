# Propuesta 2026-11-24 - verificar scripts inyectados sin cache
Accion: ADD (grep inyeccion/cache/?nc= : sin match; relacionada con regla 9, no la duplica)
Senal: se va a concluir "el script/pixel/tag no esta" mirando una landing o pagina ya visitada.
Causa raiz: se verifico sobre una copia cacheada (proxy) en vez del HTML real servido.

## Leccion (archivo 04-lecciones/2026-11-24-verificar-inyeccion-con-parametro-nc-y-curl.md)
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

## INDEX
- Script/pixel "no aparece" tras configurarlo -> pedir con ?nc= y curl al HTML crudo antes de concluir [[2026-11-24-verificar-inyeccion-con-parametro-nc-y-curl]]

## Checklist (<=220)
- 2026-11-24 | agente que verifica tags | Antes de decir "no esta inyectado" pide la pagina con ?nc=<ts> y curl al HTML crudo; negativo con cache no cuenta. [[2026-11-24-verificar-inyeccion-con-parametro-nc-y-curl]]
