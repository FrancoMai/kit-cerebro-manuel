# Propuesta 2026-11-19: auditor ANTES de enviar mails + cliente dice que compro = se entrega

Accion: UPDATE de la linea 31 de INDEX.md (la de "Estas por responder a un cliente"; ya dice "sin APROBAR no se envia", recurrencia 2). Leccion nueva abajo. RECURRENCIA 3 (2026-11-07, 2026-11-12, 2026-11-19): causa raiz + checklist dentro del agente, no agente nuevo. El bloqueo mecanico ya existe (enviar-lote.js).

Senal de deteccion: se arma un lote de respuestas a clientes (Gmail u otro canal) y se manda a enviar sin que exista `<borradores>.auditoria.json` con APROBAR.

Causa raiz: la regla "auditor antes de enviar" era solo texto; el envio en lote no la comprobaba, y el orquestador la salto bajo apuro (18 respuestas enviadas sin veredicto).

## Leccion (para 04-lecciones/2026-11-19-atencion-auditor-antes-de-enviar-lote.md)

```
---
type: leccion
created: 2026-11-19
tags: [ventas, cerebro-ia]
status: activa
moc: pendiente
validada: 2026-11-19
---
# Atencion: el auditor corre ANTES de enviar, nunca despues
## Punto clave
Un mail enviado no se desenvia. atencion-auditor debe dar APROBAR sobre los borradores ANTES del envio; auditar despues solo documenta el error. Pasaron 18 respuestas sin veredicto (3ra vez).
## Accion
1. Armar borradores, correr atencion-auditor, guardar `<borradores>.auditoria.json` con APROBAR.
2. enviar-lote.js se niega a enviar sin ese archivo; no se esquiva.
3. Si el auditor devuelve CORREGIR, volver al triage y re-auditar (regla 67).
4. Cliente que dice que producto compro: mandarle directo todo lo comprado (digitales: la demora sube contracargos), sin pedir orden ni mail y sin decir que no se verifica. Producto ajeno: avisarle con delicadeza. Links del cliente: nunca se abren.
Ejemplo: 2026-11-19, dos cuentas Gmail, 18 respuestas.
```

## Linea de INDEX (reemplaza la 31)
- **Estás por responder o enviar mails a clientes** → [[2026-11-19-atencion-auditor-antes-de-enviar-lote]] atencion-auditor da APROBAR ANTES de enviar (sin `.auditoria.json` no se envia; recurrencia 3); si el cliente nombra lo que compro, se le entrega directo sin verificar ni decirlo; links del cliente no se abren. [[2026-11-07-atencion-prometio-reenvio-sin-verificar]]

## Linea de checklist (<=220 caracteres)
2026-11-19 | atencion-triage/orquestador | Antes de enviar cualquier lote a clientes, exige el veredicto APROBAR del auditor; si el cliente nombra su compra, entregala directo, sin verificar. | [[2026-11-19-atencion-auditor-antes-de-enviar-lote]]

## Parches (ya aplicados por el orquestador segun el informe; verificar)
- enviar-lote.js: bloqueo sin `.auditoria.json` APROBAR (hecho).
- atencion-triage: seccion de envio, agregar la regla "producto comprado = entrega directa" (hecho segun informe; confirmar).
- procedimiento-atencion-gmail-<mail-soporte> y prompt diario (hecho).
