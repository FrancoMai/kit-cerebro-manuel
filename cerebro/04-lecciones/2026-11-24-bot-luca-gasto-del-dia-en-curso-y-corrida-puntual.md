---
type: leccion
created: 2026-11-24
tags: [meta-ads]
status: activa
moc: moc-meta-ads
source: "yo, sesion 2026-11-24"
---

# Bot Luca: el gasto "va X" no incluye hoy; corridas puntuales con script aparte

## Punto clave
El bot cuenta solo dias cerrados: dijo "Cortisolo va 37,72 USD, sigue" cuando Meta ya mostraba 47,48 (campana de 15 USD/dia, ~10 USD de perdida sin ventas de mas). Por eso Franco "veia" 40 USD y el bot no.

## Senal
Franco pide correr el bot "ahora" o apagar al llegar a N USD, y el simulacro dice ESPERAR.

## Que hacer
- REGLA DE FRANCO (2026-11-24, aplicada en luca_bot.py, respaldo luca_bot.py.bak-2026-11-24): para APAGAR sin ventas el gasto cuenta HOY (perdida real); para ESCALAR solo dias cerrados; en otros momentos tambien se mira el dia. Si Meta ya cuenta compras hoy, no se apaga hasta cruzar con Impultienda.
- Antes de decir "todavia no llega", leer el gasto total real con insights date_preset=maximum (incluye hoy) y contrastar con el "va X" del bot. Nunca dar el reporte del bot como el dato final (regla 9).
- Pedido puntual de un horario o umbral distinto = script aparte de una sola vez (herramientas/apagar_hoy_16h.py como molde) + tarea Once; no tocar luca_bot.py ni su plan.
- Register-ScheduledTask: no usar -DeleteExpiredTaskAfter con trigger -Once sin fin (error 0x80041319, EndBoundary).
- Meta con compras y Impultienda 0: no apagar; las ventas de Impultienda llegan solo hasta ayer, las de hoy no se ven.
- Para ahorrar tokens: correr `luca_bot.py | grep -v ESPERAR` y no releer escala-vuelta.ps1 ni la cabecera del bot.
- Campana relanzada (Franco 2026-11-24, Fegato IT - Ventas <ID>): su vida cuenta desde la fecha de relanzamiento; se registra en herramientas/luca-bot-plan.json clave "reinicios" {id: fecha}. Al relanzar una campana con historial, agregarla ahi siempre.
