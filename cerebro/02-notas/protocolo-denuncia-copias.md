---
type: nota
created: 2026-10-21
tags: [productos-digitales]
source: "Lautaro, cerebro propio (armado por Claude en su sesion 2026-10-16 a pedido suyo; canales verificados en vivo y en la ayuda oficial de Shopify y Hotmart), destilado para Nahue 2026-10-21"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Protocolo para denunciar una copia"]
---

# Protocolo para denunciar una copia de un producto propio

## Punto clave
Una copia se baja por derechos de autor, en el lugar donde vive (tienda, hosting, cobro) y
donde se anuncia (Meta), siempre a nombre de la misma titular y con prueba fechada que el
copion no pueda borrar. Antes de denunciar se lee lo ya presentado y solo se denuncia lo nuevo.
Claude prepara y carga; Enviar y el captcha los toca el titular.

## Detalle
0. Inventario de lo ya presentado (si no, se repite y se contradice): Gmail -> acuses
   "Reporte de propiedad intelectual" de Meta (traen el formulario entero), mails enviados a
   la direccion legal de Shopify y al abuse de cada hosting, respuestas. Sacar la lista de IDs
   ya denunciados y cruzarla con los activos. Lo ya denunciado se espera; se denuncia lo nuevo.
1. Mapa de la copia (solo lectura):
   - Biblioteca de anuncios: buscar la marca de la copia por frase exacta, con "activos", en
     todos los paises; anotar paginas, IDs (los agrupados "N anuncios usan este contenido"
     tambien cuentan) y dominios de destino. Repetir por cada idioma de la copia.
   - Cada dominio: `dig` (IP 23.227.38.x = Shopify; CNAME <tienda>.impultienda.ar = Impultienda;
     otra IP = hosting, buscar su abuse), WHOIS (fecha de creacion = prueba de que es
     posterior), /products.json en Shopify (fecha de alta de cada producto, re-subidas).
   - Donde cobra: checkout propio, Impultienda, Hotmart, etc. (skill /quien-cobra).
   - /cloaker-xray a la landing: si sale sospechoso con firma de cloaker, eso tambien se
     denuncia (eludir revisiones); si sale limpio, no se inventa.
2. Prueba de la obra, que no se pueda caer:
   - anuncio propio en la Biblioteca de Meta con fechas de circulacion (el mas viejo con el
     mismo producto); fecha de alta del producto propio; WHOIS de los dominios ajenos.
   - Nunca solo la URL del producto propio: el copion la puede bajar con su propia DMCA.
3. Titular: siempre la misma persona en todos los canales (la titular declarada, con Lautaro
   como representante autorizado). Si una plataforma pide poder notarial o que denuncie la
   titular en persona (Hotmart), lo hace ella.
4. Canales:
   - Meta: formulario de derechos de autor del Centro de ayuda (platform_copyright=FACEBOOK_CORE
     o INSTAGRAM). Hasta 30 IDs y 500 caracteres de descripcion por envio; el codigo que llega
     al mail vale 1 hora y sirve para todos los envios; captcha al final. Paginas de Facebook y
     cuentas de Instagram: mismo formulario, con la URL del perfil.
   - Shopify: formulario DMCA (la via rapida segun su ayuda); el mail a su area legal tambien
     vale. Un link por producto, nunca el de la tienda. Pedir politica de reincidencia si re-sube.
   - Hosting propio del copion: abuse del proveedor, con pruebas y autorizacion firmada.
   - Plataformas de tienda/checkout (Impultienda, Hotmart): su canal de denuncia.
5. Quien aprieta: Claude prepara y carga; el titular toca Enviar y el captcha (el clasificador
   de permisos de Claude Code frena enviar declaraciones juradas). Dejar todas las pestanas
   cargadas y que las envie juntas, sin sacarlas del grupo de Claude hasta que termine.
6. Seguimiento cada 2-3 dias: anuncios activos (Biblioteca), tiendas en linea (curl al
   producto) y respuestas en Gmail. Lo re-subido se denuncia como reincidencia con fecha de alta.
7. Lo que no se hace: denunciar por "estafa" o "contenido sexual" sin base, ni denuncias en
   masa con bots. Es manipulacion de la plataforma y le da al copion el argumento para tumbar
   las denuncias verdaderas.

## Aplicacion
Para cuando aparezca una copia de un producto de Lautaro (la decision de denunciar es suya).
Recibir una denuncia y relanzar: [[2026-10-13-shopify-producto-suspendido-por-dmca]].
