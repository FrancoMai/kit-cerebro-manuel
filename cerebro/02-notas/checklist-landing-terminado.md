---
type: nota
created: 2026-11-14
tags: [ofertas, productos-digitales]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-13 (Franco respondio SI a los 20 puntos)"
aliases: ["Checklist de landing terminada", "Criterio de terminado de landing"]
---

# Checklist de landing terminada
- 3 BONOS EXACTOS (Franco, 2026-12-10, regla dura; metodo Luca D30+ manda sobre D8 "2 a 4"): toda oferta NUEVA o MODELADA lleva EXACTAMENTE 3 bonos gratis (ni 1, ni 2, ni 4, ni 5), cada uno con portada de libro, valor tachado + GRATIS, y 1 <img> por bono en el bloque 8. Modelar no copia la cantidad del competidor. Bono que sobra de duplicar_tienda se convierte en uno de los 3, nunca se borra dejando 2. Menos o mas de 3 = ROJO/BLOQUEAR (chequeo-lanzamiento.py compuertas). Clones: copian el original. [[2026-12-10-landing-con-1-bono-en-vez-de-3]]

## Punto clave
Toda landing de oferta nueva se da por lista solo si cumple los 20 puntos (Franco, 2026-11-13: SI a todos). Estructura de 8 bloques en orden, FAQ opcional solo al final, imagenes con tope menor a 1 USD y auditor antes y despues. Estilo de referencia: Apple; congruencia con la oferta y el avatar.

## Estructura (8 bloques, en orden, sin agregar ni quitar)
1. Promesa con la imagen del producto.
2. Dolores.
3. Imagen de oferta general (puente dolores-beneficios).
4. Beneficios.
5. Carrusel del producto por dentro.
6. Presentacion con un solo boton de compra.
7. Garantia de 7 dias (solo en la landing).
8. Bonos (con portada de libro real).
Opcional: FAQ al final, solo si aporta.

## Los 21 puntos de terminado
1. Los 8 bloques, en ese orden.
2. Promesa arriba, con imagen del producto.
3. Imagen de oferta general entre dolores y beneficios.
4. Carrusel del producto por dentro.
5. Un solo boton de compra en la presentacion.
6. Garantia de 7 dias solo en la landing.
7. Bonos con portada de libro real.
8. Cero testimonios y cero rating.
9. Cero FAQ en el medio, cero "como funciona", cero planes multiples.
10. Contador de 15 minutos, siempre.
11. Nunca decir "PDF": decir ebook o guia digital.
12. Sin promesa de cura ni aviso medico; se nombra la condicion.
13. Checkout sin texto legal ni aviso de desistimiento.
14. Checkout sin campo de telefono (solo email, nombre y apellido).
15. Precio base en USD y precio local fijo por mercado; -75% con tachado (tachado = precio / 0,25).
16. Portada de la landing igual a la portada principal del producto.
17. Pixel con token CAPI verificado antes de prender anuncios.
18. Revisada a 390 px, sin scroll horizontal.
19. Texto de las imagenes en el idioma del mercado.
20. Paleta y tipografia propias de cada oferta, congruentes con la oferta y el avatar.
21. Carrusel AUTOMATICO: se desliza solo (marquee del procedimiento), SEG=34, sin scroll-snap ni flechas como unico movimiento. Verificar con `curl ... | grep -o 'id="trk"\|SEG=34'`. Receta: [[procedimiento-carrusel-automatico-landing]] (Franco, 2026-11-15).

## Imagenes
- Gasto por landing menor a 1 USD (APIMart).
- Auditor antes de generar y auditor despues de generar.
- Insumos: portada aprobada y paginas del ebook por oferta.

## Referencias
- Modelo: la landing de [[referencias-landings-ganadoras]] mas coherente con la oferta (no siempre la misma).
- Calidad y paleta: landing 11 (domina-la-ia-en-7-dias), en _adjuntos/landings-ganadoras/11.html.
- Diseno: Apple como referencia de marca.

## Señal de deteccion
- **Estas por dar una landing por lista → recorre los 20 puntos antes de decir "listo".**
