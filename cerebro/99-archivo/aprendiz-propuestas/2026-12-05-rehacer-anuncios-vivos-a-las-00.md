# Propuesta aprendiz 2026-12-05: rehacer anuncios en campanas vivas = cambio a las 00:00 AR

Accion: UPDATE (regla 65 y meta-vigia linea 40; no hay leccion previa: grep "00:00/mitad del dia/rehacer" sin match de este tema). Recurrencia: 1ra vez.

## Senal de deteccion
Se van a rehacer, reemplazar o agregar anuncios en una campana que YA esta publicada (ACTIVE) y no son las 00:00 AR.

## Causa raiz
Los anuncios nuevos se activaron a mitad del dia en campanas que aun no habian gastado; Meta comprime el presupuesto diario entero en las horas que quedan.

## Leccion propuesta (04-lecciones/2026-12-05-meta-rehacer-anuncios-vivos-arranca-a-las-00.md)
---
type: leccion
created: 2026-12-05
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, correccion 2026-12-05"
---
# Rehacer anuncios en campanas vivas arranca a las 00:00 AR

## Punto clave
Rehacer, reemplazar o sumar anuncios en campanas vivas a mitad del dia hace que Meta gaste el presupuesto del dia de golpe en pocas horas. El cambio se programa para las 00:00 AR del dia siguiente.

## Caso
29 anuncios en 9 campanas rehechos ~14 hs AR: los viejos no habian gastado; los nuevos gastaron 10-21 USD cada uno de golpe (~150 USD el dia).

## Accion
Crear los nuevos en PAUSED (o conjunto/anuncio con start_time manana T00:00:00<offset>), dejar los viejos como estan, y a las 00:00 AR activar nuevos + DELETED viejos (tarea programada o vigia). Nunca a mitad del dia salvo orden explicita de Franco o rechazo que deja la campana sin anuncios.

## Linea de INDEX
- [meta-ads] Anuncios nuevos en campana viva -> en pausa; swap a las 00:00 AR, nunca a mitad del dia. [[2026-12-05-meta-rehacer-anuncios-vivos-arranca-a-las-00]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-05 | meta-armador, meta-vigia | Anuncio nuevo en campana viva: crealo en pausa; activar y borrar viejos a las 00:00 AR. [[2026-12-05-meta-rehacer-anuncios-vivos-arranca-a-las-00]]

## Moldes a cambiar
`propagar-regla.py buscar "rehacer anuncios"` = 0 moldes; se cambian a mano estos:
1. CLAUDE.md linea 125 (regla 65), agregar tras "...status=DELETED...)": " HORA DEL CAMBIO (Franco 2026-12-05): en campana viva, los nuevos se crean en pausa y el cambio (activar nuevos + DELETED viejos) se hace a las 00:00 AR del dia siguiente; nunca a mitad del dia salvo orden de Franco."
2. .claude/agents/meta-vigia.md linea 40, al final: "REEMPLAZO EN CAMPANA VIVA (Franco 2026-12-05): nuevo creativo en pausa; el swap se hace a las 00:00 AR; excepcion: rechazo que deja la campana sin anuncios activos."
3. .claude/agents/meta-armador.md linea 71, tras "1) start_time = manana T00:00:00...": "En campana YA publicada (rehacer/reemplazar/sumar anuncios) los anuncios nuevos nacen PAUSED y se activan a las 00:00 AR junto con el DELETED de los viejos (Franco 2026-12-05)."
4. ~/herramientas/arreglar-mejoras-ia.py: si activa anuncios nuevos o borra viejos, sumar flag `--a-las-00` por defecto (crea en PAUSED y agenda el swap); hoy cambia en el acto.
5. 02-notas/reglas-armado-campanas-meta.md: misma linea que el punto 1.
Patron viejo para `propagar-regla.py viejo`: ninguno (no existia regla escrita de hora del cambio).
Cierre: `propagar-regla.py cerrar "rehacer anuncios en campana viva = cambio a las 00:00 AR"`.
