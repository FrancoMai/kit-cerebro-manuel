---
type: leccion
created: 2026-11-11
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
validada: 2026-11-11
---
# Agente caido: no se repite el mismo prompt; lecturas enteras y salidas grandes, nunca

## Punto clave
- Un agente que cae ("Autocompact is thrashing", 429) no se relanza con el mismo prompt: se busca la causa (casi siempre leyo un HTML, PDF o INDEX entero) y se relanza con prompt angosto: lista de lectura y PROHIBIDO.
- Ninguna salida de mas de ~5k caracteres entra al contexto del orquestador: va a archivo y se revisa con grep. Cada turno la relee y gasta la cuota.
- Lo que un script verifica (conteos, tiempos, cruces entre listas) lo corre el trabajador antes de pedir auditor; el auditor queda para el criterio.
- Tools del agente con lista exacta, sin comodin mcp__<server>__* (cargar cientos de herramientas lo tumba). Correccion de Franco en una oferta se re-chequea en todas las ofertas abiertas en el mismo turno (2026-11-19).
- Lo independiente se lanza junto en una sola tanda; solo se espera lo que depende de otra salida.

## Accion
Caso de origen (ejemplo, 2026-11-11): una oferta con 35 agentes, 9 reintentos iguales y 3 auditorias de un ebook por fallas que un cruce mecanico atrapaba; se agoto el limite de 5 h. Recurrencia 3+.
