# Plantillas de prompts para APIMart (gpt-image-2)

Solo para piezas SIN texto. El texto, los marcos y los rotulos los pone el HTML.

## Formato base

```
[TIPO DE PIEZA], [SUJETO PRINCIPAL], [CONTEXTO Y LUZ], [ESTILO], [PALETA EN HEX],
no text, no letters, no logos, no watermark, no people's faces, clean composition
```

Las palabras "no text, no letters" van siempre. Si el modelo mete texto, la pieza se descarta.

## Foto de producto o resultado (pagina de ficha, portada, "Como venderlo")

```
Professional product photograph of [PRODUCTO], [ESTADO: fresco / terminado / en proceso],
placed on [SUPERFICIE], [FONDO SOBRIO], soft natural window light, shallow depth of field,
commercial quality, 2:3 vertical, no text, no logos, [PALETA: colores de la oferta]
```

## Foto de proceso (paso a paso)

```
Close-up photo of [ACCION EN CURSO: por ejemplo "hands rolling dough into a log"],
[HERRAMIENTAS VISIBLES], warm even light, neutral background, editorial food/craft photography,
no text, no letters, 2:3 vertical
```

## Ilustracion tecnica o botanica (sin rotulos: los pone el HTML)

```
Fine-line technical illustration of [SUJETO], [VISTAS: frontal y de corte], thin dark ink lines
on cream paper, subtle hatching, no labels, no numbers, no text, no arrows, 2:3 vertical,
palette [HEX DE LA OFERTA]
```

## Textura o fondo de portada

```
Seamless [TEXTURA: linen / paper / dark green grid] background, subtle, low contrast,
no text, no objects, palette [HEX]
```

## Piezas que NO se generan con APIMart

- Titulos, pasos, tablas, precios, cifras, rotulos con flechas: HTML.
- Iconos de tarjeta: HTML/SVG simple (o un icono vectorial propio), no imagen generada.
- Cualquier texto en polaco, frances o ingles dentro de la imagen.

## Formato del archivo piezas.json

```json
[
  {
    "slug": "01-portada-foto",
    "prompt": "Professional product photograph of ...",
    "size": "2:3",
    "resolution": "2k"
  }
]
```

Verificar que `size` acepte el valor antes de la tanda completa: el script trae "4:5" por defecto y el formato del libro es 2:3.
