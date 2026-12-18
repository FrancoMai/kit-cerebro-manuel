PROPUESTA aprendiz 2026-11-14. Accion: UPDATE de la propuesta hermana `2026-11-14-proceso-ganar-perder-necesita-auditor-previo-y-analista-periodico.md` (misma leccion; si el auditor-aprendizajes prefiere archivos separados, ADD). Recurrencia: 2da vez del patron "se declaro terminado sin probar el artefacto" (ver leccion hook-probar-con-llamada-real 2026-11-07); aun no 3 strikes, sin agente nuevo.

## Senal de deteccion
Se crea un auditor, analista o playbook y se da por terminado sin haberlo corrido sobre un caso real, o el analista periodico depende de datos que viven en un staging que se vacia.

## Causa raiz
Se verifico que los agentes existen y cargan, no que funcionan sobre un caso real ni que sus datos persisten; el analista semanal habria medido un vacio.

## Leccion (archivo propuesto: 04-lecciones/2026-11-14-auditor-nuevo-se-prueba-en-caso-real-y-lleva-registro-persistente.md)
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
moc: pendiente
---
# Todo auditor nuevo se prueba en un caso real y necesita registro persistente

## Punto clave
Un auditor o analista no esta terminado cuando carga sin error: esta terminado cuando se corrio (en seco) sobre un caso real y deja evidencia, y cuando los datos que el analista va a medir viven en un registro persistente (02-notas/), no en _staging.

## Accion
- Antes de decir "listo": correr el auditor sobre 1 caso real o historico y anotar el veredicto; si no discrimina, ajustar el checklist.
- Crear el registro de casos (una fila por caso: fecha, resultado, motivo) y hacer que el proceso diario lo llene al actuar.
- Verificar que el analista lee ese registro y que tiene filas; sin datos no se programa.
- Si Franco ya dijo "aplicalo", se aplica; no se deja pregunta pendiente por la leccion general.
Ejemplo: contracargos; auditor, analista y playbook creados sin prueba ni registro; se agrego 02-notas/contracargos-registro-casos.md y prueba en seco.

## Linea de INDEX
- **Estas por dar por terminado un auditor, analista o playbook nuevo** -> corrido en seco sobre un caso real + registro persistente en 02-notas/ que el proceso llena y el analista lee; sin filas no hay medicion; si Franco dijo "aplicalo", no dejar la pregunta pendiente. [[2026-11-14-auditor-nuevo-se-prueba-en-caso-real-y-lleva-registro-persistente]]

## Linea de checklist (<=220 car.)
- 2026-11-14 | todo agente que crea auditores o analistas | Corre el auditor en seco sobre un caso real y crea el registro persistente en 02-notas/ que el analista lee, antes de dar listo. [[2026-11-14-auditor-nuevo-se-prueba-en-caso-real-y-lleva-registro-persistente]]

## Parche a agentes/skills
Ninguno. Sugerencia: tarea diaria de contracargos, al responder, agrega la fila en 02-notas/contracargos-registro-casos.md (ya aplicado por el orquestador).
