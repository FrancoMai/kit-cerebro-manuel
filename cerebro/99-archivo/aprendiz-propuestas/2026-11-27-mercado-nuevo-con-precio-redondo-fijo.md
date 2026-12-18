# Propuesta aprendiz 2026-11-27: mercado nuevo con precio redondo fijo
Accion: ADD (grep "precio redondo", "markets", "mercado moneda": solo el bot Markets lo hace; la creacion manual no tiene regla). Recurrencia: 1ra.

Senal: se crea un mercado en Impultienda a mano (campana multi-pais por idioma) y queda con 0 precios fijos (20,05 EUR, 16,79 GBP, 404,16 MDL por conversion).
Causa raiz: crear el mercado y fijar sus precios se tratan como dos pasos; el chat de campana hizo solo el primero y nadie verifico.

## Leccion (04-lecciones/2026-11-27-mercado-nuevo-con-precio-redondo-fijo.md)
---
type: leccion
created: 2026-11-27
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Mercado nuevo sin precio fijo cobra numeros de conversion
## Punto clave
Todo mercado de Markets creado (a mano o por bot) lleva EN EL MISMO PASO precio redondo fijo en moneda local (D5, tachado = precio/0,25) en el principal y en TODOS los adicionales (bumps, upsells, downsells). Sin eso cobra 20,05 EUR o 404,16 MDL.
Accion: impultienda_configurar_mercado -> impultienda_precio_por_pais por cada producto -> impultienda_ver_markets y contar productos con precio fijo = productos de la tienda; ver checkout ?country=XX. Faltante = no se da por listo.
Ejemplo: tienda RO por idioma rumano, mercados EUR/GBP/CAD/ILS/MDL creados a mano con 0 precios (auditor Markets 2026-11-27).

## Linea de INDEX
- [productos-digitales] Estas por crear un mercado de Markets (moneda nueva, campana multi-pais) -> en el mismo paso precio redondo fijo al principal y a todos los adicionales; ver_markets cuenta 100%. [[2026-11-27-mercado-nuevo-con-precio-redondo-fijo]]

## Linea de checklist (<=220)
2026-11-27 | orquestador/clon-tienda/landing-constructor | Al crear un mercado, fija en el mismo paso precio redondo local a principal y adicionales y verifica con ver_markets. [[2026-11-27-mercado-nuevo-con-precio-redondo-fijo]]

## Parche sugerido
~/herramientas/markets-auditor.prompt.md ya lo detecta; agregar a skill clonar-oferta y lanzar-oferta (paso de cobro/moneda local): "mercado creado = precio_por_pais de todos los productos + ver_markets".
