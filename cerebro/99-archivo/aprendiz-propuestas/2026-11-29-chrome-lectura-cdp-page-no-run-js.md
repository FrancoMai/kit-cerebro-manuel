# Propuesta aprendiz 2026-11-29: lectura en Chrome de trabajo con cdp-page.js, no run.js

Accion: UPDATE (INDEX linea 71, bloque Chrome de trabajo). stage-mio: NOOP (ya cubierto en INDEX linea 119).

Senal: run.js (playwright connectOverCDP) da "Timeout 30000ms" con varias pestanas abiertas en el Chrome 9333.
Causa raiz: connectOverCDP engancha TODAS las pestanas del navegador y se cuelga si hay muchas; cdp-page.js se conecta a una sola.

## Leccion propuesta (04-lecciones/2026-11-29-chrome-trabajo-lectura-con-cdp-page-no-run-js.md)
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Leer paginas del Chrome de trabajo con cdp-page.js, no run.js
## Punto clave
run.js (playwright connectOverCDP) cuelga con Timeout 30000ms cuando el Chrome de trabajo tiene varias pestanas.
Para leer: `turnos.py pestana --chat ID URL` devuelve el id; luego `cdp-page.js <id>` con Runtime.evaluate document.body.innerText.
Accion: en tareas de lectura (contracargos, atencion, reportes) usar cdp-page.js con el id de turnos.py; run.js solo si hace falta playwright y hay pocas pestanas.
Caso: contracargos semanal 2026-11-29.

## Linea INDEX (anexar al final de la linea 71, mismo bloque)
‖ [run.js da Timeout 30000ms o vas a leer texto de una pestana] usa cdp-page.js con el id de turnos.py pestana (Runtime.evaluate innerText), no run.js. [[2026-11-29-chrome-trabajo-lectura-con-cdp-page-no-run-js]]

## Linea checklist (<=220)
2026-11-29 | todo agente con Chrome de trabajo | Para leer una pestana usa cdp-page.js con el id de turnos.py, no run.js (cuelga con muchas pestanas). [[2026-11-29-chrome-trabajo-lectura-con-cdp-page-no-run-js]]

## Parche sugerido
Skill/procedimiento de contracargos (02-notas/procedimiento-contracargos-diario.md), seccion de lectura en Chrome: reemplazar run.js por "turnos.py pestana -> cdp-page.js <id>".
