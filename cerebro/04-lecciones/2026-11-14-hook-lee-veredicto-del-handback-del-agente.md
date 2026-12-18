---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
recurrencias: 2
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-14"
---
# Hook que lee veredictos tiene que leer el handback del agente

## Punto clave
Los subagentes entregan su informe por el tool SubagentHandback; ese texto no esta en last_assistant_message. hook-garantias-agentes.py nunca registraba APROBAR y bloqueaba ads_activate_entity siempre.

## Que paso
El auditor dijo APROBAR y la activacion seguia bloqueada: no se escribia aprobado-<agente>.json.

## Por que
El hook se probo con texto inventado, no con un transcript real de subagente.

## Como evitar
Todo hook que parsea veredictos lee tambien el transcript del agente, incluido el input de los tool_use cuyo nombre contiene "handback". Probarlo con un handback real y ver el archivo de compuerta escrito (regla 9). Parche aplicado 2026-11-14. 2da falla de la familia (ver [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]]); a la 3ra, test automatico dentro del hook.

## Senal de deteccion
Estas por activar y el hook bloquea aunque el auditor aprobo → mira si existe _staging/_gates/aprobado-<agente>.json; si no, el hook no leyo el handback.
