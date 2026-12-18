---
type: leccion
created: 2026-10-31
tags: [ofertas, productos-digitales]
status: activa
recurrencias: 2
validada: 2026-10-31
moc: moc-productos-digitales
source: "yo, sesion 2026-10-31 (Franco pidio quitar telefono del checkout, ya lo habia pedido)"
---

# El checkout nunca pide teléfono: solo email, nombre y apellido

## Punto clave
- Al configurar cualquier checkout o landing: `impultienda_configurar_checkout` con `pedir_telefono: false`, y verificar que quede solo email, nombre y apellido. - No activar teléfono en ningún caso ni en ninguna oferta.


## Qué pasó
El checkout de Nuggetsy PL tenía el campo teléfono. Franco pidió quitarlo, y ya lo había dicho antes. Lo tuve que quitar después de que él lo señalara.

## Por qué pasó
La regla estaba en una nota de landing, no en el momento de armar el checkout. No la consulté al configurar.

## Cómo evitar
- Al configurar cualquier checkout o landing: `impultienda_configurar_checkout` con `pedir_telefono: false`, y verificar que quede solo email, nombre y apellido.
- No activar teléfono en ningún caso ni en ninguna oferta.

## Señal de detección
- **Estás por configurar un checkout o una landing de Impultienda → detente: confirmá que el teléfono esté apagado (pedir_telefono: false).**

Ver feedback-checkout-sin-telefono (memoria) y [[circuito-landing-impultienda]].
