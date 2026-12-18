---
type: leccion
created: 2026-10-30
tags: [ofertas, productos-digitales, cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-10-30
moc: moc-cerebro-ia
source: "yo, sesion 2026-10-30"
---

# Landing: leer el cerebro antes de escribir una línea de HTML

## Punto clave
Antes de la primera línea de HTML de una landing, leer en este orden: 1. `02-notas/metodo-multi-idioma-una-tienda-impultienda.md` — DESCARTADO 2026-10-31: ver `02-notas/decisiones-landings-franco-2026-10-31.md`. 2. `02-notas/metodo-mentor-luca-resumen.md` y `02-notas/decisiones-oferta-franco-2026-10-29.md` (estructura, contador de 15 min, cero testimonios). 3.


## Qué pasó
Para la oferta de nuggets en polaco hice cuatro landings seguidas. Ninguna usó lo que el cerebro ya tenía: el método multi-idioma, la estructura del mentor Luca, las decisiones D1-D29 y el harness de maquetas. Las dos primeras no tenían claves `data-t` ni tokens de precio, así que la tienda no podía traducirlas. Además copié una landing de referencia sin adaptarla a la oferta, y dije que E2 a E5 no existían sin revisar el harness completo.

## Por qué pasó
Tomé la primera referencia que tenía a mano y fui directo a escribir HTML. No hice el paso de inventario de fuentes antes de empezar. Y cuando no encontré una pieza (la paleta de la oferta), concluí que el cerebro no tenía nada, en vez de buscar más.

## Cómo evitar
Antes de la primera línea de HTML de una landing, leer en este orden:
1. `02-notas/metodo-multi-idioma-una-tienda-impultienda.md` — DESCARTADO 2026-10-31: ver `02-notas/decisiones-landings-franco-2026-10-31.md`.
2. `02-notas/metodo-mentor-luca-resumen.md` y `02-notas/decisiones-oferta-franco-2026-10-29.md` (estructura, contador de 15 min, cero testimonios).
3. `.claude/skills/maqueta-landing/references/arnes.html` (solo lo que sirve: E1 y E6 se descartan) y `.claude/skills/evaluar-landing/SKILL.md`.
4. `02-notas/transcreacion-landings-y-anuncios-por-idioma.md` (la estructura se hereda, los textos se transcriben).
Usar `data-t` en todo texto que no sea precio. El precio va con los tokens `{{price}}`, `{{original_price}}`, `{{savings}}`, `{{currency}}`, fuera de nodos traducibles. Verificar el precio desde un mercado de ese país, no desde la IP propia.

## Señal de detección
- **Estás por escribir HTML de una landing o cambiar su estructura → detente: lee los 4 archivos de la lista antes, y confirma que cada texto tenga `data-t` y el precio tenga tokens.**
- **Estás por dar una landing por verificada con un auditor que mide precio en USD → detente: el precio se ve desde un mercado del país, no desde tu IP.**
