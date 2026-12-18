---
type: leccion
created: 2026-11-26
tags: [meta-ads, cerebro-ia]
status: activa
moc: "[[moc-meta-ads]]"
---
# Escalar por pedido: cambiar el bot y correrlo, no armar la lectura a mano

## Punto clave
Cuando Franco pide escalar por un criterio nuevo (ej. 48 h y ROAS > 4 = x2), el camino barato y seguro es: (1) cambiar la regla en luca_bot.py, (2) mirar su simulacro (~2k tokens: tabla de todas las campanas con horas, ventas, ROAS real), (3) correrlo --vivo. Armar la lectura a mano con el conector gasto ~25k tokens y causo un error.

## Accion
1. Primero `py -3 ~/herramientas/luca_bot.py` (simulacro). Ahi estan edad, gasto, ventas reales y ROAS por campana.
2. Cambiar presupuesto SOLO con `meta_ads.py presupuesto --conjunto|--campana ID --diario USD --confirmar` (relee y verifica). `ads_update_entity daily_budget` por el conector crea un BORRADOR en centavos (30 = 0,30 USD) y no aplica: descartarlo con discard_draft_changes en 2 pasos.
3. No listar adsets/tiendas enteros: usar object_ids + fields cortos; level campaign; ids de tiendas de un archivo guardado, no listar_tiendas (32 tiendas = ~8k tokens).
4. Cuando Franco dice un ROAS que no coincide, comparar Meta vs Impultienda (Meta atribuye con 1d_view y suma ventas de otro dia): decidir con Impultienda y decirle la diferencia.
5. Una regla de escala vive en 3 lugares (constante, condicion del codigo, regla 45 de CLAUDE.md): cambiar los 3 y probar en simulacro.
Caso: pedido de duplicar mercados con ROAS > 4 y 48 h. 4 llamadas fallidas por parametros mal adivinados, un listado de 60 conjuntos, un borrador colgado; el chat paso de ~100k a ~186k tokens.
