---
type: leccion-propuesta
created: 2026-11-17
tags: [cerebro-ia]
status: propuesta
moc: pendiente
---
# Frase ambigua: lectura minima; memoria nueva se verifica contra reglas viejas

**Senal:** Franco dice algo corto o ambiguo ("no usamos X") y el agente lo amplia a una accion que APAGA algo (ubicacion, funcion, regla); o una memoria nueva choca con una regla vigente y se obedece sin cotejar.
**Causa raiz:** se eligio la lectura amplia de una frase ambigua y se confio en una memoria nueva sin verificarla contra CLAUDE.md/AGENTS.md; el error se propago a leccion, checklists y hooks.

## Punto clave
Ante una frase ambigua, aplicar la lectura minima que no apaga nada y no ampliarla; si el alcance importa, una pregunta simple con opciones numeradas. Antes de obedecer una memoria nueva que choque con una regla vieja, leer la regla en CLAUDE.md/AGENTS.md.

## Accion
1. Frase ambigua: elegir la interpretacion que deja todo como esta (no desactivar, no borrar, no restringir).
2. Memoria/leccion nueva que contradice una regla: cotejar con CLAUDE.md/AGENTS.md antes de aplicarla ni escribir checklists.
3. No propagar a hooks ni checklists hasta confirmar.
Ejemplo: "no usamos Instagram" se leyo como "sin ubicacion Instagram" y se apago; lo correcto era solo "sin cuenta IG aparte".

**INDEX:** Estas por interpretar una frase corta/ambigua de Franco o por obedecer una memoria nueva que choca con una regla vieja -> lectura minima que no apaga nada; cotejar con CLAUDE.md antes de aplicar. [[2026-11-17-frase-ambigua-lectura-minima-y-verificar-memorias]]

**Checklist (<=220):** 2026-11-17 todos los agentes: ante frase ambigua aplica la lectura minima que no apaga nada; antes de obedecer una memoria nueva, cotejala con CLAUDE.md. [[2026-11-17-frase-ambigua-lectura-minima-y-verificar-memorias]]

**Accion:** ADD (relacionada con 2026-11-17-meta-instagram-siempre-prendido-con-pagina-facebook, no la duplica). Sin parche de agente.
