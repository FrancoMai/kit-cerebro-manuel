---
type: propuesta-aprendiz
created: 2026-12-08
tags: [cerebro-ia]
status: propuesta
accion: UPDATE
moc: moc-cerebro-ia
---

# Apagar una automatizacion = barrer todas sus referencias en el mismo turno

## Senal de deteccion
Franco pide apagar o cambiar una tarea programada (Cerebro-Whop-Semanal, Vipps, 2026-12-08). Claude apaga el scheduler, deja HOT.md y la tabla de automatizaciones diciendo que sigue activa, y pregunta si quiere corregirlo. Franco: "vos tenes que actualizar todo lo necesario cuando te pida que hagas algo... no me preguntes mas esas cosas".

## Causa raiz
Claude trata el apagado como el acto final, no como un cambio de estado que el cerebro debe reflejar; y duda si corregir la referencia (regla 12: lo reversible se decide y se avanza).

## Leccion (UPDATE de 2026-12-02-regla-nueva-no-llega-si-el-molde-o-la-tarea-no-cambian)
Regla de ampliacion, ya existe la base (barrer moldes); falta el caso de APAGAR:

Al APAGAR, cambiar o crear una tarea programada, bot o procedimiento, el cerebro queda con la verdad nueva en el mismo turno. Sin preguntar:
1. grep del nombre de la tarea y de su tema en HOT.md, 02-notas (tablas de automatizaciones), herramientas/*.prompt.md, skills y memoria.
2. Corregir cada referencia que diga otra cosa: prefijo "DESACTIVADA <fecha> (Franco): NO EJECUTAR"; quitar frases tipo "sigue hasta que...", "lo revisa sola", "reporta por Telegram".
3. Verificar por archivo, no por log: grep de la frase vieja debe dar 0.
4. Cerrar con una linea: "Actualice: <archivos>".

## Punto clave
Apagar la tarea no termina el pedido: el cerebro, los prompts y la memoria tienen que decir lo mismo que el scheduler. Corregir todo en el mismo turno, sin preguntar, y avisar en una linea.

## Linea de INDEX (UPDATE de la linea 77, reemplaza "crear o editar una tarea programada")
- **Estas por crear, editar o APAGAR tarea, bot o procedimiento** -> barrer HOT.md, tablas, prompts y memoria, sin preguntar + [[2026-12-02-regla-nueva-no-llega-si-el-molde-o-la-tarea-no-cambian]]

## Linea de checklist aprendido (2026-12-08, agente afectado: Claude en cualquier turno de automatizacion)
AUTOMATIZACION: al apagar, cambiar o crear tarea, bot o procedimiento, barrer HOT.md, tabla, prompts y memoria en el mismo turno, sin preguntar. [[2026-12-02-regla-nueva-no-llega-si-el-molde-o-la-tarea-no-cambian]]

## Parche exacto (regla dura de CLAUDE.md: PROPAGAR A LOS MOLDES)
- CLAUDE.md, linea "PROPAGAR A LOS MOLDES" (Franco 2026-12-02): agregar tras "toda regla o correccion va a los moldes": "y todo apagado, cambio o alta de tarea programada, bot o procedimiento (Franco 2026-12-08)".
- Nota 2026-12-02-regla-nueva-no-llega...md, seccion "Como evitar": agregar la vinea "- Apagar o cambiar una tarea: barrer HOT.md, tabla de 02-notas/procedimiento-automatizaciones-madrugada.md, prompts y memoria en el mismo turno; sin preguntar (Franco 2026-12-08)."

## Moldes a cambiar
Busqueda: `py -3 ~/herramientas/propagar-regla.py buscar "automatizacion tarea apagar"` y `buscar "Cerebro-Whop"`.

Ya corregidos (VERDE, no tocar):
- ~/cerebro/HOT.md linea 24: ya dice "DESACTIVADA 2026-12-08"; Franco corrigio la linea.
- ~/cerebro/02-notas/procedimiento-automatizaciones-madrugada.md linea 29: ya dice DESACTIVADA 2026-12-08.
- ~/herramientas/whop-semanal.prompt.md linea 1: ya dice "DESACTIVADA 2026-12-08 (Franco): NO EJECUTAR".
- Memoria feedback-actualizar-todo-al-cambiar-automatizacion.md: ya existe.

Pendiente (contradice la regla):
- ~/herramientas/whop-verificacion-horaria.prompt.md linea 11, texto viejo: "NO se apaga por fecha: sigue hasta que Whop resuelva todo." Nuevo: "Tarea DESACTIVADA 2026-11-19 (Franco): NO EJECUTAR; solo si Franco la reactiva." Patron viejo para `propagar-regla.py viejo`: "NO se apaga por fecha".
- ~/herramientas/whop-verificacion-horaria.prompt.md linea 1: sumar al tope "DESACTIVADA 2026-11-19 (Franco): NO EJECUTAR."
- ~/cerebro/CLAUDE.md, linea "PROPAGAR A LOS MOLDES": sumar el parche de arriba (Franco 2026-12-08). Se hace con el auditor, no se edita desde aca.
- ~/cerebro/04-lecciones/2026-12-02-regla-nueva-no-llega-si-el-molde-o-la-tarea-no-cambian.md, seccion "Como evitar": sumar la vinea del parche (UPDATE, no nota nueva).
- 04-lecciones/INDEX.md linea 77: reemplazo de arriba.

Sin cambio (NOOP): ~/herramientas/whop-verificacion-revision.prompt.md (tarea unica ya corrida, sin proxima fecha); ~/herramientas/archivo-tareas/LEEME.md (ya dice reemplazada); ~/herramientas/salud-tareas.py (solo mapea nombre a log).

## Recurrencia
Segunda vez: la misma causa (molde que no se barre tras un cambio) aparecio el 2026-12-02 y el 2026-12-08. Tercera vez = checklist dentro de CLAUDE.md o del aprendiz, no agente nuevo.
