# Propuesta aprendiz 2026-12-10: tarea de Windows con programa con ruta y probada por el Programador

Accion: ADD (1 leccion, 1 linea de INDEX, 2 lineas de checklist, 6 parches de molde).
Recurrencia: 3 STRIKES de la misma causa (04/12 una migracion, 10/12 dos tareas de 00:00; hubo un 4to caso el 05/12 en un vigia de apelacion). Va checklist dentro de los moldes que crean tareas, sin agente nuevo.
REEMPLAZA a `_staging/aprendiz-propuestas/2026-12-05-schtasks-tr-con-ruta-absoluta-del-interprete.md`, que nunca se escribio (sin leccion en 04-lecciones, sin linea en INDEX ni en el checklist): por eso el error volvio. Aplicar solo esta.

## Senal de deteccion
Tarea Cerebro-* con LastTaskResult 2147942402 (0x80070002) y SIN registro escrito; o vas a crear una tarea de Windows (sobre todo de una sola vez: activar una campana, cambio de 00:00); o vas a duplicar, reemplazar o pausar una campana.
Grep previo (INDEX, checklist, CLAUDE.md, meta-armador, meta-vigia, procedimiento-automatizaciones-madrugada): sin match para `py` pelado, 0x80070002 ni "tarea de activacion" = ADD.

## Causa raiz
Ningun molde dice como crear una tarea de Windows, y se la dio por "verificada" por proxy (estado Listo + script corrido a mano), sin probar que el Programador pudiera arrancarla.

## Leccion (04-lecciones/2026-12-10-tarea-windows-programa-con-ruta-y-probada.md)
---
type: leccion
created: 2026-12-10
tags: [cerebro-ia, meta-ads]
source: "yo, sesion 2026-12-10 (reparador de las 04:00, verificado en vivo)"
status: validada
recurrencias: 3
moc: moc-cerebro-ia
---

# Tarea de Windows: programa con ruta y probada por el Programador

## Punto clave
El Programador de tareas busca el programa de la accion solo en el PATH del sistema, y `py.exe` esta en el del usuario. Una tarea con `py` pelado termina en 2147942402 (0x80070002) y no deja registro. Verla en estado Listo no prueba que arranque.

## Accion
- Programa = `powershell.exe -File x.ps1`, `cmd.exe /c x.cmd` o la ruta completa `%LOCALAPPDATA%\Programs\Python\Launcher\py.exe`. Nunca `py`, `py.exe` ni `python` pelados.
- "Verificada" = `Start-ScheduledTask` con el argumento de simulacro, `LastTaskResult` 0 y su registro escrito; recien ahi el argumento real. Correr el script a mano no cuenta (regla 9).
- Toda tarea de una sola vez se anota en estado.md de la oferta.
- Antes de duplicar, reemplazar o pausar una campana: `Get-ScheduledTask Cerebro-*` y estado.md; si tiene una tarea de activacion pendiente, desactivarla o actualizarla en el mismo paso.
- Red de seguridad: `tareas-ejecutable.py --arreglar` (vigilante cada 5 min y 04:00).

## Caso
Dos tareas de 00:00 no arrancaron. Una activaba una campana cuya oferta ya corria en una campana gemela de otro chat: re-correrla duplicaba presupuesto.

## Linea INDEX
- [cerebro-ia] **Creas una tarea de Windows o duplicas una campana con tarea pendiente** -> programa con ruta, probar con Start-ScheduledTask; desactivar la vieja [[2026-12-10-tarea-windows-programa-con-ruta-y-probada]]

## Lineas de checklist (reglas-de-franco-para-agentes.md, <=220 cada una, sin nombre de oferta)
- 2026-12-10 | quien crea tareas Windows | Programa con ruta (powershell, cmd o py.exe completo), nunca `py` pelado; probar con Start-ScheduledTask: 0 y registro. [[2026-12-10-tarea-windows-programa-con-ruta-y-probada]]
- 2026-12-10 | meta-armador, meta-vigia | Antes de duplicar, reemplazar o pausar una campana, desactiva o actualiza su tarea Cerebro-* de activacion. [[2026-12-10-tarea-windows-programa-con-ruta-y-probada]]

## Moldes a cambiar
Armado con `propagar-regla.py buscar` sobre: "tarea programada" (17 moldes), "Programador de tareas" (4), "schtasks" (5), "ScheduledTask" (7), "cambio_00h" (1), "py.exe" (1), "Register-ScheduledTask" (0). Solo los de abajo dicen otra cosa o callan el paso; el resto solo nombra el tema.

1. `02-notas/procedimiento-automatizaciones-madrugada.md`, seccion "Como se agrega o mueve una tarea", linea 36 (paso 2). Agregar al final de la linea:
   ` PROGRAMA DE LA ACCION (2026-12-10): powershell.exe -File <x>.ps1, cmd.exe /c <x>.cmd o la ruta completa del lanzador (%LOCALAPPDATA%\Programs\Python\Launcher\py.exe); nunca py, py.exe ni python pelados: el Programador solo busca en el PATH del sistema (codigo 2147942402, sin registro). Vale igual para las tareas de una sola vez.`
