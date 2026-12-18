# Propuesta 2026-11-14: Windows, py -3 con script en archivo
Accion: ADD

Senal: bash con `python3 - <<EOF ... || py -3` en Windows; cuelga ~120 s y no aplica la edicion (python3 = acceso directo de la Microsoft Store).
Causa raiz: se uso el habito de Linux (`python3` + heredoc por stdin) pese a que CLAUDE.md dice `py -3`; el `||` nunca dispara porque python3 cuelga, no falla.

## Leccion (04-lecciones/2026-11-14-windows-py3-script-en-archivo-nunca-python3-heredoc.md)
---
type: leccion
created: 2026-11-14
tags: [cerebro-ia]
status: activa
moc: moc-cerebro-ia
---
# Windows: py -3 con script en archivo, nunca python3 ni heredoc
## Punto clave
En Windows `python3` es un acceso directo de la Store que cuelga ~120 s sin ejecutar nada; `||` no rescata un cuelgue. Una edicion que "corrio" sin verificar puede no haberse aplicado.
## Accion
1. Usar `py -3 <archivo.py> </dev/null` (script escrito en el scratchpad), jamas `python3` ni `python3 - <<EOF`.
2. Para editar texto preferir Edit/Write.
3. Tras cualquier edicion por script, verificar por artefacto (grep del cambio) antes de decir "listo" (regla 9).

## Linea de INDEX
- **Estas por correr python desde bash en Windows (python3, heredoc, `||`)** → usa `py -3 script.py </dev/null` con el script en archivo; despues grep del cambio. [[2026-11-14-windows-py3-script-en-archivo-nunca-python3-heredoc]]

## Linea de checklist (<=220)
- 2026-11-14 todos los agentes: en Windows ejecutar Python solo como `py -3 archivo.py </dev/null` (nunca python3 ni heredoc) y verificar con grep que la edicion se aplico.
