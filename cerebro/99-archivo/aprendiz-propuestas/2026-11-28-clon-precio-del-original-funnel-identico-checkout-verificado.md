# Propuesta aprendiz 2026-11-28: clon = precio del original, funnel identico rama por rama, checkout verificado siempre

Accion: ADD leccion + ADD linea INDEX + UPDATE clonar-oferta SKILL.md (lineas 14 y 74-75) + UPDATE moldes worker-clon.txt.
Recurrencia: SI (3+). "SIN VERIFICAR"/"lo arregla a mano" ya aparecio en clonar-oferta lineas 101 y 118 y en el clon S/O BG; precio de tabla en vez del original ya en linea 134. Respuesta = checklist dentro de la skill y del molde, no agente nuevo.

## Senal de deteccion
Clon que escribe un precio desde D5 / tabla de mercado, un funnel con "AVISO: el conector no deja" o un checkout "sin comprobar, lo confirma la primera venta".

## Causa raiz
El molde del worker de clon mezclaba reglas de oferta NUEVA (precio D5) con el clon y permitia cerrar con avisos en vez de exigir igualdad verificada con el original.

## Leccion propuesta: 04-lecciones/2026-11-28-clon-precio-del-original.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-28 (correccion de Franco)"
---
# Clon: precio del original, funnel identico y checkout verificado

## Punto clave
Un clon copia el precio del principal del ORIGINAL VIVO en moneda local redonda; D5 es solo para ofertas nuevas. El funnel postcompra queda identico rama por rama al original. El checkout del pais se verifica siempre antes de cerrar.

Caso: clon S/O a Bulgaria salio a 14,90 EUR por D5 cuando el original vende a 19,99; Tracker-rechaza salteaba Culpa y quedo como aviso; checkout BG "lo confirma la primera venta".

Accion:
1. Precio principal = el del original (ej. 19,99 -> 19,99 en la moneda local, redondo); tachado = precio/0,25.
2. Antes de cerrar: ver_postcompra de ambas tiendas, comparar cada rama aceptado/rechazado. Si conectar_oferta_postcompra no alcanza (rama con oferta creada debajo): borrar en el panel (Chrome de trabajo, turnos.py) y reconectar. Nunca "AVISO" ni "a mano".
3. Checkout: firecrawl_scrape location del pais + mobile; sin creditos = firecrawl-rotar.py y repetir. Nunca pendiente.

## Linea INDEX (seccion productos-digitales)
- [productos-digitales] Precio, funnel o checkout de un clon -> precio del original vivo (no D5); ver_postcompra de ambas rama por rama (panel si no deja); checkout firecrawl pais mobile. [[2026-11-28-clon-precio-del-original]]

## Linea checklist (<=220)
2026-11-28 | clonar-oferta | Clon: precio del original vivo (no D5), funnel igual rama por rama; checkout del pais verificado; sin avisos. [[2026-11-28-clon-precio-del-original]]

## Parches exactos (no aplicados)
A) .claude/skills/clonar-oferta/SKILL.md linea 14: reemplazar "precio local (D5)" por "precio local = el del principal del ORIGINAL VIVO en moneda local redonda (D5 es solo de ofertas nuevas)".
B) misma skill, seccion "## Checkout y precios del clon" (tras linea 75), agregar:
- CIERRE SIN AVISOS (Franco, 2026-11-28): (1) precio principal = original vivo; (2) ver_postcompra de original y clon comparados rama por rama aceptado/rechazado; si conectar_oferta_postcompra no deja, borrar la rama en el panel (Chrome de trabajo) y reconectar; (3) checkout firecrawl location pais + mobile, rotando cuentas sin creditos. "AVISO", "a mano" o "lo confirma la primera venta" = clon no terminado. [[2026-11-28-clon-precio-del-original]]
C) Moldes _staging/oferta-*/worker-clon.txt (bg y los que se copien de el), paso 1: reemplazar "Precio D5 este de Europa ~17 USD en moneda local redondo" por "Precio del principal = el del original vivo en moneda local redonda (NO tabla D5)". Paso 2: agregar al final "si no hay creditos, firecrawl-rotar.py y repetir; nunca dejarlo pendiente". Agregar paso final: "Funnel: ver_postcompra de origen y clon, rama por rama iguales; si el conector no deja, panel por turnos.py; prohibido cerrar con AVISO."
