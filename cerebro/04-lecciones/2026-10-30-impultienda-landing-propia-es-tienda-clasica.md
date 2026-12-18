---
type: leccion
created: 2026-10-30
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 1
validada: 2026-10-30
moc: moc-productos-digitales
source: "yo, sesion 2026-10-30"
---

# Landing propia en Impultienda = tienda clasica + guardar_html

## Punto clave
Para cualquier landing propia en Impultienda: crear tienda tipo clasica (crear_tienda, tipo clasica, descripcion de 20+ caracteres), luego impultienda_guardar_html en dos pasos (vista previa, luego confirmar con token). Checkout solo sirve si la landing vive afuera. Ademas, en clasica el precio tachado y el contador se configuran en la landing; los precios por mercado van con precio_por_pais.


## Qué pasó
Para la oferta de nuggets en polaco arme la landing (HTML propio) y la quise alojar en Impultienda. Cree una tienda de tipo checkout, que no tiene landing: no admite HTML propio ni aloja la pagina. Hubo que rehacer el trabajo en una tienda clasica.

## Por qué pasó
No consulte impultienda_conocimiento antes de elegir el tipo de tienda. La base dice que el checkout no tiene landing y que el tipo no se convierte despues. Asumi el tipo por el nombre ("checkout") sin verificar qué aloja cada uno.

## Cómo evitar
Para cualquier landing propia en Impultienda: crear tienda tipo clasica (crear_tienda, tipo clasica, descripcion de 20+ caracteres), luego impultienda_guardar_html en dos pasos (vista previa, luego confirmar con token). Checkout solo sirve si la landing vive afuera. Ademas, en clasica el precio tachado y el contador se configuran en la landing; los precios por mercado van con precio_por_pais.

## Señal de detección
- **Estás por crear una tienda de Impultienda para una landing propia (HTML) → detente: la landing va en tienda clasica con guardar_html; checkout no aloja landing. Lee impultienda_conocimiento antes de crear.**
