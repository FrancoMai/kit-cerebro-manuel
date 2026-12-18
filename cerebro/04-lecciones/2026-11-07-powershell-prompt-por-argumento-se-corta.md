---
type: leccion
created: 2026-11-07
tags: [cerebro-ia]
status: activa
recurrencias: 1
validada: 2026-11-07
moc: "moc-cerebro-ia"
source: "yo, sesion 2026-11-07 (jardin semanal en Windows)"
---

# Un prompt multilinea pasado como argumento a claude.exe llega cortado

## Punto clave
Desde PowerShell, `& claude.exe -p $prompt` manda solo la primera linea del prompt. El jardin respondio a un texto incompleto y no hizo nada. Pasar el prompt por entrada estandar (`$prompt | & claude.exe -p`) lo manda completo.

## Senal de deteccion
Un script PowerShell que llama a `claude -p` con un texto de varias lineas y la salida dice algo como "no llego ningun pedido" o responde a un fragmento.

## Que hacer
- Pasar prompts largos o multilinea por stdin, no como argumento.
- Verificar la corrida por artefacto (commits, diff), no por el exit code: el exit code salio 0 y no hubo cambios.

## Por que importa
Sin esto, la tarea semanal parece funcionar y nunca cura nada.
