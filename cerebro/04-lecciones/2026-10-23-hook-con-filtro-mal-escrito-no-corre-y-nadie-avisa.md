---
type: leccion
created: 2026-10-23
tags: [cerebro-ia, meta-ads]
source: "Franco, auditoria de la sesion 2026-10-23"
status: activa
recurrencias: 2
validada: 2026-11-09
moc: moc-cerebro-ia
---

# Un hook con el filtro mal escrito no corre y nadie lo avisa

## Punto clave
Copiar el nombre exacto de la herramienta (de la lista de herramientas, no de memoria) al escribir un matcher, y probar con una llamada real que el hook se dispare. Despues de editar settings.json, comparar cada matcher contra los nombres reales.


## Qué pasó
En settings.json el filtro del hook de armado de Meta decia `mcp__claude_ai_Meta_ADS_MCP__.*` y el
conector real se llama `mcp__claude_ai_Meta_Ads_MCP__`. Las mayusculas no coinciden, asi que el
hook no corria. Estuvo asi sin que nadie lo notara, y diagnostico-cerebro.py decia "TODO OK".

## Por qué pasó
El diagnostico prueba que el comando del hook anda, no que el filtro (matcher) agarre el nombre
real de la herramienta. El filtro distingue mayusculas y minusculas.

## Cómo evitar
Copiar el nombre exacto de la herramienta (de la lista de herramientas, no de memoria) al escribir
un matcher, y probar con una llamada real que el hook se dispare. Despues de editar settings.json,
comparar cada matcher contra los nombres reales.

## Recurrencia 2026-11-09: agentes con YAML invalido
Seis agentes de .claude/agents/ (congruencia-auditor, landing-constructor, ebook-auditor, ebook-constructor,
creador-creativos, video-auditor) tenian `description` con ":" sin comillas -> YAML invalido -> no se
registraban. Se rodeo con general-purpose sin avisar, asi que el auditor de promesa nunca corrio. Franco:
"todos los agentes deben funcionar siempre, resolviendo de inmediato, sin rodearlos".
Causa raiz: el archivo existe pero no se registra, y el error no avisa; rodear la falla la esconde.
Accion: `description` siempre entre comillas; tras crear/editar un agente correr
`py -3 ~/herramientas/validar-agentes.py` (debe decir "agentes ok"); si un agente sale "not found", es
bug a arreglar en el momento (el registro recarga en sesion nueva), nunca sustituirlo en silencio por
general-purpose.

## Señal de detección
Si vas a invocar un agente y da "not found", o creaste/editaste uno en .claude/agents/ → validar-agentes.py antes de seguir; no lo rodees.
Estás por registrar o revisar un hook con matcher → copiá el nombre exacto de la herramienta y
probalo con una llamada real; "los hooks corren" del diagnostico no prueba el filtro.
