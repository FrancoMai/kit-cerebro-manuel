---
type: ficha-regla
created: 2026-12-11
version: 2026-12-11
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "CLAUDE.md vigente, literal (generar-fichas.py v2); texto largo en [[claude-md-texto-completo-2026-12-11]]"
aliases: [Ficha Postcompra, bumps y upsells]
---
# Ficha de reglas: Postcompra, bumps y upsells

## Punto clave
Reglas operativas de postcompra, bumps y upsells, LITERAL de CLAUDE.md; cada regla vive en UNA sola ficha. Manda lo vigente.
Cambiar una regla = CLAUDE.md + su ficha (propagar-regla.py). Historia y texto largo: [[claude-md-texto-completo-2026-12-11]].

## Reglas

### Vigentes (2026-10-31): leer esto primero
- AOV (Franco, 2026-11-23): meta 100+ USD por cliente. Precio minimo (2026-12-11): front nueva >=17,99 USD; ganadora y clones de ganadora >=19,99 USD; India y Filipinas 12,99; precio de Franco manda [[regla-precio-minimo-front-y-paises-pobres]]. 5 bumps (40-60%) + 4 upsells + 4 downsells (D52). Robot AOV/A-B 03:00 y Clarity 03:40 en toda tienda con ventas; cambios al Telegram 06:00. [[decisiones-aov-franco-2026-11-23]]
- RESCATE AOV 1 PRODUCTO (Franco, 2026-12-12, prioridad n.1 del AOV): meta 100 USD por cliente unico y MINIMO 2 productos por cliente. Cada dia, PRIMERO las tiendas donde casi todos se llevan 1 solo producto: en su historial maximo (impultienda_estadisticas desde la creacion) bump <35% o post-compra <15%. A esas se les sube el AOV YA, como sea: bajar bumps a 20-35% del principal (piso de impulso ~3,9-5,9 USD o local; manda sobre el 40-60%), bump n.1 = el mas barato e irresistible, 'Agregar todas' en combo con descuento, mejorar titulo/descripcion/portada del bump, bajar upsell y downsell (downsell ~4,9-6,9 USD que casi todos compren), cambiar producto por uno que resuelva una necesidad real. Varios cambios juntos si la tienda esta en rescate (no espera la regla de una variable); el principal nunca se baja. Se mide por % de clientes con 2+ productos y AOV 7d; sin mejora en 48 h, otra palanca. Al bajar bumps, revisar el ultimo downsell (repite los bumps con %): piso 5,4 USD, fijarlo con precio_final; con Markets el pais paga el precio fijo del mercado (precio_por_pais), no el base. [[decisiones-aov-franco-2026-11-23]]
- AGREGAR TODAS Y MONEDA UNICA (Franco, 2026-12-12): toda tienda de Impultienda (existentes y toda nueva, clon o modelada) lleva la fila 'Agregar todas' de order bumps PRENDIDA (si el conector no la trae: panel con manos.py en el Chrome de trabajo, regla 46). Congruencia total de moneda: principal, 5 bumps, upsells y downsells con precio FIJO en la moneda local de cada mercado (impultienda_precio_por_pais), para que el cliente pague todo en una sola moneda y nunca le cambie en la postcompra; se verifica con checkout real con IP del pais y captura mobile 360-414 px sin nada cortado antes de dar la tienda por lista. En post-compra NUNCA cargar precio tachado fijo (Impultienda cobra tachado menos descuento = cobra de mas); 'Agregar todas' no existe en tiendas con menos de 2 extras (quiz). Chrome de trabajo 9333: usar chrome-trabajo/cdp-page.js (manos.py apunta a 9222). [[ficha-regla-postcompra]]
- TICKET MINIMO 1,5x (Franco, 2026-11-24): ticket real (Impultienda) >= 1,5x el principal. [[feedback-ticket-minimo-1-5x-valor-real]]

### Reglas duras
58. 5 bumps + 4 upsells + 4 downsells en toda oferta nueva (Franco, 2026-11-25; clones: 70): exactamente, necesidad real atada al principal; auditores verifican 5+4+4. [[aprendizajes-upsells-sabiduria-oculta-2026-11-25]]
71. Postcompra siempre en HTML con juego y A/B (Franco, 2026-11-11): juego dopaminico que no falla (nunca trivia); promesa, 2-3 dolores, 2-3 beneficios; downsell con rebaja real. [[procedimiento-postcompra-html-juegos-ab-obligatorio]]

## Notas de detalle
- [[regla-precio-minimo-front-y-paises-pobres]] [[decisiones-aov-franco-2026-11-23]] [[feedback-ticket-minimo-1-5x-valor-real]] [[aprendizajes-upsells-sabiduria-oculta-2026-11-25]] [[procedimiento-postcompra-html-juegos-ab-obligatorio]]
