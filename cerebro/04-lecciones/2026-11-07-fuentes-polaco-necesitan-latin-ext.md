---
type: leccion
created: 2026-11-07
tags:
  - meta-ads
status: activa
moc: moc-meta-ads
---

# Fuentes de Remotion sin latin-ext rompen el polaco

## Punto clave
Con subsets ["latin"] las letras ł ą ę salen en otra fuente (feo, distinto). Cargar siempre ["latin","latin-ext"] en theme.ts para PL y otros idiomas europeos. Senal: mirar la hoja de contactos con subtitulos en polaco antes de entregar.

## Que hacer
Revisar theme.ts de cada proyecto nuevo. Verificado en R25 con miniatura (TŁUMACZYSZ, kochają, dwanaście). Plantillas ya corregidas.
