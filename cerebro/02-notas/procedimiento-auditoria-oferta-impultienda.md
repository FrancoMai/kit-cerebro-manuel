---
type: nota
created: 2026-10-30
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-10-30 (Franco pidio auditar toda oferta antes de lanzar)"
aliases: ["Auditoria de oferta Impultienda", "Checklist de oferta"]
---

# Auditoria de oferta en Impultienda (antes de lanzar)

## Punto clave
Ninguna oferta se da por lista sin pasar esta auditoria entera, verificada contra Impultienda (MCP), no de memoria. Si un punto falla, la oferta NO se lanza: se dice cual y el paso exacto.

## Orden de la landing (fijo, para toda oferta nueva)
1. Promesa = la que dio Franco; si no dio, = nombre del producto, que es el literal de "lanza X" (sin numero ni plazo que Franco no dio; regla 2026-11-20).
2. Mini presentacion del producto y de la oferta.
3. Dolores ("Znasz to?" / equivalente).
4. Oferta: precio tachado, precio real, ahorro, contador de 15 min.
5. Beneficios.
6. Presentacion de compra: precio y boton a `/checkout`.
7. Garantia.
8. Bonos.
Sin testimonios ni preguntas frecuentes (D10 de [[decisiones-oferta-franco-2026-10-29]]).

## Como se escribe
- HTML propio con tokens de Impultienda: `{{price}}`, `{{original_price}}`, `{{savings}}`, `{{currency}}`. Asi lo traduce la tienda por mercado. Nada de textos de idioma en JavaScript.
- Boton de compra: `href="/checkout"` (la tienda agrega UTMs y upsells solos).
- Guardar en dos pasos: vista previa, luego confirmar con token.

## Checklist de auditoria
- [ ] Tienda clasica (no checkout) si hay landing propia.
- [ ] Producto principal con precio por mercado y precio tachado (`impultienda_listar_productos`, `impultienda_ver_markets`).
- [ ] Bonos: nombres y descripciones de la oferta, sin precio, sin claims de salud.
- [ ] Order bump = upsell SIN `solo_post_compra`, precio por mercado.
- [ ] Upsell post-compra = `solo_post_compra`, precio por mercado, y funnel post-compra creado (`impultienda_ver_postcompra`). Sin funnel, la oferta no se muestra.
- [ ] Downsell configurado (`impultienda_ver_postcompra`).
- [ ] Entregable cargado en el principal y en cada bono/upsell (`estado_generacion` distinto de "pending" o PDF/link cargado).
- [ ] Pasarela operativa y pixel con token CAPI (`impultienda_estado_onboarding`, `impultienda_ver_pagos`).
- [ ] Landing: los 8 bloques en orden, tokens presentes, contador de 15 min, sin testimonios ni FAQ (`impultienda_ver_landing`).
- [ ] Pagina publica: tokens renderizados (sin `{{` sueltos), boton a `/checkout`, precio correcto para el mercado.
- [ ] Ningun producto activo con precio o nombre que no acordamos (los auto-generados por la tienda se corrigen).

## Herramientas
- Impultienda (MCP): las de lectura de arriba.
- `~/herramientas/auditar-landing.py <url> <idioma>`: revisa restos de idioma, boton a /checkout, precio renderizado, imagenes y contadores (pensado para landings clonadas; sirve de control basico).
- Skill `evaluar-landing`: compuertas de diseno (anterior a D10; leer con la capa de Franco arriba).

## Señal de detección
- **Estas por dar una oferta por lista o por decir "lista para lanzar" → detente: corre el checklist completo contra Impultienda y muestra cada punto con su resultado.**
