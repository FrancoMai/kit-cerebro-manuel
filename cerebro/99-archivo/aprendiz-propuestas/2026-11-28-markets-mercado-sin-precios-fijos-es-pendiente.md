# Propuesta aprendiz 2026-11-28: mercado sin precios fijos = pendiente

Accion: ADD (leccion nueva; tema vecino en INDEX linea 47 "multimoneda-markets-verificar", que trata otra cosa: moneda del comprador). Recurrencia: 1ra vez de esta causa.

Senal: un bot o agente de Markets reporta "0 cambios" / "todo ok" y el auditor de Markets da CORREGIR por mercados con 0 precios fijos.

Causa raiz: el bot mide si el mercado del pais EXISTE (proxy) y no si tiene precio fijo cargado por producto (el artefacto).

## Leccion propuesta: 04-lecciones/2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente.md
---
type: leccion
created: 2026-11-28
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Mercado de Markets sin precios fijos es pendiente, no hecho
## Punto clave
Un mercado creado pero con 0 precios fijos cobra por conversion automatica (precio no redondo). Existir no es estar listo: el bot cuenta precios fijos por producto, no mercados.
## Caso (ejemplo)
2026-11-28: Markets-Auto dio "0 cambios" 3 vueltas seguidas; el Markets-Auditor marco CORREGIR: dos tiendas con mercados EUR, GB, CH, CA sin ningun precio fijo, justo antes de arrancar campanas de ampliacion de idioma.
## Accion
Por cada mercado: impultienda_ver_markets y contar precios fijos por producto. 0 = pendiente: cargar precio redondo en moneda local (impultienda_precio_por_pais) copiando la cantidad del mercado base, para principal, bumps y post-compra. Verificar con checkout ?country=XX antes de prender o ampliar una campana.

## Linea de INDEX (productos-digitales)
- **Bot de Markets da "0 cambios"** -> mercado con 0 precios fijos = pendiente. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Linea de checklist (<=220)
2026-11-28 | bot Markets-Auto y markets-auditor | Mercado con 0 precios fijos = pendiente: carga precios redondos en moneda local copiando el mercado base; existir no es listo. [[2026-11-28-markets-mercado-sin-precios-fijos-es-pendiente]]

## Parche (no aplicado)
Bot Markets-Auto (~\herramientas, tarea Cerebro-Markets), paso donde decide "mercado ya existe -> saltar": cambiar por "mercado existe Y precios_fijos >= productos del mercado base -> saltar; si no, cargar precios redondos y contarlo como cambio". El reporte debe listar mercados con 0 precios fijos aunque no haya cambios.

APRENDIZAJE: un reporte de "0 cambios" se verifica contra el dato que importa (precios cargados), no contra la existencia del contenedor.
