# Propuesta aprendiz 2026-11-27: mercado sin precios fijos

Accion: ADD leccion + UPDATE procedimiento-bot-markets-automatico (sin match en INDEX por "markets"/"precio fijo").
Recurrencia: 1ra vez (el auditor lo pidio 2 vueltas seguidas en la misma tienda).

Senal: mercado no Default con 0 precios fijos (impultienda_ver_markets) = conversion automatica con precio no redondo.
Causa raiz: el bot solo carga precios en los mercados que crea el; el creado a mano no tiene dueno que le ponga precio.

## Leccion propuesta: 04-lecciones/2026-11-27-mercado-de-markets-sin-precios-fijos.md
---
type: leccion
created: 2026-11-27
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
---
# Mercado de Markets sin precios fijos
## Punto clave
Todo mercado no Default de una tienda activa lleva precio fijo redondo en moneda local (D5) en cada producto, sea quien sea que lo creo. 0 precios fijos = conversion automatica = precio feo.
Caso: tienda RO, 5 mercados EUR/GBP/CAD/ILS/MDL creados a mano quedaron sin precios; el auditor lo marco 2 vueltas.
Accion: (1) quien crea un mercado a mano carga impultienda_precio_por_pais en el mismo paso y verifica con ver_markets; (2) el bot, en cada corrida, barre todo mercado no Default con 0 precios fijos y le carga precio redondo.

## Linea de INDEX
- **Creas o revisas un mercado de Markets** -> 0 precios fijos = cargar precio redondo local ya; el bot barre huerfanos. [[2026-11-27-mercado-de-markets-sin-precios-fijos]]

## Linea de checklist (<=220)
2026-11-27 | bot-markets | Al crear un mercado de Markets carga precio fijo redondo a sus productos en el mismo paso; 0 precios fijos = falla. [[2026-11-27-mercado-de-markets-sin-precios-fijos]]

## Parche exacto (no aplicado)
02-notas/procedimiento-bot-markets-automatico.md, tras la linea 14 ("Dos veces por dia ..."), agregar:
"Ademas, en cada corrida barre TODOS los mercados no Default de las tiendas activas: si un mercado tiene 0 precios fijos (creado a mano o por otro), le carga precio redondo D5 a cada producto. Sigue sin cambiar precios fijos existentes."
Y el script del bot (Cerebro-Markets-Auto) implementa ese barrido.
