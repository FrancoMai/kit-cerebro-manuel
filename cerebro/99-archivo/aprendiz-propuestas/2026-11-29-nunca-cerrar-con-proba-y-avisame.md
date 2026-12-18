# Propuesta aprendiz: nunca cerrar un arreglo con "proba y avisame"
Accion: ADD (grep "proba y avis", "avisame si falla", "pruebe" en 02-notas/feedback-*, memoria e INDEX: 0 matches; complementa reglas 9, 41 y 48)

Senal de deteccion: Claude va a cerrar un arreglo con "proba / abri un chat / avisame si falla" dirigido a Franco.
Causa raiz: Claude delego la verificacion del arreglo a Franco en vez de probarlo el mismo y blindarlo contra recaida.

## Leccion propuesta: 04-lecciones/2026-11-29-claude-verifica-el-arreglo-nunca-proba-y-avisame.md
---
type: leccion
created: 2026-11-29
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-29"
---
# Claude verifica el arreglo; nunca "proba y avisame"
## Punto clave
Un arreglo no esta cerrado hasta que Claude lo prueba solo (repro del fallo + prueba que ya no pasa) y deja algo que impida que vuelva (quitar la causa, hook, chequeo o regla). Prohibido cerrar pidiendole a Franco que pruebe.
## Accion
1. Reproducir o comprobar el fallo original por artefacto (regla 9).
2. Aplicar el arreglo y repetir la misma prueba Claude mismo (ej. `claude -p` de prueba, proceso, variable, archivo).
3. Blindar: sacar la causa de raiz (desinstalar, quitar variables/hooks/MCP) y anotar que impide la recaida.
4. Cerrar con "verificado: <prueba y resultado>", nunca con "proba y avisame".
Ejemplo: Headroom (2026-11-29) se desinstalo entero; el cierre correcto era probar un chat nuevo uno mismo.

## Linea de INDEX (area cerebro-ia)
- Vas a cerrar un arreglo con "proba y avisame" -> probalo vos, blindalo contra recaida y cerra con la prueba hecha. [[2026-11-29-claude-verifica-el-arreglo-nunca-proba-y-avisame]]

## Linea de checklist (todos los agentes y chat principal)
- 2026-11-29 | todos | Verifica vos cada arreglo y deja la causa quitada; nunca cierres pidiendo a Franco que pruebe y avise. [[2026-11-29-claude-verifica-el-arreglo-nunca-proba-y-avisame]]

Recurrencia: 1ra vez registrada (afin a reglas 9/41/48, no 3 strikes de esta causa exacta).
