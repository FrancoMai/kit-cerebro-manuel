# Propuesta 2026-12-10: sesion de fondo con modelo y potencia explicitos
Accion: ADD (UPDATE 08:35: predeterminado = Opus potencia baja; grep "modelo","respaldo","API" en INDEX: sin match; recurrencia 1ra vez)
Senal: se lanza trabajador/resolutor de fondo (gerente.py, lanzar-trabajador.ps1) sin --model.
Causa raiz: el lanzador no tenia parametro de modelo; heredaba el default (el mas caro) o uno fijo en codigo; Franco no podia elegir (clon Brasil gasto 34 M de peso).

## Leccion (04-lecciones/2026-12-10-sesion-de-fondo-modelo-y-potencia-explicitos.md)
---
type: leccion
created: 2026-12-10
tags: [cerebro-ia]
status: activa
moc: pendiente
source: "Franco, chat gerente 2026-12-10"
---
# Toda sesion de fondo lleva modelo y potencia explicitos
## Punto clave
Lo que lanza una sesion de fondo (trabajadores de oferta, resolutor) recibe modelo y potencia de razonamiento elegidos por Franco (torre: preferencias.json) o declarados en el pedido. Nunca heredar el default sin decirlo. PREDETERMINADO DE TODO (Franco 2026-12-10 08:35) = Opus potencia baja: settings.json model=opus + env CLAUDE_CODE_EFFORT_LEVEL=low; lanzadores --model opus --effort low. Fable u otra potencia SOLO si Franco lo pide o lo elige en la torre. Caso: selector agregado pero defaults propios (Sonnet medio torre, Opus medio pendientes, trabajadores en Fable) y global en Fable.
## Accion
Lanzador sin --model/--effort = bug. Leer preferencias.json; el pedido de Franco manda; sin eleccion = opus/low, nunca un default "propio" ni Fable; el modelo usado queda en la salida del lanzamiento.

## INDEX
- [cerebro-ia] **Vas a lanzar una sesion de fondo (gerente.py, lanzar-trabajador.ps1, resolutor)** -> pasar modelo y potencia explicitos (preferencias.json o pedido); sin eleccion = Opus potencia baja; Fable solo si Franco lo pide [[2026-12-10-sesion-de-fondo-modelo-y-potencia-explicitos]]

## Checklist (<=220)
- 2026-12-10 lanzadores: sesion de fondo con --model/--effort explicitos; sin eleccion = Opus low; Fable solo a pedido de Franco. [[2026-12-10-sesion-de-fondo-modelo-y-potencia-explicitos]]

## Moldes a cambiar (buscar: propagar-regla.py buscar modelo -> sin moldes de lanzador listados)
- herramientas/gerente/gerente.py (funcion lanzar): leer preferencias.json y pasar --model/--effort; si falta, error, no default.
- herramientas/lanzar-trabajador.ps1: parametros -Modelo y -Potencia obligatorios, se pasan a claude.
- .claude/skills/gerente/SKILL.md: seccion lanzar: "modelo y potencia = preferencias.json o pedido de Franco".
- Resolutor de la torre (prompt/lanzador): igual.
- Patron viejo para `viejo`: lanzamientos sin --model (claude sin flag de modelo) o con modelo fijo en codigo.
- ~/.claude/settings.json: "model": "opus" y env CLAUDE_CODE_EFFORT_LEVEL=low (aplicado 2026-12-10; verificar).
- herramientas/gerente/torre-servidor.py: defaults del selector = opus/low (torre y pendientes).
- gerente.py y lanzar-trabajador.ps1: default -Modelo opus -Potencia low (no Fable).
- Patron viejo 2: "sonnet" o "fable" o effort "medium" como default en lanzadores/torre.
