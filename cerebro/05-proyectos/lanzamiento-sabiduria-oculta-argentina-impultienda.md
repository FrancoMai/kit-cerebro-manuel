---
type: proyecto
created: 2026-10-24
tags: [lanzamientos, argentina, sabiduria-oculta]
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Lanzamiento Argentina Impultienda", "Emprende Argentina en Impultienda"]
---

# Lanzamiento: Sabiduria Oculta Argentina en Impultienda (estado vivo, 2026-10-24)
Orden de Franco 2026-10-24 (regla 28): mudar la tienda "Emprende | Argentina" de Shopify a Impultienda tal cual, y lanzar con los anuncios ganadores en CP ESCALA MANUAL. Liquidez ya.

## Hecho (verificado por artefacto, 2026-10-24 tarde, tras las correcciones de Franco)
- [x] Tienda: https://<tienda>.impultienda.ar (panel impultienda.ar/dashboard/emprende-argentina). Espanol AR.
- [x] Landing = CLON EXACTO de la de Shopify (regla 40): se tomo el HTML de <main> con todo el CSS del tema inlineado, imagenes alojadas, scripts originales (contador 9:00, "quedan 2", "personas viendo"). Altura 13.220 vs 13.215 px; boton "Agregar al carrito" verde rgb(64,195,80) = el de Shopify; enlaza a /checkout. Texto de precios literal ($19.999,00 ARS, tachado $46.800,00 ARS).
- [x] Productos en Impultienda con PORTADA y link de entrega: principal (19.999 / 46.800, entrega = carpeta Drive completa "Acceso // TODO EL CONTENIDO"), upsell III y IV (12.999 / 40.000), bono "Mini Curso de Respiracion y Presencia" (valor 19.999, carpeta REGALO 2) y bono "963 Hz God Frequency" (valor 9.999, carpeta REGALO 1). 4 portadas verificadas en la lista.
- [x] Checkout: SIN telefono (solo email, nombre y apellido), boton de pago verde #40C350, barra "personas comprando" apagada. Verificado en la pagina publica. El idioma del checkout depende del pais del comprador (visto desde Brasil sale en portugues; en el editor con Argentina sale en espanol).
- [x] Meta, CP ESCALA MANUAL: campana VENECIA 1-1-16 ARG IMPULTIENDA (id <ID>), CBO 10 USD/dia, Pixel Franco, 7d_click, sin catalogo, UTM inline. Conjunto "ARG 18-65 | 06hs | 25-10" (id <ID>) con inicio 2026-10-25 06:00 ART y 16 anuncios de video: 12 de Drive "ADS WINNERS GLOBAL/VIDEOS" (subidos a Meta por URL de Drive publica) + 4 del "diablo rojo". Conjunto viejo de 4 anuncios PAUSADO. La campana queda en PAUSA hasta el OK de Franco.

- [x] 2026-10-25 (orden de Franco): portada del upsell 2x1 cargada; 4 upsells "solo post-compra" con portada y link Drive (2x1 III-IV, Libro del Simbolismo, Paquete 5x1, Paquete 3x1). Funnel post-compra "Disparar siempre" ACTIVO en Impultienda, copiado del funnel de Aftersell (Post-compra S/O nuevo: 2x1 15.000, Simbolismo 15.990, 5x1 14.990, 3x1 14.999) y mejorado: el 5x1 (incluye III-IV) solo sale a quien rechaza el 2x1; quien lo acepta ve Simbolismo y luego 3x1 (solo herramientas), sin duplicados; cada rechazo baja a un downsell mas barato. Precios finales: 2x1 13.200, Simbolismo 15.990, 3x1 14.720; downsells 5x1 14.990, Simbolismo 10.660, 3x1 9.600 (descuento sobre precio original tachado).
- [x] 2026-10-25 Meta: campana VENECIA 1-1-16 ACTIVA, conjunto ACTIVO con inicio 2026-10-25 06:00 ART, 10 USD/dia, sin borradores. 15 anuncios activos con Instagram verificado; "Es solo un libro GANADOR" pausado (sin effective_instagram_media_id, regla 18). Franco autorizo estirar el tope de 20 a 30 USD/dia solo esta vez.
- [x] 2026-10-25 Upsells PRE-compra (orden de Franco, copiados del carrusel de Selleasy "Upsell pre compra Sabiduria" en Shopify): en Impultienda son los upsells que NO son "solo post-compra" y salen como order bump en el checkout. Cargados 2 con portada, link de Drive publico y precio: Los Secretos de una Mente Abundante (9.999 / 25.000) y Diario de Manifestacion + Tracker (9.999 / 35.000). Verificado en el checkout publico (-60% y -71%). Tope de Impultienda: 6 upsells en total (ya 6/6, 4 son post-compra).

## Falta
- [ ] Pre-compra: Selleasy ofrecia 6 (2x1 III-IV 12.999, Secretos, Diario, Guia Facil Dejar Ir la Culpa 7.999/18.000, Guia Alimentacion Consciente 11.999/40.000, Seminario Secreto 14.999/33.000). Solo entraron 2 por el tope de 6 upsells; el 2x1 ya esta como post-compra. Faltan Guia Facil, Alimentacion y Seminario: decide Franco cuales (o subir de plan).
- [x] Mercado Pago conectado en Impultienda (Franco, confirmado 2026-10-25); falta confirmar cuotas sin interes activadas (el anuncio y la landing las prometen).
- [ ] Pixel Franco + token CAPI cargados en Impultienda (Configuracion > Meta / Tracking): el sitio no carga pixel (verificado por curl).
- [ ] Compra de prueba que descargue + "Comprar - Ultima recepcion" del pixel.
- [ ] Revisar a las 06:00-09:00 ART que el conjunto gaste y que el pixel reciba eventos (sin pixel+token cargado en Impultienda no hay eventos de compra).

## Avisos al lado del entregable (regla 10, no aplicados)
- Tope diario: la regla 39 pone 20 USD/dia total y esta campana suma 10 USD: Franco la ordeno explicitamente; hay que bajar otras o confirmar el tope.
- Un 10 USD/dia con ticket ~14 USD y CPA historico ~12 USD da ~1 venta/dia: "2 ventas con 10 USD" exigiria CPA de 5 USD, no garantizable.
- Selleasy/Aftersell no se migraron (apps en iframe, sin ingresos en 30 dias).
- Campanas viejas de la cuenta (Bidcap arg, CBO ESCALA ARG S/O) siguen apuntando a Shopify.
- Quedan borradores/campana "DESCARTADO" sin publicar en la cuenta (el conector no los borra).
