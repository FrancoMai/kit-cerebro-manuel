# Propuesta aprendiz: mas paginas del libro, medido y con prioridad a las ilustradas (UPDATE)

Accion: UPDATE (no ADD). Ya existe la regla "MAS LIBRO" (CLAUDE.md regla 61, nota formato-edicion-video-obligatorio-2026-11-16, commit e9fbe5b, hoy). Falta: (1) que video-auditor la MIDA, (2) priorizar paginas mas ilustradas y paso a paso.
Recurrencia: 2da vez el mismo dia (regla escrita en nota pero no en agentes). Causa raiz: la regla quedo en CLAUDE.md/nota y no como compuerta medible en creador-creativos ni video-auditor.

## Senal de deteccion
Video de anuncio con libro solo al inicio y despues tramos de B-roll seguidos; Franco: "pocas paginas".

## Leccion (04-lecciones/2026-11-21-video-paginas-del-libro-medidas-50-por-ciento.md)
---
type: leccion
created: 2026-11-21
tags: [meta-ads]
status: activa
moc: moc-meta-ads
---
# Paginas del libro >= 50% del video, medido
## Punto clave
Una regla de montaje que no se mide en el auditor no se cumple. En todo video nuevo, libro (portada + paginas) >= 50% del tiempo, medido por la tabla frase-clip; paginas elegidas por mas ilustradas y paso a paso; B-roll intercalado, nunca 2 tomas seguidas.
Ejemplo: rodilla IT 2026-11-21, libro solo al inicio. Solo visual: el guion no cambia.
## Accion
creador-creativos: sumar % libro en la tabla y elegir paginas por ilustracion. video-auditor: medirlo y CORREGIR si < 50% o 2+ B-roll seguidos.

## Linea de INDEX
- [meta-ads] Montas o auditas video -> libro >= 50% del tiempo, paginas ilustradas/paso a paso, max 1 B-roll seguido; auditor lo mide. [[2026-11-21-video-paginas-del-libro-medidas-50-por-ciento]]

## Linea de checklist (reglas-de-franco-para-agentes)
2026-11-21 | creador-creativos, video-auditor | Medir libro >= 50% del tiempo, paginas ilustradas, nunca 2 B-roll seguidos. [[2026-11-21-video-paginas-del-libro-medidas-50-por-ciento]]

## Parches exactos (no aplicados)
- creador-creativos.md, lista de montaje, despues del item 11: "12. MAS LIBRO MEDIDO (2026-11-21): la tabla frase-clip suma % de tiempo con libro (portada+paginas) >= 50%; paginas elegidas por mas ilustradas y paso a paso, sin repetir; nunca 2 tomas de B-roll seguidas. El guion no cambia."
- video-auditor.md, despues del item 9: "9-bis. Libro en pantalla: sumar segundos de portada+paginas en las hojas de cuadros. CORREGIR si < 50%, si hay 2+ B-roll seguidos o si las paginas mostradas son de solo texto habiendo ilustradas/paso a paso."
- clon-videos: NO aplica (clon copia el original, regla 70).
