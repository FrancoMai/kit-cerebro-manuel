---
description: Corre el loop del jardinero (curaduría autónoma del vault) según _plantillas/jardin.md
---

**UBICACION DEL VAULT: `~/cerebro`.** Esta sesion puede estar abierta en cualquier
carpeta. Antes de hacer nada, trabaja SIEMPRE contra `~/cerebro`: todos los `git`,
lecturas y escrituras van ahi (usa rutas absolutas o `git -C ~/cerebro`). Si el
vault no existe, DETENTE y avisa.

Carga y ejecuta al pie de la letra el prompt en `_plantillas/jardin.md`. Ese
prompt manda sobre esta descripción; CLAUDE.md manda sobre ambos. No crees
contenido nuevo, no investigues, no borres nada — solo cura lo que ya existe,
siguiendo exactamente los permisos PUEDES / NO PUEDES y las reglas de parada
ahí descritas.

**GUARDAR SIN ENGORDAR (Franco 2026-12-03, regla dura, ver CLAUDE.md 'Antes de escribir'):** cada cosa a SU lugar: procedimiento -> la skill o agente que lo ejecuta; caso, historia, IDs -> nota de 02-notas/ o la leccion; lo que debe pasar siempre -> hook o script, probado con caso real, nunca por obediencia; a CLAUDE.md solo el NUCLEO de una regla (1-3 lineas, con numero y "(Franco, fecha)") y el detalle en [[claude-md-detalle-2026-12-03]] o una nota enlazada; a MEMORY.md solo un enlace en la seccion de su tema (nunca repetir CLAUDE.md); al INDEX de lecciones una linea senal + nucleo + [[enlace]]. Si ya existe, UPDATE en el mismo lugar. Topes: CLAUDE.md 40 KB, MEMORY.md 15 KB, INDEX.md 40 KB: si un guardado los pasa, compactar ANTES de sumar (texto viejo textual a la nota de detalle, memory/archivo/ o 99-archivo/, nunca se borra).

**CANDADO-ORDEN (Franco 2026-12-11: muchos chats guardando a la vez sin pisarse).** La parte lenta va EN PARALELO sin candado: pensar que guardar, grep, y escribir notas/lecciones NUEVAS propias. Antes de tocar CUALQUIER archivo compartido (HOT.md, MOCs, INDEX.md, diario, registros, CLAUDE.md, MEMORY.md) y antes del commit: `py -3 ~/herramientas/orden-candado.py tomar` (espera su turno solo). Con el candado: RELEER cada compartido recien ahi (otro chat pudo cambiarlo), sumar lo tuyo encima (si otro chat ya guardo lo mismo = NOOP o UPDATE, nunca duplicar), stage-mio, commit. Despues, SIEMPRE (tambien si algo fallo): `py -3 ~/herramientas/orden-candado.py liberar`. Con candado tomado no se piensa: solo editar compartidos y commitear (segundos).

