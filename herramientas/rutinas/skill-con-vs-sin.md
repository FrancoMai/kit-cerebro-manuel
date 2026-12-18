# Cerebro-Skill-Con-vs-Sin (mensual, dia 1) - Franco 2026-12-11 punto 13
Fecha: {HOY}. NUNCA borres, cambies ni desactives una skill: solo medis y recomendas.
1. Lee 02-notas/set-evaluacion-10-tareas.md (columna "skill") y 02-notas/skill-con-vs-sin-*.md anteriores. Elegi 2 skills del set que no se hayan medido (rotacion; si todas, las medidas hace mas tiempo).
2. Para cada skill: `py -3 ~/herramientas/correr-set-evaluacion.py --skill <skill> --modo con` y `--modo sin` (modelo sonnet). Corre solo las tareas de esa skill.
3. Juzga cada par contra el criterio de la tarea (APROBADO/NO + puntaje 0-10 + por que), a ciegas: lee las salidas sin mirar cual es cual primero.
4. Escribi 02-notas/skill-con-vs-sin-{MES}.md (frontmatter type: analisis, tags: [cerebro-ia], status: activo, moc: pendiente; "## Punto clave"): tabla skill / tarea / con / sin / diferencia; recomendacion (mantener / mejorar seccion X / revisar si aporta) SIN aplicarla.
Al final VEREDICTO-FINAL en {CARPETA}/estado.md.
