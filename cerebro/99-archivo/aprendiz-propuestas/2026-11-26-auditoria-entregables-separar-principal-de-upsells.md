# Propuesta aprendiz 2026-11-26: veredicto de entregables separa principal vs upsells/bonos
Accion: UPDATE de [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]] (solapa: ya cubre A/B y filtro de activas; falta separar principal/upsells y verificar artefacto).

## Senal de deteccion
Vas a dar un veredicto de entregables (Drive/Impultienda) de una tienda: principal, bumps, upsells, bonos.

## Causa raiz
Se comparo todo contra el principal y se reporto desde un proxy (listado) en vez del artefacto de cada producto, sin explicar la causa al reportar.

## Leccion (parche: agregar a "Que paso" y "Accion" de la leccion existente; total leccion <=1500 car.)
Que paso (+): Auditoria reporto "Drive solo tiene I y II" (correcto para el principal; el hallazgo real era si los upsells III, IV, Simbolismo y guias tenian contenido propio), explico mal los titulos repetidos (eran versiones A/B) y marco bonos como faltantes sin abrir el artefacto.
Accion (+):
4. Separar el veredicto en bloques: principal / bumps / upsells / bonos. Cada uno se compara con lo que DEBE contener (su propia promesa), nunca con el principal; un upsell con el contenido del principal = hallazgo.
5. "Falta" solo tras abrir el artefacto de ese producto (entregable cargado, Drive, tiene_entregable); si no se puede verificar, decirlo asi.
6. Cada hallazgo se explica en palabras simples con su causa real (ej. "son 2 versiones A/B del mismo upsell") ANTES de pedir decision a Franco.

## Linea de INDEX (UPDATE de la linea existente de la 2026-11-26, linea 132)
- [productos-digitales] Vas a auditar tiendas o productos de Impultienda -> filtrar activas primero; veredicto separado principal/bumps/upsells/bonos, cada uno contra lo que debe contener; "falta" solo tras abrir el artefacto; A/B no es duplicado; explicar simple. [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]]

## Linea de checklist (len 220 o menos)
2026-11-26 | auditor | Separa principal/upsells/bonos, compara cada uno con lo que debe tener, abre el artefacto antes de decir falta, explica simple | [[2026-11-26-auditoria-tiendas-filtrar-activas-antes-de-reportar]]

## Parche a agente/skill
No cambia procedimiento de un agente; si hay agente auditor de entregables, agregar las reglas 4-6 a su checklist.

## Recurrencia
2da vez misma familia (auditoria con proxy/sin explicar, antes: 40 "sin archivo"). Aun no 3 strikes; si vuelve, checklist dentro del agente auditor.
