# Propuesta aprendiz 2026-12-01: bot de Markets carga el valor de los bonos desde el mercado principal

Accion: UPDATE (parche al prompt del bot) + ADD (leccion, linea INDEX, linea checklist). Recurrencia: 3 en el mismo dia (3 vueltas del auditor) = checklist dentro del bot, no agente nuevo.

## Senal de deteccion
Markets-Auditor dice "bonos sin valor fijo" o "bonos sin redondear" (ej. 14 de 17 precios en mercado BR; bonos 9306/6514/4653 Kz en AO) y el log del bot dice "no tengo su valor base en USD".

## Causa raiz
El prompt de markets-auto (linea 27) ordena cargar valor_mostrado de los bonos pero no dice DE DONDE sale el valor base, y el bot se salta el paso.

## Leccion propuesta (04-lecciones/2026-12-01-markets-valor-de-bonos-sale-del-mercado-principal.md)
---
type: leccion
created: 2026-12-01
tags: [productos-digitales]
status: aplicada-2026-12-02
moc: moc-productos-digitales
---
# El valor de los bonos en un mercado nuevo sale del mercado principal
## Punto clave
Al crear un mercado en Markets, el valor de cada bono no esta en USD en ningun lado: se lee el valor_mostrado del bono en el mercado principal de la tienda (impultienda_ver_markets o el producto), se convierte a la moneda local y se redondea sin centavos raros. Sin ese paso quedan bonos sin valor fijo o con montos feos (9306 Kz).
## Accion
Por cada bono: valor base = valor_mostrado del mercado principal (o precio_original del producto) / cotizacion de esa moneda -> USD -> moneda local -> numero redondo comercial. Contar al cerrar: precios_fijos del mercado = productos no-bono + bonos; si falta uno, el mercado no esta listo. Nunca escribir "no tengo su valor base".
Caso: tiendas Portugal y Brasil, mercados BR y AO, 3 vueltas del auditor el 2026-12-01 sin arreglo.

## Linea de INDEX (area productos-digitales)
- **Estas por crear o completar un mercado de Markets con bonos** -> valor del bono = valor_mostrado del mercado principal convertido y redondeado; contar precios_fijos = no-bono + bonos antes de cerrar. [[2026-12-01-markets-valor-de-bonos-sale-del-mercado-principal]]

## Linea de checklist (reglas-de-franco-para-agentes.md) (len < 220)
- 2026-12-01 | markets-auto | Bono en mercado nuevo = valor_mostrado del principal convertido y redondeado; contar precios_fijos = no-bono + bonos. [[2026-12-01-markets-valor-de-bonos-sale-del-mercado-principal]]

## Parche exacto (no aplicado)
Archivo ~\herramientas\markets-auto.prompt.md, linea 27 ("- BONOS: cargar valor_mostrado redondo..."). Reemplazar el inicio por:
"- BONOS: el valor base NO esta en USD: leerlo del valor_mostrado de cada bono en el mercado principal de la tienda (impultienda_ver_markets; si no tiene, precio_original del producto en la moneda de la tienda), pasarlo a USD con la cotizacion y a moneda local, redondo sin centavos raros (miles redondos en AOA/HUF/etc.), y cargarlo con impultienda_precio_por_pais. PROHIBIDO dejar un bono sin valor o escribir 'no tengo su valor base'. Si un mercado ya existente tiene bonos sin valor o sin redondear (lo marca markets-auditor-ultimo.md), corregirlo en esta vuelta."
Y agregar al paso de lectura inicial: "Leer ~\herramientas\logs\markets-auditor-ultimo.md (si existe) y corregir primero sus CORREGIR pendientes."