2. Mismo archivo, linea 39 (paso 4). Texto nuevo de la linea:
   `4. Verificar: (a) Get-ScheduledTaskInfo con NextRunTime en la franja; (b) PROBADA POR EL PROGRAMADOR (2026-12-10): Start-ScheduledTask con el argumento de simulacro, LastTaskResult 0 y su registro escrito, y recien ahi el argumento real. Estado Listo o correr el script a mano no prueban nada (regla 9). Actualizar esta tabla. [[2026-12-10-tarea-windows-programa-con-ruta-y-probada]]`
3. Mismo archivo, linea nueva despues de la 40 (paso 6):
   `6. Tarea de una sola vez que activa o cambia una campana: anotarla en estado.md de la oferta. Quien duplique, reemplace o pause esa campana busca Get-ScheduledTask Cerebro-*<oferta>* y la desactiva o actualiza en el mismo paso.`
4. `.claude/agents/meta-armador.md` despues de la linea 110 (HORA DEL CAMBIO), `.claude/agents/meta-vigia.md` despues de la linea 50 (HORA DEL CAMBIO) y `02-notas/reglas-armado-campanas-meta.md` despues de la linea 138 (HORA DEL CAMBIO). Las mismas 2 lineas en los tres:
   `- TAREA DE ACTIVACION O CAMBIO DE 00:00 (2026-12-10): programa = powershell.exe, cmd.exe o ruta completa de py.exe, nunca py pelado; probada con Start-ScheduledTask en simulacro (resultado 0 + registro); va en estado.md.`
   `- CAMPANA CON TAREA PENDIENTE (2026-12-10): antes de duplicar, reemplazar o pausar una campana, buscar Get-ScheduledTask Cerebro-*<oferta>* y estado.md; tarea pendiente = desactivarla o actualizarla ahi mismo.`
5. `~\.claude\skills\lanzar-oferta\SKILL.md` linea 319 (paso 6 "Meta: misma campana si hay ganador ... start_time no se edita") y `.claude/skills/clonar-oferta/SKILL.md` linea 127 ("start_time manana 00:00 (despues no se edita, error 1487057)"). Agregar al final de cada linea:
   ` Si por eso la activacion queda en una tarea de Windows: crearla y probarla segun [[procedimiento-automatizaciones-madrugada]] (programa con ruta, Start-ScheduledTask en simulacro) y anotarla en estado.md.`
6. `~\.claude\skills\globo\SKILL.md` linea 78 (unica version vieja viva hoy, pendiente desde la propuesta del 05/12). Texto nuevo:
   `- Windows: schtasks /Create /SC ONLOGON /TN "El Globo" /TR "\"<ruta completa de pythonw.exe, sacada con where pythonw>\" %USERPROFILE%\globo\globo.py servir"` (nunca pythonw pelado).

Sin cambio (revisados): `herramientas/vigia-apelacion-ee.py` linea 34 ya usa `sys.executable`; `herramientas/reparador.prompt.md` linea 11 ya manda verificar que no se duplique antes de re-correr; `.claude/skills/auditoria/SKILL.md` linea 20 ya mira LastTaskResult distinto de 0; `herramientas/tareas-ejecutable.py` y `salud-tareas.py` son el arreglo de hoy.

Patron viejo para `propagar-regla.py viejo` (probado hoy contra agentes, skills, herramientas, procedimientos y lecciones: solo matchea el molde 6):
`py -3 ~/herramientas/propagar-regla.py viejo tarea-windows-interprete-pelado "(/TR[\"', ]+f?[\"']?|-Execute\s+[\"']?)(py|python|pythonw)(\.exe)?[\"' ]" "Tarea de Windows: el programa es powershell.exe, cmd.exe o la ruta completa del interprete; nunca py/python pelado"`
Despues: `propagar-regla.py cerrar "tarea de Windows con programa con ruta y probada por el Programador"`. Queda ROJO hasta aplicar el molde 6.

## Avisos para el orquestador (no los toque: no son mios)
- `HOT.md` linea 22 dice "verificado 09/12 20:50" para la tarea del cambio de 00:00: esa verificacion era por proxy; corregir al refrescar HOT.
- `_staging/oferta-mente-estoica/estado.md` lineas 36 y 39 siguen diciendo PROGRAMADO: la tarea quedo desactivada y la oferta corre en la campana gemela. Es carpeta de otro chat (candado): lo corrige su dueno.
- `04-lecciones/INDEX.md` pesa 40.182 bytes (tope 40 KB): compactar antes de sumar la linea si el arranque lo marca.
- Sin verificar por mi: que `Start-ScheduledTask` en simulacro sirva en todo script (el que no tenga modo simulacro necesita una tarea gemela de prueba con el mismo programa que solo escriba una linea en el registro).
