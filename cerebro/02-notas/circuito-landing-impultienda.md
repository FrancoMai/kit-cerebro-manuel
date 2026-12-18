---
type: nota
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-10-31 (circuito verificado en Nuggetsy PL, tienda b2bdc057)"
aliases: ["Circuito de landing en Impultienda", "Procedimiento de landing Impultienda"]
---

# Circuito de landing en Impultienda (paso a paso, verificado)

## Punto clave
Todo se hace por MCP, sin pasos manuales de Franco. Las imágenes se alojan en Impultienda (sus propios productos), no en servicios externos. Nada se publica sin la orden de Franco (guardar_html con confirmar).

## 1. Precios (moneda local)
- La tienda tiene moneda base USD: el listado muestra el precio base en USD y no se puede cambiar a PLN. Lo visible para el comprador en el mercado propio sale del precio fijo del mercado.
- Mercado propio del país (ej. Polska, PLN) con `impultienda_precio_por_pais` (previa, luego confirmar con token) para el principal (precio y tachado), el bump y el upsell post-compra.
- Verificar con `impultienda_ver_markets` (precios_fijos por mercado).
- Limitación: el Default no lleva precios fijos. Países sin mercado propio ven el precio base convertido. Por eso: una tienda por país (regla de Franco 2026-10-31).

## 2. Imágenes de productos (portada y bonos; mismo flujo para ambos)
1. `impultienda_editar_producto` con `imagen: "subir"`, `formato: "webp"`, `item_id` (principal o bono).
2. `curl -X PUT -H "Content-Type: image/webp" --data-binary @archivo.webp "<url_subida>"` (vence ~2 h, máximo 5 MB).
3. `impultienda_editar_producto` con `imagen: "confirmar"`, `ruta` y `item_id`.
4. URL pública: `https://<tienda>.impultienda.ar/storage/v1/object/public/ebook-images/<ruta>` (verificada: 200).
- Tamaño: WebP de hasta 1200 px, calidad 85-88 (portada), 900 px (bonos).

## 3. Imágenes de beneficios y recursos libres (CORREGIDO 2026-10-31)
- NO usar base64. Van a «Recursos» de la tienda con:
  (a) `impultienda_subir_recurso_desde_url` si la imagen ya tiene URL https pública (la pasa a WebP y devuelve la URL);
  (b) `impultienda_link_subida_recursos` si está en la PC (link de 30 min, hasta 50 archivos).
- Después `impultienda_ver_recursos` para leer la URL pública y usarla en el HTML.

## 4. HTML de la landing
- Landing de HTML propio en tienda clásica. Editar el HTML final con URLs de Impultienda; no dejar rutas relativas.
- Tokens de precio: {{price}}, {{original_price}}, {{savings}}, {{currency}}.
- Vista previa: `impultienda_guardar_html` sin confirmar (devuelve token). Confirmar solo con la orden de Franco.

## 5. Verificación
- Imágenes: `curl -I` a cada URL pública (200, image/webp).
- Precios: `impultienda_ver_markets` y `impultienda_precio_por_pais` (sin cambios = ya fijado).
- Landing: captura en el navegador de trabajo, una sola pestaña, y cerrar al terminar.

## Señal de detección
- **Estás por cargar una oferta en Impultienda → recorré 1 a 5 en orden; no propongas compresión, base64 ni pasos manuales antes de verificar el paso 3 de Beneficios.**
