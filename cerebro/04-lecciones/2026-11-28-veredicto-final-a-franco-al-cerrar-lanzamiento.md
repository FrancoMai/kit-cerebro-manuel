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
Al terminar de auditar todo, a Franco se le dice SIEMPRE una de dos: "Listo, oferta lanzada correctamente" o "La oferta NO se lanzo, hay errores a corregir" (con la lista corta). Los errores los corrige solo el agente que corresponde (regla 67), sin pedirle ayuda. En ofertas modeladas (2026-11-29), el VEREDICTO-FINAL y el mensaje a Franco dicen "modelada de <competidor> (page id X)", con X verificado por grep en modelo.md y brief-franco.md de la carpeta del candado; si no coincide, NO LANZADA.
Ejemplo: clon en Serbia activado por un trabajador en segundo plano sin aviso claro.
Accion: el ultimo paso de lanzar/clonar/modelar escribe VEREDICTO-FINAL en estado.md y lo manda al chat (y al reporte si corre sin chat).
