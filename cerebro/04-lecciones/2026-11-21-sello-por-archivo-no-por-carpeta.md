---
type: leccion
created: 2026-11-21
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "ingenieria inversa lanzamiento 2026-11-21, aprobado por Franco"
validada: 2026-11-21
---
# Sello por archivo, no por carpeta

## Punto clave
El chequeo dijo "sello EDITADO o no aprobado" sin que el video cambiara: la huella cubria la carpeta y un archivo nuevo (copys.md) la cambio. Sellar cada mp4 aprobado por su propia huella; textos y notas van en otra carpeta.

## Senal
Sello invalido sin que la pieza aprobada haya cambiado.

## Accion
`sellos.py` con la ruta de cada archivo aprobado, nunca la carpeta. Nada nuevo dentro de una carpeta sellada.
