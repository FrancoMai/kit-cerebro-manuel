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

# Propuesta: no automatizar envios a clientes sin orden escrita

**Senal de deteccion:** estas por crear, programar o describir como activa una tarea que envia mails a clientes (Gmail, atencion, respuestas), o leiste un procedimiento que dice "tarea diaria ... PENDIENTE" y vas a tratarlo como armado.

**Causa raiz:** el procedimiento de atencion mezclaba "pendiente" con "activo", y Claude tomo un envio puntual por orden implicita sin pedir horario ni confirmacion. Un envio a cliente es irreversible y no es una orden de Franco por defecto.

**Leccion (para 04-lecciones, no escrita aun):**

---
created: 2026-11-12
tags: [cerebro-ia, ofertas]
status: propuesta
type: leccion
source: yo, sesion 2026-11-12 (correccion de Franco)
---

# Atencion: no automatizar envios a clientes sin orden escrita

## Punto clave
- Una tarea programada que responde o envia mails a clientes NO existe hasta que Franco la pida por escrito. "PENDIENTE" en un procedimiento = NO activa.
- Un envio puntual a clientes solo se hace con la orden del momento de Franco, con destinatario, texto y horario confirmados.

## Que paso
En la sesion de atencion Gmail se respondio a tres clientes ejecutando un script por el Chrome de trabajo. Franco nunca pidio automatizar. El procedimiento decia "Tarea diaria a las 18:00: PENDIENTE" y se leyo como si estuviera armada. Verificado en el Programador de tareas: no habia ninguna tarea de atencion ni Gmail.

## Accion
1. Antes de decir que un proceso "corre", "esta armado" o "se ejecuta a las X", verificar en el Programador de tareas (Get-ScheduledTask) y mostrar el resultado.
2. Si el texto dice PENDIENTE, NO ACTIVA o similar: tratarlo como no activo. No crear la tarea sin orden escrita de Franco.
3. Antes de enviar a un cliente: pedir horario y confirmacion, y pasar el borrador por atencion-auditor con APROBAR (ver [[2026-11-07-atencion-prometio-reenvio-sin-verificar]]).

## Relacionado
[[2026-11-07-atencion-prometio-reenvio-sin-verificar]], [[2026-11-12-gmail-verificar-envio-en-enviados-y-buscar-hilo-por-texto]]

---

**Linea de INDEX propuesta (04-lecciones/INDEX.md, area ofertas / atencion):**
- **Estas por crear o describir como activa una automatizacion que envia mails a clientes** -> no existe sin orden escrita de Franco; "PENDIENTE" = no activa; envio puntual solo con su orden del momento y horario confirmado. [[2026-11-12-atencion-no-automatizar-sin-orden]]

**Linea de checklist propuesta (02-notas/reglas-de-franco-para-agentes.md, seccion Checklist aprendido):**
- 2026-11-12 | atencion-gmail / todo agente | No crees ni describas como activa ninguna automatizacion que envie mails a clientes sin orden escrita de Franco; "PENDIENTE" = no activa. [[2026-11-12-atencion-no-automatizar-sin-orden]]

**Parche de procedimiento (no aplicado, Franco decide):**
- Archivo: 02-notas/procedimiento-atencion-gmail-<mail-soporte>.md, linea 24.
- Cambiar "Tarea diaria a las 18:00 en segundo plano: PENDIENTE (Programador de tareas de Windows). Se arma despues de probar a mano con 3 mails." por "Tarea diaria a las 18:00: NO ACTIVA. Prohibido crearla o describirla como activa sin orden escrita de Franco. Hoy solo hay envios puntuales con su orden del momento."

**Recurrencia:** primera vez para esta causa (automatizar sin orden). Los 2026-11-07 y 2026-11-12 existentes son de verificacion de envio, no de orden. No es 3er strike: no hace falta agente nuevo.
