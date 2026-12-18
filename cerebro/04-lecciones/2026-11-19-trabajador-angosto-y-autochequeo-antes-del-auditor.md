---
type: leccion
created: 2026-11-23
tags: [productos-digitales]
status: activa
recurrencias: 2
validada: 2026-11-23
moc: "moc-productos-digitales"
aliases: ["Trabajador angosto y autochequeo antes del auditor"]
---

# Trabajador angosto y autochequeo antes del auditor

## Qué pasó
En Pressione Alta y Notti Fresche IT (2026-11-19) las landings llegaron al landing-auditor con los mismos errores repetidos: H1 con plazo, portada sin fondo, carrusel quieto, bonos sin tachado + GRATIS, falta garantia de 7 dias o contador de 15 min, testimonios, la palabra "PDF". Cada vuelta del auditor gastaba un agente entero para cazar fallas que se cuentan con un grep. Ademas, agentes con `mcp__<server>__*` en tools cargaban cientos de herramientas y se caian.

## Por qué pasó
El auditor era el primer control: nadie corria un chequeo mecanico antes. Y los trabajadores tenian herramientas de mas.

## Cómo evitar
- El constructor corre `py -3 ~/herramientas/chequeo-landing-nueva.py <url publicada> --idioma xx` sobre la landing PUBLICADA (no el HTML local). Con algun ROJO (sale con codigo 1) arregla y repite; recien en verde pide landing-auditor. Solo ofertas nuevas, no clones.
- Todo agente lleva en tools la lista exacta de herramientas MCP, nunca el comodin. Ver [[2026-11-11-agentes-no-reintentar-igual-y-salidas-grandes-a-archivo]].

## Señal de detección
Estás por pedir landing-auditor sin haber corrido chequeo-landing-nueva.py en verde → detente y correlo. Estás por escribir `mcp__<server>__*` en un agente → detente y lista las herramientas exactas.
