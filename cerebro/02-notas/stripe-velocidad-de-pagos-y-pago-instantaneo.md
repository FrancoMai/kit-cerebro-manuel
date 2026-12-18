---
type: nota
created: 2026-11-28
tags: [finanzas]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-28 (pedido de Franco: cobrar Stripe en el dia en Mercury). Verificado en vivo en el Dashboard de Stripe y en el chat de soporte (agentes humanos); limites del pago instantaneo de docs.stripe.com/payouts/instant-payouts"
---

# Stripe: velocidad de pagos a Mercury y pago instantaneo

## Punto clave
La cuenta Stripe <TU_LLC> (EE. UU.) cobra en automatico todos los dias a Mercury (Choice Bank ••1277), 2 dias habiles despues de la venta, sin comision. Es lo mas rapido que tiene hoy: el pago instantaneo NO esta habilitado y Stripe no dice cuanto hay que vender para habilitarlo. Avisa por mail cuando la cuenta califique.

## Estado verificado (2026-11-28)
- Configuracion > Liquidacion: transferencias automaticas diarias, divisa USD. No se toco.
- Demora: 2 dias habiles (delay_days). Pago al dia siguiente: no aparece como opcion en la cuenta.
- Pago instantaneo: no disponible. Lo decide el equipo de riesgo de Stripe segun historial; no se puede pedir ni forzar.
- Soporte (chat, agentes Drin e Ishita): no comparten el volumen necesario "por seguridad"; mandan mail cuando califique. Quedo pendiente la verificacion de identidad que ofrecieron: la hace Franco.

## Cuando llegue el mail de Stripe
1. Activar el pago instantaneo hacia la tarjeta de debito o la cuenta de Mercury (Choice/Evolve/Column figuran en la lista de bancos de Stripe). La tarjeta la carga Franco.
2. Ver la comision exacta en el Dashboard antes de confirmar. Limites segun la doc: 0,50 a 9.999 USD por pago, hasta 10 por dia y un tope diario.
3. Recomendacion: un solo retiro por dia, con monto fijado por Franco.

## Como entrar
Edge de Franco (Browser 1 en Claude in Chrome) con la sesion de Stripe abierta. El Chrome de trabajo no tiene la sesion de Stripe. El login y la verificacion de identidad los hace Franco.
