---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
recurrencias: 2
validada: 2026-10-31
moc: moc-cerebro-ia
source: "yo, sesion 2026-10-31 (propuse bajar la calidad de las imagenes sin buscar la forma de subirlas a Impultienda)"
---

# Impultienda: buscar la subida firmada antes de proponer un workaround

## Punto clave
Subir una imagen propia a Impultienda, sin pérdida y sin pasos manuales: 1. `impultienda_editar_producto` con `imagen: "subir"`, `formato: "webp"` (o png, jpg, gif) y `item_id` del producto. Devuelve `url_subida` y `ruta`. No cambia nada todavía. 2. `curl -X PUT -H "Content-Type: image/webp" --data-binary @archivo.webp "<url_subida>"` (vence en ~2 h, máximo 5 MB). 3.


## Qué pasó
Para publicar las imágenes de la landing propuse comprimirlas mucho y pegarlas en base64 dentro del HTML, con pérdida de calidad y gasto alto de tokens. Franco lo rechazó: sus amigos lo hacen directo en Impultienda, sin bajar calidad.

## Por qué pasó
No busqué primero. La base de conocimiento de Impultienda (`impultienda_faq`) y las descripciones de las herramientas ya tenían la respuesta: una subida firmada. Propuse una idea sin investigar la plataforma.

## Cómo evitar
Subir una imagen propia a Impultienda, sin pérdida y sin pasos manuales:
1. `impultienda_editar_producto` con `imagen: "subir"`, `formato: "webp"` (o png, jpg, gif) y `item_id` del producto. Devuelve `url_subida` y `ruta`. No cambia nada todavía.
2. `curl -X PUT -H "Content-Type: image/webp" --data-binary @archivo.webp "<url_subida>"` (vence en ~2 h, máximo 5 MB).
3. `impultienda_editar_producto` con `imagen: "confirmar"`, la misma `ruta` y el `item_id`. Recién ahí queda como imagen del producto.
4. URL pública: `https://<tienda>.impultienda.ar/storage/v1/object/public/ebook-images/<ruta>` (verificada con curl: 200, image/webp).
Mismo patrón para el logo (`impultienda_cambiar_logo`) y los PDFs (`impultienda_cargar_entregable`).

## Señal de detección
- **Estás por proponer comprimir, pegar base64 o subir a un servicio externo para una imagen de Impultienda → detente: buscá antes en `impultienda_faq` y en las herramientas `editar_producto` (imagen subir/confirmar) y `cargar_entregable`.**
