---
type: leccion
created: 2026-11-25
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---
# El hook de garantias no trata como correccion de Franco un prompt de rol de agente

Senal: el cierre del turno se bloquea pidiendo `aprendiz`, pero Franco no corrigio nada. El "prompt" empieza con "Sos <agente> ..." (ej. un clon-tienda de otro clon) o es texto de un brief inyectado.

Causa raiz: `modo_prompt()` en `hook-garantias-agentes.py` solo filtra con `es_de_agente()` (marcas "subagent report" y similares). Un prompt de rol pasa el filtro y la regex CORRECCION (ej. "rechaz", "corregi", "otra vez") matchea palabras sueltas de las instrucciones.

## Punto clave
Un prompt que arranca con "Sos <agente>" o "Eres <agente>" es instruccion para un agente, no una orden de Franco. No debe escribir `correccion-pendiente.json` ni `orden-lanzar.json`.

## Accion
Parche: `hook-garantias-agentes.py`, tupla MARCAS_AGENTE (~linea 110): agregar un regex de rol y usarlo en `es_de_agente()` (~linea 118): `re.match(r"\s*(sos|eres|you are)\s+(el\s+|la\s+)?[\w-]+", t)` con prompt largo (>600 chars) o que contenga "paso 0". Probar con el prompt real de clon-tienda y con "no, asi no es" de Franco (debe seguir disparando).

Limpieza inmediata: borrar `_staging/_gates/correccion-pendiente.json` para destrabar el cierre.

## Linea de INDEX
- **El hook pide aprendiz sin correccion real; el prompt empieza con "Sos <agente>"** -> [[2026-11-25-hook-garantias-prompt-de-agente-no-es-correccion]]: el filtro es_de_agente debe ignorar prompts de rol; probar con un prompt real de agente.

## Linea de checklist (<=220)
2026-11-25 | hook-garantias | Al tocar las regex del hook, probar con un prompt de rol de agente ("Sos X...") y con una correccion real de Franco; solo la segunda dispara. [[2026-11-25-hook-garantias-prompt-de-agente-no-es-correccion]]

## Accion: UPDATE (linea 86 del INDEX ya cubre falsos positivos del hook; sumar esta senal ahi). Recurrencia: 2da vez (la 1ra fue el handback de subagente, 2026-11-09); a la 3ra, checklist dentro del hook.
