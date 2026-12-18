---
type: leccion
created: 2026-11-26
tags: [meta-ads]
source: "Franco, sesion 2026-11-26; error 1885194 en logs del bot"
status: activa
recurrencias: 3
validada: 2026-11-28
moc: "[[moc-meta-ads]]"
---

# BIDCAP: Meta no copia 3+ objetos juntos; copiar por partes o con ads_duplicate_entity

## Punto clave
luca_bot.py fallo al armar la BIDCAP de Italia: POST /copies con deep_copy de campana+conjunto+anuncios da error 1885194 (maximo 2 objetos). Se copia campana sola, luego conjunto, luego solo el mejor anuncio; o por conector con ads_duplicate_entity (borrador). Al elegir el mejor anuncio usar su ID, no el nombre (los copiados comparten nombre). Pasos: [[procedimiento-armar-bidcap-copia-campana]]

## Segundo error (2026-11-26): la copia quedo en borrador, con fecha vieja y sin UTM
- Que paso: la BIDCAP de Italia quedo en borrador "para que la publique Franco", con la fecha de la original (07/11) en el nombre, start_time = hoy y el creativo sin url_tags. Franco lo reclamo.
- Por que: el procedimiento decia "Franco lo mira y publica" y ads_duplicate_entity copia nombre, fecha de inicio y creativo tal cual (el creativo original no tenia url_tags).
- Como evitar: la BIDCAP se PUBLICA para manana: nombres con la fecha de manana (anuncio con PS/PC), start_time manana 00:00 Europe/Paris en campana y conjunto, creativo inline con url_tags en el borrador (sin standard_enhancements, error 3858504), ads_activate_entity publish_as_active=true, leer en vivo url_tags y lanzar meta-vigia.
- Senal: estas por terminar una copia/duplicado de campana en Meta -> detente: revisa nombre, fecha de inicio y url_tags del creativo, y publicala; nunca la dejes en borrador.

## Tercer error (2026-11-28): el bot no puede COPIAR anuncios por API
- Que paso: luca_bot.py armo la BIDCAP de Hungria por API: copio campana y conjunto y fallo al copiar el anuncio (1885183: la publicacion se hizo con una app en modo desarrollo; 1885499: el token no es anunciante de la pagina). Quedo una campana a medias.
- Como se arreglo: el bot ya NO copia nada por API. Deja la orden en herramientas/logs/bidcap-pendiente.json (mejor anuncio, puja, 15 USD) y la arma bidcap-ejecutor.ps1 (claude -p con el conector de Meta) dentro de la tarea Cerebro-Ampliacion-Idioma 01:30. Si encuentra una copia a medias, la borra antes.
- Despues: Franco aprobo el acceso y Good Living Today quedo asignada al usuario Claude del bot (ADVERTISE): el token ya crea anuncios con object_story_id (validado), pero /copies de un anuncio sigue fallando (app sin publicar; publicarla pide verificacion + revision de Meta).
- Senal: un script con el token propio va a COPIAR un anuncio (/copies) -> detente: usa el conector, o crea el anuncio con object_story_id + url_tags. Pagina nueva de una oferta = asignarla al usuario Claude en el negocio de la cuenta.
