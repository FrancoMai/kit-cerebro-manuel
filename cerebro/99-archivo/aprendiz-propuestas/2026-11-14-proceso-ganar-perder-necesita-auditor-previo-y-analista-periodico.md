PROPUESTA aprendiz 2026-11-14. Accion: ADD (INDEX ya tiene una linea de contracargos, pero es de causa puntual "falta boton de descarga"; esta es general y distinta).

## Senal de deteccion
Un proceso automatico o diario cuyo resultado es ganar/perder (disputas, apelaciones, postulaciones, tests de anuncios) responde o envia sin revision previa y nadie mide la tasa de ganados ni compara ganados vs perdidos.

## Causa raiz
Se automatizo el ENVIO pero no el control de calidad previo ni el ciclo de medicion, asi la tasa quedo estancada (61% ganados) sin que nadie descubra por que se perdia el resto.

## Leccion (archivo propuesto: 04-lecciones/2026-11-14-proceso-ganar-perder-auditor-previo-y-analista-periodico.md)
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia, finanzas]
status: activa
moc: pendiente
---
# Todo proceso ganar/perder lleva auditor previo y analista periodico

## Punto clave
Un proceso cuyo resultado es ganar o perder no se deja solo con "responder y listo". Necesita (1) un auditor que revise cada salida contra un playbook ANTES de enviarla y (2) un analista periodico que compare ganados vs perdidos (ingenieria inversa) y actualice el playbook.

## Accion
- Crear playbook de "que hace ganar" con la evidencia y el formato que ganaron.
- Auditor previo: checklist contra el playbook; sin PASA no se envia.
- Analista (semanal, tarea programada): mide tasa de ganados, compara casos ganados vs perdidos, propone cambios al playbook y al checklist.
- Medir la tasa desde el dia 1; si no hay medicion, el proceso no esta terminado.
Ejemplo: contracargos, 61% ganados con respuesta diaria sin auditor. Se crearon contracargo-auditor, contracargo-analista y el playbook.

## Linea de INDEX
- **Un proceso con resultado ganar/perder (contracargos, apelaciones, disputas) responde sin auditor previo o nadie mide ganados vs perdidos** -> playbook de lo que gana + auditor previo al envio + analista periodico de ganados vs perdidos; sin medicion no esta terminado. [[2026-11-14-proceso-ganar-perder-auditor-previo-y-analista-periodico]]

## Linea de checklist (<=220 car.)
- 2026-11-14 | todo agente con proceso ganar/perder | Antes de enviar, pasa por auditor contra playbook; programa analista periodico de ganados vs perdidos y mide la tasa. [[2026-11-14-proceso-ganar-perder-auditor-previo-y-analista-periodico]]

## Parche a agentes/skills
Ninguno (los agentes ya fueron creados por el orquestador). Sugerencia: la tarea diaria de contracargos debe invocar contracargo-auditor antes de responder.

## Recurrencia
No es 3er strike de la misma causa: primera vez como patron general. Ya se resolvio con agentes especificos; el aporte es la regla para futuros procesos similares.
