---
type: nota
created: 2026-11-01
tags: [productos-digitales]
source: "yo, sesion 2026-11-01 (pedido de Franco: conectar Stripe y pixel en cada tienda de Impultienda sin pasos manuales). Parte verificada en vivo; el resto queda pendiente y marcado"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Conectar Stripe y pixel en Impultienda", "Procedimiento pasarela y pixel"]
---

# Conectar Stripe y pixel en cada tienda de Impultienda

## Punto clave
DESDE 2026-11-14: antes de este instructivo, decidir la pasarela por pais con [[regla-impulpay-o-stripe-por-pais]]; "Impul Pay OFF" vale solo para paises Stripe (en los de la lista Impul Pay va ON).
DESDE 2026-11-12: el Stripe de cada tienda sigue el "Instructivo fijo de Stripe" de abajo (Multidivisa, Stripe conectada, metodos locales ON, Impul Pay OFF, Guardar cambios, verificar).
DEFAULT (Franco, 2026-11-01): esto se hace solo en CADA oferta nueva, sin que Franco lo pida. Claude lo corre en la etapa 1 de lanzar-oferta.
Se hace con el conector de Impultienda (MCP) para leer el estado y con el Chrome de trabajo para el clic de Stripe. Antes de tocar nada, confirmar que el navegador y el conector estan en LA MISMA cuenta de Impultienda: el 2026-11-01 no lo estaban y el paso se corta ahi.

## Estado verificado (2026-11-01)
- Conector: 3 tiendas. S/O (`133aac5c-...`, checkout, subdominio emprendeconsabiduria), Nuggetsy PL landing (`b2bdc057-...`) y Nuggetsy PL checkout (`df4ae5c9-...`).
- Ninguna tiene pasarela operativa ni pixel. S/O ademas tiene un precio sospechoso de 19.999 USD en "ACCESO / Biodesco RAIKA" (bloquea "puede cobrar"): revisar antes de publicar.
- Chrome de trabajo: logueado en OTRA cuenta de Impultienda ("Emprende | Argentina", "Salud Viva", "Ukryta Mądrość", "Remedios | Global"). No aparecen las tiendas del conector. Stripe conectado ahi seria en la tienda equivocada.

## Instructivo fijo de Stripe (videos de Franco, 2026-11-12): usar SIEMPRE en cada tienda
Fuente: dos videos de Franco ("config stripe claude 1 y 2"), analizados el 2026-11-12. Los pasos de abajo son el orden fijo; si la pantalla real no coincide, se para y se avisa.
Aviso: en los videos el panel aparece con otros dominios (impulpay.store e impulflow.com). Antes de tocar, comprobar que la tienda del panel sea la de `impultienda_listar_tiendas`.

Orden fijo, por tienda:
0. Configuraciones > Pagos: "Modo de cobro" = Multidivisa. Si no, "Cambiar modo" antes de seguir.
1. Stripe: si no esta conectada, "Configurar" > "Conectar con Stripe". En Stripe: mail de equipo (<EMAIL>) > Continuar > "Inicia sesion con Google" (NUNCA escribir contrasena) > Continuar > codigo 2FA del Autenticador de Edge (6 digitos, dura 30 s) > elegir la cuenta <TU_LLC> > Conectar. Espera hasta "CONECTADO". El nombre de empresa que muestra Stripe es ZOUT TECH LLC. La cuenta Stripe tiene que ser de EE. UU.
2. Stripe: encender "Metodos de pago locales" (PIX, OXXO, iDEAL, Klarna, Apple Pay, Google Pay, segun pais). Esperar la ventana de activacion y tocar "Listo".
3. Impul Pay: en "Configurar", apagar "Cobrar con Impul Pay en esta tienda" (OFF) y cerrar con la X. Excepcion: solo las tiendas que Franco nombre (pendiente, ver abajo).
4. Tocar "Guardar cambios" (boton verde arriba a la derecha). SIN este paso, al recargar se revierte todo (visto en el video).
5. Verificar por artefacto: recargar (F5) y confirmar: Stripe CONECTADO, metodos locales ON, Impul Pay OFF, Multidivisa. Recien ahi la pasarela cuenta como lista.

