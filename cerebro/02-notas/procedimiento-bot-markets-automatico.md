---
type: nota
created: 2026-11-27
tags: [productos-digitales, cerebro-ia]
source: "yo, sesion 2026-11-27"
status: activa
moc: "moc-productos-digitales"
aliases: ["Bot Cerebro-Markets-Auto"]
---

# Bot Cerebro-Markets-Auto: moneda local automatica en tiendas activas

## Punto clave
Dos veces por dia (02:15 y 14:00 AR) un bot mira las tiendas activas de Impultienda y, por cada pais que dio senal en 7 dias (venta, carrito o pago) y todavia paga en USD, le crea o suma un mercado en su moneda con precio fijo redondo (D5). Nunca cambia precios existentes, ni la pasarela, ni toca Meta (solo lee).

## Detalle
- Tienda activa = la que recibe una campana ACTIVE con gasto en los ultimos 3 dias en las 3 cuentas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O; Franco 2026-12-18) (CP CEREBRO, CP CEREBRO 2 y francia no cuentan). El estado en Impultienda no cuenta.
- Paises con compradores (desde 2026-11-27): Meta solo lectura, ads_get_ad_entities level=campaign, breakdowns country, last_7d, omni_purchase u omni_initiated_checkout >= 1; el pais va a la tienda de esa campana. Impultienda no trae pais del comprador.
- Moneda ya con mercado -> impultienda_asignar_paises. Sin mercado -> impultienda_configurar_mercado + impultienda_precio_por_pais para TODOS los productos (principal D5 con tachado = precio/0,25; bumps, upsells y downsells/postcompra = su USD convertido y redondeado; bonos con valor_mostrado redondo). Vista previa y token, uno por vez.
- Tachado del checkout (impultienda_faq checkout.precio-total-tachado): el total tachado = tachado del principal + valor de cada bono, por diseno (igual en PT: 79,96 + 9 + 6,49 + 5,49 = 100,94 EUR). Por eso los bonos tambien llevan valor redondo por mercado. Caso 2026-11-27: AO mostraba 83 321 Kz por bonos sin redondear; quedo 62 000 + 9 300 + 6 500 + 5 600 = 83 400 Kz.
- Landing: nunca precios escritos a mano; {{price}} / {{original_price}} y script bv() para valores de bonos (separador de miles segun la moneda). La landing respeta ?country=XX para verificar.
- Verificacion: firecrawl_scrape <url>/?country=XX y /checkout?country=XX, location del pais, maxAge 0, waitFor 5000, query "every price with currency in page order"; tambien el pais principal.
- Auditor (2026-11-27): `~/herramientas/markets-auditor.prompt.md`, solo lectura. Revisa cada cambio del reporte (mercado y moneda, pais, precio y tachado como visitante, todos los productos con precio, precios viejos y pasarela intactos, pais principal igual) y da APROBAR o CORREGIR con lista. El .ps1 corre en lazo bot -> auditor hasta 3 vueltas; si sigue CORREGIR lo anota en el diario. Reporte: `~/herramientas/logs/markets-auditor-ultimo.md`. `markets-auto.ps1 -SoloAuditor` arranca auditando sin correr el bot.
- Archivos: `~/herramientas/markets-auto.prompt.md` (el pedido y las reglas), `~/herramientas/markets-auto.ps1` (lanza `claude -p` con lista cerrada de herramientas), log `~/herramientas/logs/markets-auto.log`, reporte `~/herramientas/logs/markets-auto-ultimo.md`, una linea por cambio en el diario del dia.
- Tareas: Cerebro-Markets-Auto (02:15) y Cerebro-Markets-Auto-Tarde (14:00, excepcion a la regla 72 pedida por Franco), con despertar la PC y correr si se perdio la hora.

## Aplicación
Terminado = reporte de hoy escrito y auditor en APROBAR (o anotado en el diario tras 3 vueltas). Para cambiar reglas se edita el .prompt.md, no el .ps1. Ver [[procedimiento-automatizaciones-madrugada]].

