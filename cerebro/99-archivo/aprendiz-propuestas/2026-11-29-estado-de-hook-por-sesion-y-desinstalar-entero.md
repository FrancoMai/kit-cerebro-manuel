# Propuesta aprendiz: estado de hook por sesion y desinstalar herramientas enteras

Accion: ADD (grep "session_id", "headroom", "desinstal" en INDEX: 0 matches). Recurrencia: 1ra vez.

Senal de deteccion: un chat queda frenado por algo de OTRO chat, o un chat da ECONNREFUSED / MCP caido de una herramienta que ya no se usa.
Causa raiz: el estado entre turnos se guardaba global (no por session_id) y una herramienta abandonada quedo instalada a medias.

## Leccion propuesta (04-lecciones/2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero.md)
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-29"
---
# Estado de hook por sesion y desinstalar herramientas enteras
## Punto clave
Todo archivo que un hook deja para el proximo turno lleva el session_id en el nombre; uno compartido hace que la correccion de un chat frene a otros.
Herramienta que se deja de usar = se quita entera: MCP en ~/.claude.json, hooks en settings y settings.local, variables de entorno.
## Caso
hook-garantias-agentes.py usaba correccion-pendiente.json unico (ahora correccion-pendiente-<sid>.json, probado con 2 chats). Headroom (proxy 8787) se dejo hace 24 dias pero seguia su MCP y un hook selfheal:
Resultado: chats con ECONNREFUSED.
## Accion
Al escribir un hook con estado: nombre por session_id y prueba con 2 sesiones.
Al retirar una herramienta: grep su nombre en ~/.claude.json, settings*.json y variables de entorno; respaldo .bak y quitar todo.

## Linea de INDEX (area cerebro-ia)
- Chat frenado por otro chat o ECONNREFUSED de herramienta vieja -> estado de hook por session_id; desinstalar MCP+hooks+env enteros [[2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero]]

## Linea de checklist
- 2026-11-29 | hooks/config | Ligar al session_id todo estado que un hook deja; al dejar una herramienta quitar MCP, hooks y env juntos | [[2026-11-29-estado-de-hook-por-sesion-y-desinstalar-entero]]
