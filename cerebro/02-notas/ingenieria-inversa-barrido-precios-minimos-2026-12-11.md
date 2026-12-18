---
type: nota
created: 2026-12-11
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-12-11"
---
# Ingenieria inversa: barrido de precios minimos en 95 tiendas (11/12)

## Punto clave
Un cambio masivo en Impultienda NO se paraleliza por agentes: el conector tiene cupo por minuto COMPARTIDO y cupo DIARIO. 6 agentes en paralelo chocaron entre si (-32005), gastaron el cupo diario y dejaron el trabajo a medias. Lo correcto: 1 solo trabajador secuencial, plan escrito por tienda antes de tocar, y verificacion final por relectura.

## Pedido y razonamiento
- Franco: front nueva >=17,99; ganadora y clones de ganadora >=19,99 (piso, no techo; subir solo con datos y medir); redondeo hacia arriba en moneda local; adicionales suben en proporcion; solo paises pobres debajo.
- Paises pobres por DATOS, no por opinion: India vendio sostenido a 12,99 (28 ventas); Filipinas 0 ventas en 90 dias a 17,99 -> 12,99. Egipto/Marruecos/Arabia/Turquia venden a 19,99 -> sin excepcion. Resultado en [[regla-precio-minimo-front-y-paises-pobres]].
- Solo SUBIR: lo que estaba arriba del piso no se toco (Hidden Wisdom PH ~16,35 queda: bajar no estaba pedido).
- Tests A/B: subir producto A y B por el mismo factor (el test sigue comparable); nunca tocar el % de la oferta ni crear/terminar tests; el A/B de precio de Mente Estoica JP no se toca hasta 17/12.

## Errores y causa raiz
1. **Paralelo contra un cupo compartido** (6 lotes a la vez) -> rate limit, reintentos, cupo diario agotado. Causa: aplicar la regla 54 (paralelo) a un recurso con cuota unica. Mismo caso que la EXCEPCION META de la 54.
2. **Agentes que devolvian sin hacer lo pendiente** o salteaban postcompra por miedo a los A/B. Causa: el brief no traia la decision de A/B escrita de entrada. Toda decision de borde va al BRIEF antes de lanzar.
3. **Agente subio 4 variantes B en Mauricio (MUR)** y las revirtio. Causa: el brief no listaba los item_id prohibidos. Lista negra de ids en el brief.
4. **Tarea programada sin sesion** fallaria el candado -> se fijo `CEREBRO_DUENO` en el guardian. Toda tarea que retoma un trabajo con candado necesita el dueno en env.
5. **"Aplicado" no es verificado**: el avance se conto por respuestas de la herramienta; la relectura final quedo para el guardian (regla 9).

## Como hacerlo la proxima vez (mas rapido, menos tokens)
- Paso 1, solo lectura: 1 pasada `listar_tiendas` + `ver_markets` -> tabla tienda | mercado | precio | factor (archivo). Sin IA para el calculo: script.
- Paso 2: 1 trabajador de fondo secuencial (lanzar-trabajador.ps1) con la tabla, ids prohibidos y decisiones de borde; espera fija tras -32005; al "maximo diario" escribe CUPO-DIARIO y una tarea lo retoma (molde: herramientas/precios-minimos-guardian.ps1).
- Paso 3: relectura de cada tienda -> VERIFICACION.md -> VEREDICTO-FINAL.
- El chat principal no supervisa agente por agente: es lo que mas tokens comio.

## Estado al cierre de la sesion
Terminado salvo lo que el cupo diario corto (pendientes en _staging/precios-minimos-2026-12-11/pedido-trabajador.md). Lo termina la tarea Cerebro-Precios-Minimos-1212 (01:30, se reintenta a diario hasta VEREDICTO-FINAL y se apaga sola). SIN VERIFICAR hasta el 12/12: que arranque y que la relectura final de OK; se ve en estado.md y herramientas/logs/precios-minimos-guardian.log.
