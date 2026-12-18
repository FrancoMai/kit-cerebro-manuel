---
type: nota
created: 2026-10-21
tags: [productos-digitales]
source: "Lautaro, cerebro propio (limite 0,80 % y frecuencia: criterio suyo, sesion 2026-10-14; metodo: Claude en el admin de Shopify, Stripe y Gmail, 2026-10-14 a 2026-10-20), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Contracargos: limite 0,80 % y como responderlos"]
---

# Contracargos: limite 0,80 % y como responderlos

## Punto clave
Criterio de Lautaro (2026-10-14): ninguna tienda Shopify puede llegar a 0,80 % de
contracargos (30 dias), salvo una tienda muy nueva; se revisan todas cada 2 dias, todo reporte
de una tienda trae la tasa con su fuente y el accionable es responderlos. Alerta desde 0,60 %.
En digital se ganan con el registro de descargas y el consentimiento de la app de entrega.

## Detalle
- Como mide Shopify: contracargos / pedidos de Shopify Payments en 30 dias (PayPal va
  aparte). Se ve en Configuracion -> Pagos -> Monitoreo de contracargos. No hay umbral
  oficial publicado; en foros se habla de ~1 %. Con menos ventas la tasa sube sola.
- Patron tipico en producto digital: "no recibido / no reconozco el cobro" en compras ya
  descargadas; cliente de una sola compra, riesgo bajo, entregado al minuto, trafico de
  Facebook/Instagram. No depende del pais.
- Pruebas que sirven (app de entrega LDT, por pedido): "Download proof" (fecha, IP,
  dispositivo) y "Download consent proof" (renuncia al desistimiento aceptada antes de
  descargar). Motivo en Shopify: "El titular recibio el producto o el servicio". No adjuntar
  capturas de la landing ACTUAL si muestran algo que no existia el dia de la compra.
- Caso debil (0 descargas, mail de entrega rebotado): igual se pelea (orden de Franco, 2026-10-23,
  regla 34); primero reenviar el acceso y adjuntar esa prueba. Nunca se reembolsa.
- Consultas ("no fui yo", "esperaba algo fisico"): se contestan en el idioma del cliente, con
  las pruebas, sin ofrecer reembolso, antes de que escalen. Lautaro no quiere reembolsos
  preventivos (2026-10-14).
- Nombre en el resumen de la tarjeta (Shopify Payments, EE. UU.): 2-19 caracteres y tiene que
  incluir el nombre de la tienda, la empresa o la URL; si no, Shopify lo cambia solo. Un nombre
  generico solo de rubro (tipo "juego digital") fue rechazado.
- No es solo Shopify: las disputas de Stripe de los cobros de Impultienda llegan por mail y
  nadie las mira en un panel. Sumarlas al control con su vencimiento; la que vence en menos de
  7 dias va primero. Sin respuesta se pierden solas.
- Permisos: responder pide acceso de colaborador con Pedidos y Pagos en esa tienda (o la sesion
  de Stripe); si el perfil de Chrome no lo tiene, se le pide a Lautaro.

## Aplicacion
En cada control: tasa 30 dias por tienda con su fuente, disputas que necesitan respuesta con su
plazo (Shopify y Stripe), y responderlas con las pruebas de la app de entrega. Alerta si una
tienda pasa 0,60 %. Enviar la respuesta es accion sobre plata: se prepara y la confirma Lautaro
si el no lo delego.
