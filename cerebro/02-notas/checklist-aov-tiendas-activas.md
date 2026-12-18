---
type: nota
created: 2026-11-24
tags: [productos-digitales, cerebro-ia]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-24 (Franco: aplicar mejoras de [[ingenieria-inversa-subir-aov-2026-11-24]])"
---
# Checklist AOV: cambios de precio o checkout en tiendas activas

## Punto clave
Todo pedido que toque precios, bumps, post-compra o checkout en varias tiendas va en UN prompt completo con esta lista. Lo que no esta en el prompt el agente no lo hace y hay que re-mandarlo (cada reanudacion relee todo su contexto).

## Lista (pegar entera en el prompt del agente)
1. Lista blanca en archivo `_staging/<tarea>/tiendas.md`: toda tienda con campana ACTIVE en Meta francia, haya gastado o no; excluir solo las apagadas. Se arma una vez; todos los agentes la leen.
2. Pre Y post compra siempre juntos en el alcance (nunca uno solo salvo orden de Franco).
3. Bumps: 40-60% del principal, precios DISTINTOS y decrecientes en el orden de muestra (campo `orden`), tachado = precio / 0,25. Al terminar, contar repetidos = 0.
4. Post-compra: cada oferta mas barata que la anterior; cada downsell mas barato que la oferta que reemplaza; revisar la cola final (los bumps reaparecen al final del funnel).
5. Moneda: leer `precios_que_no_cambian` de fijar_precio, actualizar precio_por_pais; el comprador del pais ve SU moneda (verificar). Montos escritos a mano en textos/HTML se actualizan.
6. Checkout: "Pago despues de los order bumps" ON, fila "Agregar todas las ofertas" ON, descripcion de upsells y descripcion entera ON. Cada bump con descripcion (si falta, escribirla: copy es de Claude, tambien en el original y sus clones).
7. Tests A/B: no cambiar precio dentro de un test de otra variable; no tocar bumps y post-compra de la misma tienda el mismo dia si hay tests vivos (o declararlo y anotar que la lectura reinicia en [[registro-ab-postcompra]]).
8. Verificar TODAS las tiendas tocadas: firecrawl_scrape mobile:true + location del pais (precio, moneda, orden, fila, descripciones, nada cortado). Pais que firecrawl no alcanza = "SIN VERIFICAR" en una linea.
9. Salida a archivo (`_staging/<tarea>/resultado.md`) + resumen <=10 lineas.
- (2026-12-03, caso India) Precios por PAIS segun poder adquisitivo: bumps 40-60% del principal en moneda LOCAL; la B nunca muestra mas de 1,5x la A; post-compra con 20+ vistas y 0 pagos en 7d = bajar en ese pais. Revisar precios fijos del mercado, no solo el USD de la tienda.
- RESCATE AOV 1 PRODUCTO (Franco, 2026-12-12, prioridad n.1 del AOV): meta 100 USD por cliente unico y MINIMO 2 productos por cliente. Cada dia, PRIMERO las tiendas donde casi todos se llevan 1 solo producto: en su historial maximo (impultienda_estadisticas desde la creacion) bump <35% o post-compra <15%. A esas se les sube el AOV YA, como sea: bajar bumps a 20-35% del principal (piso de impulso ~3,9-5,9 USD o local; manda sobre el 40-60%), bump n.1 = el mas barato e irresistible, 'Agregar todas' en combo con descuento, mejorar titulo/descripcion/portada del bump, bajar upsell y downsell (downsell ~4,9-6,9 USD que casi todos compren), cambiar producto por uno que resuelva una necesidad real. Varios cambios juntos si la tienda esta en rescate (no espera la regla de una variable); el principal nunca se baja. Se mide por % de clientes con 2+ productos y AOV 7d; sin mejora en 48 h, otra palanca. Al bajar bumps, revisar el ultimo downsell (repite los bumps con %): piso 5,4 USD, fijarlo con precio_final; con Markets el pais paga el precio fijo del mercado (precio_por_pais), no el base. [[decisiones-aov-franco-2026-11-23]]

- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. En post-compra NUNCA cargar precio tachado fijo (Impultienda cobra tachado menos descuento = cobra de mas); 'Agregar todas' no existe en tiendas con menos de 2 extras (quiz). Chrome de trabajo 9333: usar chrome-trabajo/cdp-page.js (manos.py apunta a 9222). [[ficha-regla-postcompra]]
