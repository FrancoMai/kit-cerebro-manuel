---
type: nota
created: 2026-11-21
tags: [meta-ads]
source: "yo, sesion 2026-11-21"
status: activa
moc: "moc-meta-ads"
aliases: ["Bot de Luca", "luca_bot"]
---

# Bot de Luca: apaga y escala solo, de madrugada

## Punto clave
VIGENTE HOY (Franco 2026-11-23 a 2026-12-09; manda la regla 45 de CLAUDE.md y el codigo): corre 01:00 AR en CP CEREBRO y CP CEREBRO 2, con ventas REALES de Impultienda; x2 con ROAS real >4, +20% con ROAS>=2 y 5+ ventas, GANADORA/replicar con ROAS real >=1,8. Lo de abajo (03:00, cuenta francia, ROAS>=7, replica >=2, compras de Meta) es la HISTORIA del 2026-11-21, ya no vale.
Historia: desde 2026-11-21 (orden de Franco) hay un bot que EJECUTA todos los dias a las 03:00 AR: apaga y escala campanas de la cuenta francia con las reglas de Luca (D33, D34) sin que nadie se lo pida. Reemplaza al "solo reporte" de la regla 45. Es por CAMPANA y solo con dias cerrados.

## Detalle
- Script: `~/herramientas/luca_bot.py` (parametros en `luca-bot-plan.json`). Tarea `Cerebro-Escala-Presupuesto`, 03:00, `--vivo`, despierta la PC y corre si se perdio la hora. Reporte: `~/herramientas/logs/bot-luca-ultimo.md`; estado: `logs/bot-luca-estado.json`.
- APAGAR (D33, corregido por Franco 2026-11-21): a las 48 h SIN NINGUNA VENTA se pausa. Con ventas, recien a los 3 dias cerrados: ROAS <= 1,12 (break-even o menos) se pausa.
- ESCALAR (D34) [VIEJO; vigente = regla 45 de CLAUDE.md desde 2026-11-26: x2 con ROAS real >4 en 48 h sin minimo de ventas, +20% con ROAS>=2 y 5+ ventas en 3 dias, ganadora 1,8 (2026-12-09)]: +20% cada 3 dias si ROAS >= 2 y 3+ compras (umbrales elegidos por Claude, regla 25; "muchas compras" no tiene numero en Luca); x2 con ROAS >= 7 y 3+ compras; 2 dias cerrados despues, x2 otra vez si ROAS >= 5, si no queda QUIETA para siempre. Nunca baja presupuesto, borra ni prende.
- AVISAR (D38): ROAS >= 2 en 4 dias con lunes y martes = REPLICAR; la replica la arma Claude. Franco quiere el aviso por Telegram; `telegram.py` ya esta conectado pero falta el token del bot (paso de Franco).
- Respeta cambios manuales: lee el historial de la cuenta (`act/activities`) para no subir dos veces seguidas.
- Verificado: en simulacro, gasto/compras/ROAS de Portugal coincidieron exacto con el panel de Meta (28,74 USD, 3 compras, 2,62). Primer cambio real: Italia S/O Copia 17 -> 20,40 USD/dia, releido en Meta.
- Limite: lee compras de Meta (7d_click), no de Impultienda. Claude concilia con Impultienda al abrir el chat (verdad de ventas).
- Los bots viejos (`escala_madrugada.py`, `guardia_anuncios.py`) ya no corren en la tarea; respaldo `escala-vuelta.ps1.bak-2026-11-21`.

## Aplicación
Al abrir el chat: leer `bot-luca-ultimo.md`, conciliar con Impultienda y decirle a Franco en una linea que paso. Para volver a solo reporte: quitar `--vivo` de `escala-vuelta.ps1`. Relacionadas: [[decisiones-oferta-franco-2026-11-14]], [[bot-escala-de-madrugada-por-franja-horaria]], [[procedimiento-automatizaciones-madrugada]].
