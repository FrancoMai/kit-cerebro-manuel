---
type: leccion
created: 2026-10-24
tags: [meta-ads]
source: "Franco, sesion 2026-10-24 (criterio declarado); manual-definitivo-productos-digitales y surfeo-por-horario-pico (terceros, solo respaldo)"
status: activa
recurrencias: 3
validada: 2026-10-28
moc: "[[moc-meta-ads]]"
---

# En cost cap la canilla es la puja; se juzga en ventanas de 3/7 dias, nunca por el dia

## Punto clave
- Conjunto/campana con ventas: se mide en ventana de 3 y 7 dias con venta real (manual: 15/7/3 dias, "nunca el dia"). Tras tocar algo, 48 h sin juzgar y un cambio por conjunto cada 72 h. - Apagar anuncios sin ventas por gasto acumulado (>= 10 USD) sigue valiendo. - Cost cap: el control es el bid, no el presupuesto ni la pausa. Caro pero bueno en historial: bajar la puja DRASTICAMENTE de una (ej.


## Qué pasó
Pause dos conjuntos CostCap (TESTEOS FRANCIA "ADS X 4 - Copia", francia "Conjunto 29 - Copia") por un
solo dia malo (0 ventas con 20 USD; CPA 39,94). En 7 dias el primero tenia CPA 14,47 y ROAS 1,75: era el
mejor de la cuenta. Franco lo hizo reactivar. Lo pause leyendo la regla de Lauti por dia y la 29 sin ventana.

## Por qué pasó
Aplique el corte del dia a un conjunto de puja con tope. Ahi el presupuesto grande (500-575 USD) no gasta:
solo gasta lo que permite la puja. Apagar tira el aprendizaje; la puja lo evita.

## Cómo evitar
- Conjunto/campana con ventas: se mide en ventana de 3 y 7 dias con venta real (manual: 15/7/3 dias,
  "nunca el dia"). Tras tocar algo, 48 h sin juzgar y un cambio por conjunto cada 72 h.
- Apagar anuncios sin ventas por gasto acumulado (>= 10 USD) sigue valiendo.
- Cost cap: el control es el bid, no el presupuesto ni la pausa. Caro pero bueno en historial: bajar la
  puja DRASTICAMENTE de una (ej. de 17 a 14 o menos) para frenar el gasto. Vende mucho: subirla de a pasos.
  Es abrir y cerrar la canilla. Los presupuestos altos no chocan con el tope de 30 USD (lo limita la puja).
- Campanas y escalados nuevos: arrancar con POCO presupuesto e ir de a poco (orden de Franco 2026-10-24).
- En trabajo de ads, releer [[manual-definitivo-productos-digitales-2026-10-20]] y
  [[surfeo-por-horario-pico-manual-operativo-de-terceros]] antes de decidir (criterio de Franco).
- Criterio de rentabilidad (Franco, 2026-10-24, source: "yo, sesion 2026-10-24"): ser muy rata con el costo. Objetivo ROAS 2, minimo ROAS 1,50 en la ventana de 3/7 dias; si en el tiempo queda por debajo de 1,50, se apaga. Claude decide solo. Gana a la nota de break even 1,12 (esa queda como piso absoluto). Ticket medio FR ~25 USD: ROAS 2 = CPA ~12,6; ROAS 1,5 = CPA ~16,8.
- Cambiar la puja por el MCP pausa el conjunto (status_forced_to_paused): reactivar y leer el bid de vuelta (verificado 2026-10-24). 25/10: en cuenta con borrador el update queda staged (is_draft=true): hay que publicar con ads_activate_entity object_ids=[conjunto] y publish_as_active=true, y releer bid y estado. Por la Graph API directa (el bot) NO pausa: releido ACTIVE.
- Canilla abierta por pasos (Franco, 2026-10-25): sin gasto en 1 h → puja +1 USD; si a los 40 min el gasto no cambio, otro +1, hasta que gaste; 10 USD sin venta → se apaga; 2+ ventas con ROAS >= 2 → puja +1. Funciono: G4/G5 pasaron de 0,20 a ~1 USD/dia al abrir de 12 a 12,84.
- Escalados nuevos (Franco, 2026-10-24, regla 38 de CLAUDE.md): anuncio sin ventas con ~8-10 USD gastados el mismo dia que arranco = se apaga directo (Lauti, conservador, porque el presupuesto es recortado). Si ya vendio, manual de la Biblia (ventanas).
- Al crear campana OUTCOME_SALES por el MCP, Meta le mete product_catalog_id (pasó de nuevo 24/10 en 2 cuentas): se saca con {"promoted_object":null} antes de agregar conjuntos. Un creativo de video con image_url Y image_hash falla al publicar (ObjectStorySpecRedundant): no reusarlo por creative_id. Cuenta UNSETTLED = no se crean anuncios (error 2490592).
- Identidad de anuncios (Franco, 2026-10-24, regla 18 actualizada): siempre pagina de Facebook, nunca cuenta de Instagram. Anuncio inline con object_story_id + url_tags, sin instagram_user_id. Tambien arregla el error ObjectStorySpecRedundant de los videos que fallaban por creative_id.

## Recurrencia 3 (2026-10-28): el bot abrio la canilla sin ventas, y despues la cerro de mas
- Que paso: la canilla (abre +1 USD si no gasta) y la regla de pico (abre +7 %) del bot subieron la puja de
  conjuntos ES global y COSTCAP con 0 ventas en 4 dias: el CPA subio. Despues, la regla quedo tan estricta
  que no abrio en CP Manual (peli: 4 ventas y ROAS 4d 3,5). Y las pujas de espiritu Copia 2 bajaron con ROAS
  4d 1,94-1,97 con 17 ventas.
- Por que: abrir y cerrar la puja con UN dia de datos, o con la regla sin evidencia minima.
- Como evitar (aplicado en el bot): abrir puja solo con 2+ ventas y ROAS 4d >= 2, o venta de hoy con ROAS
  >= 2 (con enfriamiento de 3 h). Canilla y pico nunca abren sin esa evidencia. Cerrar: ROAS 4d bajo 2.
  El dia a dia (cada 20 min) mira hoy para subir y la ventana de 4 dias para bajar.
- Propuesta (recurrencia 3): promover a regla dura de CLAUDE.md. Esperando OK de Franco.
