---
type: leccion
created: 2026-10-18
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-18 sobre su bot de Telegram, recurrencias hasta 2026-10-21), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 2
validada: 2026-10-21
moc: moc-cerebro-ia
---

# Mensajes al celular: solo resultado o pedido; y una orden corta no revierte una pausa

## Punto clave
- Cada mensaje al celular es (a) el resultado, (b) una decision o accion que le toca a el, o (c) un bloqueo que lo necesita. Nada mas. Preferencias sin entregable: se aplican en silencio. Lo terminado, si se avisa, en UNA linea. El avance va en la terminal. - Una orden corta NO revierte una orden anterior suya (pausa, apagado) por inferencia.


## Qué pasó
- En la sesion del bot de Telegram, Lautaro pidio mensajes minimos y despues el profit del dia.
  Le llegaron tres mensajes que no le pedian nada ("Entendido.", "Calculando...", "ya te lo
  paso"). El segundo lo hizo preguntar "¿tengo que hacer algo?". Respuesta: "No me mandes
  mensajes de confirmacion si no tengo que hacer nada".
- 2026-10-19: Lautaro mando pausar una cuenta entera. Al rato escribio "Subi cbo mix" y se
  interpreto como prender y subir la CBO de esa cuenta. A los 30 min: "Noo apaga la cbo mix de
  esa cuenta"; habia CBO con ese nombre activas en otras dos cuentas.
- 2026-10-20: un chat termino con "ACCION REQUERIDA: confirmame vos aca". Lautaro contesto
  "Confirmo" tres veces por Telegram: le llegaron al bot, no a ese chat, y no sirvieron. En el
  mismo minuto habia otra pregunta abierta del bot que movia plata: "Confirmo" era ambiguo.
- 2026-10-20: pedirle a Lautaro que cargara un token tomo 6 idas y vueltas: el pedido salio en
  jerga, sin decir para que le servia ni si era urgente, y con el nombre de otro pixel (copiado de
  una nota vieja).
- 2026-10-21: Lautaro pauso a mano una CBO; 3 minutos despues contesto "Si" a dos preguntas de
  otro chat (prender esa CBO y usar APIMart) y el bot la prendio sin mirar quien la habia pausado.

## Por qué pasó
- Acusar recibo se tomo como cortesia; para el dueno es una notificacion mas en el celular.
- Una orden corta se leyo por inferencia sobre la ultima conversacion, no contra sus ordenes
  vigentes ni contra los nombres repetidos en otras cuentas.
- Un OK escrito en un canal no llega a otro chat.

## Cómo evitar
- Cada mensaje al celular es (a) el resultado, (b) una decision o accion que le toca a el, o
  (c) un bloqueo que lo necesita. Nada mas. Preferencias sin entregable: se aplican en silencio.
  Lo terminado, si se avisa, en UNA linea. El avance va en la terminal.
- Una orden corta NO revierte una orden anterior suya (pausa, apagado) por inferencia. Si el
  nombre existe en varias cuentas o lo unico que encaja es algo que el mando pausar: una pregunta
  de una linea ("¿la de la cuenta A o la de la B?") antes de tocar. Subir presupuesto no incluye
  prender lo pausado.
- Antes de prender una campana o conjunto pausado: ads_account_get_activity_logs (status) de esa
  cuenta. Si la pausa es de Lautaro (o del Administrador, "Power Editor") en las ultimas 24 h, no
  se prende con un "Si" suelto: "La pausaste vos a las HH:MM, ¿la prendo igual?". La pausa mas
  nueva manda sobre una pregunta vieja de otro chat.
- "Si"/"Confirmo" suelto con dos preguntas abiertas: no mover plata con el; decir en una linea a
  cual se tomo. Un OK que solo vale en un chat se pide asi: "escribilo en la Mac, en este chat".
- Pedirle algo tecnico: (1) que gana el, sin siglas; (2) si es urgente; (3) pasos numerados con
  los nombres de pantalla; el objeto con su nombre e ID leidos hoy en el artefacto.

## Señal de detección
Estás por mandar un mensaje al celular que no trae resultado, decisión ni pedido → no lo mandes.
Orden corta que choca con una pausa suya o nombra algo que está en varias cuentas → preguntá cuál
en una línea antes de tocar. Estás por prender algo pausado con un "Si" suelto → mirá en el
registro de actividad si lo pausó Lautaro.