Como lo ejecuta Claude:
- Leer estado: `impultienda_estado_pasarela` y `impultienda_ver_pagos` (conector).
- Metodos locales: `impultienda_metodos_locales_stripe` (primero sin confirmar, para la vista previa; despues con `confirmar: true`).
- Impul Pay on/off: no hay herramienta de conector para eso (`impultienda_activar_whop` dice que se prende desde Pagos). Se hace en Chrome de trabajo con la misma cuenta de Impultienda (regla 43: abrir con abrir-oculto.ps1, cerrar al terminar).
- Login de Stripe: sesion de Google de equipo@ ya guardada en el perfil de Chrome de trabajo. Si la sesion no esta, reconectar (regla 37) antes que pedirle nada a Franco.
- Codigo 2FA: sale del Autenticador de Edge. Claude no lo puede leer desde el chat. Si no hay otra via, es el UNICO paso que pide a Franco, en una linea, con el codigo pedido en ese momento. Nunca se guarda el codigo en el vault.
- Errores ya vistos en el video: el permiso de portapapeles de Edge bloquea la copia del codigo en el primer intento (volver a abrir la extension y copiar de nuevo).

Pendiente de Franco (una sola pregunta): que tiendas conservan Impul Pay ("excepto las que yo te diga"). Hasta que responda, Impul Pay queda OFF en todas.
Estado de conector al 2026-11-13: las herramientas de Impultienda estaban DESCONECTADAS en la sesion. Reconectar con /mcp antes de correr el paso.

## Stripe (por tienda, version anterior de 2026-11-01)
1. `impultienda_estado_pasarela` (solo lectura) para ver si ya esta conectada.
2. `impultienda_conectar_pasarela` con `pasarela: "stripe"` devuelve el link de Configuraciones > Pagos y los pasos. Nunca recibe credenciales.
3. En el Chrome de trabajo (abrir con `abrir-oculto.ps1`, regla 43): Configuraciones > Pagos > "Conectar con Stripe" y login con la sesion de Google de <EMAIL> (sesion ya guardada en el perfil; Claude no escribe contrasenas).
4. Verificar con `impultienda_ver_pagos`: Stripe "configurada" y "operativa".
5. Prender metodos locales: `impultienda_metodos_locales_stripe` (primero sin confirmar para la vista previa con token; despues con `confirmar: true`). Ver [[medios-de-pago-locales-por-pais]].

Via de navegador (2026-11-01): Franco pidio usar Edge con Claude in Chrome. En esa sesion NO aparecio ninguna herramienta de Claude in Chrome (ni enable__mcp__claude-in-chrome), asi que no se pudo. Falta conectar la extension en Edge y reabrir la sesion.

Pendiente de verificar: el clic "Conectar con Stripe" y el login de Stripe con la cuenta equipo@ (no se llego a hacer por el punto de cuenta).

