---
type: leccion
created: 2026-10-18
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-18, area finanzas en su indice), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 1
validada: 2026-10-18
moc: moc-meta-ads
---

# Cuenta de Meta frenada por pago: no reintentar, y como (y si) se llega a un humano

## Punto clave
- Cuenta desactivada por pago: NO tocar "Pagar ahora" en repeticion. Si ya hay bloqueo, esperar a que pase y hacer UN solo intento. El cobro sale primero de los fondos prepagos. - Camino que SI llego a personas: Administrador de anuncios -> Ayuda (barra izquierda) -> Chats -> el chat de Meta Pro. Si pausan el chat ("parece que no estas disponible"), un mensaje corto lo reanuda.


## Qué pasó
Una cuenta publicitaria quedo desactivada por un saldo chico impago. El dia anterior hubo ~10
intentos de cobro con distintas tarjetas y medios, casi todos con error. Eso disparo un bloqueo:
"Alcanzaste el numero maximo de veces que puedes reintentar realizar el pago. Vuelve a intentarlo
en 24 horas". Desde ahi, aunque la cuenta tenia fondos prepagos cargados, "Pagar saldo actual"
fallaba siempre.
- El asistente de Meta AI intento "procesar el pago interno" dos veces y devolvio "no hay
  facturas pendientes para cobrar" mientras la cuenta seguia desactivada: es el bloqueo, no que
  este saldada.
- El formulario "Obtener ayuda" de Facturacion con categoria "Error en el pago" se colgaba con
  error 500 del lado de Meta (4 intentos). El asistente de IA NO deriva a humanos.
- Desenlace: con la deuda ya pagada de los fondos, la cuenta seguia UNSETTLED. La destrabaron
  PERSONAS por el chat de Meta Pro del Administrador (Ayuda -> Chats), escalando de agente a
  especialista: insistiendo en "hoy", volvieron a liquidar el saldo con los fondos y la cuenta
  paso a ACTIVE (verificado por el conector). El pago fallido viejo trababa la actualizacion.
- En ese chat escribian a la vez Lautaro y Claude: el texto de uno quedo pegado al del otro.

## Por qué pasó
Cargar fondos no paga la deuda vieja; cada intento manual de pago durante la ventana la reinicia.
Pedirle "hablar con un agente" al asistente de IA, o al formulario por "Error en el pago", no es
el camino: uno no deriva nunca, el otro se rompe.

## Cómo evitar
- Cuenta desactivada por pago: NO tocar "Pagar ahora" en repeticion. Si ya hay bloqueo, esperar
  a que pase y hacer UN solo intento. El cobro sale primero de los fondos prepagos.
- Camino que SI llego a personas: Administrador de anuncios -> Ayuda (barra izquierda) -> Chats
  -> el chat de Meta Pro. Si pausan el chat ("parece que no estas disponible"), un mensaje corto lo
  reanuda. Pedido concreto que funciono: "reintenten liquidar el saldo pendiente con los fondos,
  hoy". No aceptar "se cobra el dia de facturacion": insistir en que el negocio esta parado y
  pedir que lo escalen. De madrugada o fin de semana puede no haber nadie.
- Alternativa que abrio un formulario con boton "Chat": Facturacion -> "Obtener ayuda" ->
  describir el problema como cuenta restringida/desactivada + metodo de pago restringido -> el
  asistente clasifica en "Activo desactivado o restringido" -> elegir el activo.
- Chat compartido con otra persona: antes de escribir, leer la caja; si tiene texto, no mandar.
- El pago, la verificacion de identidad y los datos de tarjeta los hace el dueno de la cuenta:
  Claude llena texto y sostiene el chat, no ingresa credenciales ni numeros de tarjeta. Una
  captura adjunta muestra solo los ultimos 4 digitos.
- Verificar por el artefacto: "no se cobro" = saldo sigue > 0 en Facturacion; "enviado" en el
  chat = aria-label "Mensaje enviado ... por Tu:" y la casilla vacia.

## Señal de detección
Estás por reintentar un pago en una cuenta de Meta desactivada, o por pedirle un humano al
asistente de IA → no reintentes dentro de 24 h; humano real: Administrador -> Ayuda -> Chats
(Meta Pro); pedí que reintenten liquidar el saldo con los fondos e insistí. Pagos y tarjetas: el
dueño de la cuenta.
