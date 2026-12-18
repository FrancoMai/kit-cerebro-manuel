---
type: leccion
created: 2026-10-13
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-13, recurrencias hasta 2026-10-21), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 4
validada: 2026-10-21
moc: moc-cerebro-ia
---

# Como operar el editor de Impultienda desde Chrome sin pisar a nadie

## Punto clave
- Una oferta por llamada: navegar, LEER el estado, recien ahi escribir y guardar. El boton Guardar queda deshabilitado cuando no hay cambios pendientes. - En el demo: buscar el boton con find, scroll_to, screenshot y clic por coordenadas. - Antes de pisar un HTML: respaldarlo (localStorage de impultienda.ar o archivo) y decir que existe. - Antes de pegar, comparar lo publicado con lo ULTIMO que pegaste vos;


## Qué pasó
Editando 12 ofertas: dos scripts que recorrian varias ofertas seguidas se cortaron a los 45 s
(timeout de CDP) y no se sabia cuales habian quedado guardadas. Un `click()` por JS sobre "No
gracias" del demo no avanzaba. Y no se pudo sacar el HTML existente de una pagina para
respaldarlo: el filtro de salida lo bloquea ("Cookie/query string data").

Agregado 2026-10-15: el HTML pegado en Diseno de tienda -> Contenido salio con los acentos y las
letras propias del idioma rotas. Se habia copiado con `pbcopy` sin locale: pbcopy toma el texto
como Mac Roman y rompe el UTF-8.

Recurrencia 2 (2026-10-19): un script en loop para fijar "Precios por mercado" de 5 productos
piso el precio del PRINCIPAL con el de un bump. Dos fallas juntas: en zsh `for x in $VAR` no
separa palabras, y el selector `getByRole(...).first()` abria siempre el dialogo del primer
producto. Mismo dia, "Metodos de pago locales": el checkbox es sr-only y marcarlo por script no
persiste.

Recurrencia 3 (2026-10-21): se pego una landing regenerada y, entre dos guardados, otro chat
habia editado la pagina publicada (oculto un bloque, saco una tarjeta, agrego un medio de pago en
los textos). El pegado lo piso. Se salvo porque el script respalda el textarea antes de pegar:
diff, se restauro la version del otro chat y se le sumo solo el cambio propio.

## Por qué pasó
Cada oferta tarda ~6-8 s entre volver al funnel, abrir y guardar. Los botones data-pp-decline
solo responden a un clic real. El HTML de las paginas contiene cadenas que el filtro toma por
datos sensibles. El generador local no es la fuente de verdad cuando hay otro chat en la misma
tienda.

## Cómo evitar
- Una oferta por llamada: navegar, LEER el estado, recien ahi escribir y guardar. El boton
  Guardar queda deshabilitado cuando no hay cambios pendientes.
- En el demo: buscar el boton con find, scroll_to, screenshot y clic por coordenadas.
- Antes de pisar un HTML: respaldarlo (localStorage de impultienda.ar o archivo) y decir que existe.
- Antes de pegar, comparar lo publicado con lo ULTIMO que pegaste vos; si difiere, alguien mas lo
  toco: no pegar, partir de lo publicado y aplicar solo tu cambio.
- Pegar por portapapeles: `LANG=en_US.UTF-8 pbcopy < archivo.html`, y despues leer el textarea y
  buscar un caracter no ASCII del idioma antes de guardar.
- Precios por mercado por script: abrir cada dialogo por indice (`.nth(i)`, nunca `.first()`),
  pasar los argumentos explicitos y releer cada precio en el checkout con IP real del pais.
  Cambiar precios igual pide OK de Lautaro antes (regla dura 10).
- Pagos locales: clic en el interruptor VISUAL, esperar "Activando...", Listo, Escape y "Guardar
  cambios". Un cambio por script esta hecho recien cuando se releyo en el checkout del pais.

## Señal de detección
Estás por editar varias ofertas de Impultienda en un script o pisar el HTML de una página → una
oferta por llamada, leé antes de escribir, respaldá, y compará lo publicado con lo último que
pegaste vos (si cambió, lo tocó otro chat). Precios por mercado o pagos locales por script →
`.nth`, interruptor visual + Guardar, y releé en el checkout con IP del país.

## Actualizacion 2026-10-25 (upsells de Argentina)
- Tope de Impultienda: 6 upsells por tienda (bonos 5). "Solo post-compra" activado = solo funnel post; apagado = order bump en el checkout (pre-compra). Contá el cupo ANTES de planear cuántos pre y post van; 3 de 6 ofertas de Selleasy no entraron.
- Tarjetas: el orden del DOM no es el visual (ubicá la tarjeta por su texto); "Precio, título y más" está en "Ver más opciones" si la tarjeta es "Sin contenido" y como botón si es "Listo". Un script de alta que prende el switch post-compra no sirve para pre-compra.
- Selleasy y Aftersell son iframes = targets CDP aparte. Un confirm() bloquea CDP. Los títulos son visibles al comprador: con tildes, verificá con curl en el checkout público.
