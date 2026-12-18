---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Pasarelas y cobro]
---
# Ficha de reglas: Pasarelas y cobro

## Punto clave
Reglas operativas de pasarelas y cobro, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- CHECKOUT SOLO EMAIL + NOMBRE + APELLIDO (Franco, 2026-11-26): pedir_telefono=false, nombre y apellido true, "Pedir direccion" apagado.
- IMPUL PAY Y LA LLC (Franco, 2026-11-26): nunca decirle a Franco que la verificacion esta "vencida" o pendiente; solo importa puede_cobrar.
- UNA SOLA PASARELA (Franco, 2026-11-24): Impul Pay o Stripe, nunca las dos, segun [[regla-impulpay-o-stripe-por-pais]] (TW+HK, Filipinas, India = Impul Pay). Preferida Impul Pay (2026-12-10) si tiene todos los medios locales verificados en checkout real; si no, Stripe. Tienda Argentina = solo Argentina (2026-11-29). Salud Stripe: [[regla-salud-cuenta-stripe]].
- RECLAMOS, CONTRACARGOS Y CLIENTES (Franco, 2026-11-26): nunca se escalan a Franco; Claude decide (sin reembolso, regla 34). [[feedback-nunca-escalar-reclamos-a-franco]]

### Reglas duras
34. Contracargos: se pelean todos y nunca se reembolsa (Franco, 2026-10-23). 02-notas/procedimiento-contracargos-diario.md.
41. "No pares hasta que este al 100%" se cierra entero (Franco, 2026-10-24): "listo" solo tras verificar landing, productos, portadas, checkout y campana.

## Tambien aplican (viven en otra ficha)
- ver ficha-regla-clonar: 16. Cobro antes de anuncios

## Notas de detalle
- [[regla-impulpay-o-stripe-por-pais]] [[regla-salud-cuenta-stripe]] [[feedback-nunca-escalar-reclamos-a-franco]]
