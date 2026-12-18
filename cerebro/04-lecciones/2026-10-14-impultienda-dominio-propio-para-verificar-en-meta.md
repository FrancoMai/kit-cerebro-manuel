---
type: leccion
created: 2026-10-14
tags: [productos-digitales, meta-ads]
source: "Lautaro, cerebro propio (leccion del 2026-10-14), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 1
validada: 2026-10-14
moc: moc-meta-ads
---

# Una tienda de Impultienda en subdominio no se verifica en Meta: hace falta dominio propio

## Punto clave
- Antes de lanzar una tienda de Impultienda en Meta: si esta en *.impultienda.ar, pedir dominio propio (comprarlo es decision de Lautaro, regla dura 14). - Flujo que funciono: Impultienda -> Configuracion -> Dominio (escribir el dominio, "Conectar"); en el DNS del dominio: A @ -> <IP> y CNAME www -> <tienda>.impultienda.ar; Impultienda "Ya lo hice" (certificado 5-30 min);


## Qué pasó
Al relanzar una oferta, la tienda vivia en un subdominio de impultienda.ar. Se intento verificar
ese subdominio en Meta y no hay forma: la pantalla "Agregar un dominio" dice que solo verifica el
dominio raiz, nunca un subdominio (verificado en vivo, 2026-10-14). Hubo que comprar un dominio y
conectarlo. Despues, la verificacion parecio trabada porque desde la Mac el www daba error de
certificado: era la cache de DNS local con el CNAME viejo; desde el DNS publico ya andaba.

## Por qué pasó
impultienda.ar no esta en la lista de sufijos publicos: para Meta el dominio raiz es el de la
plataforma, no el del vendedor. Y un CNAME recien cambiado queda cacheado en la Mac hasta 1 h.

## Cómo evitar
- Antes de lanzar una tienda de Impultienda en Meta: si esta en *.impultienda.ar, pedir dominio
  propio (comprarlo es decision de Lautaro, regla dura 14).
- Flujo que funciono: Impultienda -> Configuracion -> Dominio (escribir el dominio, "Conectar");
  en el DNS del dominio: A @ -> <IP> y CNAME www -> <tienda>.impultienda.ar; Impultienda "Ya
  lo hice" (certificado 5-30 min); Meta -> Configuracion del negocio -> Dominios -> Agregar ->
  metaetiqueta; pegar el codigo en Impultienda -> Meta / Tracking -> "Verificacion de dominio";
  cuando el www abra, "Verificar dominio".
- Para probar el www no confiar en la Mac: resolver con <IP> y curl --resolve.
- Cambios de DNS: el permiso automatico de Claude Code los frena; pasan con OK explicito del
  usuario en el chat.

## Señal de detección
Estás por lanzar o anunciar una tienda de Impultienda que vive en *.impultienda.ar → Meta no
verifica subdominios: dominio propio (A @ <IP>, CNAME www <tienda>.impultienda.ar) +
metaetiqueta en Meta / Tracking; probá el www con DNS público.
