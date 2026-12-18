---
type: leccion
created: 2026-11-21
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "ingenieria inversa lanzamiento 2026-11-21, aprobado por Franco"
validada: 2026-11-21
---
# Ebook: autochequeo antes del auditor

## Punto clave
Un ebook llego a 6 vueltas de auditor por paginas faltantes e ilustraciones repetidas. El constructor cuenta paginas contra el indice y hashes de ilustraciones antes de entregar; los videos no arrancan sin ebook APROBAR.

## Senal
ebook-auditor da CORREGIR por paginas faltantes o ilustraciones repetidas; videos rehechos por falta de paginas para mostrar.

## Causa raiz
El constructor entregaba sin contar paginas ni ilustraciones unicas, y la etapa de videos arrancaba con el ebook a medio hacer.

## Accion
Conteo en el cierre de ebook-constructor (paginas = indice, 0 ilustraciones repetidas por hash, 0 paginas solo texto). Videos esperan el sello del ebook; mientras, guiones, ganchos y clips.
