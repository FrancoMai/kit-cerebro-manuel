# Propuesta aprendiz 2026-12-09: cambio masivo en publicados = prueba en 2-3 campanas primero

Accion: UPDATE (regla CLAUDE.md "CAMBIO MASIVO EN ANUNCIOS PUBLICADOS" + leccion nueva enlazada). Recurrencia: 1ra vez de esta causa (no 3 strikes).

## Senal de deteccion
Un plan o script toca anuncios publicados en 4+ campanas a la vez (reemplazos regla 65, cambio_00h, renovaciones, arreglos de mejoras IA).

## Causa raiz
El orquestador trata "avisar antes" como unico freno y planifica el cambio en TODAS las campanas, sin una fase de prueba medible.

## Leccion (04-lecciones/2026-12-09-meta-cambio-masivo-primero-prueba-en-2-3-campanas.md)
---
type: leccion
created: 2026-12-09
tags: [meta-ads]
status: propuesta
moc: pendiente
source: "Franco, sesion 2026-12-09"
---
# Cambio masivo en anuncios publicados: primero prueba en 2-3 campanas
## Punto clave
Todo cambio en anuncios publicados que abarque muchas campanas se hace primero en 2-3 campanas de prueba, se mide 3+ dias cerrados y con resultado igual o mejor se extiende. Nunca el lote entero de una.
## Caso
Renovacion S/O: 88 pares de reemplazo en 24 campanas; Franco lo limito a India, Ucrania y Grecia porque en paralelo se compara "campana nueva vs conjunto nuevo dentro de la vieja".
## Accion
Plan masivo = listar campanas de prueba + fecha de medicion + criterio de extension; scripts aceptan lista de campanas (por defecto la de prueba, nunca "todas").

## Linea de INDEX
- Cambio en anuncios publicados de 4+ campanas -> primero 2-3 campanas de prueba, medir 3 dias cerrados, despues extender: [[2026-12-09-meta-cambio-masivo-primero-prueba-en-2-3-campanas]]

## Linea de checklist (reglas-de-franco-para-agentes.md)
- 2026-12-09 | meta-armador, meta-vigia | Cambio en publicados de muchas campanas: probar en 2-3, medir 3 dias cerrados y recien extender [[2026-12-09-meta-cambio-masivo-primero-prueba-en-2-3-campanas]]

## Moldes a cambiar
(de `propagar-regla.py buscar "cambio masivo"`)
1. cerebro/CLAUDE.md:31, agregar al final de la regla: "PRIMERO PRUEBA (Franco 2026-12-09): 2-3 campanas de prueba, 3 dias cerrados, despues extender. [[2026-12-09-meta-cambio-masivo-primero-prueba-en-2-3-campanas]]"
2. .claude/agents/meta-armador.md:101 y .claude/agents/meta-vigia.md:41: agregar debajo la linea de checklist de arriba.
3. 02-notas/reglas-de-franco-para-agentes.md:151: agregar debajo la linea de checklist.
4. 04-lecciones/INDEX.md:172: agregar debajo la linea de INDEX.
5. herramientas/escala-vuelta.ps1:33 y herramientas/arreglar-mejoras-ia.py:13: comentario "cambio masivo = avisar antes y probar en 2-3 campanas".
6. _staging/oferta-renovacion-so-2026-12-09/mercados/cambio_00h.py: limitar a India, Ucrania, Grecia (staging, lo hace el orquestador de esa oferta).
7. 02-notas/regla-renovacion-creativos-ofertas-escaladas.md: sumar "reemplazos en campanas vivas: primero 2-3 de prueba".
Patron viejo para `propagar-regla.py viejo`: no hay frase vieja contradictoria (la regla nueva suma, no reemplaza).
