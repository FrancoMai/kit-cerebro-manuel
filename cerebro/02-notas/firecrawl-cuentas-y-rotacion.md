---
type: procedimiento
created: 2026-11-20
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-20"
---
# Firecrawl: 9 cuentas, una a la vez

## Punto clave
Firecrawl tiene 9 cuentas (FrancoMaI18, <mail-soporte>, francomagnetica, polomai, franxomg, francograbaciones, equipo-emprende, creaturealidad, bertinocleria; las 5 ultimas sumadas 2026-12-12). Se usa UNA a la vez, en ese orden.
Si Firecrawl dice "sin creditos": `py -3 ~/herramientas/firecrawl-rotar.py` pasa a la siguiente con creditos. Nunca dejar un trabajo a medias por eso.

## Como
- Claves: `~/herramientas/secretos/firecrawl-claves.json` (nunca en markdown).
- `firecrawl-rotar.py` mide creditos de cada cuenta y pone en el MCP la primera con >=20.
- El MCP lee la clave al abrir el chat. Chat ya abierto: `/mcp` -> firecrawl -> reconectar, o usar la API directo:
  `curl -s -X POST https://api.firecrawl.dev/v2/scrape -H "Authorization: Bearer $(py -3 ~/herramientas/firecrawl-rotar.py --clave)" -H "Content-Type: application/json" -d '{"url":"<URL>","formats":["markdown"]}'`
- Cada cuenta: 1000 creditos/mes (medido 2026-11-20). FrancoMaI18 renueva 2026-12-05; las otras 3, 2026-12-21.
- Cuenta nueva: se agrega al final de la lista del json.
