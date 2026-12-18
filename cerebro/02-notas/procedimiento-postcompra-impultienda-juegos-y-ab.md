---
type: nota
created: 2026-11-04
tags: [productos-digitales, ofertas]
source: "terceros (2 videos de un mentor de productos digitales sobre post-compra) + yo, sesion 2026-11-04 (Franco pidio adaptarlo a nuggets PL); orden y textos: mio sin validar"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Procedimiento post-compra en Impultienda con juegos y test A/B"]
---

# Procedimiento: post-compra en Impultienda con juegos y test A/B

> Parcialmente reemplazada el 2026-11-11 por [[procedimiento-postcompra-html-juegos-ab-obligatorio]] (regla 71): la oferta comun y la trivia/multiple choice quedan NO APLICAR. Sigue valida la parte tecnica de Impultienda.

## Punto clave
El comprador que acaba de pagar es el mas calificado: se le ofrece algo que complementa lo que compro, con una razon. Escalera: upsell, downsell del mismo producto si rechaza, siguiente upsell. Juegos sin azar y precio visible aunque falle el JS. Todo precio lo aprueba Franco.

## Pasos
1. Producto: `impultienda_crear_producto` (parametro `nombre`, no `titulo`) con descripcion larga en el idioma del mercado; despues `impultienda_generar_ebook` (tipo `ebook`, vista previa + token). Portada APIMart distinta de la principal, subida DESPUES de generar el ebook.
2. Funnel: `impultienda_crear_funnel_postcompra` (vista previa + token). Trae descuentos por defecto (15 % upsell, 40 % downsell): se corrigen con `impultienda_modificar_oferta_postcompra` con `item_id` y `aplicar_a` (upsell | downsell). Sin `aplicar_a` toca el upsell.
3. Producto extra al funnel: marcar `solo_post_compra` y `impultienda_agregar_oferta_postcompra` con `item_id`. Un downsell del MISMO producto con otro precio no ocupa cupo de upsell.
4. HTML por oferta: `impultienda_guardar_html_postcompra` (vista previa, token, confirmar con los mismos argumentos) y despues `impultienda_alternar_html_postcompra` con `activo: true` (tambien vista previa). Botones `data-pp-accept` / `data-pp-decline`; tokens `{price} {compare} {savings} {product-image} {order-number}`.
5. Generador de las pantallas: `_staging/of-006-lunchbox-nuggets/post-compra/build_pantallas.py` (6 pantallas en polaco). Es banco de trabajo, no fuente de verdad.

## Limites verificados (2026-11-04)
- Plan Max: 3 upsells por tienda (el bump cuenta). Extras (3 USD/mes cada uno) solo se compran en el panel, Mi cuenta, Suscripcion. El conector no los compra.
- El Chrome de trabajo puede estar logueado en OTRA cuenta de Impultienda que la del conector: comparar tiendas visibles antes de comprar nada.
- Los scripts de los juegos no corren en la vista previa del editor: se prueban con una compra real o "Compartir demo".
- El test A/B (Marketing, Tests A/B) solo se arma en el panel.

## Juegos del pack (2026-11-04)
- Franco paso un HTML con 7 juegos (ruleta, cartas, raspadita, tragamonedas, caja, trivia, dado), solo CSS, tokens `{discount} {price}`. Adaptador: `_staging/of-006-lunchbox-nuggets/post-compra/adaptar_juegos.py` (polaco, paleta de la landing, sin reloj, lista por oferta). Oferta SIN descuento = el juego "destapa" la oferta, no promete rabat; con descuento real (downsells) el `{discount}` si se muestra.
- Puesto en vivo: caja en la oferta 3 (plan 4 semanas). Resto de ofertas con el quiz/pantalla simple; las otras variantes quedan generadas para el A/B.
- El cupo extra de upsell (3 USD/mes) se compra en Mi cuenta, Addons: boton + y Guardar cambios (verificado: limite 4 por tienda).

## Test A/B (2026-11-04, criterio: subir el ticket promedio)
- Se arma en Marketing, Tests A/B, Nuevo test, Oferta post-compra, eligiendo la oferta A. Crea B como copia y arranca ya: la copia aparece en `ver_postcompra` con otro `oferta_id`; cargarle enseguida su HTML con `guardar_html_postcompra`. Un test no se edita (para cambiarlo se termina y se crea otro); reparto 50/50; ganador solo con 7 dias y 30 conversiones por version.
- Se prueba UNA variable en la oferta que abre la escalera (la 1: de ella cuelgan la 2 y la 3). Test activo: oferta 1, quiz (A) vs caja sorpresa (B), mismo precio y mismos textos. Si gana B, probar luego el juego en las otras ofertas y recien despues el precio.
- Precios: moneda local siempre (ver [[2026-10-31-precio-usd-base-desde-pln-del-mercado]]).

## Sin verificar
Reloj de la plataforma (no usado), render real del juego en celular, moneda del upsell (producto cargado en USD con equivalente de zl).
