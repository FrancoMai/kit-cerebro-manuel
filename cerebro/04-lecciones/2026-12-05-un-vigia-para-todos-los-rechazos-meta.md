# Propuesta aprendiz 2026-12-05: un solo vigia para todos los anuncios rechazados

Actualizada 2026-12-05 por correccion de Franco (dos capas, corte 72 h; ya implementado).
Accion: ADD leccion + UPDATE meta-vigia (linea 9 APELAR) + INDEX + checklist. Recurrencia: 2da vez (vigia-apelacion-ro 2026-11-28, vigia-apelacion-ee 2026-12-04): un caso mas = 3 strikes.

Senal: aparece un rechazo de Meta en una campana que no tiene "su" vigia; se crea un vigia-apelacion-<pais>.py.
Causa raiz: el vigia se ataba a la oferta o anuncio que lo origino, no a la CUENTA; lo no previsto nadie lo miraba.

## Leccion propuesta: 04-lecciones/2026-12-05-meta-un-solo-vigia-de-rechazos-por-cuenta.md
---
type: leccion
created: 2026-12-05
tags: [meta-ads]
status: validada
moc: pendiente
source: "Franco, sesion 2026-12-05"
---
# Un solo vigia para todos los anuncios rechazados
## Punto clave
Dos capas (Franco 2026-12-05): el meta-vigia de cada lanzamiento SE QUEDA y cuida su oferta. El vigia general (vigia-rechazos.py, Cerebro-Vigia-Rechazos cada 10 h, registro _staging/vigia-rechazos/registro.json) barre la CUENTA (CP CEREBRO y CP CEREBRO 2) pero NO toca campanas de menos de 72 h; pasadas 72 h las toma el.
Quien sube o rehace anuncios NO apela ni le pasa rechazados a Franco: los toma vigia-rechazos.py (cada 15 min, CP CEREBRO y CP CEREBRO 2; registro en _staging/vigia-rechazos/registro.json). El informe dice "N rechazados en manos del vigia, fase <fase>". Caso 2026-12-11: 4 rechazados reportados a Franco cuando ya estaban apelados.

## Accion
- Nunca apagar el meta-vigia de una oferta. Prohibido crear scripts sueltos vigia-apelacion-<pais>: lo que pasa de 72 h va al registro del general.
- 1 sola apelacion por anuncio (Claude in Chrome). Rechazado de nuevo tras apelar = rehacer tapando el nombre del autor abajo, anuncio nuevo en el mismo conjunto, viejo DELETED (regla 65), y listo.
Caso: los vigias sueltos solo miraban 2 anuncios; dos rechazos de otras campanas los vio Franco. Error previo: se escribio 'nunca vigia por oferta' y se apago el de una oferta nueva (reactivado).

## Linea INDEX
- [meta-ads] **Rechazo de Meta en cualquier campana / tentacion de crear vigia por oferta** -> meta-vigia cuida su oferta <72 h; vigia-rechazos.py (cuenta) toma >72 h: 1 apelacion por anuncio; re-rechazo = rehacer tapando autor [[2026-12-05-un-vigia-para-todos-los-rechazos-meta]]

## Linea checklist (reglas-de-franco-para-agentes.md)
- 2026-12-05 meta-vigia: Deja vivo el vigia de cada oferta (<72 h); el general vigia-rechazos.py toma >72 h. 1 apelacion por anuncio; re-rechazo = rehacer. [[2026-12-05-un-vigia-para-todos-los-rechazos-meta]]

## Moldes a cambiar (de `propagar-regla.py buscar apelacion`)
- .claude/agents/meta-vigia.md linea 9 (APELAR): agregar al final: "Este vigia cuida SU oferta; nunca se apaga. Pasadas 72 h la toma el general (herramientas/vigia-rechazos.py, cada 10 h, que no toca campanas <72 h). 1 apelacion por anuncio; re-rechazo = rehacer tapando el nombre del autor abajo (Franco 2026-12-05)."
- CLAUDE.md linea 31 (SEGURIDAD META): sumar "rechazos: meta-vigia por oferta <72 h, vigia-rechazos.py la cuenta >72 h, 1 apelacion por anuncio (Franco 2026-12-05) [[2026-12-05-un-vigia-para-todos-los-rechazos-meta]]".
- herramientas/vigia-apelacion-ro.ps1, vigia_apelacion_ro.py, vigia-apelacion-ro.prompt.md, vigia-apelacion-ee.py: moldes viejos; cabecera "Reemplazado por vigia-rechazos.py el 2026-12-05" y tareas deshabilitadas (verificar Cerebro-Vigia-Apelacion-RO).
- Patron viejo para `propagar-regla.py viejo`: "vigia-apelacion-" y "nunca armar vigia por oferta"
