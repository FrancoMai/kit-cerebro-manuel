# Propuesta aprendiz 2026-11-24: precios de clon contra el original vivo

Accion: UPDATE (matchea 2026-11-19-clonar-no-es-lanzar-el-original-manda y clon-auditor punto 5; no es leccion nueva aparte). Recurrencia: 1ra vez de esta causa (sin strike 3).

## Senal de deteccion
Un agente de clon escribe "= <original vivo>" en un precio o override sin haber leido ese precio en el original vivo. En el clon S/O Francia, la postcompra EUR fija (14,90; 12,90; 11,90; 9,90) se declaro igual a Italia, pero Italia solo fija los 5 bumps en EUR y convierte el resto desde USD (x0,9156; 19,99 -> 18,30). FR quedo ~1 EUR mas alto.

## Causa raiz
Se asumio la igualdad con el original en vez de medirla; ademas precio_por_pais es solo escritura y no sirve para leer.

## Leccion (propuesta, <=1.500 car.)
---
type: leccion
created: 2026-11-24
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Precios de un clon se miden en el original vivo, no se asumen
## Punto clave
"Igual al original" es una afirmacion que se verifica. Antes de fijar precios u overrides en un clon: (1) scrapear checkout y postcompra del original vivo con firecrawl_scrape location del pais y anotar cada precio; (2) leer impultienda_ver_markets (precios_fijos) del original para saber cuales son fijos en moneda local y cuales se convierten desde USD; (3) el clon replica esa misma mezcla (fijo donde era fijo, conversion donde era conversion) y la cotizacion del original. precio_por_pais solo escribe: no se usa para leer, se lee con ver_markets o con el scrape.
## Accion
Tabla "precio original vivo vs clon" en precios.md, con fuente de cada valor. clon-auditor la recalcula por scrape; diferencia >0,05 en moneda local sin motivo declarado = CORREGIR. Caso: S/O Francia vs Italia, ~1 EUR de mas en postcompra.

## Linea de INDEX (<=220)
- [productos-digitales] Fijas precios de un clon -> leelos del original vivo (scrape con location + ver_markets precios_fijos); precio_por_pais no lee. [[2026-11-24-clon-precios-se-comparan-con-el-original-vivo]]

## Linea de checklist (<=220)
- 2026-11-24 | clon-tienda, clon-auditor | Precio de clon: leelo del original vivo (scrape location + ver_markets), nunca "= original" sin medir. [[2026-11-24-clon-precios-se-comparan-con-el-original-vivo]]

## Parche exacto
- clon-tienda.md, linea 16 (Entradas): agregar "precios.md debe traer, por precio, el valor del original vivo (scrape location) y si es fijo o convertido (ver_markets precios_fijos)".
- clon-tienda.md, paso 3 (linea 20): antes de aplicar precios, "contar precios_fijos del original y replicarlos; los demas salen de USD x cotizacion del original; no usar precio_por_pais para leer".
- clon-auditor.md, punto 5 (linea 23): agregar "recalcular cada precio de postcompra y bump contra el scrape del original vivo; diferencia sin explicar = CORREGIR".

## Fila registro-pruebas
No aplica (no es prueba de Meta).
