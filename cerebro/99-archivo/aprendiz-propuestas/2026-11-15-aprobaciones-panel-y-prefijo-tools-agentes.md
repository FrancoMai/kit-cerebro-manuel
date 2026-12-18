# Propuesta aprendiz 2026-11-15: aprobaciones del panel y prefijos de tools

Accion: ADD leccion + UPDATE INDEX linea 46 (area agentes/hooks) + ADD checklist. Recurrencia: 2da vez de "frenar esperando a Franco con orden de lanzar" (ver feedback-no-preguntar-resolver-y-lanzar); no 3 strikes aun.

Senal: un agente cierra BLOQUEADO esperando una aprobacion de Franco en un panel (link vencido), o un auditor da BLOQUEAR por "tool not found".
Causa raiz: el orquestador trato un paso de panel como paso de Franco en vez de hacerlo con Chrome de trabajo, y validar-agentes.py no verifica que los prefijos mcp__ de los agentes existan.

## Leccion propuesta: 04-lecciones/2026-11-15-aprobacion-de-panel-la-hace-claude-y-prefijos-de-tools-validados.md
---
type: leccion
created: 2026-11-15
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "Franco, sesion 2026-11-15"
---
# Aprobacion de panel la hace Claude; prefijos de tools validados
## Punto clave
Con orden de lanzar, un "Aprobar en el panel" (Impultienda u otro) o un link vencido NO es bloqueo: Claude abre el panel con Chrome de trabajo (abrir-oculto.ps1), aprueba y verifica por artefacto. Un agente con tools de prefijo viejo (mcp__claude_ai_Meta_Ads_MCP__ -> hoy mcp__claude_ai_Facebook_Ads__) falla en silencio y su auditor bloquea.
## Accion
1. Pendiente de aprobar: Chrome de trabajo, aprobar, releer el estado por la tool. Solo si pide login de Franco, una linea.
2. validar-agentes.py: cruzar cada mcp__<servidor>__ de los agentes con los servidores cargados; prefijo inexistente = falla.
Caso: Articolazioni Leggere IT, pixel pendiente + meta-auditor con prefijo viejo.

## Linea de INDEX (anexar al final de la linea 46)
‖ [Un agente queda BLOQUEADO esperando "Aprobar" en un panel, o da tool not found] aprobalo vos con Chrome de trabajo y verifica; validar-agentes.py chequea que existan los prefijos mcp__. [[2026-11-15-aprobacion-de-panel-la-hace-claude-y-prefijos-de-tools-validados]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-11-15 | orquestador lanzar-oferta / auditores | Aprobacion pendiente en un panel o link vencido: aprobala con Chrome de trabajo y verifica; nunca cerrar BLOQUEADO por eso. [[2026-11-15-aprobacion-de-panel-la-hace-claude-y-prefijos-de-tools-validados]]

## Parches (no aplicados)
- ~/herramientas/validar-agentes.py: agregar chequeo: extraer tools `mcp__X__*` del frontmatter de cada agente y fallar si X no figura en los servidores MCP vigentes (lista en settings / `claude mcp list`).
- skill lanzar-oferta, seccion de bloqueos: "Pendiente de Aprobar en panel = paso de Claude via Chrome de trabajo, no de Franco".

APRENDIZAJE: un paso de panel o link vencido nunca es bloqueo; lo resuelve Claude con el navegador de trabajo.
