---
type: leccion
created: 2026-10-14
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-14, recurrencias 2026-10-16 y 2026-10-18), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 3
validada: 2026-10-18
moc: moc-cerebro-ia
---

# /actualizar pisa la personalizacion del dueno del cerebro: re-fusionar desde los respaldos

## Punto clave
Antes de correr /actualizar, foto previa (tar de CLAUDE.md, ~/.claude/commands, las SKILL.md y ~/herramientas). Despues, antes de cerrar: 1. `find ~/.claude ~/herramientas ~/cerebro -maxdepth 4 -name '*respaldo-<sello>*'` con el sello de esa corrida. 2. `diff` de cada respaldo contra el archivo nuevo; re-fusionar lo propio conservando lo nuevo del kit. Antes de "restaurar" algo, mirar si el archivo existe en el kit.


## Qué pasó
El 2026-10-14, instalar.py del kit (via /actualizar) reemplazo CLAUDE.md y se perdieron reglas
propias del dueno del cerebro (la de /aprende sin preguntar, la del catalogo, la de Instagram),
skills de la lista y la seccion "Cuando sugerir cada comando". Tambien piso commands/aprende.md y
una fila de la skill meta-ads. El veredicto del instalador fue "[ok con avisos]" y el diagnostico
salio limpio: ninguno lo detecta.
- 2026-10-16: el kit traia solo cambios de una skill y el instalador igual piso CLAUDE.md,
  aprende.md, orden.md, meta-ads y la funcion de revisiones vencidas de recordatorios.py.
- 2026-10-18: el kit estaba al dia y el instalador igual reemplazo 6 archivos. Uno distinto en
  la foto previa no era del kit: era otro chat trabajando. La verificacion marco "[error] HAY
  CREDENCIALES EN TEXTO" en metodo-6c/.venv/.../PIL/ImageFont.py: es una tipografia en base64 que
  matchea el patron. Falso positivo: no se toca la libreria.

## Por qué pasó
El instalador considera "del kit" a la constitucion y a los comandos/skills, y los reemplaza
dejando un respaldo `*.respaldo-YYYYMMDD-HHMMSS`. Solo preserva el bloque de perfil.

## Cómo evitar
Antes de correr /actualizar, foto previa (tar de CLAUDE.md, ~/.claude/commands, las SKILL.md y
~/herramientas). Despues, antes de cerrar:
1. `find ~/.claude ~/herramientas ~/cerebro -maxdepth 4 -name '*respaldo-<sello>*'` con el sello
   de esa corrida.
2. `diff` de cada respaldo contra el archivo nuevo; re-fusionar lo propio conservando lo nuevo
   del kit. Antes de "restaurar" algo, mirar si el archivo existe en el kit.
3. Si cambio la numeracion de reglas: grep "regla dura N" en 04-lecciones/INDEX.md, skills y
   HOT.md y renumerar.
4. Sumar las skills nuevas a la lista de CLAUDE.md.
Archivos a revisar siempre: CLAUDE.md, commands/aprende.md, commands/orden.md, skills/meta-ads,
herramientas/recordatorios.py, herramientas/meta_ads.py.

## Señal de detección
Estás por cerrar un /actualizar → buscá los respaldos de esa corrida, hacé diff contra lo nuevo y
devolvé lo propio antes de decir que quedó instalado; el "[error] credenciales" en
metodo-6c/.venv/PIL es falso positivo.
