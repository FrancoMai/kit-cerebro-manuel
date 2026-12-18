# Propuesta aprendiz 2026-12-10: diagnostico = la causa explica los que andan y los que no

Accion: ADD (grep "hipotesis", "no entrega", "causa" en INDEX y agentes meta: sin leccion equivalente). Recurrencia: 1ra vez.

## Senal de deteccion
Vas a decirle a Franco "la causa es X" o pedirle una accion (cambiar app, permiso, pago, cuenta) para destrabar entrega, ventas o un error.

## Causa raiz
Se tomo la primera hipotesis plausible como causa sin contrastarla contra el grupo de control (63 anuncios de la misma app 2.0 entregando 63/63; la app vieja tambien en desarrollo y funcionaba).

## Leccion propuesta: 04-lecciones/2026-12-10-diagnostico-la-causa-debe-explicar-lo-que-si-funciona.md
---
type: leccion
created: 2026-12-10
tags: [meta-ads, cerebro-ia]
status: propuesta
moc: pendiente
source: "Franco, correccion 2026-12-10"
---
# La causa tiene que explicar tambien lo que SI funciona

## Punto clave
Antes de llamar "causa" a algo o pedirle una accion a Franco, cruzar la hipotesis con los casos que funcionan bajo la misma condicion. Si X esta presente en los que andan, X no es la causa. Se busca lo que cambia entre los que andan y los que no.

## Accion
1. Armar 2 grupos: los que fallan y los que andan (misma cuenta, app, pixel o pagina).
2. Por cada hipotesis: esta en ambos grupos = descartada. La causa tiene que estar solo en los que fallan.
3. Hasta tener eso: decirle "hipotesis, sin confirmar" y seguir probando solo (regla 48). Nada de pedirle acciones.
4. Ejemplo: las campanas nuevas no entregaban y se culpo a la app en modo desarrollo. Pero 63 anuncios de la misma app entregaban 63/63 y la app vieja tambien estaba en desarrollo.

## Linea de INDEX
- [[2026-12-10-diagnostico-la-causa-debe-explicar-lo-que-si-funciona]] SENAL: decir "la causa es X" o pedir accion a Franco por una falla. NUCLEO: X presente en lo que SI anda = no es causa; cruzar ambos grupos antes.

## Linea de checklist (Checklist aprendido)
- 2026-12-10 | meta-vigia, meta-auditor, analista-anuncios | Antes de dar una causa o pedirle algo a Franco, verifica que no este en lo que SI anda | [[2026-12-10-diagnostico-la-causa-debe-explicar-lo-que-si-funciona]]

## Moldes a cambiar
`propagar-regla.py buscar "no entregan"` = 0 moldes; `buscar diagnostico` = solo usos ajenos (descargos medicos, quiz). Lineas a agregar:
- .claude/agents/meta-vigia.md, tras la linea 7 (GUARDIA CP CEREBRO), agregar: "> DIAGNOSTICO (Franco 2026-12-10): una causa de no entrega solo vale si NO esta en los anuncios que si entregan (misma app/cuenta/pixel); si no, es hipotesis y se sigue probando solo, sin pedirle nada a Franco."
- .claude/agents/meta-auditor.md, tras la linea 7: misma linea.
- .claude/agents/analista-anuncios.md, al final de su procedimiento de diagnostico: misma linea.
- meta-vigia.md y meta-auditor.md linea 7 dicen "Crear creativos nuevos por Graph falla con 1885183 (app en modo desarrollo)": NO es patron viejo a borrar (el 1885183 es un error real documentado), pero agregar "(modo desarrollo NO frena la entrega de anuncios ya creados)".
Patron viejo para `propagar-regla.py viejo`: ninguno.
