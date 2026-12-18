---
type: leccion
created: 2026-11-09
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-09 (auditoria exhaustiva pedida por Franco)"
---

# /actualizar o copiar el kit pisa CLAUDE.md, skills, herramientas y comandos, y los validadores dicen OK

## Punto clave
El 2026-11-08 a las 21:54 el kit de Lautaro sobrescribio CLAUDE.md (se perdieron las reglas 25-52), 11 skills, 6 herramientas (freno de auditoria de APIMart, hook de Meta con el nombre nuevo del conector, bot de escala) y orden.md. Los validadores (validar-agentes, diagnostico-cerebro) siguieron en verde porque solo miran sintaxis. Las copias .respaldo-AAAAMMDD-HHMMSS que dejo el kit fueron lo que permitio recuperar todo.

## Reflexion
- **Causa raiz:** el kit se aplica por encima del cerebro de Franco, que tiene capa propia (reglas 25+, Windows, Franco como dueno). Nadie comparo contra el respaldo despues.
- **Senal:** existen archivos `*.respaldo-*` junto a skills/herramientas/CLAUDE.md, o CLAUDE.md pasa de ~430 a ~250 lineas.
- **Regla:** tras cualquier /actualizar o pegado del kit, antes de seguir: diff de cada `.respaldo-*` contra el actual (ignorando CRLF); lo propio de Franco se restaura, lo nuevo del kit se fusiona. Un validador en verde no prueba que la capa de Franco siga ahi (regla 9).
