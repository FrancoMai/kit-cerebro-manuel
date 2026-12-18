---
type: propuesta-aprendiz
created: 2026-11-12
tags:
  - cerebro-ia
  - ofertas
status: propuesta
moc: moc-cerebro-ia
accion: ADD
---

# Propuesta: pedido recurrente de Franco = tarea automatizada armada y verificada

**Senal de deteccion:** Franco pide algo que se repite (todos los dias, a una hora fija, cada semana) y vos respondes con una frase o una nota en vez de crear la tarea programada. Tambien: el pedido ya estaba dado antes en el chat o en el panel y lo tratas como nuevo.

**Causa raiz:** el pedido recurrente se guardo como texto o como ejecucion manual y nunca se convirtio en tarea programada verificada; no hubo paso que lo comprobara contra el Programador de tareas antes de dar el pedido por cumplido.

**Leccion (para 04-lecciones, no escrita aun):**

---
created: 2026-11-12
tags: [cerebro-ia, ofertas]
status: propuesta
type: leccion
source: correccion de Franco, sesion 2026-11-12
---

# Pedido recurrente de Franco: tarea automatizada, no nota

## Punto clave
- Si Franco pide algo recurrente (diario, semanal, a hora fija), la orden ya es escrita: se crea la tarea programada en el mismo dia.
- "Ya te dije" o "como te pedi" de Franco = pedido vigente. Antes de responder, buscar en el panel y en el chat si ya estaba pedido.
- Cumplido = tarea visible en el Programador de tareas (Get-ScheduledTask) con su hora, mas un corrido de prueba. Una nota o un procedimiento no cuentan.

## Que paso
Franco pidio una tarea automatizada para responder a clientes todos los dias a las 18:00. No se creo, y el pedido quedo sin convertirse. Franco lo corrigio con "como ya te dije". Esto no es una orden nueva: es un pedido recurrente ya dado.

## Accion
1. Al recibir un pedido recurrente, anotarlo en el panel con estado "en curso" y crear la tarea programada en ese mismo turno.
2. Verificar la tarea por artefacto (Get-ScheduledTask y, si aplica, el log de salida) antes de decir "listo".
3. Si el pedido ya estaba y no esta creado, no preguntar de nuevo: crearlo y avisar en una linea que faltaba.
4. Distincion con [[2026-11-12-atencion-no-automatizar-sin-orden]]: esa leccion frena automatizaciones SIN orden escrita de Franco. Este caso SI tiene orden escrita; lo que falta es ejecutarla. Un procedimiento que dice "PENDIENTE" sin orden de Franco sigue sin activarse.

## Relacionado
[[2026-11-07-atencion-prometio-reenvio-sin-verificar]]

---

**Linea de INDEX propuesta (04-lecciones/INDEX.md, area cerebro-ia):**
- **Franco pide algo recurrente o a hora fija ("todos los dias a las X", "ya te dije")** -> crear la tarea programada en el mismo turno, verificarla en el Programador de tareas y avisar; una nota no cuenta como hecho. [[2026-11-12-pedido-recurrente-se-convierte-en-tarea-automatizada]]

**Linea de checklist propuesta (02-notas/reglas-de-franco-para-agentes.md, seccion Checklist aprendido):**
- 2026-11-12 | atencion-gmail / todo agente | Si Franco pide algo recurrente o a hora fija, crea la tarea programada y verificala en el Programador antes de decir que esta hecho. [[2026-11-12-pedido-recurrente-se-convierte-en-tarea-automatizada]]

**Parche de procedimiento:** no hay parche de agente. Sugerencia para Franco: revisar la linea del procedimiento de atencion que dice "Tarea diaria a las 18:00: PENDIENTE" y, si el pedido es vigente, reemplazarla por "Tarea diaria a las 18:00: ACTIVA (Programador de tareas, verificada el FECHA)" una vez creada.

**Recurrencia:** primera vez para esta causa (pedido recurrente no convertido en tarea). No es 3er strike: no hace falta agente nuevo.

**Aviso para el auditor-aprendizajes (PREGUNTAR probable):** esta propuesta contradice en apariencia la propuesta del mismo dia 2026-11-12-atencion-no-automatizar-sin-orden.md (que prohibe automatizar envios sin orden escrita). No se contradicen si se aplica la distincion del punto 4: orden escrita de Franco existe aqui. Conviene que Franco confirme antes de guardar ambas, para que el checklist no quede en conflicto.
