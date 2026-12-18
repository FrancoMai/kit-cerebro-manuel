---
type: leccion
created: 2026-10-13
tags: [meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencias hasta 2026-10-21), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 4
validada: 2026-10-21
moc: moc-meta-ads
---

# El pixel de la landing tiene que ser el de la campana, y estar recibiendo la compra

## Punto clave
Antes de publicar o prender una campana de ventas: (1) `curl -sL <landing> | grep -oE 'pixelIds = \[[0-9", ]*\]'` (o buscar fbq('init')) y confirmar que aparece el pixel del conjunto; (2) ads_get_datasets: si last_fired_time es 1969, el pixel nunca recibio un evento. En Impultienda: Configuracion -> Meta / Tracking;


## Qué pasó
Una VENECIA gasto decenas de USD con 76 clics y cero visitas, carritos o compras en Meta. La
campana optimizaba con el pixel nuevo de la oferta, pero la landing de Impultienda cargaba otro
pixel (el de la cuenta vieja). El pixel nuevo nunca habia disparado (last_fired 1969).

## Por qué pasó
Se creo el pixel en Meta y se puso en el conjunto, pero nadie lo cargo en la tienda. Nadie
comparo el pixel del conjunto con el que dispara la pagina antes de prender.

## Cómo evitar
Antes de publicar o prender una campana de ventas: (1) `curl -sL <landing> | grep -oE
'pixelIds = \[[0-9", ]*\]'` (o buscar fbq('init')) y confirmar que aparece el pixel del conjunto;
(2) ads_get_datasets: si last_fired_time es 1969, el pixel nunca recibio un evento. En
Impultienda: Configuracion -> Meta / Tracking; si el pixel viejo tiene token de CAPI, usar
"Agregar otro pixel" en vez de pisarlo (el token es de ese pixel). Si ya gasto sin senal: pausar
y relanzar limpio (Lautaro lo hizo con una ABO 1-1-1).

Recurrencia 2 (2026-10-18): para relanzar una oferta en otra cuenta se PISO el pixel de la tienda
en vez de "Agregar otro pixel". Las campanas activas de la cuenta vieja optimizaban con ese pixel
(con historial de compras) y la landing dejo de cargarlo. Despues alguien lo volvio a cambiar y
la tienda cargaba un tercer pixel distinto del anotado en la nota. No gasto a ciegas solo porque
la cuenta estaba frenada por pago. Arreglo: agregar el viejo como segundo pixel; verificado con
curl (pixelIds con los dos), fbq.getState() en el navegador (recargar sin cache: la primera
lectura salio vieja) y last_fired en Meta. Una tienda puede alimentar a varias cuentas a la vez:
cambiar su pixel apaga la medicion de las campanas de la otra cuenta sin que nada avise.

Recurrencia 3 (2026-10-19, misma tienda): el arreglo quedo a medias. El pixel volvio a recibir
PageView, AddToCart e InitiateCheckout, pero la ultima COMPRA que le llego era de 8 dias antes,
mientras la tienda vendia todos los dias. Causa: en Impultienda el segundo pixel se cargo SIN
token de API de conversiones, y la compra solo sale por servidor ("un pixel sin token recibe solo
los eventos del navegador"). El curl y el last_fired dieron bien porque miran visitas, no
compras. Consecuencias: el bot de escala recorto la cuenta leyendo cero compras y Lautaro la
mando pausar entera. Arreglo (lo hace el dueno de la cuenta: Claude Code bloquea que un agente
cargue tokens): Administrador de eventos -> el pixel -> Configuracion -> API de conversiones ->
Configurar sin Dataset Quality API -> Generar token de acceso, y pegarlo en el campo de token de
ESE pixel en Impultienda. Verificacion: "Comprar" en el resumen del pixel con "Ultima recepcion"
posterior a la proxima venta de la tienda. Si el boton "Generar token de acceso" sale gris, a la
cuenta le falta el mail asociado o el control total sobre el pixel.
Regla que cambia: un pixel se da por sano cuando le llega la COMPRA, no la visita. Antes de
juzgar, recortar o escalar por compras del pixel, comparar "Comprar - Ultima recepcion" con las
ventas de la tienda del mismo dia; si la tienda vende y el pixel no, el dato es el de la tienda.
Promovida a regla dura 23 de CLAUDE.md (Lautaro, 2026-10-20): ninguna oferta se lanza sin token
CAPI en cada pixel y eventos de servidor verificados (ads_get_dataset_stats con event_source
SERVER_ONLY).

Recurrencia 4 (2026-10-21): en un mercado, Meta atribuia bastante menos ventas que las que
registraba la tienda en el mismo dia, y una cuenta se veia con ROAS muy por debajo de 1. Juzgar
el mercado con la tienda, no con el pixel.

## Señal de detección
Estás por publicar, prender, recortar o escalar por compras del pixel, o por cambiar el pixel de
una tienda → el pixel se AGREGA, nunca se pisa (otra cuenta puede estar usándolo); confirmá por
curl que la landing carga el pixel del conjunto y que ya disparó; en Impultienda, cada pixel con
SU token de CAPI; sano = le llegó una compra después de la última venta de la tienda; si la
tienda vende y el pixel no, vale la tienda.
