---
type: leccion
created: 2026-12-12
tags: [cerebro-ia, aprendizaje]
status: validada
recurrencias: 2
moc: pendiente
source: Franco, 2026-12-12
---
# Lo que debe pasar siempre va por hook, no por instruccion

## Punto clave
Una regla escrita en un prompt depende de que el agente obedezca; Franco exige que pase si o si. Una tarea programada que no se probo de punta a punta falla en silencio.

## Accion
1. Regla que debe cumplirse siempre = hook (additionalContext, bloqueo) o script; la instruccion en el prompt es solo respaldo. Antes de decir "funciona", probar el hook con un caso real y ver el artefacto.
2. Tarea programada nueva o cambiada = corrida real completa (que hizo el trabajo, no solo exit code) antes de decir que corre sola.
3. Toda tarea avisa su falla a Telegram (URGENTE) si termina sin su artefacto o sale por candado ajeno.
4. Regla de forma de respuesta (cuando hablar, formato) que choca con el prompt del entorno = hook que la recuerde en cada mensaje (UserPromptSubmit) y avise al violarla (PostToolUse) con log, ignorando subagentes; probar con transcripts malo/bueno/roto.

## Ejemplo
2026-12-12: fichas por PRIMER PASO (obediencia) -> pasadas a hooks SubagentStart/PreToolUse Skill/UserPromptExpansion/SessionStart (hook-ficha-inyectar.py, una ficha por hook por el tope de 10.000 caracteres de additionalContext). Cerebro-Fichas-Continuar abortada 02:20 por "NO ES TU CANDADO" sin aviso -> candado propio + URGENTE a Telegram.
2026-12-12 regla 77 (todo al final): solo texto, perdia contra VS Code ("actualizaciones intermedias estan bien") -> herramientas/hook-regla77.py, log herramientas/logs/regla77.log.
