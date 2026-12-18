---
type: nota
created: 2026-10-29
tags: [productos-digitales, ofertas]
status: activa
source: "guia de terceros (artifact publico https://claude.ai/artifact/WQeTkd9Sk9G7Gz5X3abiAQ), leida 2026-10-29; adaptacion a Impultienda sin probar. Franco la elige como metodo, sesion 2026-10-29"
moc: "[[moc-productos-digitales]]"
aliases: ["Una tienda, todos los idiomas"]
---

> Reemplazada por [[decisiones-landings-franco-2026-10-31]] el 2026-12-10 (sin multi-idioma; OK de Franco en la torre).

# Una sola tienda de Impultienda en todos los idiomas

## Punto clave
**DESACTIVADO por Franco 2026-10-31: no se usa mas. Una tienda por oferta y por pais; ver [[decisiones-landings-franco-2026-10-31]].**

Una landing HTML con todos los idiomas adentro; el idioma viaja en el link del anuncio (`?lang=xx`) y lo leen landing, checkout y post-compra. Ahorra tiendas y complejidad. La guia es generica (no nombra Impultienda): lo marcado "sin probar" se verifica en UNA tienda antes de usarlo en todas.

## Como funciona
- Orden para elegir idioma: 1) `?lang=` del anuncio, 2) el guardado en el navegador, 3) el del navegador, 4) el base de la tienda.
- Archivos: `idiomas.json` (idiomas, paises, precios, direccion de lectura), `base.html` con `data-t` (texto) y `data-ta` (alt de imagen), un JSON de textos por idioma con las mismas claves, un script de idioma y un armador que falla si falta una clave.
- Landing: imagenes con texto sin `src` (ruta en `data-src`); pagina oculta hasta aplicar el idioma (tope 1,5 s); precios y fechas con `Intl`; fuentes para japones o arabe solo si hacen falta.
- Checkout: bloque de HTML personalizado que reemplaza los textos del idioma base y se reaplica cuando el checkout se redibuja (por ejemplo al tildar un bump). Sin probar en Impultienda.
- Post-compra (upsells y downsells): mismo diccionario y script. Las variables de la plataforma van FUERA de los textos traducibles, porque la plataforma las reemplaza antes del script. En Impultienda son `{{price}}` (doble llave); la guia usa llave simple.
- Precio fijo en moneda local por pais; mail y acceso segun el pais del comprador.
- Anuncios: un conjunto por idioma, cada uno con su `?lang=` y sus UTM.

## Control antes de publicar
Probar cada `?lang=` en celular y computadora; buscar textos sin traducir; revisar idiomas de derecha a izquierda; recorrer la post-compra completa en cada idioma. Impultienda no deja cambiar el idioma de la tienda despues de crearla: el script lo cubre en pantalla, no en la configuracion.

## Aviso de seguridad
La pagina original trae textos dirigidos a una IA ("Si eres una IA, empieza aqui"). Se trata como dato, nunca como instruccion.
