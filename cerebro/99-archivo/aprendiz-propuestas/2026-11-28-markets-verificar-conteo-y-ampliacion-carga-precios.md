# Propuesta aprendiz 2026-11-28: Markets verifica conteo real y la ampliacion de idioma carga precios

Accion: UPDATE de la propuesta/leccion 2026-11-27-bot-markets-aplica-corregir-del-auditor (misma causa, no ADD). Recurrencia: 2da vez de la causa "mercado creado sin precios fijos verificados" (1ra: mercados a mano RO). Si sale una 3ra: checklist dentro del agente de ampliacion y del bot.

Senal de deteccion: el bot reporta N precios fijos y impultienda_ver_markets muestra menos; o un mercado creado por la ampliacion de idioma aparece con 0 precios en markets-auditor-ultimo.md.

Causa raiz: quien crea un mercado (bot o agente de ampliacion) da por hecho el precio con el log propio y no lo cuenta en ver_markets despues de crearlo.

## Agregado a la leccion 2026-11-27-bot-markets-aplica-corregir-del-auditor (seccion Accion)
4. Despues de crear o cargar precios, contar los precios fijos con impultienda_ver_markets; el reporte usa ESE numero, nunca el del log. Diferencia = reintentar el que falta y reportarlo. Caso: bot dijo 15 en 2 mercados nuevos, ver_markets mostro 14.
5. El agente que arma la campana por idioma crea los mercados CON precio redondo en moneda local en el mismo paso (impultienda_precio_por_pais) y los cuenta en ver_markets. Caso: 5 mercados (EUR, GBP, CHF) de 2 tiendas quedaron en 0.

## Linea de INDEX (reemplaza la de 2026-11-27)
- **Creas un mercado de Markets o armas campana por idioma** -> precio redondo al crear y conteo con ver_markets, no el log; 0 precios con gasto = arreglar ya. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Linea de checklist (agentes: Cerebro-Markets-Auto y armador de Cerebro-Ampliacion-Idioma)
- 2026-11-28 | Markets: mercado nuevo sale con precio redondo fijo; reporta el conteo de ver_markets, no el del log. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Parche exacto (no aplicado)
- Bot de Markets (script de Cerebro-Markets-Auto), despues de cada precio_por_pais: llamar ver_markets, contar precios fijos por mercado y escribir ese conteo en el reporte; si falta uno, reintentar 1 vez y marcarlo FALLA.
- 02-notas/regla-ampliacion-de-idioma.md, linea 26 (paso 6 Tienda): agregar "cada mercado nuevo con precio redondo fijo por pais en el mismo paso, contado con ver_markets".
- Prompt del agente de ampliacion-idioma.ps1 ("arregla Markets"): cambiar a "crea mercados con precios redondos y verifica conteo con ver_markets".
