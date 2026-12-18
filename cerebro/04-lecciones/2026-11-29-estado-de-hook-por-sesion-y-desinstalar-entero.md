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
hook-garantias-agentes.py usaba correccion-pendiente.json unico (ahora correccion-pendiente-<sid>.json, probado con 2 chats). Headroom (proxy 8787) se dejo hace 24 dias pero seguia su MCP y un hook selfheal que reenganchaba los chats al proxy apagado.
Resultado: chats con ECONNREFUSED.
## Accion
Al escribir un hook con estado: nombre por session_id y prueba con 2 sesiones.
Al retirar una herramienta: grep su nombre en ~/.claude.json, settings*.json y variables de entorno; respaldo .bak y quitar todo.

## Actualizacion 2026-11-29 (2da vez)
Un aviso de hook con texto de Franco que no es de ESTE chat no se usa ni se le menciona. Toda marca de hook va por session_id; sin id no se marca (hook-garantias-agentes.py ya no usa 'sin-sesion'). Prueba: chat A recibe la correccion, chat B no.
- Falso positivo: correg[ií] matcheaba 'corregir' en preguntas; arreglado con correg[ií](?!r). Todo regex de hook se prueba con 1 pregunta y 3 correcciones reales antes de dejarlo.
