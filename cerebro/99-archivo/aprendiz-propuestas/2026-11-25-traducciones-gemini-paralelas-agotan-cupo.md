Accion: UPDATE (va junto a la linea de INDEX "clon pre-vuelo ... traducir-gemini.py + flash-lite" y a la memoria feedback-traducir-libros-gemini-primero). No es recurrencia: 1ra vez.

Senal: traducir-gemini.py vivo pero la carpeta de salida no suma archivos en 10 min; 429/403 en todas las claves.
Causa raiz: 4 traducciones en paralelo sobre el mismo modelo flash-lite agotaron el cupo de las 8 claves, y el script reintenta sin morir.

## Leccion propuesta: 04-lecciones/2026-11-25-traducciones-gemini-en-paralelo-agotan-cupo.md
---
type: leccion
created: 2026-11-25
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Traducciones Gemini en paralelo agotan el cupo y quedan colgadas

## Punto clave
El cupo de Gemini es por modelo y se comparte entre todas las claves que usa el script. Mas de 2 traducciones a la vez lo agotan
y el proceso sigue vivo sin avanzar. "Proceso vivo" no es avance: se mide contando archivos traducidos.

## Accion
- Maximo 2 traducciones de libros a la vez con traducir-gemini.py.
- Medir avance por cantidad de archivos de salida cada 10 min, nunca por proceso vivo.
- 0 archivos nuevos en 10 min: matar y relanzar con --modelo gemini-3-flash-preview (cupo aparte; probado 200 el 2026-11-25).
- No usar gemini-flash-latest (503) ni gemini-2.5-flash (404).
- Plan B (3 relanzos sin avance o 429 en todas las claves): repartir los archivos faltantes en 8 lotes
  balanceados por caracteres (~100k c/u) y lanzar 8 agentes en paralelo que traducen y validan
  cantidad de bloques igual al original; ~10 min y ~210k tokens por agente.
Caso: 4 libros (da, fi, sv, nb) en paralelo; nb quedo 30+ min en 27/358. Plan B tradujo los 331 restantes.

## Linea de INDEX
- [productos-digitales] traducir-gemini sin sumar archivos en 10 min o 429 -> max 2 a la vez; relanzar con flash-preview; si sigue, 8 agentes por lotes. [[2026-11-25-traducciones-gemini-en-paralelo-agotan-cupo]]

## Linea de checklist (2026-11-25, clon-traductor / skill clonar-oferta)
- Correr max 2 traducciones Gemini a la vez; medir avance por archivos cada 10 min; sin avance, flash-preview; si falla, 8 agentes por lotes. [[2026-11-25-traducciones-gemini-en-paralelo-agotan-cupo]]

## Parche sugerido (no aplicado)
Memoria feedback-traducir-libros-gemini-primero.md: agregar la linea de checklist al final.
