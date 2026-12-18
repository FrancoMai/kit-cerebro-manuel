---
type: nota
created: 2026-11-09
tags: [cerebro-ia]
source: "yo, sesion 2026-11-09 (Franco: el cerebro existe para que Claude se nutra de si mismo y sea cada vez mas inteligente; prioridad maxima)"
status: activa
moc: "moc-cerebro-ia"
aliases: ["Cerebro que se nutre de si mismo"]
---

# Cerebro que se nutre de si mismo

## Punto clave
Proposito del cerebro (Franco, 2026-11-09): que Claude aprenda de TODO lo que ya sabe, en todas las areas, y sea mas inteligente cada vez. Ciclo fijo: CONSULTAR antes, ACTUAR, CERRAR el bucle despues, SINTETIZAR cada tanto. Aplica a todas las ofertas y areas, no a una.

## Ciclo
1. **Consultar (Paso 0 de todo agente y skill):** `py -3 ~/herramientas/consultar-cerebro.py <palabras>` devuelve solo lineas de INDEX, checklist aprendido, MOCs, registro de pruebas y notas. Se abre completo solo lo que matchea. Los 13 agentes no-atencion lo traen en su seccion "Paso 0 y cierre".
2. **Actuar** con lo ya aprendido; si el cerebro no sabe, es terreno nuevo y se anota.
3. **Cerrar el bucle:** el agente devuelve "APRENDIZAJE: <regla general>"; el `aprendiz` la guarda (leccion + INDEX + checklist, sin nombre de oferta). Franco corrige -> /aprende. Prueba de Meta -> registro-pruebas-meta-ads.
4. **Sintetizar:** `py -3 ~/herramientas/sintesis-cerebro.py` (solo reporte) marca lecciones sin INDEX, areas sobre el techo de 8, recurrencias (3+ = causa raiz y checklist), notas sin MOC, capturas sin destilar y agentes sin Paso 0. Correrlo al abrir el dia y en /jardin; `validar-agentes.py` falla si un agente pierde el Paso 0.
5. **Destilar:** capturas crudas -> nota al lado, original intacto (regla 3).

## Hecho con el OK de Franco (2026-11-09: "si a todo")
- INDEX fusionado por tema: ofertas 7, cerebro-ia 6, productos-digitales 5 senales (cada una junta las lecciones parecidas; ninguna se perdio). Copia previa en _staging/INDEX-antes-de-fusion-2026-11-09.md.
- 82 archivos con moc "pendiente" asignados a los 3 MOCs existentes (sin crear MOCs nuevos); las 10 notas quedaron enlazadas en su MOC.
- Regla 53 en CLAUDE.md: consultar antes, cerrar con APRENDIZAJE, sintesis al cerrar.
- Capturas: el aviso "14 sin destilar" cuenta cada archivo de 01-diario, que es el registro diario ya procesado por /orden; no hay inbox real pendiente. El diario es append-only y no se reescribe.
