# Propuesta aprendiz 2026-11-30: decision cambiada sobrevive en prompts de tareas programadas
Accion: UPDATE (no ADD) de [[2026-11-09-regla-descartada-sobrevive-en-skills-y-hook-falso-positivo]] + su linea de INDEX (linea 103). Recurrencia: 4ta vez de la misma causa.

Senal: una tarea programada sigue pidiendo/ejecutando algo que Franco ya decidio distinto (caso: tarea diaria pide pasar un pais a otra pasarela que Franco dejo como estaba).
Causa raiz: al cambiar una decision se barrieron memoria/notas pero no los prompts de tareas programadas (~/herramientas/*.prompt.md) ni la nota de regla que la tarea lee.

## Texto a agregar en la leccion (seccion historial + Punto clave)
4ta vez (11-30): la decision de Franco (un pais queda con su pasarela actual) vivia solo en memoria; el prompt de la tarea diaria y la nota de regla seguian con el pendiente viejo y la tarea lo pedia cada dia.
Accion: al cambiar/descartar una decision, grep del termino tambien en ~/herramientas/*.prompt.md y en las notas de regla que esas tareas leen; actualizar o desactivar la tarea el mismo dia y anotarlo en el diario.

## Linea de INDEX (reemplaza el final de la linea 103, agregar)
 4ta (11-30): tambien barrer ~/herramientas/*.prompt.md de tareas programadas y la nota de regla que leen; tarea sin objeto = desactivarla.

## Checklist aprendido (len < 220)
- 2026-11-30 | todos | Si cambia una decision de Franco, grep el termino en herramientas/*.prompt.md y notas de regla; corregir o apagar la tarea. [[2026-11-09-regla-descartada-sobrevive-en-skills-y-hook-falso-positivo]]

## Parche concreto (no aplicado por el aprendiz)
- ~/herramientas/paypay-japon-diario.prompt.md: dejar de pedir el paso a Impul Pay (o desactivar Cerebro-PayPay-Japon-Diario 03:15 y sacarla del horario de la regla 72).
- 02-notas/regla-impulpay-o-stripe-por-pais.md, punto 0000: Japon = Stripe, decision de Franco 2026-11-26 (PayPay solo via Whop).
