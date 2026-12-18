---
type: nota
created: 2026-11-28
tags: [productos-digitales, finanzas]
source: "yo, sesion 2026-11-28 (chat AOV S/O con Franco)"
status: activa
moc: "[[moc-productos-digitales]]"
aliases: ["Ingenieria inversa estandar Japon post-compra S/O"]
---

# Ingenieria inversa: estandar Japon en post-compra y bumps de S/O (2026-11-28)

## Punto clave
Salio: 15 tiendas S/O con escalera de precios de Japon (A), B mas cara con ruleta y -75%, bumps de Japon, robot que nunca deja un precio quieto. Costo: ~13 agentes y ~3M tokens, 3 rehechos evitables (bumps frenados por mal razonamiento, lote de HTML a 1 agente, B con 0% sin tachado). Proxima vez: el checklist de abajo en UN prompt por frente, repartido desde el inicio.

## Razonamiento que llevo al resultado
1. Franco dijo "Japon tiene el mayor ticket". Se midio AOV 7d por tienda (logs/aov-medicion.json, gratis) y se confirmo: JP 50,6 USD = 2,7x el principal.
2. Se separo POR QUE: misma secuencia en todos los clones; cambia el PRECIO (U1 47, U2 37) y la toma de bumps (55%). La tasa de post-compra era igual a otras.
3. Franco leyo "India gana en post-compra". Se midio facturado/30d: India 21 USD vs JP 158. Regla: comparar por ingreso por comprador, nunca por % de aceptacion.
4. Se cruzo con A/B previos: 47 gana en JP/HU, pierde en RO -> en RO precio intermedio (27), no volver al barato.
5. Estandar: A = mejor configuracion medida; B = siempre algo que suba mas el ingreso. Lo que gana en una tienda se replica como B en las demas.

## Errores y causa raiz
- Bumps frenados "para no confundir que movio el ticket": falso, Impultienda separa venta de bump y de upsell. Causa: no pensar que dato ya da la plataforma antes de inventar una restriccion.
- Lote de 30 HTML a 1 agente: se quedo sin contexto en 10. Causa: no estimar llamadas (cada subida manda la pagina 2 veces).
- B con precio alto en el PRODUCTO y oferta al 0%: el HTML escondio tachado y %. Hubo 2 pasadas extra (U1/U2 y despues downsells/3x1). Causa: no leer ver_postcompra de la B despues de cambiar el precio.
- NL: B compartia producto con la A; cambiar_producto_oferta_postcompra toca todas las ofertas del producto -> panel + producto propio + cargar entregable.
- Ids cortos en lote.md: un agente fallo la primera llamada. Guardar siempre ids completos.

## Checklist para la proxima (subir AOV en muchas tiendas)
1. Medir con lo que ya existe: aov-medicion.json + metricas_postcompra (facturado por oferta) de la tienda modelo y la mejor rival. 2 llamadas.
2. Decidir A (mejor medida) y B (mas alta) por tienda; mercados donde el alto ya perdio = intermedio.
3. UN prompt por frente (precios, bumps, HTML), con: ids completos, -75% = producto final x4 + precio fijo x4 + 75% por oferta_id, ver_postcompra antes (si la A usa el producto: producto propio por panel con entregable), verificar ver_postcompra despues.
4. Lotes de HTML: generar el molde, auditar 1, y repartir en 3 agentes por grupos de tiendas desde el inicio.
5. Bumps y post-compra en el mismo pase (se miden por separado).
6. Cierre: listar_tests_ab + ver_postcompra de 2-3 tiendas al azar y captura mobile de 1.

## Ahorro de tokens
- Lo barato que funciono: leer el registro A/B y el json del robot antes de llamar al conector.
- Lo caro: agentes que releen todo; mandar fixes de a uno. Juntar todas las correcciones del auditor en un solo mensaje (se hizo bien).
- Chat paso de 150k: el seguimiento de agentes en el mismo chat suma; para frentes largos, cerrar con /orden y seguir en chat nuevo.

## Pendiente
- Revision 2026-12-05: AOV 7d por tienda, % pedidos con bump (base JP 55, GR 9, RO 25) e ingreso por comprador A vs B.
- Captura mobile de las B con ruleta (nadie la miro en pantalla).
- Grecia: mismo precio de bump que JP y 9% de toma -> el freno es texto/presentacion; probar B de textos.
