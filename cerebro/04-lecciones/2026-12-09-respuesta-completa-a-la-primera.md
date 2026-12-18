---
type: leccion
created: 2026-12-09
tags: [cerebro-ia]
source: "yo, sesion 2026-12-09 (Franco corrigio: 'eso no puede pasar nunca mas', regla dura)"
status: activa
recurrencias: 1
moc: moc-cerebro-ia
---

# Respuesta completa a la primera: 4 pasadas antes de decir "listo"

## Punto clave
Nunca entregar algo como terminado ("listo", "completo", "pega esto") sin 4 pasadas: todo lo que Franco pidio en el chat, lo que ya existe y se puede romper, las reglas que choca, y prueba por artefacto. Franco no tiene que preguntar "estas seguro?". Lo exige hook-completitud.py (Stop). Regla 76.

## Que paso
2026-12-09: Claude entrego la nota del modo GERENTE ([[diseno-modo-gerente-unico-y-torre-de-control-2026-12-09]]) con "pega esto en un chat nuevo y construi". Franco pregunto si estaba seguro y recien ahi Claude reviso y encontro 7 huecos: lista de lo que no se rompe, interruptor y vuelta atras, reglas de CLAUDE.md que cambian, ~70 sesiones de historial en otras carpetas, secretos y privacidad al leer chats, respaldo si SendMessage no llega, criterio de terminado por fase.

## Por que paso
Se reviso contra el ultimo mensaje, no contra todo el chat ni contra lo que ya corre en el cerebro. La completitud dependia de la memoria del modelo, sin control del harness.

## Como evitar
1. PEDIDO: releer TODOS los mensajes de Franco del chat; cada pedido cubierto con su detalle.
2. LO QUE EXISTE: scripts, hooks, tareas programadas, skills, agentes, otras sesiones y carpetas que esto toca o puede romper; decir como se protege. Si el cambio toca como funciona el cerebro (guardado, hooks, tareas, scripts compartidos): decir en la MISMA entrega el peor caso (traba, chat viejo que no conoce el cambio, tarea programada) y por que falla hacia lo seguro, sin esperar que Franco lo pregunte (2026-12-11).
3. REGLAS: chequear CLAUDE.md y decisiones de Franco; si chocan, decir cual manda y escribirlo.
4. PRUEBA: cada afirmacion verificada (regla 9) o marcada "sin verificar" con como se verifica; criterio de terminado.
5. El hook Stop bloquea una vez el cierre cuando el texto anuncia fin; con stop_hook_active no repite (sin bucle).
