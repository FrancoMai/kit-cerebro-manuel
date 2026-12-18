---
type: leccion
created: 2026-11-11
tags: [productos-digitales]
status: activa
moc: moc-productos-digitales
source: "yo, sesion 2026-11-11"
recurrencias: 1
validada: 2026-11-11
---

# Postcompra: downsell CON juego (regla 71), banner de espera y contador verificado

## Punto clave
Franco corrigio mis postcompra: el banner decia "pedido confirmado" en vez de urgencia, los downsells tenian juego y repetian dolores, y afirme que el contador existia sin verificarlo. El estandar vigente sale de esa correccion.

## Que paso
Genere upsells y downsells con el mismo molde (juego en todos, dolores en todos, banner de confirmacion). Dije que el contador estaba sin leer el HTML guardado.

## Por que paso
Copie la estructura del upsell al downsell y confie en el token `{timer}` (Impultienda lo descarta).

## Como evitar
- Texto siempre en el idioma del mercado.
- Banner: "{first-name}, poczekaj! Twoje zamowienie nie jest jeszcze gotowe." (adaptado al idioma), nunca "pedido confirmado".
- Juego en upsell Y downsell (DEROGADO 'downsell sin juego': regla 71, Franco 2026-11-26 y 2026-12-05), con scroll suave automatico al desbloqueo.
- Contador propio en JS, "15:00", visible; leer el HTML guardado (todos los tramos) antes de decir que existe.
- A/B: A y B ambos con juego, prueban otra variable (test 'con juego vs sin juego' prohibido, Franco 2026-12-05).

## Senal de deteccion
Estas por armar un downsell copiando el upsell, o por decir que un contador/script funciona → detente: aplica el estandar y verifica leyendo lo guardado.
