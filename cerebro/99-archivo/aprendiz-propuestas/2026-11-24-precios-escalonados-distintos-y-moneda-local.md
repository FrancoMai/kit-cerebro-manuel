# Propuesta aprendiz 2026-11-24: precios escalonados distintos y moneda local

Accion: ADD (grep "escalon|repetid|bump" en INDEX: sin match de precios). Recurrencia: 1ra vez.

Senal de deteccion: estas por fijar o bajar precios de order bumps o upsells (por factor/porcentaje del principal, en lote o en varias tiendas).
Causa raiz: el prompt fijo escalones por porcentaje sin exigir precios distintos y ordenados, y con 5 bumps los porcentajes redondeados cayeron en el mismo precio; nadie conto repetidos ni miro la escalera post-compra.

## Leccion (04-lecciones/2026-11-24-precios-bumps-upsells-distintos-escalonados.md)
---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24"
---
# Bumps y upsells: precios distintos, de mayor a menor, en moneda local

## Punto clave
Todo bump pre-compra y todo upsell post-compra lleva un precio DISTINTO y escalonado de mayor a menor en el orden en que se muestra. Un factor por porcentaje no alcanza: con 4-5 items el redondeo repite precios.

Caso: al bajar bumps al 45-55% del principal con escalones 0,45/0,50/0,55, las tiendas con 5 bumps quedaron con 3 bumps iguales a 10,90 y no se reviso la escalera post-compra.

## Accion
1. Antes de fijar: listar todos los items en orden de muestra y asignar un precio por item, estrictamente decreciente.
2. Despues de fijar: leer los precios reales de la tienda, contar repetidos (debe dar 0) y verificar orden decreciente, en bumps y en post-compra.
3. Verificar como visitante del pais (firecrawl location) que vea el precio en su moneda local.

## Linea de INDEX
- [productos-digitales] Precios de bumps/upsells (por % o en lote) -> distintos y de mayor a menor en orden de muestra; 0 repetidos; moneda local. [[2026-11-24-precios-bumps-upsells-distintos-escalonados]]

## Linea de checklist (agentes: landing-constructor, postcompra-constructor, landing-auditor)
- 2026-11-24 landing/postcompra-constructor, landing-auditor: bumps y upsells con precio distinto y decreciente en orden de muestra; repetido = CORREGIR. [[2026-11-24-precios-bumps-upsells-distintos-escalonados]]

## Parche (no aplicado)
- landing-auditor, chequeos de bumps: "Precios repetidos entre bumps o upsells >0 = CORREGIR; orden no decreciente = CORREGIR; precio no local desde el pais = CORREGIR."
- landing-constructor y postcompra-constructor, al fijar precios: "Asignar un precio por item, estrictamente decreciente en orden de muestra; nunca solo factor %."
- Nota para el orquestador: todo prompt que delegue cambios de precio en lote debe incluir esa exigencia.
