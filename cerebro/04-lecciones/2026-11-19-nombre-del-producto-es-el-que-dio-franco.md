---
type: leccion
created: 2026-11-19
tags: [ofertas, portadas]
status: activa
moc: moc-productos-digitales
validada: 2026-11-20
---
# El nombre del producto es el que dio Franco, literal

## Punto clave
Nombre = texto de "lanza X", literal. Promesa = la que Franco da; si no da, = nombre. Sin acortar, sin optimizar, sin marca, sin numero ni plazo inventado. Solo Franco lo cambia (Franco, 2026-11-20; reemplaza la version del 2026-11-19 que dejaba optimizar).

## Accion
1. oferta-investigador: guarda la orden cruda en brief-franco.md y copia a la ficha nombre_franco y promesa_franco; ignora los "candidatos de nombre" de oferta-completa.
2. Todo auditor (congruencia, landing, portada, video, meta) compara contra brief-franco.md, no entre piezas.
3. verificar-ficha.py frena si nombre_franco no esta en brief-franco.md o si nombre/promesa no coinciden.
Ejemplos (2 ofertas): orden "Guia paso a paso para que tu bebe de 0 a 2 anos duerma de corrido sin dejarlo llorar solo" -> se publico "Tutta la Notte in 14 Notti"; orden "Remedios Naturales para Sofocos e Insomnio en la menopausia +45" -> "Notti Fresche in 14 Giorni". Causa: la regla dejaba optimizar, oferta-completa enseñaba a bautizar, y los auditores comparaban entre piezas.

## Generalizacion (2026-11-20)
Todo dato que Franco dicta (nombre, promesa, precio, plazo) es la fuente. Un auditor compara contra la orden cruda (brief-franco.md), nunca solo entre piezas: piezas coherentes entre si pero distintas de la fuente = CORREGIR. Cuando Franco cambia una regla, grep de la frase vieja en .claude/agents, ~/.claude/skills y 02-notas y corregir todo en el mismo paso; si no, la regla vieja reaparece en la proxima oferta. Cada auditor dice que fuente uso. Compuerta ya puesta tambien en ebook-auditor-previo, ebook-auditor y postcompra-auditor.

## Punto clave (agregado Franco 2026-11-29)
Promesa de mas de ~60 caracteres: el NOMBRE del producto es un resumen de 3-7 palabras de esa promesa (sin inventar nada que no diga).
Va en titulo de portada, nombre en Impultienda y anuncios. La promesa completa va como subtitulo de portada y H1 de la landing.
Accion: al cerrar la ficha, medir len(promesa); si >60, llenar `nombre_corto` y que todo agente lo use en tapa/producto.
Ejemplo: oferta modelada con nombre=promesa de ~140 caracteres puesta entera en la portada; Franco: "queda muy mal tanto texto".
Si Franco dio un nombre corto propio, manda el suyo.
