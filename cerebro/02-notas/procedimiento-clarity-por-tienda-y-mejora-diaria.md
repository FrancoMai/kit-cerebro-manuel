---
type: nota
created: 2026-11-24
tags: [productos-digitales, ofertas]
status: activa
moc: moc-productos-digitales
source: "Franco, sesion 2026-11-24 (orden: Clarity en todas las tiendas, analisis y mejora diaria); API: doc oficial de Microsoft Clarity"
---

# Clarity por tienda y mejora diaria de landings

## Punto clave
Toda tienda de Impultienda (27 hoy, 2026-11-24; las 3 nuevas Japon, Taiwan-HK y Francia se sumaron el mismo dia; verificado en vivo: el ID sale en el HTML como `clarityId = "..."`, no como URL fija) tiene su PROPIO proyecto de Microsoft Clarity, cargado con `impultienda_configurar_tracking clarity_id` (Impultienda lo inyecta solo en landing y checkout; no en quiz). Cada dia 03:40 AR corre `Cerebro-Clarity-Diario`: baja datos, el agente `clarity-analista` decide y aplica UN cambio por tienda, y a los 7 dias compara antes/despues contra ventas reales de Impultienda.

## Piezas
- Proyectos y mapa tienda -> ID: `~/herramientas/clarity/tiendas.json`. Tokens de la API (secreto, fuera del vault): `~/herramientas/clarity-tokens.json`.
- Recolector: `~/herramientas/clarity/clarity_diario.py` (3 consultas por tienda; tope oficial 10/dia por proyecto, ultimos 1-3 dias, 1000 filas; fuente: doc oficial Clarity Data Export API).
- Lanzador: `~/herramientas/clarity-diario.ps1`, tarea `Cerebro-Clarity-Diario`, 03:40 AR (franja regla 72).
- Agente y criterios: `.claude/agents/clarity-analista.md`. Libro de cambios: `_staging/clarity/cambios.jsonl`. Salidas: `_staging/clarity/reporte-<fecha>.md` y `analisis-<fecha>.md`.

## Actualizacion 2026-11-26 (Franco)
Causa del hueco en Suecia: el proyecto existia y la pagina lo cargaba, pero nadie saco el token de datos ni lo agrego a tiendas.json; Noruega, Finlandia y Manifestazione no tenian Clarity y Dinamarca (duplicada de Italia) heredo el ID de Italia. Arreglado el mismo dia: 32 de 32 tiendas con ID propio, token y alta en tiendas.json. Alta de una tienda: `py -3 ~/herramientas/clarity/alta_clarity.py "<nombre>" <store_id> <sub>` y luego configurar_tracking. El analista prioriza ofertas nuevas y ROAS real <=1,80 y solo cambia por evidencia de Clarity.

## Tienda nueva o clon (obligatorio, regla 16-style)
Al crear o duplicar una tienda: 1) crear proyecto Clarity (sitio web, `<sub>.impultienda.ar`) con `~/herramientas/clarity/cmd-clarity-bulk.js` (via turnos.py, regla 69); 2) token de API con `cmd-clarity-tokone.js` (guarda en clarity-tokens.json); 3) `impultienda_configurar_tracking clarity_id=<ID>`; 4) agregar la tienda a `clarity/tiendas.json`; 5) verificar el ID en el HTML de landing y checkout. Sin esto el analisis dice "FALTA CLARITY".

## Limites aprendidos
- Los datos tardan en aparecer: el primer dia hay 0 sesiones. No se decide con menos de 60 sesiones/dia ni 200 acumuladas.
- Los nombres de campos de la respuesta de la API (parser de `clarity_diario.py`) NO estan verificados con datos reales: revisar en la primera corrida con trafico y corregir.
- El token se copia con el boton "Copiar token" (no esta en el DOM) y se lee del portapapeles; solo se muestra una vez.
- Cada proyecto quedo con tokens sobrantes de pruebas fallidas: se pueden borrar en Clarity > Exportar datos.
- (Franco 2026-12-03) Solo cambios CRITICOS con dato de Clarity (errores, boton de compra muerto, roto en celular = ya; lo demas con compuertas). Cada cambio llega a Franco por Telegram en palabras simples con el link de la tienda (_staging/clarity/telegram-<fecha>.txt, lo manda clarity-diario.ps1). Si el analisis no sale, segunda vuelta sola. 429 = reintento en clarity_diario.py.
