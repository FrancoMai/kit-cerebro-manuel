---
type: leccion
created: 2026-11-14
tags:
  - cerebro-ia
  - meta-ads
status: propuesta
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-14"
---
# Editar las compuertas de un auditor sin renumerar ni probarlo lo deja roto

## Senal de deteccion
Vas a agregar, quitar o cambiar un punto de la lista de compuertas de un agente auditor (.claude/agents/*-auditor.md).

## Causa raiz
Se inserto una compuerta nueva en la lista sin renumerar y sin correr el auditor despues: quedaron dos "10", el punto 11 mezcla registro con el prefijo de nombre, y la seccion Salida sigue diciendo "tabla de 11 compuertas" con 13 puntos.

## Punto clave
Un auditor es infraestructura: si no devuelve APROBAR / CORREGIR / BLOQUEAR con una tabla que cuadra, no protege nada. Un punto nuevo sin renumerar y sin prueba es una falla.

## Accion
1. Antes de editar: leer la lista completa y contar las compuertas.
2. Al agregar: insertar en el lugar logico, renumerar todo el bloque en forma consecutiva y actualizar el conteo de la seccion Salida.
3. Un punto por numero: no mezclar dos reglas en la misma compuerta.
4. Correr `py -3 ~/herramientas/validar-agentes.py` (debe decir "agentes ok").
5. Probar el auditor en seco sobre un caso real o de prueba y verificar que la tabla sale completa con el numero nuevo, antes de decir "listo".
6. Si el auditor falla, arreglar la causa raiz; nunca reintentarlo igual.

## Linea de INDEX (UPDATE de la linea 46, "Estas por crear/editar un agente en .claude/agents/")
Agregar al final: "si editas compuertas de un auditor: renumerar, conteo de Salida y prueba en seco antes de darlo por listo. [[2026-11-14-auditor-compuerta-editada-sin-renumerar-ni-probar]]"

## Linea de checklist (aprendido)
2026-11-14 | meta-auditor (y todo auditor) | Al cambiar compuertas de un auditor: renumerar, actualizar el conteo de la Salida, correr validar-agentes y probarlo en seco antes de darlo por listo. [[2026-11-14-auditor-compuerta-editada-sin-renumerar-ni-probar]]

## Parche exacto sugerido (no aplicado)
Agente meta-auditor, seccion "## Compuertas": renumerar todo el bloque en forma consecutiva (hoy hay dos "10" y el punto 11 mezcla registro con prefijo). Dejar el prefijo "PS - / PC -" solo en la compuerta de nombre del anuncio. Seccion "## Salida" (ultima linea del archivo): cambiar "tabla de 11 compuertas" por el numero real de puntos.

## Recurrencia
Segunda vez que un auditor queda sin prueba tras un cambio (la primera: 2026-11-14-auditor-nuevo-se-prueba-en-caso-real). No llega a 3 strikes: no crear agente nuevo.

## Notas
- Franco (2026-11-14): "arregla este error de una vez porque no quiero que se vuelva a cometer... el auditor tiene que seguir funcionando".
- Accion propuesta: UPDATE (linea 46 de INDEX) + ADD de la leccion.
