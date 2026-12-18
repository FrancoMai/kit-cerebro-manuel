---
description: Extrae lecciones (formato Reflexion) de esta sesión y las guarda tras confirmación
---

**UBICACION DEL VAULT: `~/cerebro`.** Esta sesion puede estar abierta en cualquier
carpeta. Antes de hacer nada, trabaja SIEMPRE contra `~/cerebro`: todos los `git`,
lecturas y escrituras van ahi (usa rutas absolutas o `git -C ~/cerebro`). Si el
vault no existe, DETENTE y avisa.

Ejecuta el comando /aprende descrito en CLAUDE.md:

1. Revisa la sesión actual en busca de errores operativos o de negocio (tuyos o del humano) de los que un agente futuro se beneficiaría al saber.
2. Para cada candidato, redacta en formato Reflexion:
   - Qué pasó
   - Por qué pasó
   - Cómo evitar
   - Señal de detección (en segunda persona imperativa: "estás por hacer X → detente")
3. Decidí vos cuáles valen (decisión del dueño, 2026-10-12: NO preguntar). Escribí las que un agente futuro usaría para actuar distinto y que acercan al dueño a sus metas; descartá las que ya cubre un hook o una nota. NOOP sigue siendo válido si no hay ninguna.
4. Al terminar, contale al dueño en una lista corta cuáles guardaste, cuáles fusionaste y cuáles descartaste, y por qué.
5. Antes de escribir: grep en 04-lecciones/ por lecciones similares en la misma área.
   - Si no existe una similar: ADD — nueva nota en 04-lecciones/YYYY-MM-DD-<slug>.md (plantilla leccion.md) + línea nueva en 04-lecciones/INDEX.md (bajo el área correspondiente, señal primero).
   - Si existe una similar y esta la reafirma: incrementa `recurrencias` en la existente.
   - Si existe una similar y esta la contradice: SUPERSEDE — la nueva reemplaza, la vieja se mueve a 99-archivo/ con nota "Reemplazada por [[x]] el FECHA".
5b. **COMPUERTA DE TECHO — un área no crece sin descargar.** Antes de escribir un ADD,
   contá las lecciones ACTIVAS del área en `04-lecciones/INDEX.md` (las de la sección
   final "Ya son compuerta" NO cuentan). Si el área ya está en 8 o más, no escribas
   todavía: primero descargá una, en este orden de preferencia:
   - **(a) ¿Alguna ya es regla dura de CLAUDE.md o la ejecuta un hook?** → moverla a
     "Ya son compuerta", en UNA línea. Ya no depende de que alguien la lea: la máquina
     la aplica sola, y ocupando lugar en el índice sólo empuja a que no se lea ninguna.
   - **(b) ¿Dos lecciones comparten la misma causa raíz?** → fusionar por recurrencia;
     la absorbida va a `99-archivo/` con "Reemplazada por [[x]] el FECHA".
   - **(c) ¿La que ibas a escribir va por recurrencia 3+?** → no la redactes mejor:
     preguntate qué hook la vuelve innecesaria y escribilo en la misma sesión
     ([[2026-08-11-cerebro-ia-leccion-que-se-repite-pide-compuerta]]).
   Si ninguna se puede descargar, decíselo al dueño con el conteo y esperá. Sumar la
   número 9 sin descargar es exactamente cómo un área termina con el doble de
   lecciones y ninguna se lee.

**GUARDAR SIN ENGORDAR (Franco 2026-12-03, regla dura, ver CLAUDE.md 'Antes de escribir'):** cada cosa a SU lugar: procedimiento -> la skill o agente que lo ejecuta; caso, historia, IDs -> nota de 02-notas/ o la leccion; lo que debe pasar siempre -> hook o script; a CLAUDE.md solo el NUCLEO de una regla (1-3 lineas, con numero y "(Franco, fecha)") y el detalle en [[claude-md-detalle-2026-12-03]] o una nota enlazada; a MEMORY.md solo un enlace en la seccion de su tema (nunca repetir CLAUDE.md); al INDEX de lecciones una linea senal + nucleo + [[enlace]]. Si ya existe, UPDATE en el mismo lugar. Topes: CLAUDE.md 40 KB, MEMORY.md 15 KB, INDEX.md 40 KB: si un guardado los pasa, compactar ANTES de sumar (texto viejo textual a la nota de detalle, memory/archivo/ o 99-archivo/, nunca se borra).

5c. **La línea del INDEX es una SEÑAL, no un párrafo.** Máximo ~40 palabras: cuándo
   detenerse y qué hacer. El detalle vive en la lección. Si al agregar una señal nueva
   la línea pasa de ahí, es indicio de (c): esa lección pide compuerta, no más texto.

6. Si `recurrencias` llega a 2+ (mismo dolor dos veces) con la lección ya cargada: propón promoverla a regla dura numerada en CLAUDE.md y espera confirmación.
**CANDADO-ORDEN (Franco 2026-12-11: muchos chats guardando a la vez sin pisarse).** La parte lenta va EN PARALELO sin candado: pensar que guardar, grep, y escribir notas/lecciones NUEVAS propias. Antes de tocar CUALQUIER archivo compartido (HOT.md, MOCs, INDEX.md, diario, registros, CLAUDE.md, MEMORY.md) y antes del commit: `py -3 ~/herramientas/orden-candado.py tomar` (espera su turno solo). Con el candado: RELEER cada compartido recien ahi (otro chat pudo cambiarlo), sumar lo tuyo encima (si otro chat ya guardo lo mismo = NOOP o UPDATE, nunca duplicar), stage-mio, commit. Despues, SIEMPRE (tambien si algo fallo): `py -3 ~/herramientas/orden-candado.py liberar`. Con candado tomado no se piensa: solo editar compartidos y commitear (segundos).

7. Commit semántico ("aprende: <lección>"), como parte del mismo flujo de /orden
   si aplica. **STAGE-MIO: nunca `git add -A`, `git add .` ni `commit -a`. Lección nueva que creaste vos: `git add <ruta>`. Archivo COMPARTIDO (INDEX.md, nota/lección que ya existía, diario, HOT, MOCs): PROHIBIDO `git add`; va `py -3 ~/herramientas/stage-mio.py <ruta> <txt con SOLO las líneas que escribiste>` (txt en el scratchpad). Antes del commit, `git diff --cached` debe mostrar solo tus líneas; si aparece una ajena, `git restore --staged <ruta>` y repetir con stage-mio.** El push va **solo si hay remoto**; si no lo hay, el commit local ya es el guardado y se informa así, sin tratarlo como error.
   Stageá solo tus rutas de 04-lecciones/ (nunca -a, -A ni `.`): el árbol tiene cambios de otros chats.
