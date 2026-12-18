# Propuesta aprendiz 2026-11-28: el bot de Markets rellena todo mercado con 0 precios fijos

Accion: UPDATE de 2026-11-27-bot-markets-aplica-corregir-del-auditor (misma causa que 2026-11-28-markets-verificar-conteo-y-ampliacion-carga-precios; fusionar con esa). Recurrencia: 3ra vez de "mercado con 0 precios fijos" -> checklist dentro del bot y del agente de ampliacion, no agente nuevo.

Senal de deteccion: markets-auditor-ultimo.md marca mercados con 0 precios fijos y el bot Markets-Auto reporta "0 cambios" en varias corridas seguidas.

Causa raiz: el bot solo mira paises sin mercado; un mercado ya existente (creado por otro proceso, ej. la ampliacion de idioma) con 0 precios queda fuera de su alcance.

## Agregado a la leccion (seccion Accion)
6. En cada corrida el bot recorre TODOS los mercados de cada tienda activa con ver_markets; mercado con 0 precios fijos (lo haya creado quien sea) = cargar precio redondo en moneda local de cada producto copiando los productos del mercado principal, y contar despues. "0 cambios" con mercados vacios = FALLA, no exito. Caso: 2 tiendas (FR y CZ), mercados EUR/GBP/CHF de la ampliacion vacios tras 3 corridas del bot.

## Linea de INDEX (reemplaza la de 2026-11-27)
- **Creas un mercado de Markets, armas campana por idioma o corre el bot de Markets** -> todo mercado con 0 precios fijos se rellena con precios redondos copiando los productos del principal; contar con ver_markets. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Linea de checklist (Cerebro-Markets-Auto y armador de Cerebro-Ampliacion-Idioma)
- 2026-11-28 | Markets: cada corrida rellena todo mercado con 0 precios fijos (de quien sea) con precios redondos de los productos del principal; 0 cambios con vacios = FALLA. [[2026-11-27-bot-markets-aplica-corregir-del-auditor]]

## Parche exacto (no aplicado)
- Script del bot Markets-Auto: antes de buscar paises nuevos, paso "rellenar vacios": por tienda activa, ver_markets -> para cada mercado con precios_fijos=0, por cada producto del mercado principal, precio_por_pais redondo en su moneda; recontar; reportar mercados rellenados.
- Agente de ampliacion-idioma.ps1: crear mercados con precios en el mismo paso (ya en la propuesta del mismo dia).
