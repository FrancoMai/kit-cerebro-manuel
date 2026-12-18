---
type: leccion
created: 2026-10-15
tags: [ofertas]
source: "Lautaro, cerebro propio (leccion del 2026-10-15, recurrencias hasta 2026-10-21), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 5
validada: 2026-10-21
moc: moc-productos-digitales
---

# Antes de escribir los prompts de una tanda, releé el criterio de Lautaro en la nota

## Punto clave
- Inmediatamente antes de escribir los prompts (no al inicio de la sesion), releer la seccion "Criterio del dueno" de la nota de imagenes de la oferta y chequear cada pieza contra ella. - Releer tambien la nota de nombres por pais: la marca de la pieza sale de ahi, nunca de la referencia (una referencia ajena trae su marca).


## Qué pasó
Tanda de 7 imagenes: la nota de imagenes de la oferta se leyo al empezar la sesion. Mientras
se trabajaba, otro chat le agrego "Criterio del dueno" (una sola pieza de producto por anuncio,
sin escenas que Meta rechaza). La tanda salio contra ese criterio en 4 de 7 piezas, y con textos
mas cortos que los que Lautaro pidio despues.

Recurrencia 2026-10-15 (misma sesion): las piezas de un mercado salieron con la marca de otro
mercado y las de otro con el nombre copiado de una referencia ajena, aunque la nota de nombres
por pais ya decia "creativos con el nombre local del mercado". Hubo que corregir 15 imagenes,
pausar 6 anuncios y crear 6 nuevos.

Recurrencia 2026-10-16 (otra sesion): analizando los anuncios de carrito barato, se propuso
hacer los reemplazos "en el molde" de un anuncio que rompia el criterio. Lo que se lleva de un
anuncio que funciona es el mecanismo (el gancho, la palabra tapada, el remate), dentro del
criterio vigente. Por ser la tercera vez se escribio
~/herramientas/hook-criterio-creativos.py: frena cada corrida de apimart_imagen.py y muestra el
criterio leido en ese momento; se genera recien con CRITERIO_OK=1. Funciona si el usuario lo registra.

Extension 2026-10-17 (casi error): imagenes viejas de _staging que se iban a reusar como
insertos de video tenian impresa la marca vieja, de antes de la regla de marca.

Recurrencia 2026-10-21: una tanda se modelo sobre un ganador de carrito barato con fondo de
lenceria y la auditoria no miro la cola: 5 de 12 piezas salieron con nalgas en tanga a la vista.
Lautaro: "Noo este es fuertisimo, no se pueden ver nalgas". Se pausaron y Meta ademas rechazo
una. El limite "sin pezones, nalgas ni genitales" ya estaba en la skill de imagenes: el pedido de
"fondo mas sensual" no lo levanta.

## Por qué pasó
La nota se trato como leida una vez y para siempre. En el cerebro trabajan varios chats a la vez
y el criterio de creativos se actualiza el mismo dia. No hubo una relectura justo antes de
escribir las piezas, ni una pregunta explicita por cada limite en la auditoria.

## Cómo evitar
- Inmediatamente antes de escribir los prompts (no al inicio de la sesion), releer la seccion
  "Criterio del dueno" de la nota de imagenes de la oferta y chequear cada pieza contra ella.
- Releer tambien la nota de nombres por pais: la marca de la pieza sale de ahi, nunca de la
  referencia (una referencia ajena trae su marca).
- Reusar una imagen vieja (inserto de video, carrusel o anuncio) pasa por el mismo control:
  mirar la marca impresa antes de usarla.
- Fondos sensuales: la mujer de frente o de costado con la cadera tapada (bata, sabana, falda);
  nunca "seen from behind" con tanga. En la auditoria a 360 px, una pregunta explicita: ¿se ve cola?

## Señal de detección
Estás por escribir los prompts o el piezas.json de una tanda de imágenes, o por proponer la
dirección de una tanda nueva → releé ahora el "Criterio del dueño" de la nota de imágenes y la de
nombres, y verificá cada pieza contra ellas (marca local, sin nalgas, una pieza por anuncio).
