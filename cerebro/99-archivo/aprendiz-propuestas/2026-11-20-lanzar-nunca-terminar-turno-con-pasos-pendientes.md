# Propuesta 2026-11-20: con orden de lanzar el turno nunca termina con pasos pendientes

Accion: UPDATE (extiende 2026-11-12-lanzar-oferta-no-se-cierra-parcial-con-bucle-pendiente y feedback-nunca-dejar-lanzamiento-esperando; INDEX linea 82 ya cubre "no cerrar PARCIAL", no cubre "turno que termina solo"). Recurrencia: 2da vez (pedir token CAPI + parada tras compactar); a la 3ra, checklist ya queda en el skill.

## Senal de deteccion
Fin de turno del orquestador con estado.md con pasos sin tilde, o esperando agentes en segundo plano, o primer turno tras compactar sin leer estado.md; o por pedirle a Franco un dato que se saca solo.

## Causa raiz
El orquestador da por terminado el turno al cerrar un paso o al lanzar agentes, en vez de leer estado.md y encadenar el siguiente.

## Leccion (propuesta, <=1500 car.)
---
type: leccion
created: 2026-11-20
tags: [productos-digitales, cerebro-ia]
status: activa
moc: pendiente
---
# Con orden de lanzar, el turno no termina con pasos pendientes
## Punto clave
Un turno de lanzamiento solo termina con LANZADA. Parar con estado.md incompleto es dejar a Franco de orquestador (caso: bebe Italia, 2026-11-20: se pidio el token CAPI y tras compactar nadie retomo; Franco pregunto "seguis trabajando?").
## Accion
1. Al cerrar cada paso: leer estado.md y arrancar el siguiente en el MISMO turno.
2. Con agentes en segundo plano: hacer en paralelo otro paso independiente; no cerrar el turno a esperar.
3. Tras compactar: primera accion = leer estado.md y seguir, sin resumen ni pausa.
4. Dato que falta (token CAPI, etc.): buscar la via automatica (panel por Chrome de trabajo, regla 48) antes de pedirlo; si de verdad es de Franco, seguir con el resto y pedirlo una vez, en formato regla 66.

## Linea de INDEX (<=220)
- **Estas por cerrar turno en un "lanza X" con pasos pendientes, tras compactar, o por pedir un dato** → leer estado.md y encadenar el paso siguiente; en paralelo si hay agentes; dato faltante: sacarlo solo → [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]]

## Linea de checklist (len ~205, sin oferta)
- 2026-11-20 | orquestador lanzar-oferta | Con orden de lanzar, no cierres el turno con pasos pendientes: lee estado.md y encadena el siguiente; tras compactar, retoma sin pausa | [[2026-11-20-lanzar-nunca-terminar-turno-con-pasos-pendientes]]

## Parches exactos
- Skill lanzar-oferta (~/.claude/skills/lanzar-oferta/SKILL.md), seccion "CIERRE: PROHIBIDO PARCIAL..." (linea 94), agregar al final: "El turno nunca termina con pasos pendientes: al cerrar cada paso lee estado.md y arranca el siguiente; con agentes en segundo plano haz otro paso independiente; tras compactar retoma leyendo estado.md sin pausar."
- Mismo skill, paso del token CAPI: "sacalo solo por el panel (Chrome de trabajo); no se lo pidas a Franco".
- reglas-de-franco-para-agentes.md: agregar la misma linea de checklist (la escribe el orquestador tras PASA).
