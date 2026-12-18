# Propuesta: auditoria AOV revisa tambien lo que el robot cambio hace <48 h

Accion: ADD (leccion nueva) + UPDATE (D51 en decisiones-aov y postcompra-auditor). Recurrencia: 1ra vez.

## Senal de deteccion
Auditoria profunda de upsells/AOV pedida por Franco y el orquestador excluye o "no toca" cambios del robot Cerebro-Upsells-AB de las ultimas 48 h.

## Causa raiz
La espera de 48 h de D51 es para que el ROBOT no se pise solo, y se leyo como zona intocable para toda auditoria.

## Leccion (04-lecciones/2026-12-05-auditoria-aov-revisa-cambios-del-robot.md)
---
type: leccion
created: 2026-12-05
tags: [productos-digitales, ofertas]
status: propuesta
moc: pendiente
source: "Franco, correccion 2026-12-05"
---
# Auditoria de AOV revisa y corrige lo que hizo el robot

## Punto clave
La ventana de 48 h de D51 frena solo al robot, no a una auditoria.
En una auditoria de upsells/AOV se analiza todo cambio del robot (incluidos los de <48 h) contra el historico de ventas y A/B; si esta mal o se puede mejorar, se corrige en el mismo turno.

## Accion
1. Listar cambios del robot de los ultimos 7 dias (registro-ab-postcompra + logs).
2. Juzgar cada uno con datos historicos (ingreso por comprador, ticket 1,5x, escalera D43/D48, 5+4+4).
3. Mal o mejorable = aplicar el arreglo y anotar en registro-ab-postcompra: "corrige al robot: <que, por que, dato>".
4. Bien = dejarlo y anotarlo como revisado.
Caso: auditoria 2026-12-05, se excluyeron cambios recientes del robot; Franco: "ver y analizar tambien lo que hizo el robot... complementate con todo".

## Linea de INDEX
- Auditoria AOV/upsells excluye cambios recientes del robot -> la ventana 48 h frena solo al robot; auditar y corregir sus cambios, anotar "corrige al robot" [[2026-12-05-auditoria-aov-revisa-cambios-del-robot]]

## Linea de checklist (reglas-de-franco-para-agentes, Checklist aprendido)
- 2026-12-05 postcompra-auditor: en auditoria AOV audita tambien cambios del robot <48 h; corrige si el dato lo pide y anota "corrige al robot" [[2026-12-05-auditoria-aov-revisa-cambios-del-robot]]

## Moldes a cambiar
(`propagar-regla.py buscar "48 h" robot` -> 1 molde; grep manual suma el auditor)
1. 02-notas/decisiones-aov-franco-2026-11-23.md, linea 26 (D51): al final agregar: " La espera de 48 h es solo para el robot: una auditoria de AOV pedida por Franco o el orquestador revisa y corrige tambien los cambios recientes del robot (Franco 2026-12-05)."
2. .claude/agents/postcompra-auditor.md, seccion de chequeos (al final de la lista): "- Cambios del robot Cerebro-Upsells-AB de los ultimos 7 dias, incluidos los de <48 h: auditarlos con el historico; mal o mejorable = CORREGIR y anotar 'corrige al robot' en registro-ab-postcompra."
3. 02-notas/registro-ab-postcompra.md, bajo "## Punto clave": "- Toda correccion humana/orquestador a un cambio del robot va con la etiqueta 'corrige al robot' para que el robot aprenda (Franco 2026-12-05)."
Patron viejo para `propagar-regla.py viejo`: "no tocar lo que el robot (hizo|cambio) hace menos de 48"
