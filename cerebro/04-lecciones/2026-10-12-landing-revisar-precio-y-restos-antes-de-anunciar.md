---
type: leccion
created: 2026-10-12
tags: [productos-digitales]
source: "Lautaro, cerebro propio (leccion del 2026-10-12, recurrencias hasta 2026-10-20), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 5
validada: 2026-10-19
moc: moc-productos-digitales
---

# Antes de anunciar, revisar el precio real y los restos de la landing

## Punto clave
Leer /products/<handle>.js (precio > 0, moneda correcta) y buscar en el HTML palabras de otro idioma y textos de muestra (Mustertext, Platzhalter, lorem, randomuser) antes de cargar anuncios.


## Qué pasó
Una landing traducida respondia 200, pero el producto estaba a 0,00 en Shopify (el precio de la
pagina era texto fijo), habia una palabra en el idioma de la tienda original y resenas de muestra.

## Por qué pasó
Al clonar y traducir la tienda quedaron restos y el precio no se cargo. Un 200 solo prueba que
la pagina existe.

## Cómo evitar
Leer /products/<handle>.js (precio > 0, moneda correcta) y buscar en el HTML palabras de otro
idioma y textos de muestra (Mustertext, Platzhalter, lorem, randomuser) antes de cargar anuncios.

Recurrencia 2 (2026-10-13): el chequeo sirvio (tachado inconsistente entre arriba y abajo), pero
dio una FALSA ALARMA: extraer el texto con una regex de tags corta mal los comentarios HTML que
tienen '>' adentro y los muestra como texto visible. Sacar primero los comentarios (<!--.*?-->
en modo DOTALL) junto con script y style, o mirar la pagina renderizada.

Recurrencia 3 (2026-10-14): el .js SIN pais daba el precio en USD, pero con el market del pais
el bloque de compra cobraba otro numero que el escrito en la landing (la tienda tiene base USD y
Shopify convierte). Seguian restos de otro idioma, el titulo de la pestana con el nombre de otra
tienda y paginas legales en 404. Por ser la tercera vez se hizo compuerta:
`python3 ~/herramientas/revisar-landing.py <url> <PAIS> <idioma>` (precio del market del pais vs
precios escritos, USD en tienda europea, paginas legales, restos, escasez). Exit 1 = no se
anuncia. El titulo de la pestana lo imprime: leerlo.

Recurrencia 4 (2026-10-19, la landing se rompio con los anuncios corriendo): un producto paso a
BORRADOR al publicar su version nueva, pero la mayoria de los anuncios activos de dos cuentas
seguian apuntando a la URL vieja: 404. Se fue un dia de gasto ahi antes de verlo (lo encontro una
auditoria, no un control). Los creativos no se pueden editar; el arreglo rapido fue una
redireccion en Shopify (ruta vieja -> producto activo), verificada con curl con user-agent de
iPhone dentro de Facebook: 301 -> 200 y conserva utm y fbclid. La redireccion solo funciona
mientras el viejo siga en borrador.
Regla que cambia: la landing sana es la que ve el comprador desde el anuncio, HOY. Antes de pasar
a borrador, archivar o cambiarle el handle a un producto, listar a donde mandan los anuncios
activos de las cuentas de esa tienda; despues, curl de cada URL unica.

Recurrencia 5 (2026-10-19): una pagina fija de la tienda (datos de la empresa, la que se
presenta a Meta y a los bancos) estaba publicada con CSS global que en el tema oscuro dejaba
texto oscuro sobre negro, con el banner "Borrador" y datos de muestra. Al rehacerla, el
conversor de moneda transformo un precio escrito "US$ X" en otra moneda para un visitante de
otro pais. Arreglo: CSS acotado a un contenedor con fondo propio, precios escritos sin "$" ("X US
dollars"), captura del tema vivo a 1280 y 390 px y grep de restos del borrador.

Nota 2026-10-20: revisar-landing.py da un ROJO FALSO en tiendas de Impultienda porque busca
/products/<handle>.js, que ahi no existe. En Impultienda el control se hace a mano: precio del
panel vs landing vs checkout con IP del pais, lang= de la pagina, OCR de las imagenes y grep de
restos de otro idioma.

## Señal de detección
Estás por cargar anuncios hacia una landing nueva o traducida → corré revisar-landing.py con el
PAÍS del conjunto (en Impultienda, el control a mano); con algún [ROJO] no se anuncia. Estás por
pasar a borrador o cambiar la URL de un producto → antes mirá a dónde mandan los anuncios activos;
si alguno apunta ahí, redirección y curl. Página fija → CSS acotado, precios sin "$" y captura
en escritorio y celular.
