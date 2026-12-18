---
type: leccion
created: 2026-10-23
tags: [meta-ads, finanzas]
source: "Franco, sesion 2026-10-23"
status: activa
recurrencias: 1
validada: 2026-10-23
moc: moc-meta-ads
---

# Se corta en el break even exacto, no despues

## Punto clave
Regla 29 de CLAUDE.md: factor neto ~0.90-0.915 (comisiones reales + contracargos), ROAS de equilibrio ~1.12, CPA de equilibrio ~20 USD (ES) y ~24 USD (FR). Pausar cuando gasto >= ingreso real x factor neto (con gasto > ~15 USD) o gasto >= 1 CPA sin compra. Excepcion: metricas que vuelan, hasta 2 CPA.


## Qué pasó
Una campana (CostCap 22/10) gasto 32.62 USD por 1 venta (ROAS 0.69) antes de pausarla. Franco pidio
cortar mas temprano, en el punto de equilibrio, y salvo casos "volando".

## Por qué pasó
No habia un umbral numerico: se miraba el ROAS de Meta (inflado por ventas duplicadas) y se esperaba.

## Cómo evitar
Regla 29 de CLAUDE.md: factor neto ~0.90-0.915 (comisiones reales + contracargos), ROAS de equilibrio
~1.12, CPA de equilibrio ~20 USD (ES) y ~24 USD (FR). Pausar cuando gasto >= ingreso real x factor neto
(con gasto > ~15 USD) o gasto >= 1 CPA sin compra. Excepcion: metricas que vuelan, hasta 2 CPA.

## Señal de detección
Una campana o conjunto con gasto que ya iguala o supera lo que dejo de venta, o 1 CPA sin compras → pausar
y anotarlo en el diario con los numeros.
