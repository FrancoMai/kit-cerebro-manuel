---
type: nota
created: 2026-11-10
tags: [meta-ads, cerebro-ia]
source: "yo, sesion 2026-11-10 (Franco pidio un agente que analice cada anuncio publicado, una vez por dia, y alimente a los demas agentes)"
status: activa
moc: "[[moc-meta-ads]]"
aliases: ["Analista de anuncios diario"]
---

# Analista de anuncios diario

## Punto clave
Cada dia a las 23:50 corre solo: un recolector Python baja de Meta todas las metricas POR ANUNCIO (solo lectura) y el agente analista-anuncios explica con numeros por que uno rinde mas que otro, escribe el reporte para Franco y guarda lo aprendido en [[aprendizajes-creativos-meta-ads]], que leen los agentes de creacion. Lee desde el primer dia con señales tempranas, marcadas firme / tendencia / ruido.

## Detalle
- Recolector: `~/herramientas/analista_anuncios.py` + `analista-plan.json` (cuentas activas, pisos). Deja `logs/analista/AAAA-MM-DD.json` y `-resumen.txt`.
- Tarea: `Cerebro-Analista-Anuncios` (diaria 03:30 desde 2026-11-19, regla 72; analiza el dia anterior ya cerrado) corre `analista-diario.ps1`; log en `logs/analista-diario.log`. Sin anuncios con gasto en 3 dias no gasta cuota del agente.
- Agente: `.claude/agents/analista-anuncios.md`. Base: [[protocolo-aprendizaje-meta-ads]] y [[registro-pruebas-meta-ads]].
- Reporte para Franco: `_staging/analista-anuncios/AAAA-MM-DD-reporte.md`.
- Limites: no escribe en Meta (regla 45), no commitea (regla 1). Compras de Meta no son la verdad de ventas: el cruce con Impultienda sigue siendo aparte.

## Aplicacion
Mirar el reporte a diario; lo firme pasa a la formula de la oferta; los errores repetidos van a /aprende.
