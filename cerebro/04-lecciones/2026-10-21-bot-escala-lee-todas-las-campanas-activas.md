---
type: leccion
created: 2026-10-21
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-21 sobre su bot de escala), destilada para Nahue 2026-10-21; ampliada con la sesion de Franco 2026-10-25 (bot de presupuesto en Windows)"
status: activa
recurrencias: 2
validada: 2026-10-25
moc: moc-meta-ads
---

# El bot actua sobre lo que lee: la cuenta entera, lo apagado, lo hecho a mano y un token vivo

## Punto clave
- Cada vuelta lee TODAS las campanas activas de la cuenta, sin filtro de ids; la que no esta en el plan se agrega o se avisa. - El bot salta todo lo que no este ACTIVE/IN_PROCESS (ya implementado en escala_madrugada.py). - Todo cambio a mano de algo que maneja el bot se registra con `escala_madrugada.py anotar --objeto ID --nombre N --previo X --objetivo Y --motivo "..."`;


## Qué pasó
- (21/10, Lautaro) De madrugada se crearon a mano cinco CBO nuevas en una cuenta con bot. El archivo de
  reglas del bot solo listaba una ABO, asi que las vueltas no las leyeron: a la tarde llevaban mucho
  gasto con ROAS ~0,5 sin una sola regla aplicada.
- (25/10, Franco) Tres fallas del bot de presupuesto en Windows el mismo dia: (1) Claude bajo VENECIA FR
  de 15 a 12 USD por el conector y el bot, que solo mira su propio log, la bajo OTRA vez a 9,6 minutos
  despues; (2) el bot siguio bajandole el presupuesto a la campana de Argentina que Franco ya habia
  pausado; (3) el token pegado en la terminal era del Explorador de Meta y vencio a las 12:00 ART: el bot
  quedo muerto ~3 h sin avisar (la tarea decia resultado 0), y despues el token nuevo leia pero no
  escribia (error 200, faltaba "Administrar campanas" para el usuario de sistema).

## Por qué pasó
Se confio en la lista y en el log del bot (un proxy) en vez de mirar la cuenta (el artefacto). Lo que se
cambia fuera del bot, lo que el dueno apaga y el estado del token no entran solos a su cabeza.

## Cómo evitar
- Cada vuelta lee TODAS las campanas activas de la cuenta, sin filtro de ids; la que no esta en el plan
  se agrega o se avisa.
- El bot salta todo lo que no este ACTIVE/IN_PROCESS (ya implementado en escala_madrugada.py).
- Todo cambio a mano de algo que maneja el bot se registra con
  `escala_madrugada.py anotar --objeto ID --nombre N --previo X --objetivo Y --motivo "..."`; anotarlo
  en el diario NO alcanza (el bot no lo lee).
- Token del bot: nunca uno corto del Explorador. Usuario de sistema, rol Empleado, con las cuentas
  asignadas y "Administrar campanas", vencimiento "Nunca" (doc de Meta: Install Apps, Generate, Refresh
  and Revoke Tokens); uno por negocio ("2000 recetas" cubre francia y 2 ESCALA GLOBAL). En Windows vive en
  la variable de usuario META_TOKEN (`setx`). Un 190/463 en el log = token vencido.
- "Resultado 0" de la tarea programada no prueba que opero: leer el log y una cuenta por la API.
- Al editar el script del bot por rangos de texto, el rango puede llevarse una funcion ajena (26/10: borre
  `_descubrir` y la vuelta fallo con NameError; `ast.parse` dice "sintaxis ok" igual). Despues de cada edicion,
  una vuelta real o simulacro completa y leer el log; `ast.parse` no alcanza.
- Para "venta nueva" el bot compara con el registro VIVO de hace 3 h, no con el ultimo: contar contra el
  ultimo registro (o contra simulacros) se come las ventas que llegan durante la espera. Si la tarea queda
  "En cola" o no repite, re-crear el disparador (Set-ScheduledTask) y comprobar la siguiente corrida en el log.

## Señal de detección
Estás por cambiar a mano un presupuesto o puja que maneja el bot, o por leer una cuenta del bot filtrando
por ids que ya conocés, o por dar el bot por andando porque la tarea dice 0 → registrá el cambio con
`anotar`, listá todas las campañas activas y mirá el último renglón del log.
