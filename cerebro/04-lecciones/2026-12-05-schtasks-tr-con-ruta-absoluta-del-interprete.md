## Senal
Tarea programada creada con `schtasks /Create ... /TR 'py -3 script'` termina con codigo 2147942402 (0x80070002) y el script nunca corre. Grep INDEX/CLAUDE.md: sin match (ADD).

## Causa raiz
El Programador de tareas no tiene el PATH ni el lanzador `py` del usuario: `py` sin ruta completa = archivo no encontrado.

## Leccion (archivo 04-lecciones/2026-12-05-schtasks-usar-ruta-absoluta-del-interprete.md)
---
type: leccion
created: 2026-12-05
tags: [cerebro-ia]
status: validada
moc: pendiente
---
# schtasks /TR: ruta absoluta del interprete
## Punto clave
El Programador de tareas no resuelve `py`, `python` ni `pythonw` por nombre. Una tarea con `/TR "py -3 x.py"` falla con 0x80070002 y el script no corre, aunque a mano funcione.
## Accion
- En todo `schtasks /Create` (y en tareas de PowerShell/Register-ScheduledTask) usar ruta absoluta del interprete: `~\AppData\Local\Programs\Python\Launcher\py.exe` o `sys.executable` si el script crea la tarea.
- Entre comillas la ruta y el script; al crear una tarea, forzarla una vez (`schtasks /Run`) y verificar ultimo resultado 0 (`schtasks /Query /V /FO LIST`).
- Caso: vigia de apelacion reprogramaba con `py -3` y nunca corrio.

## Linea INDEX
- schtasks /TR con `py`/`python` sin ruta, codigo 0x80070002: usar ruta absoluta del interprete (py.exe o sys.executable) y probar con /Run -> [[2026-12-05-schtasks-tr-con-ruta-absoluta-del-interprete]]

## Linea checklist (<=220)
- 2026-12-05 | todo agente/script que cree tareas programadas | Usa ruta absoluta del interprete en /TR (nunca `py` o `python` solos) y verifica con /Run codigo 0 | [[2026-12-05-schtasks-tr-con-ruta-absoluta-del-interprete]]

## Moldes a cambiar (propagar-regla.py buscar schtasks)
1. herramientas\vigia-apelacion-ee.py, funcion reprogramar, linea 33: cambiar `f'py -3 "{os.path.abspath(__file__)}"'` por `f'"{sys.executable}" "{os.path.abspath(__file__)}"'` (agregar `import sys`). Texto nuevo exacto: `"/TR", f'"{sys.executable}" "{os.path.abspath(__file__)}"'], check=True)`. Ojo: sys.executable debe ser py.exe/python.exe, no pythonw de otro entorno; si se corre via lanzador py, usar la ruta fija de py.exe y pasar `-3`.
2. .claude\skills\globo\SKILL.md linea 78: `pythonw` sin ruta; poner ruta absoluta de pythonw.exe del Python instalado (`%LOCALAPPDATA%\Programs\Python\...\pythonw.exe`, resolverla con `where pythonw`).
3. herramientas\vigia-apelacion-ro.ps1 (lineas 13 y 19) y herramientas\fix-multianunciante.py linea 152: solo /Change /DISABLE y /Delete; no llevan /TR, sin cambio. Revisar el lugar donde se crea la tarea Cerebro-Vigia-Apelacion-RO y Cerebro-Fix-Multianunciante (no aparece schtasks /Create en el repo: si se crean por otro script, aplicar la misma regla).
4. herramientas\whop-verificacion-horaria.prompt.md: solo mencion textual, sin cambio.
5. Barrer otras tareas existentes: `schtasks /Query /V /FO LIST` y buscar acciones que empiecen con `py `, `python ` o `pythonw `; corregir cada una con ruta absoluta.
Patron viejo para `propagar-regla.py viejo`: `/TR\s+.?py -3` y `/TR .*pythonw? ` sin ruta. Luego `propagar-regla.py cerrar "schtasks /TR con ruta absoluta del interprete"`.

## Accion
ADD. Recurrencia: 1ra vez (no strike 3); el pendiente es el parche 1, que es el unico que evita la repeticion.
