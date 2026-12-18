---
type: leccion
created: 2026-10-16
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-16, recurrencias hasta 2026-10-19), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 6
validada: 2026-10-19
moc: moc-meta-ads
---

# En Meta todo se verifica en el artefacto: bloqueos, soporte, lo que muestra un anuncio y si sigue aprobado

## Punto clave
- Antes de dar por perdido un pixel o un portfolio: abrir business.facebook.com/business-support-home/<id_portfolio> y leer el estado del portfolio, de cada cuenta y de cada "Origen de datos". "Activos restringidos" no es portfolio restringido. El pixel: Events Manager -> Configuracion -> "Contenido compartido" dice con quien esta compartido.


## Qué pasó
Sesion 2026-10-15/16, recuperando un pixel tras una ola de restricciones:
- Lautaro daba el pixel por perdido ("bloquearon el portfolio"). En Business Support Home el
  portfolio figuraba "Activos restringidos" (no restringido) y el dataset "sin problemas",
  recibiendo eventos: no habia que rehacerlo.
- El Asistente de Meta AI del soporte afirmo "saldo pendiente" en una cuenta; Facturacion decia
  saldo 0. Despues afirmo un bloqueo preventivo de tarjeta que nunca se pudo ver.
- Operando el chat humano por CDP, se dio por enviado un mensaje porque su texto estaba en
  `document.body.innerText` (seguia en la casilla) y por NO enviado otro que el chat no
  renderizaba sin scroll: el resumen le llego 4 veces al agente.

Recurrencia 2026-10-16 (reporte de anuncios): se recomendo "dejar la campana como esta, tiene a
los dos que mas venden" mirando solo metricas. Al abrir las imagenes, dos rompian la formula de
la oferta (lenceria, torso, una palabra fuerte legible) y la cuenta ya tenia una advertencia de
Meta por 3 rechazos ese dia. La nota de imagenes describia a una como "pareja calida vestida": no
lo era.
Recurrencia 2026-10-17: por la regla "subi CPA < 10 con 2+ compras" se subio una CBO ~20 % por 9
ventas del dia anterior. 8 de esas 9 eran de un anuncio que Meta habia RECHAZADO el dia antes. La
CBO volco todo en otro anuncio y vendio 2. Se leyeron metricas de campana, nunca el estado del
anuncio que vendia.
Recurrencia 2026-10-18 ("¿por que estan rechazados?"): se busco el motivo en Calidad de la
cuenta (queda en blanco) y en el hover del estado (no muestra nada): unas 15 llamadas perdidas.
Lo que anduvo: el editor del anuncio trae la caja "Rechazamos tu anuncio / Por que sucedio esto"
con la politica exacta. El mismo creativo estaba aprobado en ~20 conjuntos y rechazado en uno: lo
que marca Meta es el video, y la revision no es pareja.
Recurrencia 5 (2026-10-19): dos cuentas figuraban ACTIVE en el conector y con campanas activas,
pero llevaban 0 impresiones y 0 gasto desde hacia dos semanas: sus anuncios usaban una pagina
"Restringida", sin apelacion. Otra cuenta restringida por normas (anuncios rechazados por
contenido para adultos): el chat de Facturacion la cerro en minutos ("equipo equivocado") y
Marketing Pro no revisa restricciones; el unico camino es "Solicitar revision", que pide captcha.

## Por qué pasó
Se tomo un proxy (lo que dice el dueno, lo que dice el bot, el texto en la pagina, el estado del
conector, una lista) como prueba, en vez del estado real que muestra Meta.

## Cómo evitar
- Antes de dar por perdido un pixel o un portfolio: abrir
  business.facebook.com/business-support-home/<id_portfolio> y leer el estado del portfolio, de
  cada cuenta y de cada "Origen de datos". "Activos restringidos" no es portfolio restringido. El
  pixel: Events Manager -> Configuracion -> "Contenido compartido" dice con quien esta compartido.
- Lo que dice el bot de soporte se verifica en Facturacion / Administrador antes de transmitirlo.
- Antes de recomendar mantener, escalar o usar de madre un anuncio: abrir su imagen
  (`ads_get_creatives` -> `image_url`, bajarla y mirarla) y chequearla contra la formula de la
  nota de imagenes. Con advertencia en la cuenta, el riesgo de rechazo pesa mas que el ROAS.
- Antes de subir el presupuesto de una campana por sus ventas: bajar a nivel anuncio y leer el
  `effective_status` del que hizo esas ventas. Si esta DISAPPROVED, primero reponer el ganador
  (version aprobada) y recien despues escalar.
- ACTIVE en el conector no es entrega: verificar gasto e impresiones por dia.
- El motivo del rechazo no viene por el conector: se lee en
  adsmanager.facebook.com/adsmanager/manage/ads/edit/standalone?act=<cuenta>&selected_ad_ids=<id>,
  caja "Rechazamos tu anuncio" arriba a la derecha (tarda 10-15 s; con la extension de Chrome el
  texto esta bloqueado: leer por captura). Uno por familia de creativo alcanza. Sin tocar
  "Solicitar revision" ni "Publicar".
- Restriccion por normas: solo "Solicitar revision" con captcha (lo hace el dueno de la cuenta);
  hasta el captcha, la apelacion NO esta enviada aunque el asistente diga "apelacion iniciada".
- El soporte humano solo actua con un perfil admin del activo. Todo portfolio necesita 2 admins
  con perfiles sanos.
- Chat de soporte por CDP: enviado = aparece un aria-label "Mensaje enviado ... por Tu: <texto>"
  y la casilla quedo vacia. Si Playwright `connectOverCDP` se cuelga, operar por WebSocket
  directo a la pestana (`/json/list` -> webSocketDebuggerUrl).
- Relacionadas (misma raiz): cuenta frenada por pago y como llegar a un humano,
  [[2026-10-18-meta-reactivar-cuenta-por-pago-y-llegar-a-humano]]; un bot que lee solo las
  campanas de su lista, [[2026-10-21-bot-escala-lee-todas-las-campanas-activas]].

## Señal de detección
Estás por dar por perdido un pixel o portfolio, repetir lo que dijo el soporte de Meta o dar por
enviado un mensaje en su chat → verificalo en Business Support Home, Facturación o el aria-label
"por Tú:".
Estás por recomendar mantener, escalar o usar de madre un anuncio, o subir el presupuesto de su
campaña → abrí su imagen, leé su effective_status y chequeá el riesgo de rechazo.
Estás por dar una cuenta por sana porque el conector dice ACTIVE → mirá gasto e impresiones por día.
Estás por explicar por qué Meta rechazó un anuncio → leelo en el editor del anuncio, caja
"Rechazamos tu anuncio".

Recurrencia 2026-10-24: TESTEOS FRANCIA paso a UNSETTLED a mitad del dia (saldo pendiente) y dejo de entregar (gasto clavado en 57,54 USD); ads_create_ad fallo con error 2490592 despues de crear 4 conjuntos vacios y ads_update_entity tampoco pudo pausar. Cuenta con deuda = no escribible. Antes de armar leer account_status en ads_get_ad_accounts; si no es ACTIVE, avisar el saldo (paso de Franco con su tarjeta) y trabajar en otra cuenta con el mismo pixel asignado.
