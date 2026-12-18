---
type: nota
created: 2026-12-11
tags: [finanzas, ofertas]
status: activa
moc: "[[moc-productos-digitales]]"
source: "Franco, sesion 2026-12-11 (aplica lo del video 'Stripe me bloqueo USD 22.447', youtube KwAFLeW4aiE, salvo mover ventas de golpe y LLC a familiares)"
---

# Salud de la cuenta Stripe: que no la cierren

## Punto clave
Stripe cierra cuentas sin avisar el motivo y retiene la plata. Las 3 causas conocidas: vender un producto que no le informaste, página de la LLC desactualizada y verificación de identidad o de la LLC sin completar. Se suma: más disputas de las permitidas y rechazos altos en Impul Pay (Whop), que matan ventas.

## Reglas (Franco, 2026-12-11)
1. RECHAZO POR PASARELA: toda tienda con Impul Pay se mide a diario (03:20): rechazados / intentos de pago. Más de 10% en 2 días cerrados con 5+ intentos, o el doble que con Stripe = volver a Stripe verificado. Referencia del video: Stripe ~4%, Whop 40-70% (dato de terceros, sin verificar).
2. GANADORA = INFORMAR: toda oferta con ROAS real >=1,8, escalada (5+ mercados) o 100+ ventas/día se agrega (a) en la página de la LLC (sitio de negocio de Impultienda, impultienda_ver_sitio_negocio + verificar) y (b) en Stripe (Configuración > Detalles de la empresa / descripción de productos). Sin eso, no se escala.
3. TAREAS PENDIENTES DE STRIPE: cada semana revisar "Resumen de cuenta" / tareas pendientes (pasaporte, datos de la LLC). Lo que pueda cargar Claude, lo carga; lo que solo puede Franco (documento, login) = Telegram URGENTE en una línea.
4. DISPUTAS: tasa mensual de disputas de Stripe < 0,75% (tope de la industria ~0,8-0,9%, terceros). Con 0,6%+ = alarma y reforzar entrega y atención.
5. PLATA EN STRIPE: pagos automáticos diarios (ya activos, [[stripe-velocidad-de-pagos-y-pago-instantaneo]]); con pago instantáneo habilitado, retirar a diario. Saldo pendiente > 2 días de ventas = alarma.
- Lo NO adoptado: mover ventas de golpe a una cuenta nueva (no aplica) y abrir LLC a nombre de terceros (Franco: no se hace).

## Automatizado
- Regla 1: dentro de Cerebro-Pasarelas-Seguimiento 03:20 (_staging/pasarelas-auditoria-2026-12-10/pedido-seguimiento.md).
- Reglas 2-5: tarea Cerebro-Stripe-Salud, miércoles 03:50 AR (~/herramientas/stripe-salud-semanal.cmd, pedido _staging/stripe-salud/pedido-semanal.md). Corrida unica completa: Cerebro-Stripe-Salud-22dic, martes 22/12 03:50 (pedido-22dic.md, Franco 2026-12-18).

Relacionado: [[regla-impulpay-o-stripe-por-pais]] [[procedimiento-contracargos-diario]]
