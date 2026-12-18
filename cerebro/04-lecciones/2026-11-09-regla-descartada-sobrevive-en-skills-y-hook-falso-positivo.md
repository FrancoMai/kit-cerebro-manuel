---
type: leccion
created: 2026-11-09
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-09 (auditoria propia, sin correccion de Franco)"
---

# Una regla DESCARTADA sigue viva en una skill, y un hook confunde mensajes de subagente con Franco

## Punto clave
La skill montar-landing-shopify (linea 17) siguio diciendo "UNA tienda multi-idioma" (D27/D29) 9 dias despues de que Franco descartara ese metodo (2026-10-31, decisiones-landings-franco-2026-10-31); la nota metodo-multi-idioma-una-tienda-impultienda seguia status activa. Los validadores solo miran sintaxis. Ademas hook-garantias-agentes.py disparo "Franco corrigio algo" ante un mensaje de subagente.

## Reflexion
- **Causa raiz 1:** al descartar una regla se marco CLAUDE.md y su anexo, pero nadie grepeo skills, agentes y notas activas que la repetian.
- **Causa raiz 2:** el hook trata todo mensaje entrante como del usuario.
- **Senal:** una decision de Franco dice "descartado / NO APLICAR / reemplaza" y el termino sigue en `~/.claude/skills`, `.claude/agents` o notas status activa.
- **Accion 1:** al descartar o reemplazar una regla, en el mismo momento grep del termino en skills, agentes y 02-notas; corregir las skills y proponer archivar la nota (regla 5). Mejora: chequeo periodico que grepee las reglas marcadas descartadas/NO APLICAR en CLAUDE.md y su anexo contra skills y agentes.
- **Accion 2 (APLICADO 2026-11-09 por pedido de Franco):** hook-garantias-agentes.py, donde evalua el texto del prompt: salir sin disparar si el texto empieza (tras strip) con `<agent-message` o `[Subagent hand-back]` o contiene `SubagentHandback`.
- **Prevencion automatica (2026-11-09):** `~/herramientas/reglas-descartadas.py` corre dentro de `sintesis-cerebro.py` (cierre de sesion) y tras /actualizar; hook ignora mensajes de agente (`es_de_agente`). Skills parchadas a D1-D29 (pricing, oferta-completa, investigar-mercado, espia-ofertas, desarme-completo, evaluar-landing, meta-ads).
- **Recurrencia 2026-11-10 (2da vez, misma causa):** Franco volvio a corregir "dejaste esto activo y nada de toda esta seccion tiene que estar". Quedaron vivos tras el barrido: tope fijo de 3 upsells y links a notas inexistentes en pricing y oferta-completa (parchados el 11-10), y el conector Perplexity (sin uso, sin cuota), que recien se saco con `claude mcp remove perplexity`. Causa: "descartado" se trato como texto a grepear y se cerro cuando el validador dio 0; la CONFIGURACION VIVA (conectores/MCP, plugins, hooks, tareas programadas) y las mencion secundarias no se barren con ese validador. No pude leer la seccion exacta que Franco senalo (el transcript solo trae el hook).
- **Accion 3 (checklist de cierre de un descarte):** ademas del grep de texto, listar `claude mcp list`, plugins y hooks, y quitar lo que la decision dejo sin uso; barrer tambien numeros/topes sueltos (ej. "3 upsells", "5 bonos") y wikilinks rotos de la skill tocada; recien entonces decir "0 vivas".
- **Recurrencia 2026-11-19 (3ra vez, auditor PASA):** en CLAUDE.md quedaron ~10 fragmentos muertos marcados "NO APLICAR" y un anexo. Franco: "por que no directamente sacarlas?". Esos archivos se cargan enteros en cada chat: marcar no es retirar, y se paga en tokens cada vez.
- **Accion 4:** al editar CLAUDE.md, MEMORY.md o HOT.md, o ver NO APLICAR / DEROGADO / DESCARTADO dentro de ellos: guardar el texto en una nota de 02-notas/ (sin wikilink desde CLAUDE.md) y SACARLO del archivo; nunca marcarlo. Git conserva el resto.
