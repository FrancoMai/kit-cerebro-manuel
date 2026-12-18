# Propuesta aprendiz 2026-11-24: hook-garantias falso positivo "Franco corrigio"
- Senal: el hook stop dice "Franco corrigio algo" y Franco solo dio una orden o pregunto estado (clon S/O FR, 3 disparos).
- Causa raiz: el detector toma como mensaje de Franco texto que no lo es (notificaciones de tareas en segundo plano, hand-backs, system-reminders) o palabras sueltas de la orden.
- Accion: UPDATE de [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]] (misma causa, 3er caso = recurrencia: checklist en el hook, no agente nuevo).
- Leccion (agregar): "Correccion" = solo turnos type=user escritos por Franco sin task-notification, system-reminder ni hand-back, Y con frase explicita (no, mal, te dije). Orden o pregunta no cuenta.
- Parche: herramientas/hook-garantias-agentes.py, funcion que detecta correccion: filtrar esos prefijos antes del match y exigir frase explicita; probar con el transcript del clon S/O FR (debe dar 0).
- Checklist (2026-11-24, hook-garantias-agentes): Correccion = solo mensaje real de Franco con frase explicita; avisos y ordenes no. [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]]
