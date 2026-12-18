# Propuesta aprendiz 2026-12-09: OK de Franco en otra sesion

Accion: ADD (no existe; lo mas cercano es la leccion 2026-12-02 de cambios masivos, que no habla de quien programa).
Recurrencia: 1ra vez.

## Senal de deteccion
Trabajador de fondo intenta crear tarea programada / ejecutar cambio que mueve plata o borra anuncios con un OK de Franco recibido por otra sesion; el sistema de permisos lo bloquea.

## Causa raiz
El OK de Franco autoriza solo a la sesion donde lo dio; un trabajador no puede heredarlo y nadie definio quien ejecuta.

## Leccion (04-lecciones/2026-12-09-ok-de-otra-sesion-lo-programa-la-sesion-de-franco.md)
---
type: leccion
created: 2026-12-09
tags: [meta-ads, cerebro-ia]
status: validada
moc: pendiente
---
# El OK dado en otra sesion lo ejecuta esa sesion

## Punto clave
Accion que mueve plata o borra anuncios con OK de Franco dado en OTRA sesion: el trabajador no la programa ni la ejecuta. Deja el comando listo y probado con --simulacro y lo pasa; la sesion donde Franco dio el OK la programa; el trabajador verifica despues por artefacto.

## Caso
2026-12-09, renovacion: un trabajador quiso crear una tarea de Windows para un cambio masivo con OK llegado por otra sesion; el permiso lo bloqueo y la sesion de Franco la programo ella.

## Accion
Trabajador: comando + simulacro OK + hora -> informe "PARA PROGRAMAR EN LA SESION DE FRANCO". Al dia siguiente, verificar el cambio en Meta.

## Linea de INDEX
- **Trabajador con OK de Franco de otra sesion para plata/borrar anuncios** -> no programar; comando con --simulacro a la sesion del OK [[2026-12-09-ok-de-otra-sesion-lo-programa-la-sesion-de-franco]]

## Linea de checklist (<=220)
- 2026-12-09 | meta-armador, meta-vigia | OK de Franco de otra sesion: no programes; deja el comando con --simulacro probado, lo programa esa sesion; verifica despues [[2026-12-09-ok-de-otra-sesion-lo-programa-la-sesion-de-franco]]

## Moldes a cambiar
`propagar-regla.py buscar "tarea programada OK"` = 0 moldes que digan otra cosa. Agregar la linea de checklist en:
- .claude/agents/meta-armador.md, despues de linea 101 (Checklist aprendido).
- .claude/agents/meta-vigia.md, despues de linea 41.
- 02-notas/reglas-de-franco-para-agentes.md, despues de linea 151.
Patron viejo para `viejo`: no hay.
