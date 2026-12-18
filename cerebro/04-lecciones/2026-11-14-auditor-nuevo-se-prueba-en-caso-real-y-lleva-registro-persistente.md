---
type: leccion
created: 2026-11-14
tags: [cerebro-ia, finanzas]
source: "Franco, sesion 2026-11-14 (correccion: ingenieria inversa de contracargos)"
status: activa
recurrencias: 1
validada: 2026-11-14
moc: moc-cerebro-ia
---

# Auditor nuevo: se prueba en un caso real y lleva registro persistente

## Punto clave
Un proceso que se gana o se pierde (contracargos, 61% ganados) necesita auditor previo contra un playbook y analista semanal de ganados vs perdidos. Un auditor no esta terminado cuando carga sin error: esta terminado cuando corrio en seco sobre un caso real y los datos que el analista mide viven en un registro de 02-notas/, no en _staging.

## Que paso
Cree contracargo-auditor, contracargo-analista y el playbook y valide solo que los agentes cargan. No los probe en un caso real y el analista no tenia datos persistentes que medir. Ademas deje una pregunta pendiente a Franco cuando ya habia dicho "aplicalo". La prueba en seco (EG #780833) dio BLOQUEAR: 0 descargas, acceso sin reenviar, respuesta que afirmaba entrega.

## Accion
- Antes de decir "listo": correr el auditor en seco sobre 1 caso real y anotar el veredicto; si no discrimina, ajustar compuertas.
- Registro de casos persistente (una fila por caso) que el proceso diario llena y el analista lee: [[contracargos-registro-casos]]. Sin filas no hay medicion.
- Contracargos: medir la tasa desde el dia 1; playbook en [[contracargos-playbook-ganar-2026-11-14]].
- Si Franco dijo "aplicalo", se aplica; no se deja pregunta pendiente.
