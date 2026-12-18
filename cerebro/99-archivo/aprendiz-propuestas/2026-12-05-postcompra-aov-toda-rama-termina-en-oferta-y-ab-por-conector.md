# Propuesta aprendiz 2026-12-05: postcompra = AOV, toda rama termina en oferta, A con HTML+juego, A/B por conector

Accion: ADD (leccion) + UPDATE (postcompra-constructor, postcompra-auditor). Recurrencia: regla 71 incumplida por robot (Upsell A sin HTML/juego en 4 tiendas) = 2do strike de "postcompra sin juego" (ver leccion 2026-11-11 downsell sin juego) -> checklist dentro del agente, no agente nuevo.

## Senal de deteccion
Vas a armar, auditar o cerrar un A/B de postcompra, o vas a decirle a Franco "eso hacelo vos en el panel".

## Causa raiz
El constructor y el robot tratan el postcompra como "cumplir piezas" y no como AOV, y el orquestador no busco la tool existente (impultienda_terminar_test_ab) antes de pasarle un paso manual a Franco.

## Leccion propuesta (04-lecciones/2026-12-05-postcompra-objetivo-aov-toda-rama-termina-en-oferta.md)
---
type: leccion
created: 2026-12-05
tags: [productos-digitales]
status: propuesta
moc: pendiente
source: "Franco, correccion 2026-12-05 (auditoria AOV)"
---
# Postcompra: objetivo AOV, toda rama termina en oferta
## Punto clave
El postcompra existe para el AOV: casi todo comprador debe llevarse al menos una oferta post-compra. Toda rama de rechazo termina en una oferta barata irresistible (5-10 USD). La A = formato ganador medido (HTML + juego si gano); la B prueba UNA variable. Tests A/B se terminan por conector, nunca a mano.
## Accion
1. Escalera: upsell -> downsell -> downsell del downsell -> ... ultima rama de rechazo = oferta 5-10 USD; ninguna rama termina en "gracias" sin oferta.
2. Toda version A con HTML propio y juego (regla 71), salvo que el registro A/B muestre "sin juego" ganador medido.
3. Terminar/elegir ganador: impultienda_terminar_test_ab (regla 48/35). Antes de pedirle algo a Franco, listar tools del conector.
Ejemplo: robot dejo Upsell A sin HTML ni juego en 4 tiendas; el orquestador pidio a Franco terminar tests en el panel.

## Linea de INDEX
- [productos-digitales] Postcompra o A/B -> meta AOV: rechazo final = oferta 5-10 USD; A = HTML+juego o ganador medido; cerrar con terminar_test_ab. [[2026-12-05-postcompra-objetivo-aov-toda-rama-termina-en-oferta]]

## Lineas de checklist (<=220)
- 2026-12-05 postcompra-constructor: Cerra toda rama de rechazo con oferta 5-10 USD; A con HTML+juego salvo ganador medido; B = una variable. [[2026-12-05-postcompra-objetivo-aov-toda-rama-termina-en-oferta]]
- 2026-12-05 postcompra-auditor: BLOQUEA si una A no tiene HTML con juego (sin ganador medido) o si una rama de rechazo termina sin oferta. [[2026-12-05-postcompra-objetivo-aov-toda-rama-termina-en-oferta]]
- 2026-12-05 orquestador/robot Upsells-AB: Termina tests A/B con impultienda_terminar_test_ab; nunca le pidas a Franco hacerlo en el panel. [[2026-12-05-postcompra-objetivo-aov-toda-rama-termina-en-oferta]]

## Moldes a cambiar
(`propagar-regla.py buscar "terminar test"` y `buscar "upsell A sin juego"` = 0 moldes; encontrados por grep:)
- .claude/agents/postcompra-constructor.md L22: "Se arma en el panel (Marketing, Tests A/B; solo ahi)." -> "Se arma en el panel o por conector; se TERMINA y elige ganador con impultienda_terminar_test_ab (nunca pedirselo a Franco). La A = formato ganador medido (HTML+juego por defecto); la B prueba una variable."
- .claude/agents/postcompra-constructor.md L30 (y postcompra-auditor.md L38): "Downsell: solo beneficios, sin dolores ni juego (la version con juego es la B del A/B)." -> "Downsell: solo beneficios, sin dolores; la A lleva el formato ganador medido (juego o no) y la B prueba una variable. La ultima rama de rechazo SIEMPRE es una oferta 5-10 USD." Y en el auditor quitar "downsell con juego = CORREGIR".
- .claude/agents/postcompra-constructor.md tras L41: agregar el checklist del constructor.
- .claude/agents/postcompra-auditor.md L20 (chequeo 2): sumar "Version A sin HTML propio o sin juego (sin ganador medido) = BLOQUEAR. Rama de rechazo sin oferta final barata = BLOQUEAR."
- Prompt de la tarea Cerebro-Upsells-AB (robot 03:00; ubicar con `propagar-regla.py buscar Upsells-AB`): agregar el checklist del robot + "verificar con impultienda_leer_html_postcompra que la A tenga HTML y juego en cada tienda".
- 02-notas/procedimiento-postcompra-html-juegos-ab-obligatorio.md: sumar seccion "Objetivo AOV" con los 3 puntos de la Accion.
- Patron viejo para `propagar-regla.py viejo`: "la version con juego es la B del A/B" y "Tests A/B; solo ahi".
