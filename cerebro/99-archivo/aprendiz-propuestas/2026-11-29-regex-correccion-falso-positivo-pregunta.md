# Propuesta aprendiz: regex de correccion con falso positivo
- Senal: un hook toma como CORRECCION una pregunta ("podes encontrar algo a corregir?").
- Causa raiz: regex de palabra suelta (correg[ii]) sin excluir infinitivo ni pregunta.
- Accion: UPDATE 1 linea en 04-lecciones/2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero.md, "## Caso", al final:
  "Falso positivo: correg[ii] matcheaba 'corregir' en preguntas; arreglado con correg[ii](?!r). Todo regex de hook se prueba con 1 pregunta y 3 correcciones reales antes de dejarlo."
- INDEX y checklist: sin cambio (NOOP).
