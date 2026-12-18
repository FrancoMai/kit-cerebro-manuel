---
type: leccion
created: 2026-12-12
tags: [meta-ads, cerebro-ia]
status: validada
moc: moc-meta-ads
source: "yo, sesion 2026-12-12"
---
# Meta MCP no habilitado en CP CEREBRO: leer por Graph

## Punto clave
El conector MCP de Meta responde "This ad account is not enabled for the Ads MCP" en CP CEREBRO (<ID>); en CP CEREBRO 2 (<ID>) si funciona (verificado en vivo 2026-12-12). Todo `claude -p` que lea o escriba CP CEREBRO tiene que recibir el dato por Graph API (meta_ads.py, META_TOKEN) o tener Bash(py -3) para usarla. CP CEREBRO 2 se mantiene por el MCP (Franco 2026-12-12).

## Caso
El reporte de Telegram 06:00 (telegram-escucha.py --reporte) solo tenia el conector: cada dia decia que no podia dar la ganancia. Arreglo: meta_por_graph() lee CP CEREBRO por Graph y lo pega al prompt; impul_ayer_archivo() pasa las ventas de ayer desde logs/impul-ventas.json. Bot Luca, BIDCAP y ampliacion de idioma ya caian a Graph: sin cambios.

## Regla
Tarea nueva que toca CP CEREBRO: Graph primero; MCP solo para CP CEREBRO 2. Si Meta habilita CP CEREBRO, se la saca de CUENTAS_META en telegram-escucha.py (una linea).
