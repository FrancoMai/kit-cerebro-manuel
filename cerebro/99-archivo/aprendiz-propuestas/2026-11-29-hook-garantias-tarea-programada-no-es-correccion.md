---
type: propuesta-aprendiz
created: 2026-11-29
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---
# Propuesta: tarea programada no es correccion de Franco

Accion: UPDATE de herramienta (no leccion nueva, no linea de checklist). RECURRENCIA: 5ta vez de la misma causa
(propuestas 2026-11-24 x3, 2026-11-25, hoy). Ya pasa los 3 strikes: el arreglo va al detector del hook, no a otra leccion.

## Senal de deteccion
El hook dice "Franco corrigio algo" en una ejecucion desatendida (prompt de tarea programada, ej. Cerebro-Markets-Auditor) y el cierre exige llamar a aprendiz sin que haya correccion.

## Causa raiz
El detector CORRECCION busca palabras sueltas ("rechaz", "correg", "sigue sin") en cualquier prompt, sin saber si lo escribio Franco o una tarea automatica.

## Parche exacto
Archivo `~\herramientas\hook-garantias-agentes.py`, funcion `es_de_agente` (linea ~115): sumar antes del return
```python
    if "ejecucion desatendida" in t[:600] or "tarea programada" in t[:600]:
        return True
```
Verificacion: correr el hook en modo prompt con el texto de Cerebro-Markets-Auditor y confirmar que no crea `_staging/_gates/correccion-pendiente.json`; con "esta mal, corregilo" si lo crea.
Si alguna tarea programada no dice "Ejecucion desatendida", agregar esa frase a su prompt (escala-vuelta.ps1 y pares), no ampliar el regex.

## Linea de INDEX
NOOP (es arreglo de herramienta; ya hay 4 propuestas del mismo hook).

## Linea de checklist
NOOP.
