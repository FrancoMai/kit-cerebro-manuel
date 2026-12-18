---
type: propuesta-aprendiz
created: 2026-11-12
tags:
  - cerebro-ia
status: propuesta
moc: moc-cerebro-ia
accion: ADD
---

# Propuesta: tarea programada pedida por Franco = armarla y verificarla en el Programador

**Senal de deteccion:** Franco pide una tarea programada explicita (diaria, a hora fija) y un texto de procedimiento dice "PENDIENTE", "se arma despues" o similar. Claude responde que no existe, o la deja como pendiente, en vez de armarla.

**Causa raiz:** un procedimiento escrito como "PENDIENTE" se tomo como estado real y no como pedido vigente; no hubo paso que cruzara el pedido de Franco contra el Programador de tareas (Get-ScheduledTask).

**Leccion (para 04-lecciones, no escrita aun):**

---
created: 2026-11-12
tags: [cerebro-ia]
status: propuesta
type: leccion
source: correccion de Franco, sesion 2026-11-12
---

# Tarea programada pedida por Franco: armarla y verificarla

## Punto clave
- Si Franco pidio una tarea programada (diaria, hora fija), la orden ya es escrita: se arma en el mismo turno.
- Un "PENDIENTE" en un procedimiento no es una orden ni una tarea. Antes de decir que no existe, buscar en el chat y en el panel si ya estaba pedida.
- Cumplido = tarea visible en Get-ScheduledTask con su hora, mas una corrida de prueba. Una nota no cuenta.

## Que paso
El procedimiento de atencion-gmail decia "Tarea diaria a las 18:00: PENDIENTE". Claude lo tomo como pendiente, no la armo y respondio que no existia ninguna tarea. Franco ya la habia pedido ("como ya te dije").

## Accion
1. Buscar el pedido en el chat y en el panel antes de responder.
2. Armar la tarea: script + prompt, disparador diario a la hora pedida, StartWhenAvailable para que corra al perder la hora.
3. Prueba en seco (ATENCION_DRY=1) antes de programarla.
4. Verificar con Get-ScheduledTask. Si el envio es automatico, sigue condicionado al APROBAR de atencion-auditor.
5. Distincion: la leccion 2026-11-12-atencion-no-automatizar-sin-orden frena automatizar SIN orden escrita. Aca la orden existe.

## Relacionado
[[2026-11-12-pedido-recurrente-se-convierte-en-tarea-automatizada]]

---

**Linea de INDEX propuesta (04-lecciones/INDEX.md, area cerebro-ia):**
- **Franco pide una tarea programada (diaria, hora fija) o un procedimiento dice "PENDIENTE" de algo que pidio** -> armar la tarea en el mismo turno, probarla en seco y verificarla con Get-ScheduledTask antes de decir listo. [[2026-11-12-atencion-tarea-diaria-18hs-pedido-explicito]]

**Linea de checklist propuesta (02-notas/reglas-de-franco-para-agentes.md, Checklist aprendido):**
- 2026-11-12 | atencion-gmail y todo agente | Si Franco pidio una tarea programada, armala y verificala con Get-ScheduledTask antes de decir listo; un "PENDIENTE" de procedimiento no cuenta. [[2026-11-12-atencion-tarea-diaria-18hs-pedido-explicito]]

**Parche de procedimiento:** 02-notas/procedimiento-atencion-gmail-<mail-soporte>.md, linea 24: reemplazar "Tarea diaria a las 18:00 en segundo plano: PENDIENTE" por "ACTIVA (Programador de tareas, hora 18:00, verificada el FECHA)" una vez creada y verificada.

**Recurrencia:** 1a vez para esta causa. No es 3er strike, no hace falta agente nuevo.

**Nota para auditor-aprendizajes:** solapa con la propuesta 2026-11-12-pedido-recurrente-se-convierte-en-tarea-automatizada.md (misma causa, mismo dia). Conviene fusionar en una sola antes de guardar, para no duplicar la linea de INDEX.
