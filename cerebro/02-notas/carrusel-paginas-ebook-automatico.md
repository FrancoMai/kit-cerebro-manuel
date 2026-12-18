---
type: nota
created: 2026-11-08
tags: [productos-digitales, ofertas]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-08 (Franco pidio aplicar el carrusel automatico de la landing Mira Tu Alma en todas las webs)"
aliases: ["Carrusel de paginas del ebook"]
---

# Carrusel automatico de paginas del ebook

## Punto clave
Bloque de la landing con las paginas interiores del ebook en un carrusel que avanza solo. Franco lo pidio para TODAS las landings nuevas. Muestra el producto sin copiar la referencia: las paginas son del ebook de cada oferta.

## Como aplicarlo
- Tomar 6 a 10 paginas interiores del ebook propio de la oferta (las que se ven bien a 375 px de ancho).
- Ubicarlo despues del bloque de beneficios y antes del precio.
- Movimiento automatico, en bucle; sin flechas obligatorias. Pausa al pasar el mouse en escritorio.
- Imagenes livianas (WebP o JPEG comprimido) para que no frene la carga.
- No usar paginas ajenas ni de la landing de referencia.

## Codigo verificado (2026-11-09)
Sacado de la landing Elevatify (clases `preview-carousel`, `carousel-track`, `carousel-group`, `carousel-slide`); verificado en vivo que avanza solo. Receta:
- Marquee infinito: el grupo de slides va DUPLICADO (el 2do con aria-hidden). Track `display:flex;width:max-content`, grupo `display:flex;gap:18px;padding-right:18px;flex-shrink:0`.
- Contenedor `width:100vw;left:50%;transform:translateX(-50%);overflow:hidden;touch-action:pan-y`: sale del ancho de la columna y queda centrado.
- JS con requestAnimationFrame y translate3d; velocidad por TIEMPO (`pos+=gw*dt/(SEG*1000)` con SEG=34 (Franco 2026-11-09: mas rapido; antes 68, la mitad de veloz; vale para TODAS las landings), dt tope 100 ms), no por cuadro, para que no dependa de los Hz de la pantalla. Cuando `pos>=gw` resta `gw`. Arrastre con mouse y touch, pausa con hover. `prefers-reduced-motion`: sin animacion, scroll horizontal.
- Imagenes con width/height y aspect-ratio 2/3 + `loading="lazy"`, asi el ancho del grupo no depende de la carga.
- Hospedaje: las paginas van a Impultienda con editar_producto "subir" (PUT firmado, sin confirmar) y se usa la URL publica.
- Generador de la aplicacion Pan PL: `_staging/oferta-pan-pl/landing/gen.py`. Aplicado y publicado 2026-11-09 (8 paginas). Verificado en la tienda: se mueve, centrado a 375 px, sin desborde.

Referencia: [[referencias-landings-ganadoras]] (fila 09).

## Actualizacion 2026-11-15 (Franco)
Es OBLIGATORIO en toda landing de toda oferta: el carrusel SIEMPRE se desliza solo. La receta canonica (CSS, HTML y JS listos para pegar, verificados en fegato-grasso-senza-fame) esta en [[procedimiento-carrusel-automatico-landing]]. Si la oferta vieja tiene scroll-snap estatico, se reemplaza por esa receta.
