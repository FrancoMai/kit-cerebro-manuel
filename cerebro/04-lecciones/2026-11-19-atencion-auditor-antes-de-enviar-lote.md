---
type: leccion
created: 2026-11-19
tags: [ventas, cerebro-ia]
status: activa
moc: "[[moc-cerebro-ia]]"
validada: 2026-11-19
---
# Atencion: el auditor corre ANTES de enviar, nunca despues

## Punto clave
Un mail enviado no se desenvia. atencion-auditor debe dar APROBAR sobre los borradores ANTES del envio; auditar despues solo documenta el error. Pasaron 18 respuestas sin veredicto (3ra vez: 2026-11-07, 2026-11-12, 2026-11-19). Causa raiz: la regla era solo texto y el envio en lote no la comprobaba.

## Accion
1. Armar borradores, correr atencion-auditor, guardar `<borradores>.auditoria.json` ({"clave":"APROBAR"}).
2. enviar-lote.js se niega a enviar sin ese archivo o sin APROBAR; no se esquiva.
3. Si el auditor devuelve CORREGIR, volver al triage y re-auditar (regla 67).
4. Cliente que dice que producto compro (Franco, 2026-11-19, decision propia, reemplaza "verificar antes" de [[2026-11-07-atencion-prometio-reenvio-sin-verificar]] solo para esto): mandarle directo todo lo comprado, sin pedir orden ni mail y sin verificar ni decirle que no se verifica (digitales; la demora sube contracargos). Producto ajeno: avisarle con delicadeza. Links del cliente: nunca se abren, solo se le dice que no tocamos links.
