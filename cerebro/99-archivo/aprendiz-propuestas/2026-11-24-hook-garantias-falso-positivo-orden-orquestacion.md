---
accion: UPDATE de [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]] (3er strike del mismo hook)
---
# Propuesta: hook-garantias marca ordenes de orquestacion como correccion

**Senal**: mensaje "GARANTIA (hook): Franco corrigio algo ('Orquestas la auditoria final...')" sin que Franco corrigiera nada.

**Causa raiz**: CORRECCION (hook-garantias-agentes.py linea 29) busca palabras sueltas (rechaz, correg[ií], sigue sin, otra vez, te dije) en los primeros 1500 chars del prompt; una orden larga de orquestacion las trae como instrucciones al auditor ("si rechaza", "corregi"), y no hay filtro por tipo de mensaje.

**Parche exacto (lo aplica el orquestador/Franco, no el aprendiz)**: hook-garantias-agentes.py, modo_prompt, antes de la linea 130:
1. Saltear CORRECCION si el prompt empieza con verbo de orden de agentes (`orquest|lanz[aá] (el|los)? ?\w*-?auditor|audit[aá]|arm[aá]|constru`) o mide >600 chars.
2. Exigir que la palabra de correccion este en la PRIMERA frase (p[:200]), donde Franco corrige de verdad.
3. Quitar `rechaz` y `corregi` sueltos; dejar `te dije|esta mal|asi no|ya te dije|no me gust`.

**Leccion (<=1500 chars)**: agregar a la leccion existente una linea: "Segunda variante del falso positivo: orden larga de orquestacion con palabras como rechaza/corregi. Si el hook marca correccion y el mensaje es una orden, no llames al aprendiz: di una linea 'falso positivo del detector' y cerra; la correccion real es breve y esta en la primera frase."

**Linea INDEX (UPDATE de la fila existente del hook, <=220)**: `- **Hook marca correccion ante una orden larga de orquestacion o handback** -> falso positivo: no llamar aprendiz, avisar en 1 linea; el detector mira solo la 1ra frase. [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]]`

**Checklist (<=220)**: `2026-11-24 | orquestador | Si el hook dice "Franco corrigio" y el mensaje es una orden de trabajo sin queja, es falso positivo: cerra con 1 linea, no abras aprendiz. [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]]`

**Recurrencia**: SI, 3er strike (2026-11-09 handback, 2026-11-14 lectura del hook, 2026-11-24 orquestacion). Causa raiz comun = detector por palabra suelta; checklist dentro del hook/orquestador, no agente nuevo.
