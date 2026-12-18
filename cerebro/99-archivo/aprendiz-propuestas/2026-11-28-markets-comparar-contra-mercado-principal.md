Accion: ADD (grep "markets", "precios fijos", "mercado principal" en INDEX/checklist: sin match especifico). Recurrencia: 1ra vez.

Senal: auditor o bot de Markets compara cantidad de precios fijos entre mercados de una tienda y marca "falta precio".
Causa raiz: se comparo contra otro mercado nuevo (con mas productos cargados) y no contra el mercado principal de la tienda, y el conteo del bot no se verifico contra el artefacto.

## Leccion propuesta: 04-lecciones/2026-11-28-markets-comparar-contra-mercado-principal.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Markets: los precios fijos se comparan contra el mercado principal
## Punto clave
La cantidad correcta de precios fijos de un mercado nuevo es la del mercado principal de la misma tienda, no la de otro mercado nuevo. Caso: auditor pidio cargar 1 precio en Cabo Verde/Guinea Ecuatorial (14) mirando Angola/Mozambique (17), con Portugal en 14 = correcto; el bot anoto 15 en el diario.
## Accion
1. impultienda_ver_markets: contar precios fijos del mercado principal (los productos activos que vende).
2. Mercado nuevo = ese numero; mas o menos es el hallazgo. Un mercado con mas precios que el principal no es la vara.
3. El conteo que se anota en el diario sale del artefacto (ver_markets), no del log del bot.
4. Mercado nuevo con 0 precios fijos antes de una campana que lo usa = cargar antes de que arranque.

## Linea de INDEX
- **Estas por auditar o cargar precios fijos de un mercado de Markets** → contar contra el mercado PRINCIPAL de la tienda (ver_markets), nunca contra otro mercado nuevo; conteo del diario por artefacto. [[2026-11-28-markets-comparar-contra-mercado-principal]]

## Linea de checklist (agente Cerebro-Markets-Auditor y bot de Markets)
2026-11-28 | markets-auditor + bot Markets | Compara precios fijos de cada mercado contra el mercado principal de la tienda y anota el conteo leido en ver_markets, no el del log. [[2026-11-28-markets-comparar-contra-mercado-principal]]

## Parche (no aplicado)
Auditor de Markets, seccion de chequeos: reemplazar "comparar contra otros mercados" por "comparar contra el mercado principal". Bot de Markets: el conteo del diario se toma de ver_markets despues de cargar.

## Pendiente real (para el orquestador, no leccion)
FR y CZ: mercados nuevos con 0 precios fijos; cargar antes de las campanas Idioma del 2026-11-29.
