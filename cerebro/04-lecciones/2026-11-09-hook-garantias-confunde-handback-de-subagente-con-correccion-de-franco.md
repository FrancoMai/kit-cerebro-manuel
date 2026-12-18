---
type: leccion
created: 2026-11-09
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-09
moc: moc-cerebro-ia
source: "yo, sesion 2026-11-09"
---

# El hook de garantias toma el hand-back de un subagente como correccion de Franco

## Punto clave
`hook-garantias-agentes.py` (UserPromptSubmit + stop) aplica la regex CORRECCION (`rechaz`, `corregi`, `sigue sin`, `mal hecho`...) a CUALQUIER texto que llega como prompt. Un mensaje que empieza con `<agent-message ... [Subagent hand-back]` es de un subagente, no de Franco, pero matcheo, obligo a llamar a `aprendiz` y bloqueo el cierre sin que Franco corrigiera nada. Causa raiz: el hook no distingue el origen del texto.

## Senal de deteccion
El hook dice "Franco corrigio algo ('<agent-message from=...')" o el cierre queda bloqueado pidiendo `aprendiz` cuando Franco solo hizo una pregunta u opinion.

## Accion
- Agente: si el "prompt de correccion" empieza con `<agent-message` o contiene `Subagent hand-back`, NO es de Franco: llamar a aprendiz una vez (NOOP) y seguir; no inventar una correccion.
- Arreglo propuesto (no aplicado, hook fuera del cerebro): en `modo_prompt`, antes de usar CORRECCION, descartar el prompt si `p.lstrip().startswith("<agent-message")` o `re.search(r"Subagent hand-back", p)`; limpiar el gate pendiente si ya se creo. Ejemplo de linea: `if re.match(r"\s*<agent-message", p) or "Subagent hand-back" in p: return`.
