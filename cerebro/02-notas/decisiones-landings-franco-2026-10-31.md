---
type: nota
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-10-31 (Franco, instrucciones directas)"
aliases: ["Reglas de landings vigentes"]
---

# Reglas de landings vigentes (Franco, 2026-10-31)

## Punto clave
Una tienda nueva en Impultienda por cada oferta y por cada pais. Precio siempre en la moneda local del mercado. Estructura fija de landing. Sin el metodo multi-idioma.

## Reglas
- **Sin multi-idioma.** Se descarta [[metodo-multi-idioma-una-tienda-impultienda]]. No se usan `data-t` ni `?lang=`.
- **Una tienda por oferta y por pais.** Aunque sea la misma oferta: otra tienda en Impultienda para cada mercado.
- **Precio en moneda local.** Nunca en USD. En Impultienda: el mercado Default de la tienda en la moneda del pais, y el precio base y el tachado cargados en esa moneda.
- **Estructura fija, en este orden:** promesa, dolores, beneficios, presentacion del producto (donde se compra), garantia, bonos. Nada mas. Puede haber imagenes entre medio.
- **Imagenes obligatorias en TODA landing (Franco, 2026-11-09):** (1) una imagen en cada beneficio; (2) un bloque de imagen entre dolores y beneficios; (3) la MISMA portada del hero/promesa dentro de la presentacion (precio y reloj), siempre; (4) una imagen en cada bono. Nuggets PL es ejemplo de calidad (no plantilla; cada oferta con su identidad) y no se toca. Multidivisa en TODA tienda (Franco, 2026-11-09): Multidivisa ACTIVA en la tienda (multidivisa_lista true) y landing solo con {{price}}/{{currency}}: el visitante ve la moneda de su pais por conversion automatica, SIN necesidad de Markets (Franco, 2026-11-09: S/O Italia con IP de Italia muestra euros y esta bien). Markets solo se usa para precio fijo redondo. Se verifica con IP del pais, nunca por ver_markets solo.
- **Boton de compra:** solo dentro de la presentacion del producto. Ademas, un boton flotante que aparece al llegar a la presentacion y desaparece si la persona vuelve a subir antes de ella.
- **Coherencia:** textos, imagenes, colores e identidad de la web salen de la oferta y tienen que sumar entre si.
- **Landings solas:** Claude crea y optimiza las landings sin pedir aprobacion en cada paso. Franco revisa el resultado.

## Señal de detección
- **Estas por crear una landing, cambiar su estructura o su moneda → detente: revisa esta nota; una tienda por oferta y por pais, moneda local, estructura fija, sin multi-idioma.**
