# Propuesta aprendiz 2026-11-28: mercado sin precios fijos = pendiente
Accion: ADD (la linea 47 del INDEX habla de multimoneda/afirmar moneda; esta es la falla de un bot que solo chequea si el mercado existe). Recurrencia: 1ra vez.

Senal: un bot o auditor de Markets reporta "0 cambios" en tiendas con mercados recien creados (por ejemplo por Ampliacion de idioma).
Causa raiz: el bot daba por bueno un mercado solo porque existia, sin contar sus precios fijos.

## Leccion (04-lecciones/2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente.md)
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Mercado de Markets sin precios fijos es pendiente, no OK
## Punto clave
Que un mercado exista no lo deja listo. Si tiene 0 precios fijos, el cliente ve un precio convertido y no redondo. El bot lo cuenta como pendiente y le carga los precios.
## Caso
El 2026-11-28, el bot Markets-Auto corrio 2 veces y dio "0 cambios". Los mercados creados por Ampliacion de idioma seguian con 0 precios fijos: EUR (BE/NL), GB, CH y CA en una tienda, y EUR (7 paises), GB y CH en otra.
## Accion
Por cada mercado, contar los precios fijos con impultienda_ver_markets. Si da 0, copiar los precios del mercado del pais de origen, convertidos a la moneda local y redondeados (impultienda_precio_por_pais). Despues volver a contar: tiene que dar mas de 0.

## Linea de INDEX (area productos-digitales)
- **Un bot o auditor de Markets dice "0 cambios" o "OK" sobre una tienda con mercados nuevos** -> contar los precios fijos de cada mercado; si da 0 es pendiente: cargar los del pais de origen, redondos en moneda local, y volver a contar. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Linea de checklist (Markets-Auto / Markets-Auditor)
- 2026-11-28 markets-auto: Mercado con 0 precios fijos = pendiente: cargar los del pais de origen, redondos en moneda local, y recontar antes de reportar OK. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Parche (no aplicado)
Bot Markets-Auto (en ~/herramientas): en el chequeo de cada mercado, cambiar "existe = OK" por "existe y tiene 1 o mas precios fijos = OK". Si tiene 0, cargar los precios del mercado de origen redondeados y sumarlo al conteo de cambios. Markets-Auditor: pasar a CORREGIR si algun mercado tiene 0 precios fijos.
