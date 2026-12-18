# Propuesta aprendiz 2026-12-07: tareas Cerebro-* no mueren al pasar a bateria

Accion: ADD (leccion + checklist) + parches en 2 moldes. Recurrencia: 1ra vez (2 dias seguidos, misma causa). Area: cerebro-ia.
Grep previo (bateria, StopIfGoingOnBatteries, DisallowStartIfOnBatteries) en INDEX, CLAUDE.md, agentes, herramientas y procedimiento-automatizaciones-madrugada: 0 matches. `propagar-regla.py buscar bateria` = 0 moldes.

## Senal de deteccion
Tarea programada Cerebro-* con LastTaskResult 2147943467 (0x8007042B, proceso abortado) y evento Kernel-Power 105 (cambio a bateria) a la misma hora.

## Causa raiz
Las tareas se crearon con los Settings por defecto de Windows (StopIfGoingOnBatteries=True, DisallowStartIfOnBatteries=True) y la notebook paso a bateria: Windows mata o no arranca la tarea.

## Leccion propuesta: 04-lecciones/2026-12-07-tareas-programadas-sin-corte-por-bateria.md
```
---
type: leccion
created: 2026-12-07
tags: [cerebro-ia]
status: validada
moc: pendiente
---
# Tareas programadas: nunca cortar por bateria

## Punto clave
Toda tarea Cerebro-* se crea con StopIfGoingOnBatteries y DisallowStartIfOnBatteries en False. Si no, al pasar la
notebook a bateria Windows la mata (codigo 2147943467) o no la arranca. El vigilante lo revisa en todas.

## Caso
Cerebro-Markets-Auto-Tarde abortada 05/12 y 06/12 a las 14:01: Kernel-Power 105 (paso a bateria). Arreglo: ambos en False.

## Accion
- Al crear: New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -WakeToRun -StartWhenAvailable.
- Ya creada: $t=Get-ScheduledTask X; $t.Settings.StopIfGoingOnBatteries=$false;
  $t.Settings.DisallowStartIfOnBatteries=$false; Set-ScheduledTask -InputObject $t.
- Codigo 2147943467 = mirar primero Kernel-Power 105 a esa hora antes de buscar bug en el script.
```

## Linea de INDEX
- Tarea Cerebro-* abortada 2147943467 / notebook a bateria -> crear y dejar todas con StopIfGoingOnBatteries y DisallowStartIfOnBatteries en False. [[2026-12-07-tareas-programadas-sin-corte-por-bateria]]

## Linea de checklist (cerebro-ia, 181 caracteres)
- 2026-12-07 | automatizaciones | Crea toda tarea programada con StopIfGoingOnBatteries y DisallowStartIfOnBatteries en False [[2026-12-07-tareas-programadas-sin-corte-por-bateria]]

## Moldes a cambiar
1. `~/cerebro/02-notas/procedimiento-automatizaciones-madrugada.md`, linea 37 (paso 3). Texto nuevo:
   `3. Dejar activos "despertar la PC" (WakeToRun) y "correr si se perdio la hora" (StartWhenAvailable), y APAGADOS StopIfGoingOnBatteries y DisallowStartIfOnBatteries (si no, en bateria Windows la mata: 2147943467).`
2. `~/herramientas/salud-tareas.py`, funcion `tareas()` (linea 36) y `main()` (linea 53). Parche:
   - en el pscustomobject sumar `bat=($_.Settings.StopIfGoingOnBatteries -or $_.Settings.DisallowStartIfOnBatteries);`
   - en main, tras el chequeo de codigo: `if t.get('bat'): prob.append('corta por bateria (StopIfGoingOnBatteries/DisallowStartIfOnBatteries en True)')`
   - opcional: `CODIGO_TXT = {2147943467: 'abortada (mirar bateria, Kernel-Power 105)'}` para el mensaje.
   Asi el reparador de las madrugadas lo arregla solo (regla 75).
3. Barrido unico ahora: todas las Cerebro-* con ambos en False (verificar por artefacto con Get-ScheduledTask | Select TaskName, @{n='b';e={$_.Settings.StopIfGoingOnBatteries}}).
Patron viejo para `propagar-regla.py viejo`: no hay (ningun molde decia lo contrario; el default de Windows era el problema).
