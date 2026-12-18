---
type: propuesta-aprendiz
created: 2026-11-30
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---
# Propuesta: aplicar el parche pendiente del hook de garantias (6ta vez)

Accion: UPDATE de herramienta. Sin leccion, sin linea de INDEX ni checklist (NOOP en ambos).
RECURRENCIA: 6ta vez (2026-11-24 x3, 11-25, 11-29, 11-30). Pasa los 3 strikes: se arregla el detector, no se suma leccion.

## Senal de deteccion
Corrida desatendida (Cerebro-Markets-Auditor, 2026-11-30) y el hook exige llamar al aprendiz sin correccion de Franco.

## Causa raiz
El parche de la propuesta 2026-11-29-hook-garantias-tarea-programada-no-es-correccion.md nunca se aplico: el regex CORRECCION sigue leyendo todo prompt.

## Parche exacto
`~\herramientas\hook-garantias-agentes.py`, funcion `es_de_agente` (~linea 115), antes del return:
```python
    if re.match(r"\s*(auditor cerebro-|ejecucion desatendida)", t, re.I) or "tarea programada" in t[:600].lower():
        return True
```
Verificar: prompt de Cerebro-Markets-Auditor no crea correccion-pendiente-<sid>.json; "esta mal, corregilo" si la crea.
Descartar la propuesta del 11-29 al aplicar esta (la reemplaza).
