---
type: propuesta-aprendiz
created: 2026-12-02
tags: [cerebro-ia]
status: aplicada-2026-12-02
moc: moc-cerebro-ia
---
# Propuesta: aplicar YA el parche del hook de garantias (7ma vez)

Accion: UPDATE de herramienta. Leccion, INDEX y checklist: NOOP (no cambia lo que hace un agente; cambia el detector).
RECURRENCIA: 7ma vez (11-24 x3, 11-25, 11-29, 11-30, 12-02). Pasa 3 strikes: arreglar la causa, no sumar leccion.

## Senal de deteccion
Tarea programada (Cerebro-Markets-Auditor, 2026-12-02, APROBAR, 0 cambios) y el hook pide aprendiz por "correccion de Franco".

## Causa raiz
El parche de 2026-11-29 y 2026-11-30 nunca se aplico: `es_de_agente` (linea 115 de hook-garantias-agentes.py) no excluye "Ejecucion desatendida" (grep 2026-12-02: 0 matches).

## Parche exacto
`~\herramientas\hook-garantias-agentes.py`, funcion `es_de_agente` (linea 115), primera linea del cuerpo:
```python
    if re.search(r"ejecuci[oó]n desatendida|^\s*auditor cerebro-", p, re.I): return True
```
Verificar: pasar al hook el prompt de markets-auditor.prompt.md y confirmar que no pide aprendiz; pasar "no, eso esta mal" y confirmar que si.

## Nota para el orquestador
Proponerlo de nuevo no sirve: el que ejecuta tiene que editar el .py (no es leccion; no pasa por 04-lecciones).
