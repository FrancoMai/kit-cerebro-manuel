---
type: leccion
created: 2026-11-15
tags: [productos-digitales, ofertas]
status: activa
moc: "[[moc-productos-digitales]]"
source: "yo, sesion 2026-11-15 (Franco corrigio el carrusel estatico de fegato-grasso-senza-fame)"
aliases: ["Carrusel de landing debe deslizarse solo"]
---

# Carrusel de landing debe deslizarse solo

## Punto clave
Un carrusel de landing que no se mueve solo es un fallo. Se usa la receta de [[procedimiento-carrusel-automatico-landing]] (marquee con SEG=34) en TODAS las landings. Se verifica por artefacto con curl: `id="trk"` y `SEG=34` presentes, `scroll-snap-type` ausente.

## Senal
Landing con `.car` que usa scroll-snap y no tiene JS, o un carrusel que el auditor no mira en movimiento.

## Que paso
La landing de fegato tenia el carrusel con scroll-snap estatico. Franco lo vio y pidio que sea igual que articolazioni-leggere: automatico.

## Que hacer
1. Reemplazar el carrusel por la receta canonica, con leer_html y guardar_html (reemplazos, preview, confirmar).
2. Verificar en la URL publica con curl.
3. Mantener el chequeo en landing-constructor y landing-auditor (check 6d) y en el checklist (item 21).

Relacionado: [[2026-11-12-landing-editar-html-de-impultienda-no-el-renderizado]]
