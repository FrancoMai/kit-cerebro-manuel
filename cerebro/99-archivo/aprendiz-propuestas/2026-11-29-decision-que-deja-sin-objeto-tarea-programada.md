# Propuesta aprendiz 2026-11-29 - decision que deja sin objeto una tarea programada
Senal: se registra una decision de Franco ("se deja asi", "no se hace", cambio de pasarela/mercado) y existe una tarea programada o nota de regla que la perseguia.
Causa raiz: el chat que registro la decision no barrio tareas programadas (Get-ScheduledTask Cerebro-*) ni notas de regla atadas a ella.
Caso: Cerebro-PayPay-Japon-Diario (2026-11-25) sigue corriendo tras decidir el 2026-11-26 dejar Japon con Stripe; linea 0000 de regla-impulpay-o-stripe-por-pais sin actualizar.
Leccion (ADD, 04-lecciones/2026-11-29-decision-de-franco-apaga-o-actualiza-tarea-programada.md):
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
## Punto clave
Toda decision de Franco que deja sin objeto una tarea programada se aplica en el mismo paso: Disable-ScheduledTask (o actualizar su prompt) y corregir la nota que la nombra. Verificar State=Disabled.
INDEX: - [cerebro-ia] Decision que cancela algo con tarea diaria -> apagar/actualizar la tarea y su nota de regla en el mismo paso. [[2026-11-29-decision-de-franco-apaga-o-actualiza-tarea-programada]]
Checklist: 2026-11-29 | todo chat | Decision que deja sin objeto una tarea programada: apagarla o actualizar su prompt y su nota de regla en el mismo paso. [[2026-11-29-decision-de-franco-apaga-o-actualiza-tarea-programada]]
Parche aparte (no leccion): hook-garantias-agentes.py da falso positivo con bloques fijos de regla (ej. NAVEGADOR regla 69) en prompts de tareas: excluir *.prompt.md o bloques citados de regla.
Accion: ADD. Ejecucion pendiente del orquestador: apagar Cerebro-PayPay-Japon-Diario y actualizar linea 0000 de la nota.
