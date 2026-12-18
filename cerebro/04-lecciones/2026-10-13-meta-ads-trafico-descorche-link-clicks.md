---
type: leccion
created: 2026-10-13
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencias hasta 2026-10-19 y regla de descorche del 2026-10-20), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 2
validada: 2026-10-20
moc: moc-meta-ads
---

# Trafico de descorche: clics en el enlace, nunca visitas al perfil

## Punto clave
Hay cuentas no habilitadas para anuncios de "visitas al perfil": con esa optimizacion ningun
anuncio se publica. El error que muestra el borrador puede ser un efecto, no la causa. En una
CBO publicada la optimizacion de los conjuntos no se cambia: se rehace la campana. Desde el
2026-10-20 el descorche es CBO 2 USD/dia SIN tope ni fecha de fin, arranca en el momento y se
apaga al gastar 1 USD.

## Qué pasó
Una campana de trafico de descorche estaba publicada y activa, pero con 0 anuncios publicados:
13 de 15 trababan en el borrador con el error 1815589 (CTA "Ver perfil" con titulo de enlace
obsoleto). Al crear un anuncio de prueba aparecio la causa real: los conjuntos estaban en
PROFILE_VISIT (destino pagina de Facebook) y la cuenta "isn't eligible for Profile Visit ads"
(2016153). Cambiar los conjuntos a LINK_CLICKS fallo con 1885760: en una CBO con menor costo
todos deben compartir optimizacion y no se puede cambiar una vez publicada. Se rehizo como v2
(LINK_CLICKS, destino WEBSITE, mismos 5 creativos con LEARN_MORE, 3 conjuntos) y se publico.
Ademas un ads_create_ad devolvio INTERNAL sin crear nada: se releyo el borrador antes de
reintentar.

Agregado 2026-10-15: spend_cap de campana no acepta menos de 100 USD (error en vivo). Al terminar
el descorche se publica ACTIVO (orden de Lautaro): leer el borrador (object_state=draft) y pasar
campana + conjuntos + anuncios buenos en object_ids con publish_as_active=true. Para verificar,
consultar por object_ids: el filtro por campaign.id devolvio 10 de 15 anuncios y parecia que
faltaban.

Recurrencia 2 (2026-10-19): descorche CBO con presupuesto total: la campana salio publicada
ACTIVA, pero los 3 conjuntos y los 15 anuncios quedaron en el borrador (EDITING, validados, SIN
error). Dos causas: la cuenta no tenia metodo de pago, y con presupuesto total cada CONJUNTO pide
su start_time y end_time. Cuando se cargo el pago, se le puso inicio/fin a cada conjunto y se
publicaron los hijos por object_ids (sin publish_as_active) y despues se activo la campana.
Verificado en vivo: 15 anuncios ACTIVE.

Cambio de regla (Lautaro, 2026-10-20: "no lo hagas mas con tope, ponele 2usd diarios y ya cuando
gaste 1 lo apaga el bot"): CBO daily_budget 200 (2 USD/dia), SIN lifetime_budget, SIN stop_time
ni end_time. Reemplaza el tope de 1,5 USD (lifetime + stop_time) del 2026-10-19. Mientras ningun
bot lo apague solo, se revisa a mano y se avisa cuando llega a 1 USD.

## Por qué pasó
La optimizacion de visitas al perfil esta restringida por cuenta, y el editor de anuncios
reescribe el CTA a "Ver perfil" al elegirla, lo que dispara un error secundario que tapa el
verdadero.

## Cómo evitar
Campanas de descorche: objetivo trafico, optimizacion LINK_CLICKS, destino WEBSITE, CBO 2 USD/dia
sin tope ni fin, arranque en el momento. Ante errores de borrador que no cierran, crear UN anuncio
nuevo de prueba en el mismo conjunto y leer su active_errors antes de rehacer nada. Si el problema
es la optimizacion de una CBO ya publicada, campana nueva directamente. Tras un error INTERNAL,
leer el borrador (object_state=draft) antes de reintentar, para no duplicar.
Costo del diagnostico: el anuncio de prueba y los cambios de prueba sobre conjuntos ya publicados
quedan trabados en el borrador (el conector no los descarta). Hacelo UNA vez y avisa que los
descarte quien tenga la cuenta desde el Administrador. Ni siquiera BORRAR la campana publicada
limpia su borrador: solo "Descartar borrador" en el Administrador; decilo de entrada.
Hijos trabados en el borrador sin error: la cuenta necesita metodo de pago (y, si hubiera
presupuesto total, start/end_time en cada conjunto).

## Señal de detección
Estás por armar o arreglar una campaña de tráfico de descorche → LINK_CLICKS y destino WEBSITE,
nunca visitas al perfil; arranca en el momento, CBO 2 USD/día SIN tope ni fin, se apaga al gastar
1 USD; ante un error raro del borrador, probá un anuncio nuevo para ver la causa real. Hijos
trabados sin error → método de pago de la cuenta.

## Aplicacion
Va con [[reglas-operacion-de-lautaro]] (descorche) y [[reglas-armado-campanas-meta]].