## Pixel y token de conversiones (por tienda)
Estado verificado 2026-11-05 (conector Meta + Impultienda):
- Pixel creado por Franco en el portfolio "2000 recetas" (business <ID>): "Pixel Comida", ID <ID>. Verificado con ads_get_datasets: aparece en la cuenta publicitaria francia (<ID>). Nunca disparo (last_fired 1969): normal sin tienda ni token.
- Crear pixel por API: el conector Meta NO tiene herramienta para crear pixeles (solo leerlos, eventos y parametros). Via para crearlo sin Franco: Chrome de trabajo en Administrador de eventos del portfolio 2000 recetas ("Conectar fuentes de datos" > Web > Pixel). Pendiente de probar. Verificar siempre con ads_get_datasets. [SUPERADO 2026-12-03, SEGURIDAD META: pixel nuevo = POST /<business_id>/adspixels por Graph con el usuario del sistema; token CAPI = META_TOKEN del usuario del sistema; nunca el Chrome de trabajo en Facebook]
- La CP "francia" es una campana (cuenta <ID>), NO una tienda. La tienda es Nuggetsy PL: landing b2bdc057-5c35-4707-aff6-afdf24176300 y checkout df4ae5c9-f790-427b-9b9b-1db6d7e0e753.
- Token CAPI del Pixel Comida: generado 2026-11-05 por Claude desde el Administrador de eventos (Chrome de trabajo, sesion de Franco). Opcion elegida: "Configurar sin Dataset Quality API" (la opcion con Quality API no se puede desactivar despues). El token NO se guarda en ningun archivo. [SUPERADO 2026-12-03, SEGURIDAD META: pixel nuevo = POST /<business_id>/adspixels por Graph con el usuario del sistema; token CAPI = META_TOKEN del usuario del sistema; nunca el Chrome de trabajo en Facebook]
- Carga en Impultienda 2026-11-05: pidio aprobacion del dueño en el panel en ambas tiendas (pendiente_id 5be5b6fe-... landing y d81aecf5-... checkout). Quedan PENDIENTES hasta que Franco toque Aprobar. Vencen a los 30 min. Despues: verificar con impultienda_estado_onboarding y ads_get_dataset_stats (SERVER_ONLY).
- Verificado 2026-11-05 (tarde): Franco aprobo en el panel. Nuggetsy PL landing: "Listo para anunciar: sí" (impultienda_estado_onboarding). Meta: 0 eventos aun (ads_get_dataset_stats vacio): normal sin visitas o compras. Revisar de nuevo despues de la primera visita.
- Regla de Franco: no pedirle aprobaciones. La aprobacion del panel de Impultienda la exige la plataforma (dueño). No se rodea con otra via: es el control del dueño sobre sus tiendas.
- Lo que Claude NO puede: crear pixel por API (el conector no lo permite). Lo que si puede: Chrome de trabajo para crear y para generar token (probado 2026-11-05).

1. `impultienda_estado_onboarding` muestra la guia de pixel de la tienda.
2. Pixel: el ID (15-17 digitos) sale del Administrador de eventos de Meta. Carga con `impultienda_configurar_tracking` con `pixel_id` (y `agregar_pixel: true` si la tienda ya tiene otro).
3. Token CAPI: se genera en el Administrador de eventos, pixel > Configuracion > API de conversiones > Generar token. Cada pixel lleva SU token. Se carga con `capi_token` + `pixel_id` en `impultienda_configurar_tracking`. Los cambios de pixel y token quedan PENDIENTES hasta que el dueno los apruebe en el panel (el link viene en la respuesta), salvo que el pixel ya sea de otra tienda del vendedor (`pixel_de_otra_tienda: true`).
4. Verificar: `impultienda_estado_onboarding` (pixel carga y Meta acepta el token) y `ads_get_dataset_stats` con `SERVER_ONLY` (regla 23).

Pendiente: el token no se leyo ni se pego todavia. Las reglas del sistema bloquean leer tokens en el navegador; si el token hay que copiarlo desde Meta, el paso lo hace Franco o se confirma antes.

## Errores ya vistos
- Dar por hecho que el navegador es la cuenta del conector. Antes del clic, comparar el listado de tiendas del panel con `impultienda_listar_tiendas`.
- Entrar por URL directa a `/dashboard/<slug>/configuracion` sin que la cuenta tenga esa tienda: redirige al panel general.

Relacionado: [[2026-10-13-meta-ads-pixel-de-la-landing-igual-al-de-la-campana]] (pixel que se agrega, nunca se pisa) y [[2026-10-31-impultienda-subida-firmada-antes-de-proponer-workarounds]].

## Regla de pixel por oferta (2026-11-11, Franco)
- Oferta distinta en el mismo pais: pixel propio llamado "Pixel <producto>" (ej. Pixel Pan). Detalle de las 3 patas en [[decisiones-oferta-franco-2026-10-29]] (D26).
- Orden: crear el pixel, generar el token CAPI en Events Manager (nunca la opcion Dataset Quality API: irreversible), cargarlo en la tienda con impultienda_configurar_tracking (lleva store_id; hasta 5 pixeles por tienda), verificar eventos SERVER_ONLY con ads_get_dataset_stats (dataset_id) y recien despues activar. El token NUNCA va en markdown.
- El conjunto publicado no puede cambiar de pixel (promoted_object fijo, error 3260011): se crea campana + conjunto + anuncios nuevos y se pausa la vieja solo cuando la nueva este viva.
