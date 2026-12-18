---
type: leccion
created: 2026-12-11
tags: [cerebro-ia]
status: validada
moc: pendiente
source: "Franco, orden 2026-12-11"
---
# Congruencia total al guardar

## Punto clave
Todo lo que se guarda (cualquier tema, grande o chico) va a TODOS los lugares donde se ejecuta: CLAUDE.md, memoria, HOT, skills, agentes, auditores, gerente, prompts de tareas, scripts/hooks, notas y ficha. Nunca solo a la memoria.

## Caso
La orden del 10/12 "todo en CP CEREBRO" quedo solo en memory/project-todo-en-cp-cerebro-por-ahora.md. CLAUDE.md seguia con "AMPLIACION EN LA MISMA CP" y los trabajadores crearon 2 campanas en CP CEREBRO 2.

## Garantias (2026-12-11)
- hook-garantias-agentes.py (Stop y ahora tambien SubagentStop): toda escritura en CLAUDE.md, HOT.md, cualquier .md de memory/ (MEMORY.md incluido), 04-lecciones o 02-notas/regla|reglas|decisiones|procedimiento|feedback-* exige `propagar-regla.py cerrar` en VERDE antes de terminar.
- propagar-regla.py viejo: la version vieja queda en reglas-descartadas.py y el detector la frena para siempre.
- Tarea Cerebro-Congruencia-Diaria 03:45 (congruencia-nocturna.ps1): detector sin IA; si ROJO o hay memoria nueva en 48 h, lanza el agente congruencia-cerebro.
- Para cuentas Meta: hook-armado-meta.py y meta_ads.py frenan crear campana en CP CEREBRO 2; vigilante.py alarma.
