# Propuesta aprendiz 2026-11-14: hook de veredictos ignoraba el handback

Accion: ADD leccion + UPDATE linea 75 de INDEX (misma familia: hook-garantias vs handback, 2da vez) + ADD checklist.
Senal: ads_activate_entity bloqueado siempre aunque el auditor dijo APROBAR; el hook no registra ningun veredicto.
Causa raiz: el hook se probo con texto inventado, no con un reporte real de subagente, y los auditores entregan el veredicto por el tool SubagentHandback (tool_use), no en last_assistant_message.

## Leccion propuesta: 04-lecciones/2026-11-14-hook-lee-veredicto-del-handback-del-agente.md
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-14"
---
# Hook que lee veredictos tiene que leer el handback del agente

## Punto clave
Los subagentes entregan su informe por el tool SubagentHandback; ese texto NO esta en last_assistant_message ni en bloques text. hook-garantias-agentes.py (subagent-stop) solo leia eso, nunca registro un APROBAR y bloqueo ads_activate_entity siempre.

Accion: todo hook que parsea veredictos lee tambien el transcript del agente, incluido el input de los tool_use cuyo nombre contenga "handback". Antes de darlo por bueno, se prueba con un reporte REAL de handback (transcript real) y se verifica que devuelve el veredicto esperado (regla 9: artefacto, no proxy). 2da falla de la familia hook-garantias/handback (ver 2026-11-09): a la 3ra, checklist dentro del hook.

## Linea INDEX (reemplaza la 75, misma area)
- **El hook marca correccion de Franco con un `Subagent hand-back`, o bloquea una accion aunque el auditor aprobo** -> [[2026-11-09-hook-garantias-confunde-handback-de-subagente-con-correccion-de-franco]] / [[2026-11-14-hook-lee-veredicto-del-handback-del-agente]]: el handback es de subagente; el veredicto vive en el tool_use SubagentHandback del transcript; probar el hook con un handback real.

## Linea checklist (reglas-de-franco-para-agentes.md)
- 2026-11-14 | hooks / orquestador | Un hook que lee veredictos de agentes se prueba con un reporte real de handback antes de darlo por bueno. [[2026-11-14-hook-lee-veredicto-del-handback-del-agente]]

Parche: ya aplicado en ~/herramientas/hook-garantias-agentes.py (fallback al transcript con tool_use *handback*). Sin parches pendientes.
