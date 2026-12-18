# Propuesta aprendiz 2026-11-24: SIN VERIFICAR siempre con dueno y comando

Accion: UPDATE (leccion e INDEX ya existen: 2026-11-24-controles-sin-verificar-los-cierra-el-orquestador; no se agrega leccion ni linea de INDEX nueva).
Senal: informe de auditor con SIN VERIFICAR / "re-auditar despues" / estado IN_PROCESS que el orquestador reenvia a Franco como "falta".
Causa raiz: la salida del auditor permite SIN VERIFICAR sin dueno ni comando de cierre, y el orquestador lo lee como pendiente externo.
Recurrencia: 1ra vez de esta causa exacta (relacionada con leccion 2026-11-24-api-campos-sin-verificar). Sin checklist nuevo por 3 strikes.

## Parche 1: agente meta-auditor, seccion de salida (linea 35)
Agregar al final de la linea: "Cada SIN VERIFICAR lleva al lado el comando exacto que lo cierra (ej. impultienda_configurar_tracking sin datos, firecrawl_scrape mobile+location, ads_get_ad_entities) y 'dueno: orquestador, este turno'. Lo que puedas leer vos, leelo antes de devolver."

## Parche 2: linea de checklist (reglas-de-franco-para-agentes.md, Checklist aprendido)
- 2026-11-24 | auditores y orquestador | Todo SIN VERIFICAR sale con su comando de cierre y lo cierra el orquestador en el mismo turno, nunca a Franco. [[2026-11-24-controles-sin-verificar-los-cierra-el-orquestador]]
