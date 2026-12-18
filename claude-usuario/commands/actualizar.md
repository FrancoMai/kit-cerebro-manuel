---
description: Trae la última versión del kit del cerebro (skills, comandos, herramientas) sin tocar tus notas
allowed-tools: Bash(git:*), Bash(python3:*), Bash(python:*), Bash(py:*), Bash(find:*), Bash(ls:*), Bash(cat:*)
---
Actualizá el kit del cerebro. Explicale al dueño cada paso en castellano simple.

0. El Python de esta máquina: en Mac y Linux es `python3`. En Windows NO uses
   `python3` (suele ser un acceso directo de la Microsoft Store que no ejecuta
   nada): usá `py -3`, y si no responde, `python`. Abajo, PY es ese comando.
1. Encontrá la carpeta del kit clonada desde GitHub (se llama `2docerebro-lautaro-cuvalo`, o
   `cerebro-nahue` si se clonó antes del 2026-10-21, y tiene `.git`
   adentro). Primero mirá `~/herramientas/.kit-origen`: si existe, adentro está la ruta.
   Si no, buscala en la carpeta de usuario y en Documentos/Descargas, a 3 niveles como mucho.
   Si no está, decile que la clone desde VS Code (Git: Clone → Clone from GitHub → 2docerebro-lautaro-cuvalo)
   y pará.
2. Parado en esa carpeta: `git pull`. Es lo UNICO que se hace en el repo del kit: nunca commit, push,
   rama, PR ni editar archivos ahi (solo Lautaro publica; si algo choca, `git pull` y nada mas). Si dice que no tiene acceso ("Repository not found" o "403"), que revise que acepto la invitacion de Lautaro al repo 2docerebro-lautaro-cuvalo (antes cerebro-nahue; GitHub redirige el nombre viejo) y que VS Code este logueado con su cuenta de GitHub.
3. NO corras `instalar.py` ni fusiones notas (Franco, 2026-11-25 y 2026-12-03: nada del kit
   entra al cerebro sin consultarle). Solo LISTÁ qué trae de nuevo el kit (`git log --oneline -10`
   y `git diff --stat HEAD@{1}` si hubo pull) y, por cada cosa útil, preguntale a Franco si la quiere.
   Lo que él apruebe se aplica después, a mano y de a una.
4. Corré `PY ~/herramientas/diagnostico-cerebro.py`. Si marca alguna [FALLA] o [falta],
   arreglala con lo que el propio diagnóstico indica antes de seguir.
5. Contale en 3 líneas qué cambió (`git log --oneline -5`) y recordale que cierre el chat y
   abra uno nuevo para que las mejoras se carguen.
