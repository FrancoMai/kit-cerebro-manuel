# Propuesta aprendiz: veredicto final a Franco al cerrar lanzamiento/clon/modelado
Accion: ADD (solo leccion + linea INDEX; el parche en skills ya esta aplicado)
Senal: un lanzamiento, clon o modelado termina de auditar/activar (incluso por trabajador claude -p) y Franco no recibe un aviso claro.
Causa raiz: el cierre de las skills no exigia un mensaje final binario a Franco; el resultado quedaba en logs/estado.md.

## Leccion propuesta: 04-lecciones/2026-11-28-veredicto-final-a-franco-al-cerrar-lanzamiento.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-28"
---
# Veredicto final a Franco al cerrar un lanzamiento
## Punto clave
Al terminar de auditar todo, a Franco se le dice SIEMPRE una de dos: "Listo, oferta lanzada correctamente" o "La oferta NO se lanzo, hay errores a corregir" (con la lista corta). Los errores los corrige solo el agente que corresponde (regla 67), sin pedirle ayuda.
Ejemplo: clon en Serbia activado por un trabajador en segundo plano sin aviso claro.
Accion: el ultimo paso de lanzar/clonar/modelar escribe VEREDICTO-FINAL en estado.md y lo manda al chat (y al reporte si corre sin chat).

## Linea INDEX (len<=220)
- [productos-digitales] Cierras lanza/clona/modela -> decirle a Franco "Listo, oferta lanzada correctamente" o "NO se lanzo, hay errores" y corregir solo. [[2026-11-28-veredicto-final-a-franco-al-cerrar-lanzamiento]]

## Checklist: NOOP (ya aplicado en skills clonar-oferta, lanzar-oferta, modelar-oferta y worker-clon.txt).
Recurrencia: no (1ra vez).
