---
type: nota
created: 2026-10-31
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-10-31 (Franco mando 8 landings para guardar como ejemplos ganadores)"
aliases: ["Landings ganadoras de referencia", "Biblioteca de landings"]
---

# Landings ganadoras de referencia

## Punto clave
Son las 10 landings que Franco marco como ganadoras. Se guardan en dos lugares: el HTML bajado en `_adjuntos/landings-ganadoras/` del cerebro y en la PC (`~\fuentes\landings-ganadoras\`). Se usan para estructura y ritmo, nunca para copiar textos, colores ni testimonios. Si alguna cae de la web, queda la copia.

## Inventario
| # | Landing | Que vende | Archivo | Estado de la copia |
|---|---|---|---|---|
| 01 | emprendeconsabiduria.com/products/libro | Libro (Emprende con sabiduria) | 01.html | HTML real, 130 KB |
| 02 | emprendeconsabiduria.com/products/planner | Planner | 02.html | HTML real, 123 KB |
| 03 | emprendeconsabiduria.com/products/psicologa | Producto de psicologia (Shopify) | 03.html | HTML real, 92 KB |
| 04 | saludvivaglobal.myshopify.com/pages/recetas-vigor | Recetas de vigor (Salud Viva) | 04.html | HTML real, 114 KB |
| 05 | peluditosgourmet.shop | Recetas caseras para perros | 05.html | HTML real, 180 KB |
| 06 | emprendeconsabiduria.com/products/gratitud | Producto de gratitud | 06.html | HTML real, 109 KB |
| 07 | cheflurecheadas.vercel.app | Recetas de batatas en pote (Chef Luana) | 07-render.md | HTML era una cascara de JS: se guardo el DOM renderizado como texto estructurado |
| 08 | clubpecado.store/products/3-en-1-... | Cartas para parejas (contenido adulto) | 08.html | HTML real, 213 KB. Solo como estructura, no para anuncios con esa oferta |
| 09 | miratualma.com | Guia digital de meditacion (Mira Tu Alma, propia de Franco) | 09.md | Sin archivo en disco: solo la descripcion de esta nota (scrape 2026-11-08). Candidata E2 (confirmar mercado y ticket en USD). Aporta el CARRUSEL AUTOMATICO de paginas del ebook: ver [[carrusel-paginas-ebook-automatico]] |
| 10 | Natal em Macrame (tienda Impultienda, PT-PT) | Curso/ebook de decoraciones navidenas en macrame, 80 proyectos + 8 bonos | 10.html | HTML real, 104 KB (2026-11-09). Franco la paso como ganadora. Orden: promesa con plazo, dolor, transformacion, proyectos, que recibis, 8 bonos, contenido, precio unico, CTA final (7 links a checkout). Para copiar: promesa "en 4 dias + vendelas", bonos con nombre y valor, contenido por capitulos. NO copiar: testimonios, FAQ, bloque de garantia/riesgo (reglas 34 y estructura fija), 8 bonos (nosotros 3) |
| 11 | <tienda>.impultienda.ar (Impultienda, guia de IA con prompts y plantillas) | Guia digital de IA | 11.html | HTML real, 132 KB (2026-11-13). Franco la paso como referencia de calidad y coherencia visual, aunque su estructura no es la fija. Sirve para paleta, tipografia, calidad de tarjetas e imagenes. NO copiar su orden. |

## Estructura fija de la landing (Franco, 2026-11-13, inquebrantable)
Toda landing de oferta nueva tiene estos bloques, en este orden, sin agregar ni quitar ninguno:
1. Promesa (con la imagen del producto)
2. Dolores
3. Imagen de oferta general del producto (puente dolores-beneficios)
4. Beneficios
5. Carrusel que muestra el producto por dentro
6. Presentacion con un solo boton de compra
7. Garantia de 7 dias (solo aca, nunca en el checkout)
8. Bonos

Regla: el modelo de referencia se elige por coherencia con la oferta que se lanza (no siempre la misma landing). Esta estructura reemplaza la lista de 6 bloques de antes.

Fallas a NO copiar en ofertas nuevas (regla 44 y 34): testimonios y rating 4.9; contador de reloj de las 15:00 (usar contador de 15 min); texto de "reembolso segun condiciones" (no se ofrece reembolso, regla 34).

## Como se usa
- Antes de armar una landing de una oferta nueva, abrir 2 o 3 de esta lista del mismo tipo (digital, bajo precio, publico familiar) y anotar: orden de secciones, cantidad de CTAs, lugar de la imagen del producto, uso de bonos.
- Analisis profundo (desarme) de una landing de esta lista: pedirlo por nombre. El analisis queda en una nota aparte `ref-<nombre>`.
- Las 8 se bajaron sin renderizar, salvo la 07. Para una medicion de paleta o estructura: `anatomia.py` y `paleta.py` sobre la URL viva, o sobre la copia local con `ojos.py foto --url file:///...`.

## Lo que no se copia (criterio de Franco)
- Testimonios, FAQ, "mas recomendado" y planes multiples: no entran en las landings nuevas (estructura fija de 6 bloques).
- Colores y textos de la referencia: cada oferta tiene su paleta derivada (ver [[procedimiento-identidad-visual-landing]]).

## Señal de deteccion
- **Estas por armar una landing o por proponer estructura y no abriste esta lista → detente: mira al menos 2 referencias del mismo tipo primero.**
