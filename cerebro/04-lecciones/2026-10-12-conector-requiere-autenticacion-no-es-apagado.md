---
type: leccion
created: 2026-10-12
tags: [cerebro-ia]
source: "Lautaro, cerebro propio (leccion del 2026-10-12), destilada para Nahue 2026-10-21"
status: activa
recurrencias: 2
validada: 2026-10-12
moc: moc-cerebro-ia
---

# Requiere autenticacion en Claude Code no es conector apagado

## Punto clave
Si un conector figura "requiere autenticacion", indicar /mcp -> el conector -> Authenticate en esta sesion. Claude Code ya avisa al arrancar que servidor pide autenticacion: leer ese aviso. Si figura "Connected" pero sus herramientas no aparecen (ToolSearch no las encuentra), no lo des por disponible: reinicia la sesion y prueba una llamada real de solo lectura antes de prometer algo.


## Qué pasó
Se mando a Lautaro a activar Meta Ads en claude.ai y ya estaba activo; faltaba autorizarlo en la
sesion de Claude Code.

## Por qué pasó
Se confundio el estado de la cuenta de claude.ai con el de la sesion.

Recurrencia 2 (2026-10-31): `claude mcp list` mostraba Impultienda "Connected", pero en la sesion
no cargaron sus herramientas (ToolSearch no las encontro). Se dio por disponible sin probar una
llamada real. "Connected" en la lista no prueba que las herramientas esten en esta sesion.

## Cómo evitar
Si un conector figura "requiere autenticacion", indicar /mcp -> el conector -> Authenticate en
esta sesion. Claude Code ya avisa al arrancar que servidor pide autenticacion: leer ese aviso.

Si figura "Connected" pero sus herramientas no aparecen (ToolSearch no las encuentra), no lo des
por disponible: reinicia la sesion y prueba una llamada real de solo lectura antes de prometer algo.

## Señal de detección
Estás por decir que un conector no está conectado → primero /mcp -> Authenticate en esta sesión.
Estás por decir que un conector sirve porque figura "Connected" → primero una llamada real de solo lectura; si no hay herramientas cargadas, reiniciá la sesión.
