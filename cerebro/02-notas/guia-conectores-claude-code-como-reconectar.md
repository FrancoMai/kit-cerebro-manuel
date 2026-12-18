---
type: nota
created: 2026-10-24
tags: [cerebro-ia]
source: "doc oficial de Claude Code (code.claude.com/docs/en/mcp, /errors, /remote-control, /commands), leida 2026-10-24; estados verificados en vivo con `claude mcp list`"
status: activa
moc: "[[moc-cerebro-ia]]"
aliases: ["Guia de conectores", "Reconectar conectores"]
---

# Guia de conectores: que hacer cuando uno se cae

## Punto clave
"MCP server needs you to sign in again" NO es conector apagado: la sesion perdio la conexion. Primero se mira `claude mcp list` (dice Connected o Needs authentication). Si dice Connected, la credencial esta bien y solo falta reconectar la sesion viva. Esto lo hace Franco una vez con una linea; Claude no puede escribir comandos `/` en su propio chat.

## Pasos (doc oficial)
1. Claude corre `claude mcp list` y reporta el estado real de cada conector (verificado en vivo 2026-10-24: Shopify, Drive, Mercury, Miro, Firecrawl, Perplexity = Connected; Higgsfield y context7 = Needs authentication; Meta Ads = Connected con "tools fetch failed" por timeout).
2. Si Connected pero la sesion lo da por caido: Franco escribe `/mcp reconnect claude.ai Shopify` (o `/mcp reconnect all`, reintenta todos los caidos). No hace falta volver a iniciar sesion.
3. Si Needs authentication: Franco escribe `/mcp`, elige el conector y Authenticate. Desde terminal: `claude mcp login "claude.ai Shopify" --no-browser`.
4. Si el conector nunca estuvo conectado a su cuenta: claude.ai/customize/connectors, con la misma cuenta que usa Claude Code.
5. Una sesion nueva de Claude Code arranca con los conectores reconectados.

## Lo que Claude hace solo mientras tanto
- No frena: usa el Chrome de trabajo (puerto 9333, con sesiones de Shopify, Impultienda, Drive) y las herramientas de ~/herramientas.
- Shopify: el conector solo ve una tienda; las tiendas de Franco se leen por el admin en Chrome (admin.shopify.com/store/<handle>) y por la tienda publica (`/products.json`).
- Una sola linea a Franco con el comando exacto, nunca "reautorizalo" a secas. Regla 37 de CLAUDE.md.

Ver tambien [[2026-10-12-conector-requiere-autenticacion-no-es-apagado]].
