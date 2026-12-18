---
type: propuesta
created: 2026-11-19
tags: [cerebro-ia]
status: propuesta
moc: moc-cerebro-ia
---

# Propuesta: pedido de quitar algo puntual = cambio minimo

Accion: ADD (Grep en INDEX por alcance/minimo/exagerar: sin leccion que lo cubra).
Recurrencia: sin dato de 3 strikes; es la 1ra registrada. Si se repite, checklist dentro del flujo de /aprende y reglas nuevas, no agente nuevo.

## Senal de deteccion
Franco pide quitar, prohibir o dejar de hacer UN elemento concreto y el plan toca mas de 2 archivos o crea regla, leccion, indice y parrafos en varios agentes.

## Causa raiz
Se trato un pedido chico como una politica nueva y se propago a todo el sistema sin confirmar el alcance.

## Leccion (borrador)
```
---
type: leccion
created: 2026-11-19
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Quitar un elemento puntual: cambiar lo minimo

## Punto clave
Si Franco pide quitar o dejar de hacer una cosa concreta, se corta esa cosa en el lugar donde se produce y nada mas. Reglas, lecciones y parrafos en agentes solo se agregan si el lo pide o si el cambio minimo no alcanza para que no vuelva.

## Accion
1. Hallar donde se origina el elemento (script, plantilla) y quitarlo ahi. Eso suele bastar.
2. Si pensas sumar regla nueva, leccion o texto en 3+ agentes/skills: antes decile a Franco en una linea que vas a tocar y pedi alcance.
3. Nunca neutralizar scripts o agentes extra "por las dudas".
4. Al cerrar, listar que archivos cambiaron y confirmar que no se toco nada mas.

Caso: se pidio quitar el adorno de esquinas en ebooks; se agrego regla, leccion, indice y parrafo en 5 agentes y 1 skill. Franco: "no exageres".
```

## Linea de INDEX
- [cerebro-ia] Franco pide quitar/prohibir UN elemento puntual -> cambiar solo donde se origina; no crear regla ni tocar varios agentes sin confirmar alcance. [[2026-11-19-quitar-elemento-puntual-cambiar-lo-minimo]]

## Linea de checklist (<=220 caracteres)
2026-11-19 | todo agente | Si te piden quitar un elemento puntual, cambia solo su origen y confirma el alcance antes de tocar 3+ archivos o crear reglas | [[2026-11-19-quitar-elemento-puntual-cambiar-lo-minimo]]

## Parche a agentes/skills
Ninguno. Pendiente que Franco decida si deshacer lo ya propagado a los 5 agentes y la skill (regla 10: la decision es suya); no se toco nada.

## Fila registro-pruebas-meta-ads
No aplica (no es prueba de Meta).
